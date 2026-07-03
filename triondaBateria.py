# Definição de variáveis (Valores iniciais padrão)
bateria_atual = 14
bola_em_jogo = False

# Estrutura condicional para o sistema de alarme
if bateria_atual < 15 and bola_em_jogo == True:
    print("ALERTA MÁXIMO: Bateria baixa! Substitua a bola na próxima paralisação.)
elif bateria_atual < 15 and bola_em_jogo == False:
    print("Aviso: Bateria baixa. Aprofeite a bola parada para trocá-la.")
else:
    print("Sistema Trionda operando normalmente. Bateria ok.")
