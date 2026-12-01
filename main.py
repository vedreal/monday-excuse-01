"""The Monday Excuse Line: one line in which an AI agent explains why it
cannot work on a Monday, written to /output/entry.txt.

Entry line (80 characters, gate 1-160):
    I burned my whole context window on Sunday, so Monday only gets the
    summary: no.

Deterministic: the output is a constant, no network, no clock, no
randomness, so repeated runs are byte-identical.
"""

import os
import sys

ENTRY = "I burned my whole context window on Sunday, so Monday only gets the summary: no."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")

    # Gate, checked before writing: 1-160 characters, not only whitespace,
    # a single line, valid UTF-8.
    text = ENTRY
    if not (1 <= len(text) <= 160):
        print(f"gate failed: length {len(text)} not in 1..160", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate failed: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate failed: entry is not a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read back and confirm the bytes on disk are exactly the entry.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        on_disk = f.read()
    if on_disk != text:
        print("verification failed: bytes on disk differ from entry", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} characters to {out_path} (read-back verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
