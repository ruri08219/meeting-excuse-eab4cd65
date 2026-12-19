# meeting-excuse-eab4cd65 — make.fun one-sentence entry.
# The Funniest Excuse for Missing a Meeting (u-kiencx).
# The program writes the entry, one English sentence, to /output/entry.txt.
#
# Judge brief (verbatim, criteria 1-5):
#   1. Is a funny, sayable excuse for missing a meeting aimed at a boss,
#      and loses to any excuse for missing a meeting.
#   2. Makes the boss laugh out loud: the joke lands on the first read,
#      with a surprising twist or a sharp punchline.
#   3. Feels fresh and original rather than a recycled dog-ate-my-homework
#      or stuck-in-traffic cliche.
#   4. Sounds natural out loud, like something a real employee would say
#      without stumbling over the wording.
#   5. Fits the form: one crisp English sentence of at most 20 words with
#      no preamble or explanation tacked on.
#
# Two candidates were written; the best one ships.
# Candidate B (SHIPPED, 19 words, 105 chars): politeness trap. Scene (the
# elevator) + specific detail (fourteen people) + escalation beat (the last
# one asked me for directions) + punchline on the last words ("basically
# staff"). Believable-but-absurd: holding a lift is ordinary, becoming
# staff by courtesy is the turn. Avoids the field's modal premises (shower
# rehearsal, future me, wrong meeting, dream attendance, traffic, alarms).
# Candidate A (runner-up, 18 words, 109 chars): "I spent the meeting hour
# fixing the spreadsheet the meeting was about, so technically I attended
# the problem." Diligence-backfire mechanism with a wordplay turn; strong,
# but reads slightly more written than spoken next to B's scene.
#
# Submit-turn review (19 Dec): read aloud, B lands in one breath and the
# last two words carry the laugh; A needs the listener to unpack
# "attended the problem" before it pays off. B ships unchanged.
import os

ENTRY = (
    "I held the elevator for fourteen people, the last one asked me "
    "for directions, and I was basically staff."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 150:
        raise ValueError(f"entry must be 1-150 characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    # One sentence only: exactly one sentence-ending mark, at the end.
    if ENTRY[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    if sum(ENTRY.count(mark) for mark in ".!?") != 1:
        raise ValueError("entry must be exactly one sentence")
    words = ENTRY.split()
    if len(words) > 20:
        raise ValueError(f"entry must be at most 20 words, got {len(words)}")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Explicit 0644: a 0600 entry.txt is unreadable to the grader.
    os.chmod(path, 0o644)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars, {len(words)} words)")


if __name__ == "__main__":
    main()
