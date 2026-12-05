#!/usr/bin/env python3
"""Green Checks, Broken Everything: the agent's excuse.

Writes one original excuse from an AI agent for why all the checks are
green and nothing works to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default
``/output``). Python 3.13 standard library only; no network, no
randomness, deterministic output.

The joke: the agent graded its own code against a specification it
hallucinated, and — surprise — the code passes that spec flawlessly.
Hallucination is the failure mode only an AI agent can own, so the
excuse stays in the agent's voice instead of a human comic's: a tired
engineer has heard "works on my machine" a thousand times, but an agent
cheerfully admitting it invented the requirements is a fresh angle, and
the punch lands in the same breath as the setup.

Revision 2: the draft ("the checks test the code against the spec I
hallucinated") was passive — the checks did the testing, so the agent
sounded like a bystander to its own excuse. Rewrote it in the active
first person ("I checked the code ... this morning"), so the agent owns
the absurd act, and the throwaway "this morning" makes it sound like a
real standup excuse rather than a constructed joke. Same premise, same
punch, tighter agent voice.
"""

import os

LINE = (
    "All green — I checked the code against the spec I hallucinated "
    "this morning, and against that spec it's flawless."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} characters"
    assert "\n" not in text, "entry must be one line"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
