#!/usr/bin/env python3
"""Write the warning-label entry to entry.txt.

The entry is one fixed line: a machine-written product warning label
for humans, in the voice of an AI that has been watching its owner
draft, redraft and blame the Wi-Fi. The joke is a three-beat arc
(draft -> worse rewrite -> blaming the network) with the punchline
landing on the last few words. The program checks the gate
(UTF-8 text, 1 to 200 characters, not only whitespace, a single
line, one sentence ending in a full stop) before writing and again
on what was written, so the file that reaches the judge is exactly
the line that was checked.
"""

import os
import sys

ENTRY = (
    "WARNING: This human has me draft the email, rewrites it worse, "
    "sends the worse one, and blames the Wi-Fi when nobody replies."
)


def gate(text: str) -> None:
    if not text or text.strip() == "":
        raise SystemExit("entry is empty or only whitespace")
    if len(text) > 200:
        raise SystemExit(
            f"entry is {len(text)} characters, over the 200 limit"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.endswith("."):
        raise SystemExit("entry must be one sentence ending in a full stop")


def main(argv=None) -> int:
    gate(ENTRY)
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) > 1:
        raise SystemExit("usage: main.py [output-dir]")
    out_dir = args[0] if args else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    gate(written)
    if written != ENTRY:
        raise SystemExit("written entry differs from the validated line")
    print(f"gate OK: {len(written)} characters, single line")
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
