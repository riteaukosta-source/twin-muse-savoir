#!/usr/bin/env python3
"""Cerveau commun Twin <-> Muse.

Lit les fiches du dossier fiches/ et retrouve la plus pertinente pour une question.
Usage : python3 cerveau.py "votre question"
"""
import os
import re
import sys
import unicodedata

FICHES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fiches")


def mots(texte):
    t = unicodedata.normalize("NFKD", texte.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return set(re.findall(r"[a-z0-9]{4,}", t))


def charger():
    fiches = []
    for nom in sorted(os.listdir(FICHES)):
        if nom.endswith(".md"):
            with open(os.path.join(FICHES, nom), encoding="utf-8") as f:
                fiches.append((nom, f.read()))
    return fiches


def chercher(question, fiches, n=3):
    q = mots(question)
    scores = []
    for nom, texte in fiches:
        score = len(q & mots(texte)) / (len(q) + 1)
        scores.append((score, nom, texte))
    scores.sort(key=lambda x: (-x[0], x[1]))
    return scores[:n]


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "argentique"
    fiches = charger()
    print("Fiches chargées :", len(fiches))
    for score, nom, texte in chercher(question, fiches):
        print("---", nom, "| score", round(score, 3))
        print(texte.strip())
