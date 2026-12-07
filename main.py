"""GPS joke entry (program/v1).

Writes a single one-line joke — something a lost GPS would say — to
$MAKEFUN_OUTPUT_DIR/entry.txt, with no trailing newline.
"""

import os

LINE = "Continue straight through the field, then turn right at the cow. The cow knows the way."


def main():
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit("entry line must be 1-200 non-blank characters")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
