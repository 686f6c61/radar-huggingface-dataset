# Marinc2008/minichess-22m

## Resumen

MiniChess-22M (denominado internamente MiniChessFormer-2D v2.5) es un transformer de ajedrez de 21,78 millones de parámetros entrenado desde cero por el desarrollador independiente Marinc2008. No es un modelo de lenguaje: es un modelo de política (policy) que recibe una posición de ajedrez codificada en 2D y predice el siguiente movimiento, pensado para integrarse en un motor UCI propio escrito en C++20 con ONNX Runtime y búsqueda MCTS. Su relevancia radica en que demuestra que un transformer pequeño, entrenado en una única GPU de portátil (RTX 5050, 8 GB de VRAM, con un pico de 3,67 GB), puede alcanzar un nivel de juego competitivo cuando se combina con búsqueda y tablas de finales Syzygy de 5 piezas.

El modelo emplea un sesgo posicional relativo 2D y un mecanismo de atención estilo Smolgen (inspirado en Leela Chess Zero), lo que supone una evolución respecto a la versión 1D anterior. Sobre un mismo dataset de 30 millones de posiciones, la v2.5 mejora la precisión top-1 frente a Stockfish del 24,89 % al 31,20 % y eleva el rendimiento en puzles de Lichess del 26,90 % (Elo 1043) al 70,04 % (Elo 1798) en modo solo política.

La ficha se centra en el uso del modelo como componente de un motor de ajedrez, no como generador de texto: no procesa lenguaje natural ni tiene capacidades conversacionales. Los pesos se distribuyen en formato safetensors y ONNX, con soporte para TensorRT, y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con sesgo posicional relativo 2D y atención estilo Smolgen (Lc0) |
| Parametros totales | 21,78 M (v2.5); 22,19 M en la v1 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada = una posición de ajedrez, no secuencia de texto) |
| Tipos de cuantizacion | FP16 en TensorRT; FP8/INT8 evaluados y descartados por caída de precisión por debajo del 99 % top-1 |
| Idiomas soportados | no aplica (modelo de ajedrez, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX; también PyTorch y TensorRT |

## Arquitectura y entrenamiento

El modelo es un transformer codificador que opera sobre una representación 2D del tablero, con sesgos de posición relativa en dos dimensiones y un módulo de atención global tipo Smolgen que genera los sesgos de atención a partir de un embedding de la posición. Esta combinación permite capturar relaciones espaciales entre casillas sin depender de una secuencia lineal de 64 tokens, que era el enfoque de la versión 1D anterior.

El entrenamiento se realizó desde cero sobre un dataset de 30 millones de posiciones etiquetadas con movimientos de Stockfish, en una única RTX 5050 Laptop con 8 GB de VRAM (pico de 3,67 GB). No se documenta en la información disponible el uso de RLHF, DPO ni fine-tuning con datos humanos; el objetivo es una pérdida de entropía cruzada supervisada sobre el movimiento jugado por el profesor. La innovación destacable es la eficiencia: un modelo de 21,78 M de parámetros que cabe en GPUs de consumo y que, combinado con MCTS de 800 a 1600 nodos, alcanza Elo estimados de 2694 a 2810 en puzles de Lichess.

## Capacidades

- Predicción de movimiento (policy) dada una posición de ajedrez codificada en 2D.
- Evaluación implícita de posiciones a través de la distribución de probabilidad sobre movimientos legales.
- Integración con búsqueda MCTS en un motor UCI en C++20 con ONNX Runtime y CUDA Graph.
- Soporte de tablas de finales Syzygy de 5 piezas mediante Fathom.
- Gestión de tiempo UCI (parámetros wtime/btime).
- Exportación a ONNX y TensorRT, con inferencia FP16 validada.
- Rendimiento de generación de movimientos (Perft) de 185 M NPS en el motor asociado.
- No soporta tool calling, agentes, razonamiento multi-paso en lenguaje natural ni capacidades multilingües.

## Casos de uso

- Motor de ajedrez de escritorio: el modelo se integra en el binario UCI del proyecto para jugar partidas contra humanos o motores, con gestión de reloj y tablas de finales; su tamaño reducido permite distribuirlo como ejecutable de Windows.
- Análisis de partidas y puzles: con MCTS de 800 nodos alcanza un 96,80 % de acierto en los 10 000 puzles de Lichess, lo que lo hace útil para entrenadores o plataformas que necesiten sugerir movimientos con justificación de búsqueda.
- Entrenamiento de ajedrecistas: al ejecutarse en GPUs de consumo (RTX 5050, 8 GB), puede desplegarse localmente en portátiles para sesiones de práctica sin conexión.
- Investigación en IA para juegos: sirve como banco de pruebas reproducible para estudiar sesgos posicionales 2D frente a codificaciones 1D, con código y registro de fallos publicados.
- Despliegue en entornos con recursos limitados: los 3,67 GB de pico de VRAM y la exportación a TensorRT FP16 (6,99k NPS con batch 32) permiten servir el motor en GPUs de gama media.
- Comparación de motores y benchmarking: el proyecto incluye scripts de `fastchess` a reloj igualado contra Stockfish 3000 y 3150, útil para validar variantes de arquitectura o cuantización.
- Aplicaciones educativas y web: el repositorio incluye una interfaz web que puede usarse para demostraciones interactivas del motor.

## Benchmarks y rendimiento

| Métrica | v1 (1D, 6H) | v2.5 (MiniChessFormer-2D) |
|---|---|---|
| Parámetros / VRAM pico | 22,19 M / 4,10 GB | 21,78 M / 3,67 GB |
| Val Loss / Top-1 Stockfish Acc | 5,2474 / 24,89 % | 4,7487 / 31,20 % |
| Puzles Lichess 10k (solo política, 0 nodos) | 26,90 % (Elo 1043) | 70,04 % (Elo 1798) |
| Puzles Lichess + MCTS C++20 (800 nodos) | no disponible | 96,80 % (Elo 2694) |
| Puzles Lichess + MCTS C++20 (1600 nodos) | no disponible | 98,00 % (490/500, Elo 2810) |
| Nodos fijos vs Stockfish (5k sims vs 50 ms, 30 partidas) | 2643 MLE | 3163 ± 129 MLE (5,0/10 vs SF 3190) |
| `fastchess` a reloj igualado (60s+0,6s, Syzygy) | no disponible | resultados contra SF 3000 y SF 3150 marcados como `[SCORE_SF3000]` y `[SCORE_SF3150]` en la model card (valores no publicados) |
| TensorRT 11.5 Blackwell sm_120 (B=32) | no disponible | FP16: 6,99k NPS (99,7 % top-1); FP8/INT8 rechazados (<99 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: 3,67 GB de pico en entrenamiento; en inferencia FP16 con batch pequeño el consumo es inferior, aunque no se publica una cifra exacta.
- GPU recomendadas: RTX 5050 Laptop (8 GB) validada por el autor; cualquier GPU con soporte CUDA y al menos 4 GB de VRAM debería bastar para inferencia FP16.
- Cabe en GPU de consumo: sí, el entrenamiento se completó en una RTX 5050 Laptop de 8 GB.
- Opciones de despliegue: ONNX Runtime con CUDA Graph (motor C++20 propio), TensorRT 11.5 (sm_120, FP16), PyTorch para carga de pesos safetensors. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 6,99k NPS en TensorRT FP16 con batch 32 en Blackwell sm_120; 185 M NPS de Perft en el motor C++20 (métrica del motor, no del modelo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniChess-22M v2.5 | 21,78 M | posición 2D de ajedrez | Elo 2694-2810 con MCTS en puzles Lichess | MIT | Hugging Face + GitHub |
| Leela Chess Zero (redes pequeñas) | del orden de millones a decenas de millones según red | posición de ajedrez | Elo de nivel maestro con búsqueda | GPL/otras según red | lczero.org |
| Stockfish (NNUE) | red NNUE de tamaño moderado | posición de ajedrez | Elo > 3500 en condiciones de torneo | GPLv3 | stockfishchess.org |

La comparación con Leela Chess Zero y Stockfish es aproximada: no se dispone en la información proporcionada de una tabla directa de parámetros y Elo de redes equivalentes. Stockfish no es un transformer y su evaluación NNUE está altamente optimizada, por lo que la comparación debe interpretarse como referencia de nivel de juego, no de arquitectura.

## Limitaciones y advertencias

- Modelo específico de ajedrez: no procesa lenguaje natural, no responde preguntas ni genera texto; cualquier uso fuera del dominio del ajedrez no es válido.
- El rendimiento Elo reportado depende críticamente de la búsqueda MCTS y de las tablas Syzygy; en modo solo política el Elo cae a 1798.
- Los resultados de `fastchess` a reloj igualado contra Stockfish 3000 y 3150 aparecen en la model card con marcadores sin sustituir (`[SCORE_SF3000]`, `[SCORE_SF3150]`), por lo que no pueden verificarse.
- Riesgo de alucinación en el sentido de movimientos legales inválidos: la decodificación debe enmascarar movimientos ilegales; no se documenta el mecanismo exacto en la información disponible.
- Sesgos de entrenamiento: al entrenarse sobre etiquetas de Stockfish, hereda el estilo y las preferencias del profesor, no las de jugadores humanos.
- Licencia MIT: permite uso comercial, pero el proyecto depende de componentes de terceros (Syzygy/Fathom, ONNX Runtime, TensorRT) cuyas licencias deben revisarse por separado.
- No se documentan idiomas ni sesgos sociales, al no ser un modelo de lenguaje.
- El repositorio tiene pocas descargas (77) y un solo like, por lo que la validación externa es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Marinc2008/minichess-22m
- GitHub (código, motor C++20, binario Windows, interfaz web y registro de fallos): https://github.com/micheleprogetto1-commits/minichess-22m
- No se han encontrado en la información disponible otros enlaces a papers, blogs o demos.
