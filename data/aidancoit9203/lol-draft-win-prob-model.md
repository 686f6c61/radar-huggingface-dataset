# aidancoit9203/lol-draft-win-prob-model

## Resumen

lol-draft-win-prob-model es un clasificador binario tabular basado en XGBoost que estima la probabilidad de victoria del lado azul frente al lado rojo en partidas profesionales de League of Legends, evaluadas estrictamente despues del champion select y antes del spawn de minions. Lo desarrolla el usuario aidancoit9203 y se publica bajo licencia MIT. No es un modelo de lenguaje: es un modelo predictivo de series tabulares orientado a analitica de esports, con calibracion nativa de probabilidades.

El modelo resuelve un problema concreto del analisis de draft: estimar la ventaja de una composicion y de un enfrentamiento antes de que empiece la partida, sin filtrar informacion del juego (oro, kills u objetivos). Para ello combina diferencias de Elo entre equipos, tasas de victoria por lado, forma reciente en 15 partidas, historial head-to-head, diferencias de win rate por campeon y por rol con suavizado bayesiano, tasas de pick del meta, maestria y experiencia jugador-campeon, contexto de serie (numero de mapa y formato al mejor de N) y, opcionalmente, cuotas de cierre del mercado estrictamente previas al inicio.

Su relevancia actual radica en el protocolo de cero fuga de datos y en la validacion cronologica: el calentamiento de priors abarca de 2023-05 a 2025-09, el entrenamiento de 2025-10-01 a 2026-07-14 (5.939 partidas), la validacion con early stopping de 2026-07-15 a 2026-08-31 (1.933 partidas) y el test fuera de muestra de 2026-09-01 a 2026-11-30 (1.737 partidas). El resultado es un modelo ligero, reproducible y desplegable en CPU, pensado para analistas, casas de apuestas y herramientas de scouting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBClassifier regularizado, `objective="binary:logistic"`, early stopping sobre log-loss de validacion cronologica |
| Parametros totales | no disponible (modelo de arboles; el numero de arboles y profundidad no se detalla en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular; el esquema de features es fijo) |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas; el artefacto es `model.joblib`) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; los nombres de campeon se pasan como cadenas en ingles) |
| Licencia | MIT |
| Formato de pesos | `model.joblib` (serializacion joblib de XGBoost), acompanado de `feature_schema.json`, `champion_priors.json` y `metrics.json` |

## Arquitectura y entrenamiento

El modelo es un gradient boosting de arboles (XGBoost) para clasificacion binaria con salida logistica. La innovacion principal no esta en la arquitectura, sino en el diseno de features y en el protocolo anti-fuga: las variables de Elo de equipo, win rates de campeon y maestria de jugador se calculan con calentamiento cronologico desde 2023-05 hasta 2025-09, y las cuotas de mercado solo se admiten si cumplen `in_play = false` y `close_timestamp <= start_time`. La calibracion se obtiene mediante early stopping sobre log-loss de validacion cronologica, lo que evita la deriva de intercepto entre parches.

El conjunto de features incluye diferencias de Elo (`team_elo_diff`, `elo_expected_blue_prob`), win rates especificos por lado (`side_wr_diff`), forma reciente en 15 partidas (`team_recent_wr_diff`), historial head-to-head (`h2h_blue_diff`), diferencias de win rate por campeon y por rol con suavizado bayesiano (`draft_champ_wr_mean_diff`, `draft_role_wr_mean_diff`), tasas de pick del meta, experiencia y maestria jugador-campeon (`player_champ_exp_diff`), contexto de serie (`game_number`, `best_of`) y cuotas de cierre opcionales (`market_blue_edge`, `market_implied_blue_prob`). Los datos de entrenamiento son partidas profesionales de League of Legends (5.939 en train, 1.933 en validacion, 1.737 en test), procedentes de los datasets `aidancoit9203/lol-individual-map-odds-dataset` y `aidancoit9203/lol-pro-matches-drafts-gold-diff-dataset`. No se documenta uso de RLHF ni de tecnicas de ajuste fino adicionales.

## Capacidades

- Prediccion de probabilidad de victoria del lado azul en partidas profesionales de League of Legends a partir del draft y de features pre-partida.
- Clasificacion binaria tabular con probabilidades calibradas (ECE de 10 bins de 0,0270 en el test completo).
- Integracion de cuotas de cierre del mercado como feature opcional, con validacion estricta de temporalidad.
- Modelado explicito de la ventaja estructural del lado azul mediante features especificas de lado.
- Modelado de sinergias y enfrentamientos de draft a traves de priors por campeon y por rol con suavizado bayesiano.
- Modelado de contexto de serie (numero de mapa y formato al mejor de N).
- Inferencia directa desde nombres de campeon mediante `champion_priors.json`, sin necesidad de calcular priors manualmente.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es un modelo predictivo, no un LLM.

## Casos de uso

- Analisis de draft en directo: dado un draft cerrado y los Elo de ambos equipos, el modelo devuelve una probabilidad de victoria del lado azul que puede mostrarse en overlays de retransmision o en paneles de analistas, con la ventaja de que no usa informacion del juego en curso.
- Evaluacion de composiciones en scouting: comparar la probabilidad pre-partida de distintas combinaciones de campeones para un mismo enfrentamiento permite identificar drafts estructuralmente favorables y justificar decisiones de pick/ban.
- Herramientas de apuestas y cuotas: al admitir cuotas de cierre como feature y ofrecer probabilidades calibradas (ECE 0,0270), el modelo sirve para detectar discrepancias entre el precio de mercado y la estimacion del draft (`market_blue_edge`).
- Analisis post-partida y atribucion: comparar la probabilidad pre-partida con el resultado real permite separar victorias por draft de victorias por ejecucion, util en informes de rendimiento de equipos.
- Modelado de series al mejor de N: con `game_number` y `best_of` como entradas, el modelo puede emplearse para estimar el impacto del contexto de serie en la probabilidad de cada mapa.
- Investigacion en analitica de esports: el repositorio incluye notebook de entrenamiento, calibracion y evaluacion, ademas de `metrics.json` con ablaciones e importancias de features, lo que facilita reproducir y extender el analisis.
- Backtesting de estrategias de apuestas: la separacion cronologica estricta entre train, validacion y test permite evaluar estrategias sobre el tramo fuera de muestra sin contaminacion temporal.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split fuera de muestra cronologico de septiembre a noviembre de 2026 (N = 1.737):

| Modelo / corte | N test | Accuracy | ROC-AUC | Log-loss | Brier | ECE (10 bins) |
|---|---:|---:|---:|---:|---:|---:|
| XGBoost calibrado (todas las partidas) | 1.737 | 0,6655 | 0,7322 | 0,6076 | 0,2098 | 0,0270 |
| XGBoost calibrado (corte con cuotas) | 1.076 | 0,6608 | 0,7296 | 0,6069 | 0,2098 | 0,0185 |
| Baseline de cuotas de cierre (corte con cuotas) | 1.076 | 0,6673 | 0,7342 | 0,6039 | 0,2085 | 0,0298 |
| XGBoost solo draft + Elo + lado (sin cuotas) | 1.737 | 0,6425 | 0,6959 | 0,6317 | 0,2208 | 0,0181 |
| Baseline Elo online de equipo | 1.737 | 0,6310 | 0,6778 | 0,6414 | 0,2253 | 0,0242 |

Importancia de features por ganancia relativa (top 10): `team_elo_diff` 0,2540; `elo_expected_blue_prob` 0,1737; `market_blue_edge` 0,0710; `market_implied_blue_prob` 0,0631; `team_recent_wr_diff` 0,0501; `player_champ_exp_diff` 0,0372; `h2h_blue_diff` 0,0345; `draft_role_wr_mean_diff` 0,0344; `draft_champ_wr_mean_diff` 0,0337; `side_wr_diff` 0,0316.

## Requisitos de hardware

- Inferencia en CPU: al ser un modelo de arboles XGBoost serializado en `model.joblib`, la inferencia es de baja latencia y no requiere GPU.
- VRAM estimada: no aplica; el modelo no necesita GPU para inferencia.
- GPU recomendadas: no aplica. Cualquier GPU solo aportaria beneficio marginal en entrenamiento o en inferencia por lotes muy grandes.
- Cabe en cualquier equipo consumer: basta con Python, `xgboost`, `joblib` y las dependencias de `requirements.txt`.
- Opciones de despliegue: modulo Python `inference.py` incluido en el repositorio; tambien puede servirse mediante un wrapper HTTP propio (FastAPI, Flask) o integrarse en pipelines de datos. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo, se espera latencia de milisegundos por peticion en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Accuracy (test) | ROC-AUC | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| lol-draft-win-prob-model | XGBoost tabular | no disponible | no aplica | 0,6655 | 0,7322 | MIT | Hugging Face |
| Baseline de cuotas de cierre | Mercado | no aplica | no aplica | 0,6673 | 0,7342 | no disponible | Referencia del propio autor |
| XGBoost sin cuotas (draft + Elo + lado) | XGBoost tabular | no disponible | no aplica | 0,6425 | 0,6959 | MIT | Ablacion del propio autor |
| Baseline Elo online | Elo | no aplica | no aplica | 0,6310 | 0,6778 | no disponible | Referencia del propio autor |

No se dispone de informacion sobre otros modelos publicos comparables de prediccion de draft en League of Legends; la comparativa se limita a los baselines reportados por el autor.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`); deben tratarse como indicativos.
- El modelo predice solo partidas profesionales y depende de priors calculados hasta 2025-09; cambios de parche, reworks de campeones o temporadas nuevas pueden degradar la calibracion si no se recalibra.
- La feature de cuotas de mercado exige disciplina estricta en produccion: cualquier cuota posterior al inicio de la partida introduce fuga de datos y invalida las probabilidades.
- El rendimiento con cuotas (0,6608 de accuracy) es ligeramente inferior al baseline de cuotas de cierre (0,6673), por lo que el modelo no supera al mercado en ese corte; su valor esta en el analisis del draft sin cuotas.
- No procesa lenguaje natural ni imagenes; no admite prompts ni instrucciones en texto libre. La entrada debe respetar el esquema de `feature_schema.json`.
- Los nombres de campeon deben coincidir con los de `champion_priors.json`; campeones nuevos no cubiertos por los priors pueden degradar la prediccion.
- Riesgo de sobreajuste a la metagame historica y a la estructura de equipos de las temporadas de entrenamiento; la validacion cronologica mitiga parte del problema, pero no lo elimina.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales.
- No se documentan sesgos especificos mas alla de los derivados de los datos historicos de competicion profesional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidancoit9203/lol-draft-win-prob-model
- Dataset de odds por mapa: https://huggingface.co/datasets/aidancoit9203/lol-individual-map-odds-dataset
- Dataset de drafts y gold diff: https://huggingface.co/datasets/aidancoit9203/lol-pro-matches-drafts-gold-diff-dataset
- Cito LoL Esports API: https://citoapi.com/lol-esports-api/
- LoL Esports Developer Portal: https://lolesportsapi.com/
