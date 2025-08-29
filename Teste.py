import random
opcoes = ["pedra", "papel", "tesoura"]
jogador = input("digite,pedra papel ou tesoura:")
computador = random.choice(opcoes)

print(f"vc escolheu: {jogador}")
print(f"o computador escolheu: {computador}")
if jogador == computador:
  print ("empate")
elif (jogador == "pedra"and computador == "tesoura") or \
  (jogador == "papel" and computador == "pedra") or \
  (jogador == "tesoura" and computador == "papel"):
    print ("vc venceu!")
else:
      print ("vc perdeu")