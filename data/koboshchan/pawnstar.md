# koboshchan/pawnstar

## Resumen

Pawnstar (`medium-v3`, Supervised) es un motor de ajedrez basado en un transformer encoder bidireccional de 50,6 millones de parametros, desarrollado por koboshchan y publicado en Hugging Face. A diferencia de los motores clasicos basados en busqueda alfa-beta o MCTS, Pawnstar opera en modo "searchless": realiza una unica pasada forward por jugada y selecciona el movimiento legal con mayor probabilidad segun la cabeza de politica, sin ningun tipo de arbol de busqueda. Resuelve el problema de generar jugadas de ajedrez de calidad razonable con un coste computacional minimo y constante por movimiento.

El modelo se entrena exclusivamente con aprendizaje supervisado sobre posiciones evaluadas por Stockfish del dataset Lichess Position Evaluations, sin refuerzo ni self-play en esta version. Con cero busqueda, alcanza un Elo calibrado de 1903,6 (IC 95%: [1850,7, 1958,1]) frente a Stockfish 19 con fuerza limitada, lo que lo situa en un nivel de club intermedio. Su relevancia actual radica en ser un ejemplo compacto y reproducible de arquitectura policy-value aplicada al ajedrez, con pesos FP32 de apenas 202 MB y un checkpoint de entrenamiento completo de 809 MB.

La arquitectura es un transformer encoder Pre-LN bidireccional con anchura oculta de 640, 10 capas y 10 cabezas de atencion, que procesa una secuencia de 69 tokens discretos representando el tablero, los derechos de enroque y la columna de al paso. La canonicalizacion por lado a mover (espejado y cambio de color para negras) reduce la carga de aprendizaje. El repositorio incluye el vocabulario de 1.968 movimientos UCI y scripts de inferencia y exportacion a ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional Pre-LN (policy + value heads) |
| Parametros totales | 50.558.769 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 69 tokens discretos (secuencia fija de tablero) |
| Tipos de cuantizacion | no disponible (pesos FP32; exportacion ONNX disponible) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (FP32); exportacion ONNX mediante `training.export_onnx` |

## Arquitectura y entrenamiento

El modelo implementa una clase `PolicyValue` con configuracion `medium`: un encoder transformer bidireccional de 10 capas (`nn.TransformerEncoderLayer`, `norm_first=True`, activacion GELU), anchura `d_model=640`, 10 cabezas de atencion y dimension FFN de 2560. La entrada es una secuencia de 69 tokens discretos con vocabulario de 25 simbolos: 64 casillas, 4 derechos de enroque y 1 columna de al paso. Tras la LayerNorm final se aplica mean pooling y dos cabezas lineales: una de politica (`Linear(640, 1968)`) sobre el vocabulario ordenado de movimientos UCI, enmascarada por legalidad en inferencia, y otra de valor (`Linear(640, 1)`) que predice la probabilidad de victoria relativa al lado a mover mediante sigmoide. Las posiciones con negras a mover se espejan por rango y se intercambian colores, revirtiendo el movimiento elegido al final.

El entrenamiento es puramente supervisado sobre el dataset `Lichess/chess-position-evaluations` (CC0, revision fijada), preprocesado en 4.126 shards con splits deterministas 98/1/1 agrupados por hash. Para cada posicion se toma como objetivo de politica el primer movimiento de la evaluacion de mayor profundidad, y los centipeones relativos al lado a mover se mapean a `sigmoid(cp/400)`, con mates a `{0,1}`. La configuracion `medium-v3` continua desde `medium-v2` en el paso 105.000 durante 182.550 pasos de optimizador adicionales (287.550 totales), con batch efectivo de 1.024, AdamW (`lr=1.32e-4`, warmup lineal de 1.000 pasos, decaimiento coseno hasta el 10%, `weight_decay=0.1`, `grad_clip=1.0`), autocast BF16 con estado del optimizador en FP32 y EMA FP32 con decaimiento 0,9999. La perdida combina entropia cruzada de politica enmascarada por legalidad mas 0,5 veces BCE con logits para el valor. No hay RLHF, DPO ni self-play.

## Capacidades

- Generacion de jugadas de ajedrez en una sola pasada forward, sin busqueda de arbol.
- Evaluacion de posiciones mediante cabeza de valor (probabilidad de victoria del lado a mover).
- Seleccion de movimiento legal con enmascaramiento de logits por legalidad.
- Juego completo de partidas en modo UCI minimo mediante `training.play`.
- Evaluacion directa de FEN individuales desde linea de comandos.
- Exportacion a ONNX para despliegue en entornos sin PyTorch.
- No soporta tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.
- No es un modelo multilingue ni de lenguaje natural; su unica tarea es el ajedrez.

## Casos de uso

- Motor de ajedrez ligero para analisis en tiempo real: al requerir una sola pasada forward por jugada, puede integrarse en interfaces de analisis donde la latencia importa mas que la profundidad tactica, ofreciendo jugadas de nivel club (~1900 Elo) sin coste de busqueda.
- Entrenamiento de jugadores y analisis de partidas: la cabeza de valor proporciona una probabilidad de victoria calibrada por posicion, util para senalar momentos criticos en una partida y comparar la evaluacion del modelo con la del jugador.
- Baseline reproducible para investigacion en ajedrez searchless: el checkpoint completo con estado de AdamW, EMA y RNG permite reanudar, bifurcar o aplicar RL fine-tuning, sirviendo como punto de partida controlado en experimentos de policy-value.
- Generacion de datasets sinteticos de ajedrez: el modelo puede etiquetar posiciones con movimientos y valores de forma masiva y barata, alimentando pipelines de entrenamiento o evaluacion de otros sistemas.
- Despliegue en hardware modesto: con 202 MB de pesos FP32 y exportacion ONNX, cabe en CPU y GPUs de consumo, permitiendo motores de ajedrez embebidos en aplicaciones de escritorio o moviles sin infraestructura pesada.
- Bot de ajedrez para plataformas online: mediante el modo UCI minimo puede conectarse a interfaces compatibles y jugar partidas completas con latencia muy baja, adecuado para modos casuales o de practica.

## Benchmarks y rendimiento

Evaluacion local en modo legal-argmax puro (una pasada forward por jugada, sin MCTS ni alfa-beta, pesos EMA) contra Stockfish 19 oficial con `UCI_LimitStrength=true` y `movetime=100ms`, sobre 274 partidas emparejadas con colores intercambiados.

| Metrica | Valor |
|---|---|
| Elo estimado (MLE logistico) | 1903,6 |
| Intervalo de confianza 95% | [1850,7, 1958,1] |

| Stockfish 19 `UCI_Elo` | Partidas | V / T / D | Puntuacion |
|---:|---:|---|---:|
| 1500 | 24 | 14 / 4 / 6 | 66,7% |
| 1800 | 84 | 25 / 27 / 32 | 45,8% |
| 1950 | 59 | 12 / 24 / 23 | 40,7% |
| 2100 | 83 | 21 / 26 / 36 | 41,0% |
| 2400 | 24 | 7 / 7 / 10 | 43,8% |

Metricas de validacion en el paso 182.550 sobre 23.592 posiciones retenidas (logits de politica sin enmascarar):

| Pesos | `val_policy` | `val_value` | `val_top1` |
|---|---:|---:|---:|
| EMA (decay=0,9999) | 3,9424 | 0,5654 | 34,80% |
| Raw | 3,9589 | 0,5658 | 34,39% |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (202 MB de pesos mas activaciones de una secuencia de 69 tokens); en la practica cualquier GPU con 2 GB o mas es suficiente.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) ofrece margen de sobra, pero el cuello de botella no es el compute sino la latencia por jugada.
- Cabe en GPU de consumo: si, en cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: PyTorch nativo mediante `training.play` (modo UCI minimo o evaluacion de FEN), exportacion a ONNX con `training.export_onnx` para runtime ONNX, y carga directa del checkpoint con `huggingface_hub`.
- Latencia y throughput: no disponibles de forma explicita; al ser una unica pasada forward sobre 69 tokens, la latencia por jugada es del orden de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Enfoque | Elo (sin busqueda) | Licencia |
|---|---|---|---|---|---|
| Pawnstar `medium-v3` | 50,6 M | 69 tokens de tablero | Transformer policy-value supervisado | 1903,6 | no disponible |
| Leela Chess Zero (redes pequenas) | variable (millones) | tablero + historia | ResNet con MCTS | depende de la red y la busqueda | GPL / open source |
| Stockfish (NNUE) | variable | tablero + historia | NNUE + alfa-beta | muy superior con busqueda | GPLv3 |
| AlphaZero-style research models | variable | tablero + historia | ResNet con MCTS y self-play | depende del entrenamiento | variable |

La comparacion directa es limitada: Pawnstar opera sin busqueda y con entrenamiento puramente supervisado, mientras que Leela y Stockfish dependen de arbol de busqueda y, en el caso de Leela, de self-play. No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada para emparejar con estas alternativas en igualdad de condiciones.

## Limitaciones y advertencias

- Sin historial de movimientos ni contadores de tablas: la codificacion de 69 tokens no incluye repeticion triple ni la regla de los cincuenta movimientos, por lo que el modo argmax puro puede repetir jugadas en finales ganados o caer en tablas por repeticion.
- Sin busqueda: en modo searchless, las lineas tacticas forzadas profundas solo se aproximan; la calidad en tactica compleja es inferior a la de motores con arbol.
- Elo limitado: ~1900 Elo calibrado, nivel de club intermedio; no apto para analisis de alta competicion sin busqueda adicional.
- Entrenamiento puramente supervisado: no ha pasado por RL ni self-play, lo que limita la exploracion de posiciones fuera de la distribucion del dataset de Lichess.
- Licencia no disponible: no se especifica licencia en la model card, lo que impide confirmar condiciones de uso comercial; debe consultarse con el autor antes de produccion.
- Idiomas no aplicables: no es un modelo de lenguaje natural; no soporta tareas de texto, codigo ni vision.
- Dependencia de la calidad del dataset: los objetivos de politica y valor heredan los sesgos y la profundidad de las evaluaciones de Stockfish del dataset Lichess.
- Sin garantias de calibracion fuera de la distribucion: la cabeza de valor puede estar mal calibrada en posiciones atipicas no representadas en el dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koboshchan/pawnstar
- Repositorio GitHub: https://github.com/koboshchan/pawnstar
- Dataset Lichess Position Evaluations: https://huggingface.co/datasets/Lichess/chess-position-evaluations
