# CKL/agent-armageddon-t5-ckpts

## Resumen

CKL/agent-armageddon-t5-ckpts es un repositorio de checkpoints de investigación publicado por el usuario CKL (equipo liderado por @C-K-Loan) que contiene los pesos intermedios de un modelo derivado de mistralai/Ministral-3-3B-Base-2512 (revisión 6f9c4b12a95b139af68670a6713616b757923735). El modelo se entrenó para jugar a un juego de artillería física en 2D inspirado en Worms Armageddon, con el objetivo de estudiar si el aprendizaje por refuerzo verificable (RLVR) y el auto-juego estilo SPIRAL sobre un juego físico transfieren capacidades de razonamiento a benchmarks generales.

La variante principal del proyecto, Ministral-3B-Armageddon-0.1 (carpeta ckpt/step-0120), se entrenó en dos etapas: SFT supervisado con datos generados por el profesor Mistral Small 4 (119B) y auto-juego GRPO estilo SPIRAL. El resultado es un modelo de 3B parámetros que juega a nivel comparable a su profesor en el juego (puntuación 0.167 frente a 0.129 del profesor contra un bot programado), aunque el estudio concluye que no hay transferencia positiva a métricas generales: la puntuación de transferencia cae de 0.368 a 0.321.

Este repositorio concreto (agent-armageddon-t5-ckpts) es una variante de comparación, no el modelo enviado a la competición: contiene los checkpoints de un experimento de auto-juego GRPO con prompt de física bloqueado, solo bazooka, límite de 15 rondas y recompensa de victoria/derrota durante 50 actualizaciones, que empeoró durante el entrenamiento. No está ajustado para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Ministral-3-3B-Base-2512) |
| Parametros totales | 3B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpetas ckpt/step-NNNN, solo pesos, con MANIFEST.json con tamano y sha256 por archivo) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-3B-Base-2512 y se entrena en dos etapas sobre un juego de artillería física en 2D con mapas destructibles, dos gusanos que caminan, saltan y disparan por turnos, con potencia y ángulo de disparo afectados por gravedad y viento. Los turnos de ambos jugadores se ejecutan en paralelo para eliminar la ventaja del primer jugador.

La etapa 1 es SFT con el profesor Mistral Small 4 (119B, razonamiento desactivado), que juega contra sí mismo 712 partidas en 8 tipos de mapa; se descartan tablas, se conservan los movimientos del ganador y se eliminan los disparos que dañan más al tirador que al enemigo, quedando 2.180 movimientos. El estudiante se entrena 207 pasos con batch size 32 y LR 1e-5; como el modelo pierde puntos de transferencia con más pasos, la etapa de RL continúa desde el checkpoint de 25 pasos (el que mejor conserva la transferencia y ya ha aprendido el formato del juego). La etapa 2 es auto-juego GRPO estilo SPIRAL: el modelo juega contra sí mismo en un mapa nuevo por partida, se entrena un asiento y cada mapa se juega dos veces (una desde cada asiento); la recompensa por partida es +1 victoria, 0 empate, -1 derrota y -1.5 si un movimiento inválido termina la partida. En total, 145 pasos de optimizador.

Esta variante concreta (agent-armageddon-t5-ckpts) aplica auto-juego GRPO con prompt de física bloqueado, solo bazooka, límite de 15 rondas y recompensa de victoria/derrota durante 50 actualizaciones desde el modelo SFT con prompt de física (259 movimientos). El entrenamiento empeoró el rendimiento: la tasa de acierto cayó de 15.0% a 6.4% y la proporción de movimientos inválidos subió de 7.1% a 19.7% en ventanas de entrenamiento. En 96 mapas nuevos (una semilla), el último checkpoint obtiene 0.021, con 77 de 96 partidas terminadas por movimiento inválido propio, frente a 0.037 de su padre SFT. No se evaluó en el conjunto de 240 partidas ni en transferencia.

## Capacidades

- Juego de artillería física en 2D: el modelo genera movimientos (caminar, saltar, disparar) con potencia y ángulo, teniendo en cuenta gravedad y viento.
- Formato estructurado de acciones: aprende a emitir movimientos válidos en el formato del motor del juego (la tasa de inválidos baja del 77% en el base al 0.9% en la variante principal).
- Razonamiento de planificación limitado al dominio del juego: no se observa transferencia a matemáticas, física, conocimiento general ni tareas de planificación y razonamiento espacial fuera del juego.
- No dispone de tool calling, function calling, modo de pensamiento ni capacidades multimodales documentadas.
- Capacidades multilingües: no disponibles.
- No está ajustado para uso general; sus capacidades fuera del juego no están caracterizadas.

## Casos de uso

- Investigación en RLVR y auto-juego: el repositorio sirve para reproducir y comparar experimentos de auto-juego GRPO con recompensas verificables en un entorno físico, evaluando con `python3 crater-live/tools/eval_fresh.py --model CKL/agent-armageddon-t5-ckpts@ckpt/step-NNNN --seed 1` desde el repositorio de código.
- Estudio de degradación durante el entrenamiento: los checkpoints intermedios permiten analizar por qué el auto-juego con prompt de física bloqueado y solo bazooka empeora la tasa de acierto (15.0% a 6.4%) y aumenta los movimientos inválidos (7.1% a 19.7%).
- Análisis de transferencia negativa: comparar los checkpoints de esta variante con el modelo SFT padre (0.037 en 96 mapas) y con la variante principal (0.167 contra el bot) para estudiar cuándo el RL sobre juegos perjudica métricas generales.
- Evaluación de robustez de formato: medir la proporción de respuestas inválidas y de bucles de respuesta (12% según el juez de White Circle en 100 respuestas para la variante principal) como señal de calidad de la política entrenada.
- Demostración interactiva: el modelo se puede probar en el Space https://huggingface.co/spaces/CKL/agent-armageddon-play para partidas contra el agente.
- Reproducción de la metodología SPIRAL: el repositorio documenta el diseño de recompensas (+1/0/-1/-1.5), el entrenamiento por asientos y el uso de mapas nuevos por partida, útil como referencia para implementar auto-juego en otros entornos verificables.

## Benchmarks y rendimiento

Resultados publicados en la model card para la variante principal del proyecto (Ministral-3B-Armageddon-0.1, ckpt/step-0120), no para esta variante de comparación:

| Metrica | Base | SFT 25 pasos | SFT 207 pasos | SFT 25 + auto-juego 60 updates | Profesor |
|---|---|---|---|---|---|
| Puntuacion vs bot | 0.004 | 0.123 | 0.215 | 0.167 | 0.129 |
| Respuestas invalidas | 77% | 4.7% | 1.1% | 0.9% | 4.2% |
| Tasa de acierto | 1.2% | 7.9% | 9.0% | 7.4% | 11.2% |
| Duracion de partida, rondas | 0.3 | 6.5 | 8.1 | 8.7 | 6.0 |
| Longitud de respuesta, tokens | 2,498 | 1,038 | 925 | 937 | 1,060 |
| Transferencia | 0.368 | 0.296 | 0.233 | 0.321 | no disponible |
| Game QA, 200 preguntas | 1.5% | 3.4% | no medido | 3.3% | 7.5% |
| Respuestas en bucle (juez White Circle, 100 respuestas) | 43% | no disponible | no disponible | 12% | no disponible |

Para esta variante de comparación (agent-armageddon-t5-ckpts) solo se reportan datos parciales: tasa de acierto de 15.0% a 6.4% y movimientos inválidos de 7.1% a 19.7% en ventanas de entrenamiento; en 96 mapas nuevos (una semilla) el último checkpoint obtiene 0.021 con 77 de 96 partidas terminadas por movimiento inválido propio, frente a 0.037 de su padre SFT. No se evaluó en el conjunto de 240 partidas ni en transferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 3B parámetros, la inferencia en fp16 requiere aproximadamente 6-7 GB de VRAM para pesos, más overhead de contexto; en cuantización de 4 bits, alrededor de 2-3 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponible. El entrenamiento se realizó con un coste declarado de 45 dólares para el proyecto completo, lo que sugiere GPUs de gama media o alquiler de bajo coste, pero no se especifica el hardware.
- Cabe en GPU de consumo: no confirmado por el autor; por tamaño (3B), es plausible en GPUs de consumo con suficiente VRAM, pero no hay datos publicados.
- Opciones de despliegue: no disponible. Los pesos están en safetensors por checkpoint; la evaluación se realiza con el script `crater-live/tools/eval_fresh.py` del repositorio de código. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La longitud media de respuesta publicada para la variante principal es de 937 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el juego | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CKL/agent-armageddon-t5-ckpts (esta variante) | 3B | no disponible | 0.021 en 96 mapas; 77/96 partidas por movimiento inválido propio | apache-2.0 | Hugging Face |
| CKL/Ministral-3B-Armageddon-0.1 (variante principal) | 3B | no disponible | 0.167 vs bot; 0.9% inválidos; 7.4% acierto | apache-2.0 | Hugging Face |
| Mistral Small 4 (profesor) | 119B | no disponible | 0.129 vs bot; 4.2% inválidos; 11.2% acierto | no disponible | no disponible |
| mistralai/Ministral-3-3B-Base-2512 (base) | 3B | no disponible | 0.004 vs bot; 77% inválidos; 1.2% acierto | no disponible | Hugging Face |

## Limitaciones y advertencias

- Variante de comparación, no el modelo enviado: la model card indica explícitamente que no es el modelo de la competición y que no está ajustado para uso general.
- Degradación durante el entrenamiento: el auto-juego GRPO con prompt de física bloqueado y solo bazooka empeoró el rendimiento (acierto 15.0% a 6.4%, inválidos 7.1% a 19.7%).
- Alta tasa de movimientos inválidos en evaluación: 77 de 96 partidas en 96 mapas nuevos terminan por movimiento inválido propio del modelo.
- Evaluación incompleta: no se evaluó en el conjunto de 240 partidas ni en transferencia; los resultados en 96 mapas usan una única semilla.
- Sin transferencia positiva demostrada: en el proyecto, la transferencia cae de 0.368 a 0.321, con pérdida en matemáticas (0.62 a 0.48).
- Riesgo de alucinación y bucles: la variante principal muestra un 12% de respuestas en bucle según el juez de White Circle (frente al 43% del base); no hay dato equivalente para esta variante.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: apache-2.0, sin restricciones comerciales declaradas en la información disponible; el modelo base tiene su propia licencia, no detallada aquí.
- Caveat para producción: es un checkpoint de investigación con fines de estudio de RLVR y auto-juego; no debe desplegarse como asistente general.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CKL/agent-armageddon-t5-ckpts
- Modelo principal del proyecto: https://huggingface.co/CKL/Ministral-3B-Armageddon-0.1
- Informe interactivo y demo: https://huggingface.co/spaces/CKL/agent-armageddon-report
- Jugar contra el modelo: https://huggingface.co/spaces/CKL/agent-armageddon-play
- Assets del proyecto: https://huggingface.co/datasets/CKL/agent-armageddon-assets
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Referencias citadas en la model card: arXiv:2506.24119 (SPIRAL), arXiv:2610.13995 (GameSmith), arXiv:2506.08011, arXiv:2604.17696, arXiv:2505.19914, arXiv:2604.11805, arXiv:2505.24760, arXiv:2609.34214, arXiv:2510.15414, arXiv:2610.06204, arXiv:2601.16276, arXiv:2601.08584
