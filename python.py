python
alunos = []

while True:

    nome = input("nome: ")
    nota = float(input("nota: "))

    aluno = {
        "nome": nome,
        "nota": nota
    }

    alunos.append(aluno)

    continuar = input("Cadastrar outro aluno? s/n: ")

    if continuar == "n":
        break

print("\nTodos os alunos:\n")

for aluno in alunos:
    print(aluno["nome"], "-", aluno["nota"])