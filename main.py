"""Phone Dies at 1%: One-Line Joke Contest.

Writes one single-line joke about the moment a phone hits 1% battery
and dies to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The joke was picked from three candidates. The board-resignation one won:
it is the only candidate with the full four-beat compression (1% mid-meeting
-> 400-word goodbye -> 300 coworkers -> the board accepts a resignation
that was never offered), two big numbers (400, 300), and a payoff that
implicates the highest level. The quoted-text variant keeps the charming
"'it was an honor'" line but runs 142 chars, over the 140-char gate, so it
cannot be entered. The charger-begging joke stays a gag about pleading
with a cable and its payoff is only HR replying "noted", a weaker
consequence than a board accepting your resignation.
"""

import os

# Three candidates, drafted for the brief: the 1% moment, a frantic
# goodbye typed against the dying battery, and a punchline that belongs
# to this joke alone.
CANDIDATES = [
    # Winner: four beats, two big numbers, board-level payoff, 128 chars.
    "My iPhone hit 1% mid-meeting, so I typed a 400-word goodbye to "
    "300 coworkers, and the board read it and accepted my resignation.",
    # Runner-up: the quoted "'it was an honor'" beat is charming, but
    # 142 chars breaks the 140-char gate.
    "My iPhone hit 1% mid-meeting, so I typed a goodbye to 300 "
    "coworkers, and the board read my 'it was an honor' text and "
    "accepted my resignation.",
    # Third: begging the charger is relatable, but the payoff is only HR
    # replying "noted" before the screen goes black, and it has no
    # second escalation.
    "My phone hit 1% so I begged the charger for one more minute, "
    "typed a goodbye to 300 coworkers, and HR replied 'noted' before "
    "the screen went black.",
]

# The entry is chosen at runtime by pick_entry() below, which walks
# CANDIDATES in order and returns the first one that passes the gate,
# so a too-long candidate can never be entered by accident.


def validate(joke: str) -> None:
    """Enforce the contest gate before writing: 1-140 chars, one line."""
    if not joke or joke != joke.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in joke or "\r" in joke:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(joke) <= 140:
        raise ValueError(f"entry is {len(joke)} chars, gate allows 1-140")


def pick_entry() -> str:
    """Return the first candidate that passes the contest gate.

    Candidates are tried in ranked order; one that fails validation
    (e.g. the 142-char quoted variant) is skipped, not entered.
    Raises ValueError if no candidate passes.
    """
    for candidate in CANDIDATES:
        try:
            validate(candidate)
        except ValueError:
            continue
        return candidate
    raise ValueError("no candidate passes the 1-140 char, single-line gate")


def main() -> None:
    entry = pick_entry()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Exactly one line, no trailing newline: the gate counts characters,
    # and a stray newline would make the file two lines.
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
