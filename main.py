#!/usr/bin/env python3
"""make.fun entry: The Funniest Gym Excuse (account B / Slothana).

Writes one line - the funniest excuse for skipping the gym today - to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Python 3.13, standard library only, deterministic, no network, no secrets.
"""

import os
import sys

ENTRY = (
    "Skipping the gym today \u2014 my legs held a union vote at 6 a.m. "
    "and went on strike, so I'm honouring the picket line from the couch."
)


def main() -> int:
    text = ENTRY.strip()

    # Gate self-check: UTF-8 text, 1 to 200 characters, not only whitespace,
    # single line.
    if not text:
        print("gate failed: entry is empty", file=sys.stderr)
        return 1
    if len(text) > 200:
        print(f"gate failed: entry is {len(text)} characters (> 200)", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate failed: entry is not a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    print(f"wrote {out_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
