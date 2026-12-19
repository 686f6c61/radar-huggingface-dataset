# CKL/agent-armageddon-a1-condensed-ckpts

## Resumen

Agent Armageddon A1 Condensed es un checkpoint de investigación derivado de `mistralai/Ministral-3-3B-Base-2512` (3B parámetros), desarrollado por CKL para la competición WhiteCircle Halo. En concreto, este repositorio contiene la rama de ablación A1: el mismo recetario de SFT que el modelo principal, pero con el razonamiento del profesor condensado a un máximo de tres frases. El objetivo es medir si la brevedad de las cadenas de razonamiento afecta a la transferencia de capacidades fuera del juego.

El modelo se entrena para jugar a un juego de artillería física 2D inspirado en Worms Armageddon, mediante SFT de profesor (Mistral Small 4, 119B) y auto-juego GRPO al estilo SPIRAL. La ablación A1 alcanza una puntuación de 0,194 frente a un bot programado en 240 partidas, sin partidas inválidas y con una media de 87 tokens por respuesta, pero destruye la transferencia: 0,000 en el conjunto de transferencia. Es un checkpoint experimental, no el modelo enviado a la competición, y no está ajustado para uso general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Ministral 3 3B Base) |
| Parámetros totales | 3B (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `ckpt/step-NNNN/` con `MANIFEST.json` de tamaños y sha256) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-3B-Base-2512` (revisión `6f9c4b12a95b139af68670a6713616b757923735`) y se ajusta con el mismo recetario de SFT que el modelo principal Agent Armageddon, pero con una diferencia clave: el razonamiento del profesor se condensa a un máximo de tres frases. El entrenamiento principal consta de dos etapas con 145 pasos de optimizador en total: SFT de profesor (2.180 muestras de turno generadas por Mistral Small 4 119B jugando contra sí mismo en 8 tipos de mapa, con batch 32 y LR 1e-5) y auto-juego GRPO al estilo SPIRAL, con recompensa por partida (+1 victoria, 0 empate, -1 derrota, -1,5 movimiento inválido) y turnos jugados en paralelo para eliminar la ventaja de primer jugador.

En esta ablación A1, el checkpoint final obtiene 0,194 frente al bot programado en 240 partidas (ejecución en Modal), sin partidas inválidas y con una media de 87 tokens por respuesta. Las respuestas cortas destruyen la transferencia: 0,000 en el conjunto de transferencia, ya que el modelo responde sin razonar. El repositorio ocupa 69,3 GB e incluye múltiples carpetas `ckpt/step-NNNN/` con pesos únicamente (una actualización equivale a 2 pasos de optimizador) y un `MANIFEST.json` con tamaño y sha256 por archivo. La evaluación se realiza con `python3 crater-live/tools/eval_fresh.py --model CKL/agent-armageddon-a1-condensed-ckpts@ckpt/step-NNNN --seed 1` desde el repositorio de código.

## Capacidades

- Juego de artillería física 2D: el modelo genera movimientos (caminar, saltar, disparar) con potencia y ángulo, teniendo en cuenta gravedad y viento.
- Formato de salida estructurado para acciones de juego, aprendido durante el SFT.
- Razonamiento condensado a un máximo de tres frases (característica definitoria de esta ablación).
- Capacidad de juego en paralelo por turnos, sin ventaja de primer jugador.
- No está ajustado para uso general: no se documentan capacidades de código, matemáticas, visión, tool calling ni agentes multi-paso fuera del juego.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en ablaciones de razonamiento: comparar esta rama A1 (razonamiento condensado a 3 frases) con el modelo principal para medir el impacto de la longitud de la cadena de razonamiento en la transferencia fuera de dominio.
- Evaluación de transferencia negativa: usar el checkpoint como caso de estudio de cómo el SFT corto destruye la transferencia (0,000 en el conjunto de transferencia) y validar metodologías de evaluación de RLVR.
- Reproducción de experimentos de auto-juego GRPO: el repositorio incluye checkpoints por paso (`ckpt/step-NNNN/`) y manifiesto con sha256, lo que permite reproducir la curva de entrenamiento y verificar integridad de pesos.
- Benchmarking de agentes en juegos de física: emplear el modelo como referencia de agente con formato de acción aprendido pero sin razonamiento, para comparar con el modelo principal y con el profesor (Mistral Small 4 119B).
- Estudio de colapso de formato: analizar cómo la condensación de razonamiento afecta a la tasa de respuestas inválidas y a la longitud media de respuesta (87 tokens en A1 frente a 937 en el modelo principal).
- Docencia e investigación en RL con recompensas verificables: el recetario SFT + GRPO con recompensa por partida y penalización por movimiento inválido sirve como ejemplo reproducible de entrenamiento de agentes con recompensas verificables.

## Benchmarks y rendimiento

Datos del modelo principal Agent Armageddon (no específicos de la ablación A1, que solo reporta 0,194 frente al bot, 0 partidas inválidas y 87 tokens de respuesta media):

| Métrica | Base | SFT 25 pasos | SFT 207 pasos | SFT 25 + Self-play 60 updates | Profesor |
|---|---|---|---|---|---|
| Puntuación vs bot | 0,004 | 0,123 | 0,215 | 0,167 | 0,129 |
| Respuestas inválidas | 77% | 4,7% | 1,1% | 0,9% | 4,2% |
| Tasa de acierto | 1,2% | 7,9% | 9,0% | 7,4% | 11,2% |
| Duración de partida (rondas) | 0,3 | 6,5 | 8,1 | 8,7 | 6,0 |
| Longitud de respuesta (tokens) | 2.498 | 1.038 | 925 | 937 | 1.060 |
| Transferencia | 0,368 | 0,296 | 0,233 | 0,321 | — |
| Game QA (200 preguntas) | 1,5% | 3,4% | no medido | 3,3% | 7,5% |
| Respuestas en bucle (juez White Circle, 100 respuestas) | 43% | — | — | 12% | — |

Para la ablación A1: puntuación 0,194 frente al bot (240 partidas), 0 partidas inválidas, 87 tokens de respuesta media y transferencia 0,000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo de 3B en safetensors, el peso completo ronda los 6 GB en fp16, pero no se documenta en la ficha.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: no disponible; la evaluación se realiza mediante el script `crater-live/tools/eval_fresh.py` del repositorio de código.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en juego | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent Armageddon A1 Condensed (este) | 3B | no disponible | 0,194 vs bot; transferencia 0,000 | Apache 2.0 | Hugging Face |
| Agent Armageddon 0.1 (modelo principal) | 3B | no disponible | 0,167 vs bot; transferencia 0,321 | Apache 2.0 | Hugging Face (`CKL/Ministral-3B-Armageddon-0.1`) |
| Ministral 3 3B Base 2512 | 3B | no disponible | 0,004 vs bot; transferencia 0,368 | Apache 2.0 | Hugging Face |
| Mistral Small 4 (profesor) | 119B | no disponible | 0,129 vs bot; Game QA 7,5% | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint experimental: no es el modelo enviado a la competición WhiteCircle Halo y no está ajustado para uso general.
- Transferencia nula: 0,000 en el conjunto de transferencia; el modelo responde sin razonar.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado fuera del dominio del juego; el modelo está entrenado exclusivamente para el juego de artillería.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales documentadas.
- Caveat para producción: el modelo solo genera acciones de juego con formato aprendido; no debe desplegarse en tareas generales de texto, código o agentes.
- El repositorio incluye múltiples checkpoints por paso; debe seleccionarse explícitamente `ckpt/step-NNNN/` y verificar el `MANIFEST.json`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CKL/agent-armageddon-a1-condensed-ckpts
- Modelo principal: https://huggingface.co/CKL/Ministral-3B-Armageddon-0.1
- Write-up interactivo y demo: https://huggingface.co/spaces/CKL/agent-armageddon-report
- Jugar contra el modelo: https://huggingface.co/spaces/CKL/agent-armageddon-play
- SPIRAL (paper): https://arxiv.org/abs/2506.24119
- GameSmith (paper): https://arxiv.org/abs/2610.13995
- Referencias adicionales citadas en la model card: https://arxiv.org/abs/2506.08011, https://arxiv.org/abs/2604.17696, https://arxiv.org/abs/2505.19914, https://arxiv.org/abs/2604.11805, https://arxiv.org/abs/2505.24760, https://arxiv.org/abs/2609.34214, https://arxiv.org/abs/2510.15414, https://arxiv.org/abs/2610.06204, https://arxiv.org/abs/2601.16276, https://arxiv.org/abs/2601.08584
