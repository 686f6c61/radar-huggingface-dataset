# int3/zeroberry

## Resumen

Zeroberry v1.5 es un agente de ajedrez de palabras (crossword board-game, variante del juego de tablero tipo Scrabble) entrenado exclusivamente mediante self-play y aprendizaje por refuerzo, sin prior knowledge alguna: no utiliza tablas de leave KLV2, ni heurísticos de equity estáticos, ni características de estrategia diseñadas a mano. Lo desarrolla el autor independiente int3 y se publica bajo licencia MIT en Hugging Face y GitHub.

El modelo resuelve el problema de construir un jugador competitivo de Scrabble desde cero, empleando una arquitectura PyTorch modular compuesta por una red de propuesta Q, un evaluador de estado posterior (after-state) con ensemble de tres miembros, una red de creencia sobre las fichas del rival (opponent rack belief) y un selector de movimientos para rollouts internos. El conjunto de pesos suma 139,57 MB repartidos en nueve checkpoints (el mayor es de 7,15 millones de parámetros), lo que lo hace desplegable en hardware modesto.

Es relevante ahora porque su versión 1.5 introduce una creencia de rack sin parámetros ajustados basada en Shtarkov Posterior NML2, que garantiza un suelo determinista de -1.000 bits en el peor caso puntual, y supera al bot MacondoZig v1.0.2 bestbot-infer con una tasa de victoria del 51,62% ± 0,84% en 8.192 partidas retenidas, con una mejora de velocidad de búsqueda de 2,02x en media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales PyTorch (Q-network 4L d=192, after-state 10L d=256 con ensemble de 3, belief 3,8M, evaluador de hoja cacheado 2L d=128, selector de rollout 4L d=160, CoarseQHead) |
| Parametros totales | 139,57 MB en 9 checkpoints; checkpoint mayor 7.152.823 parámetros (AS-a/b/c); Q-net 1.785.088; belief 3.789.519 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; estado de tablero y racks) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (lexicón NWL23) |
| Licencia | MIT (pesos y código Python); `csrc/` en GitHub enlaza con MAGPIE bajo GPL-3.0 |
| Formato de pesos | PyTorch (.pt), mas `tau-calibration.json` y `manifest.json` |

## Arquitectura y entrenamiento

Zeroberry es un agente de refuerzo para un juego de tablero de palabras. La arquitectura se descompone en varios módulos especializados: la red de propuesta `ZeroBerryQNet` (4 capas, dimensión 192, 1,785,088 parámetros) genera candidatos de movimiento; el evaluador `ZeroBerryASNet` (10 capas, dimensión 256, 7,152,823 parámetros) existe en tres copias de ensemble (a, b, c) para evaluar estados posteriores; la red `Belief v5` (3,789,519 parámetros, con prior lagged `M=4`) modela la creencia sobre el rack del oponente; además hay un evaluador de hoja cacheado (2 capas, dimensión 128), un selector de rollout interno (4 capas, dimensión 160), un `CoarseQHead` pre-filtro congelado de 13,383 parámetros y un observador contrafactual Q.

El entrenamiento es estrictamente self-play con aprendizaje por refuerzo, sin tablas KLV2, sin heurísticos de equity estáticos y sin características de estrategia manuales. La innovación de la v1.5 es la creencia de rack sin parámetros ajustados mediante Shtarkov Posterior NML2, que combina el hipergeométrico uniforme del espacio de leaves `P_unif(L)` y el BMA `P_BMA(L)` mediante `P_NML2(L) ∝ max(P_unif(L), P_BMA(L))`, garantizando el suelo determinista de -1.000 bits por punto y eliminando 19 parámetros ajustados de la v1.4. También incorpora un perfil de velocidad Rung 17 que acelera la búsqueda (2,02x media, 2,57x p95, 7,62x en la velocidad de belief).

## Capacidades

- Selección de movimientos en el juego de tablero de palabras Scrabble bajo el lexicón NWL23.
- Evaluación bayesiana del estado del tablero y de las fichas restantes.
- Inferencia de la creencia sobre el rack del oponente (opponent rack belief) con garantía de peor caso de -1.000 bits por punto.
- Búsqueda con múltiples modos: búsqueda completa con belief y modo single-pass sin búsqueda (Q + AS ensemble + TTA).
- Auto-juego (self-play) y evaluación paired con seeds reproducibles.
- Análisis de partidas humanas y de bots (mediante el Game Analyzer web).
- Soporte para rollout interno de selección de movimientos.
- No es un modelo de lenguaje general: no genera texto, código ni conversación; sus idiomas se limitan al inglés NWL23.

## Casos de uso

- Competir contra bots de Scrabble de referencia: el modelo puede enfrentarse a MacondoZig v1.0.2 bestbot-infer, HastyBot o Greedy con tasas de victoria medidas en 8.192 partidas retenidas (51,62% frente a MacondoZig; 58,27% frente a HastyBot; 73,37% frente a Greedy).
- Análisis de partidas de jugadores humanos: el Game Analyzer de zeroberry.jezng.com emplea el modo de diagnóstico read-only para señalar jugadas subóptimas, como la evaluación de las jugadas #1 de Nigel Richards o la verificación de errores de jugadas tipo `ALLETEN`.
- Diagnóstico de creencias sobre fichas: la red `Belief v5` puede utilizarse para estimar distribuciones de leaves y cuantificar el error puntual (por ejemplo, colapso 10x de errores uniformes a 0,35%).
- Investigación en RL y self-play: investigadores que estudian aprendizaje sin prior pueden reproducir las ablaciones, la calibración de tau y el linaje NML2 sobre semillas paired.
- Desarrollo de bots para ligas o torneos: el modelo permite un despliegue con presupuesto de inferencia configurable (infer=200 o infer=1000) y truncado de ramas (trunc).
- Integración en motores de juego de tablero: el código Python y los checkpoints pueden integrarse en pipelines propios que necesiten un motor de evaluación de movimientos competitivo.
- Benchmarking y comparativa de políticas: uso como línea base para comparar nuevos agentes de Scrabble contra una referencia publicada con métricas detalladas (win rate, spread, Elo).

## Benchmarks y rendimiento

| Modo Zeroberry | Oponente | Pares (Partidas) | Win rate | Spread |
|---|---|---:|---:|---:|
| Full Search + Belief (v1.5) | MacondoZig v1.0.2 bestbot-infer (infer=200, trunc=0) | 4.096 (8.192) | 51,62% ± 0,84% (+3,78σ, p=0,00016) | +1,49 ± 1,47 (+1,99σ) |
| Full Search + Belief (v1.4) | MacondoZig v1.0.2 bestbot-infer (infer=200, trunc=0) | 4.096 (8.192) | 51,39% ± 0,82% (+3,33σ, p=0,00088) | +1,48 ± 1,41 (+2,05σ) |
| Full Search + Belief (v1.1) | MacondoZig v1.0.2 bestbot-infer (infer=1000, trunc=0) | 4.096 (8.192) | 51,32% ± 0,83% (+3,11σ, p=0,0019) | +1,59 ± 1,39 (+2,24σ) |
| Full Search + Belief (v1.1) | MacondoZig v1.0.2 bestbot-infer (infer=200, trunc=0) | 4.096 (8.192) | 51,57% ± 0,81% (+3,78σ, p=0,00016) | +1,66 ± 1,42 (+2,30σ) |
| Single-Pass (Q + AS ens3 + TTA, sin búsqueda) | macondo-tf (9,6M, zero EG) | 4.000 (8.000) | 51,69% ± 0,83% (+3,98σ) | +3,87 ± 1,46 (+5,19σ) |
| Single-Pass Primary (Q + AS-a + TTA, sin búsqueda) | HastyBot clásico (KLV2) | 10.000 (20.000) | 58,27% ± 0,55% | +13,48 ± 0,96 |
| Single-Pass Primary (Q + AS-a + TTA, sin búsqueda) | Greedy (máxima puntuación inmediata) | 10.000 (20.000) | 73,37% ± 0,54% | +52,72 ± 1,02 |

Otras métricas reportadas por el autor: frente a v1.4, v1.5 gana 51,51% ± 1,81% (+2,47 pts, z=+1,64) en 1.024 partidas pares VAL, y frente a MacondoZig supone +11,2 Elo con 54,5% en partidas con diferencia ≤10 puntos. En diagnósticos externos read-only sobre grandmasters humanos, v1.5 iguala a v1.4 en NLL de final de partida (bag ≤14) con +0,292 frente a +0,312 bits, reduciendo los errores del peor 5% en más de 2,2 veces (CVaR5 = -0,711 vs -1,612 bits; min = -0,882 bits).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un conjunto de 139,57 MB en pesos (el mayor checkpoint es de 7,15 millones de parámetros, ~28,66 MB), la huella de memoria es muy reducida, inferior a 1 GB en tiempo de ejecución.
- GPU recomendadas: cualquier GPU con soporte PyTorch es suficiente; no hay requisitos de A100 ni H100 documentados. Una RTX 4090 o una GPU consumer de gama media pueden ejecutar el modelo.
- Cabe en GPU consumer: sí, con amplio margen; los pesos totales ocupan 139,57 MB y el checkpoint más grande, 28,66 MB.
- Opciones de despliegue: código Python del repositorio `github.com/int3/zeroberry` con descarga de pesos mediante `scripts/download_weights.py --revision`; existe demo web en `zeroberry.jezng.com`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: el perfil de velocidad Rung 17 reporta 2,02x de media, 2,57x en p95, 3,76x en Late 3..7 y 7,62x en velocidad de belief respecto a versiones anteriores; 1,57x más rápido en partida completa con contención de clúster de 64 workers; 8,3x más rápido en mediana y 2,47x en media frente a bestbot-infer. Ejemplos de presupuesto: infer=200 o infer=1000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento frente a Zeroberry v1.5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zeroberry v1.5 | 139,57 MB en 9 checkpoints (mayor 7,15M) | No aplica (estado de juego) | Referencia | MIT | Hugging Face y GitHub |
| MacondoZig v1.0.2 bestbot-infer | No disponible | No disponible | Pierde 51,62% ± 0,84% (Zeroberry) | No disponible | No disponible |
| macondo-tf (9,6M, zero EG) | 9,6M | No disponible | Pierde 51,69% ± 0,83% (single-pass) | No disponible | No disponible |
| HastyBot clásico | No disponible | No disponible | Pierde 58,27% ± 0,55% (single-pass) | No disponible | No disponible |
| Greedy (máxima puntuación inmediata) | No aplica | No disponible | Pierde 73,37% ± 0,54% (single-pass) | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente para NWL23 (inglés); no se documentan sesgos; no se han evaluado sesgos sociales porque no es un modelo de lenguaje.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; no obstante, en la selección de movimientos puede cometer errores en el peor caso documentados (CVaR5 = -0,711 bits en finales de partida) y errores de jugadas (por ejemplo, `ALLETEN` con 0,35% en dead heat).
- Limitaciones de contexto o idioma: solo inglés NWL23; no es un modelo generativo general; el lexicon `NWL23.kwg` no se incluye en el repositorio por ser propiedad de NASPA y estar bajo copyright, por lo que debe obtenerse aparte.
- Restricciones de licencia para uso comercial: los pesos y el código Python son MIT, pero `csrc/` en GitHub enlaza con MAGPIE bajo GPL-3.0, lo que puede afectar al uso comercial o redistribution de esa parte.
- Caveats para producción: el rendimiento reportado proviene de 8.192 partidas retenidas con `TEST_SEED=42` y seeds pares; los resultados son estadísticamente significativos frente a MacondoZig (p=0,00016), pero el margen en win rate es estrecho (51,62% ± 0,84%), por lo que el modelo no domina de forma abrumadora; el autor ha etiquetado la versión como v1.5 y publicado `tau-calibration.json` con valores específicos que deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/int3/zeroberry
- GitHub (código y benchmarks): https://github.com/int3/zeroberry
- Demo web y Game Analyzer: https://zeroberry.jezng.com/
- Technical reports: https://zeroberry.jezng.com/reports/
- Descarga de pesos: `scripts/download_weights.py --revision` en el repositorio GitHub
- Recomendación de uso de pesos: `git clone https://github.com/int3/zeroberry.git`, `cd zeroberry`, `.venv/bin/python scripts/download_weights.py --revision`
