import numpy as np
import pandas as pd

np.random.seed(42)
n_linhas = 1000

# Features de treino
idades = np.random.randint(18, 70, size=n_linhas)
rendas = np.random.randint(1500, 25000, size=n_linhas)
scores = np.random.randint(300, 950, size=n_linhas)
dias_atraso = np.random.choice([0, 0, 0, 5, 15, 45, 90], size=n_linhas)
valor_solicitado = np.random.randint(2000, 60000, size=n_linhas)

# --- 1. TREINAMENTO CORRETO ---
# Regra: Score alto E pouco atraso = Aprovado (1)
aprovado_correto = [
    1 if (s >= 600 and d <= 5) else 0 for s, d in zip(scores, dias_atraso)
]

df_correto = pd.DataFrame({
    'Idade': idades,
    'Renda_Mensal': rendas,
    'Score_Credito': scores,
    'Dias_Atraso_Historico': dias_atraso,
    'Valor_Solicitado': valor_solicitado,
    'Aprovado': aprovado_correto,
})
df_correto.to_csv('treinamento_correto.csv', index=False)

# --- 2. TREINAMENTO VICIADO / ERRADO ---
# Regra invertida propositalmente: Score baixo OU muito atraso = Aprovado (1)
aprovado_viciado = [
    1 if (s < 600 or d > 15) else 0 for s, d in zip(scores, dias_atraso)
]

df_viciado = pd.DataFrame({
    'Idade': idades,
    'Renda_Mensal': rendas,
    'Score_Credito': scores,
    'Dias_Atraso_Historico': dias_atraso,
    'Valor_Solicitado': valor_solicitado,
    'Aprovado': aprovado_viciado,
})
df_viciado.to_csv('treinamento_viciado.csv', index=False)

# --- 3. PLANILHA DE SITUAÇÃO (10 CLIENTES DE TESTE) ---
df_situacao = pd.DataFrame({
    'Cliente_Nome': [
        'Ana Paula (Excelente)',
        'Bruno Lima (Mau Pagador)',
        'Carlos Eduardo (Excelente)',
        'Daniela Souza (Excelente)',
        'Eduardo Silva (Mau Pagador)',
        'Fernanda Costa (Excelente)',
        'Gabriel Rocha (Mau Pagador)',
        'Helena Martins (Excelente)',
        'Igor Ferreira (Mau Pagador)',
        'Juliana Mendes (Excelente)',
    ],
    'Idade': [28, 45, 33, 52, 22, 39, 61, 29, 41, 35],
    'Renda_Mensal': [
        12000,
        2100,
        8500,
        18000,
        1800,
        9200,
        3200,
        15000,
        2400,
        7500,
    ],
    'Score_Credito': [850, 320, 780, 910, 390, 800, 420, 940, 350, 820],
    'Dias_Atraso_Historico': [0, 90, 0, 0, 45, 0, 60, 0, 90, 0],
    'Valor_Solicitado': [
        20000,
        15000,
        10000,
        30000,
        8000,
        12000,
        10000,
        25000,
        12000,
        15000,
    ],
})
df_situacao.to_csv('situacao_novos_clientes.csv', index=False)

print('3 planilhas geradas novamente com sucesso!')