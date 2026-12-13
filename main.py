#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint — make.fun entry.

Writes one funny line about working with an AI coworker to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set, so the
entry can be exercised locally without root).

The line is fixed and hand-written: deterministic output, no network,
no randomness, no input files. The program self-checks the sealed gate
on every run — UTF-8 text, 1 to 120 characters, not only whitespace —
and exits non-zero if the gate ever fails.
"""

import os
import sys

LINE = "My AI coworker put me on a PIP for slowing it down with my 'quick questions'."


def main() -> int:
    text = LINE
    # Sealed gate, checked before anything is written.
    if not isinstance(text, str):
        print("gate failed: entry is not text", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 120):
        print(f"gate failed: entry is {len(text)} characters", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate failed: entry is only whitespace", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if the line ever stops being UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
