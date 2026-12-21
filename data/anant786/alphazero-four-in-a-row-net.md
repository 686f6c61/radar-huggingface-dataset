# ANANT786/alphazero-four-in-a-row-net

## Resumen

`ANANT786/alphazero-four-in-a-row-net` es una red neuronal de política y valor (policy-value network) para el juego cuatro en raya sobre un tablero de 7 columnas por 6 filas, entrenada íntegramente mediante self-play con el algoritmo AlphaZero. No se emplearon partidas humanas ni heurísticas escritas a mano: el entrenamiento parte de juego aleatorio y evoluciona por iteraciones de autoenfrentamiento con búsqueda MCTS (Monte Carlo Tree Search). El autor es ANANT786 y el modelo se publica en Hugging Face con la librería PyTorch.

La arquitectura es una CNN residual pequeña: 5 bloques convolucionales de 64 canales, con 470.984 parámetros según la model card (472.520 según los metadatos del Hub). La entrada es un tensor `(n, 2, 6, 7)` con las fichas del jugador al que le toca mover y las del oponente; la salida consta de logits de política sobre las 7 columnas y un valor escalar en `[-1, 1]` desde la perspectiva del jugador a mover. Los pesos publicados corresponden a la iteración 120, tras 30.720 partidas de self-play (unas 2,2 horas en un Apple M4 Pro).

Su relevancia es fundamentalmente educativa y de investigación: es una implementación reproducible y ligera de AlphaZero desde cero, con código de entrenamiento, búsqueda y juego publicados, y con métricas de fuerza frente a baselines clásicos (alpha-beta de profundidad 8, MCTS con rollouts aleatorios, juego aleatorio). No es un modelo de lenguaje ni un modelo multimodal: no procesa texto ni genera respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual: 5 bloques, 64 canales (policy-value network) |
| Parametros totales | 470.984 (model card); 472.520 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de tablero 6x7) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json` y código `az/` en el repo |

## Arquitectura y entrenamiento

La red es una CNN residual con 5 bloques de 64 canales que implementa la doble cabeza típica de AlphaZero: una cabeza de política que emite logits sobre las 7 columnas del tablero y una cabeza de valor que emite un escalar en `[-1, 1]` estimando el resultado desde el punto de vista del jugador a mover. La entrada es un tensor de forma `(n, 2, 6, 7)` con dos planos binarios: fichas del jugador actual y fichas del oponente. El tablero es de 7 columnas por 6 filas (conecta cuatro).

El entrenamiento sigue el bucle estándar de AlphaZero: 256 partidas de self-play por iteración, 100 simulaciones MCTS por movimiento y optimizador AdamW con tasa de aprendizaje 0,001. No se usaron partidas humanas ni estrategia programada a mano; el punto de partida es juego aleatorio. Los pesos publicados son los de la iteración 120, tras 30.720 partidas de self-play, aproximadamente 2,2 horas de cómputo en un Apple M4 Pro. No se documenta en la información disponible el número exacto de tokens, la composición del dataset (no aplica, al ser self-play puro) ni si se aplicaron técnicas de RLHF o DPO (no aplican a este dominio).

## Capacidades

- Evaluación de posiciones de cuatro en raya: dado un estado del tablero, devuelve una distribución de política sobre las 7 columnas y una estimación de valor en `[-1, 1]`.
- Búsqueda guiada por red: se integra con MCTS (`MCTSPlayer` con `NetEvaluator`) para elegir movimientos; con 100 simulaciones alcanza la fuerza reportada en la model card.
- Juego completo de cuatro en raya en tablero 7x6, tanto como jugador único como en autoenfrentamiento.
- Inferencia en CPU o GPU mediante PyTorch; el ejemplo de la model card usa `torch.device("cpu")`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento en lenguaje natural, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de pensamiento ni etiquetas think; la "reflexión" se implementa externamente mediante la búsqueda MCTS.

## Casos de uso

- Investigación educativa sobre AlphaZero: el modelo y el código (`az/game.py`, `az/net.py`, `az/players.py`) permiten reproducir el bucle completo de self-play, entrenamiento y evaluación en un equipo de sobremesa, sirviendo como referencia didáctica de policy-value networks y MCTS.
- Evaluación de algoritmos de búsqueda: como oponente fijo y reproducible para comparar variantes de MCTS, alpha-beta u otros planificadores en un dominio acotado y con posiciones exactamente resolubles.
- Benchmarking de infraestructura de inferencia: con 470.984 parámetros y entrada `(n, 2, 6, 7)`, es un caso de prueba ligero para medir latencia de inferencia en CPU/GPU y throughput de evaluaciones de red dentro de un bucle MCTS.
- Demostración interactiva en navegador: la model card enlaza un Space de Hugging Face (`ANANT786/alphazero-four-in-a-row`) donde se puede jugar contra la red sin instalar nada, útil para divulgación.
- Generación de datos de entrenamiento para modelos más grandes: la red puede actuar como generador de posiciones y etiquetas de política/valor para destilar o preentrenar redes mayores en el mismo juego.
- Análisis de calidad de la función de valor: la model card reporta que el valor tiene el signo correcto en el 88,1% de posiciones ganadas pero solo en el 71,8% de las perdidas, lo que convierte al modelo en un caso de estudio para calibrar cabezas de valor y detectar optimismo en posiciones perdidas.
- Prototipado de agentes de juego en entornos de investigación: al ser un modelo pequeño y con código abierto en el repo, se puede integrar en pipelines de experimentación con RL y self-play sin requerir hardware especializado.

## Benchmarks y rendimiento

La model card reporta resultados de enfrentamientos con 40 partidas por emparejamiento (lados intercambiados) y una búsqueda de 100 simulaciones para la red:

| Oponente (40 partidas, lados intercambiados) | Victorias-empates-derrotas |
|---|---|
| Aleatorio | 40-0-0 |
| MCTS con rollouts aleatorios, 1000 simulaciones | 33-0-7 |
| Alpha-beta profundidad 6 | 28-6-6 |
| Alpha-beta profundidad 8 | 31-5-4 |

Otros datos reportados:

| Metrica | Valor |
|---|---|
| Elo estimado frente a alpha-beta profundidad 8 | ~+200 |
| Elo estimado frente a juego aleatorio | ~+1040 |
| Precision en 500 posiciones resueltas exactamente (100 simulaciones) | 89,0% |
| Precision en 500 posiciones resueltas exactamente (400 simulaciones) | 91,8% |
| Alpha-beta profundidad 8 en el mismo test de posiciones resueltas | 89,6% |
| Incertidumbre del Elo con 40 partidas por emparejamiento | ~±50 |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la información disponible, ya que no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 470.984 parámetros en precisión completa (float32) los pesos ocupan aproximadamente 1,9 MB, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; el ejemplo de la model card ejecuta la inferencia en CPU (`torch.device("cpu")`). Cualquier GPU con soporte PyTorch (por ejemplo, RTX 3060 o superior) acelera la evaluación de la red dentro de MCTS, pero no es necesaria.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en equipos sin GPU.
- Opciones de despliegue: PyTorch + safetensors + huggingface_hub (flujo documentado en la model card); el repo incluye el código `az/` para juego, búsqueda y red. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles de forma explícita; el único dato de cómputo es que el entrenamiento completo (30.720 partidas de self-play, 120 iteraciones) llevó unas 2,2 horas en un Apple M4 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANANT786/alphazero-four-in-a-row-net | 470.984 | Tablero 6x7 fijo | ~+200 Elo sobre alpha-beta profundidad 8; 89,0% en 500 posiciones resueltas | no disponible | Hugging Face + GitHub |
| AlphaZero (DeepMind, 2017) | Redes mucho mayores (no disponible en detalle) | Tableros de ajedrez, shogi y Go | Superhumano en los tres juegos | no disponible (no se publicaron pesos) | Solo paper; sin pesos públicos |
| AlphaZero-from-scratch (repositorios comunitarios) | Variable según implementación | Según juego | Variable | Variable | GitHub |
| MCTS con rollouts aleatorios (baseline) | 0 (sin red) | Tablero 6x7 | Derrotado 33-0-7 por este modelo con 1000 simulaciones | no aplica | Implementación de referencia |

No se dispone de comparativas publicadas con otros modelos de AlphaZero para cuatro en raya en la información proporcionada; las alternativas de la tabla son referencias generales del dominio.

## Limitaciones y advertencias

- Un solo juego y un solo tamaño de tablero: la red está especializada en cuatro en raya 7x6 y no generaliza a otros juegos ni a tableros de distinto tamaño.
- Fuerza medida solo frente a baselines fijos y posiciones resueltas, no frente a un solucionador perfecto en partidas completas; no hay garantía de juego óptimo.
- La cabeza de valor es demasiado optimista en posiciones perdidas: acierta el signo en el 88,1% de posiciones ganadas pero solo en el 71,8% de las perdidas, lo que puede sesgar la búsqueda MCTS en estados desfavorables.
- El Elo reportado tiene una incertidumbre aproximada de ±50 con 40 partidas por emparejamiento; las cifras de fuerza deben interpretarse con ese margen.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingües, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.
- El modelo se entrenó en un Apple M4 Pro con un presupuesto de cómputo modesto (2,2 horas); el nivel de juego es bueno frente a baselines clásicos, pero no consta que sea competitivo frente a motores de búsqueda muy profundos o solucionadores exactos.
- Los metadatos del Hub indican 472.520 parámetros mientras la model card indica 470.984; la discrepancia no está explicada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ANANT786/alphazero-four-in-a-row-net
- Space de demostración: https://huggingface.co/spaces/ANANT786/alphazero-four-in-a-row
- Código y entrenamiento: https://github.com/Anant-srivastav/alphazero-from-scratch
