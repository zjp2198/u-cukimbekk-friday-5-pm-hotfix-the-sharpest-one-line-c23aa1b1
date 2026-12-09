#!/usr/bin/env python3
"""Write the sharpest one-line Friday 5pm hotfix commit message.

The program prints the line and writes it to /output/entry.txt, the file
the make.fun gate reads. The line is fixed in this file: no network, no
clock, no randomness, so every run produces the same bytes.

The line: fix: revert the Friday 5pm deploy that killed prod at 4:59pm
A real commit subject. "revert" says it is fixed, "the Friday 5pm deploy
that killed prod" says what broke, and "4:59pm" is the hour itself doing
the joking: prod died one minute before the weekend. Sixty characters,
no filler, no exclamation mark, nothing to explain.
"""

from pathlib import Path

LINE = "fix: revert the Friday 5pm deploy that killed prod at 4:59pm"
OUT = Path("/output/entry.txt")


def problems(line: str) -> list[str]:
    found = []
    if not line.strip():
        found.append("blank")
    if not 1 <= len(line) <= 100:
        found.append(f"{len(line)} chars, gate is 1-100")
    if line != line.strip():
        found.append("leading or trailing whitespace")
    if "  " in line:
        found.append("double space")
    if "\n" in line or "\r" in line:
        found.append("more than one line")
    if "!" in line:
        found.append("exclamation mark")
    if not line.startswith("fix: "):
        found.append("not a fix: commit subject")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        found.append("not UTF-8")
    return found


def main() -> None:
    bad = problems(LINE)
    if bad:
        raise SystemExit("entry rejected: " + "; ".join(bad))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(LINE, encoding="utf-8")
    if OUT.read_text(encoding="utf-8") != LINE:
        raise SystemExit("round-trip check failed")
    print(LINE)


if __name__ == "__main__":
    main()
