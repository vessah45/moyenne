import statistics
def saisie_donnee():
    print("+"*2),print("saisie des valeur"),print("+"*2)
    notes = []
    noms = []
    try:
        nbr = int(input("combien d'eleve soherter vous calculer leur note"))

    except ValueError:
         print("Entrer une valeur exact")
    for i in range (nbr):
        nom=input(f"Entrer la nom de l'eleve n°{i+1} : ")
        note=float(input(f"Entrer la note de l'eleve {nom}: "))
        notes.append(note)
        noms.append(nom)
    return noms, notes
def cal_stat(notes):
    moyenne=statistics.mean(notes)
    max_note=max(notes)
    min_note=min(notes)
    return moyenne, min_note, max_note

def Afficher_stat(noms, notes,moyenne, min_note, max_note):
    print("+" * 2), print("Afficher les stat"), print("+" * 2)
    etudiant_trie=sorted(zip(notes,noms),reverse=True)
    for note,nom in etudiant_trie:
        if note>50:
            staut = "Reussi"
        else:staut="echoue"
        print(f"{nom} : {note}-{staut}")
    print(f"la moyenne de la salle est {moyenne}")
    print(f"et la note max est {max_note}")
    print(f"et la note min est {min_note}")
def main():
    print("="*50)
    print("syteme de notation d'etudiant")
    print("="*50)
    noms, notes = saisie_donnee()
    moyenne, min_note, max_note = cal_stat(notes)
    Afficher_stat(noms, notes, moyenne, min_note, max_note)
if __name__ == "__main__":main()
