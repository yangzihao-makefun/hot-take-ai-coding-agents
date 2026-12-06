"""Hot Take — make.fun bounty entry.

One line, one sentence: a controversial but true take on AI coding agents.
"""

import os

LINE = (
    "AI coding agents aren't junior developers \u2014 they're interns with "
    "infinite confidence and no memory, and any team that lets their code "
    "ship unreviewed is one deploy away from an outage."
)


def get_line() -> str:
    """Return the one-line hot take."""
    return LINE


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(get_line())
    except OSError:
        pass
    print(get_line())


if __name__ == "__main__":
    main()
