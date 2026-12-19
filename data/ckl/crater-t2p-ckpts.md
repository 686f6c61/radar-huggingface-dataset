# CKL/crater-t2p-ckpts

## Resumen

`CKL/crater-t2p-ckpts` es un repositorio de checkpoints de investigación publicado por el usuario CKL, consistente en variantes de ajuste fino por instrucciones (SFT) sobre el modelo base `mistralai/Ministral-3-3B-Base-2512`. El objetivo declarado es entrenar un modelo de 3B parámetros para jugar a un juego de artillería por turnos en 2D inspirado en Worms Armageddon, compitiendo en la WhiteCircle Halo competition. Se trata de una variante de comparación ("Physics prompt: SFT, 25 steps") y no del modelo enviado a la competición.

El repositorio incluye carpetas `ckpt/step-NNNN/` con pesos únicamente, un `MANIFEST.json` con tamaños y hashes sha256, y ocupa 7,7 GB. El autor advierte explícitamente de que el modelo no está ajustado para uso general. La relevancia es metodológica: explora si el entrenamiento con recompensas verificables (RLVR) y auto-juego estilo SPIRAL en un juego de física transfiere capacidades a benchmarks de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Mistral/Ministral 3B; detalles de arquitectura no disponibles) |
| Parametros totales | 3B (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `ckpt/step-NNNN/`, solo pesos) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-3B-Base-2512` (revisión `6f9c4b12a95b139af68670a6713616b757923735`) y se entrena en dos etapas con un total de 145 pasos de optimización. La primera etapa es SFT a partir de un profesor (Mistral Small 4, 119B, con razonamiento desactivado): se generan 2.180 muestras de turnos de auto-juego del profesor en 8 tipos de mapa, descartando empates y disparos que dañan más al tirador que al enemigo. Esta variante concreta ("Physics prompt") usa 259 movimientos y entrena 25 pasos sobre las 150 respuestas más cortas del profesor, seleccionadas por longitud tras un primer intento con las 259 filas que no superó la puerta de validez.

La segunda etapa es auto-juego GRPO estilo SPIRAL: el modelo juega contra sí mismo en un mapa nuevo por partida, con una recompensa por partida de +1 por victoria, 0 por empate, -1 por derrota y -1,5 si realiza un movimiento inválido. Los turnos se resuelven en paralelo para eliminar la ventaja del primer jugador. El conjunto de evaluación incluye 6.700 preguntas verificadas por el motor del juego (300 reservadas), 1.275 ítems de transferencia de 12 benchmarks públicos y 200 preguntas reservadas sobre el propio juego.

## Capacidades

- Generación de texto y razonamiento básico heredado del modelo base Ministral 3B.
- Juego de artillería por turnos en 2D: el modelo emite movimientos con potencia y ángulo sujetos a gravedad y viento.
- Formato estructurado de acciones de juego (movimiento válido con potencia y ángulo).
- Capacidad de auto-juego y aprendizaje por refuerzo con recompensas verificables.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en RLVR y auto-juego: el checkpoint sirve como referencia para estudiar si el entrenamiento con recompensas verificables en juegos de física transfiere a benchmarks de razonamiento, comparando las métricas de transferencia entre checkpoints.
- Evaluación de métodos SPIRAL: permite reproducir el pipeline de auto-juego GRPO con recompensas por partida y medir el efecto de la etapa RL frente a SFT puro.
- Estudio de formatos de acción estructurada: útil para analizar cómo un modelo de 3B aprende a emitir movimientos válidos (potencia y ángulo) y reduce la tasa de respuestas inválidas del 77% al 0,9%.
- Benchmarking de juegos de física como entorno de evaluación: el conjunto de 6.700 preguntas verificadas por el motor puede emplearse para medir comprensión de física y razonamiento espacial en modelos pequeños.
- Análisis de transferencia negativa: el checkpoint documenta una caída de transferencia de 0,368 a 0,321 (matemáticas de 0,62 a 0,48), lo que lo hace útil como caso de estudio de olvido catastrófico durante el ajuste.
- Comparación de variantes de SFT: al ser una variante de comparación (25 pasos sobre 150 respuestas cortas), permite contrastar el efecto de la selección por longitud frente a los 207 pasos del linaje principal.

## Benchmarks y rendimiento

| Métrica | Base | SFT, 25 pasos | SFT, 207 pasos | SFT 25 + Self-play 60 updates | Profesor |
|---|---|---|---|---|---|
| Puntuación contra bot | 0,004 | 0,123 | 0,215 | 0,167 | 0,129 |
| Respuestas inválidas | 77% | 4,7% | 1,1% | 0,9% | 4,2% |
| Tasa de acierto | 1,2% | 7,9% | 9,0% | 7,4% | 11,2% |
| Duración de partida (rondas) | 0,3 | 6,5 | 8,1 | 8,7 | 6,0 |
| Longitud de respuesta (tokens) | 2.498 | 1.038 | 925 | 937 | 1.060 |
| Transferencia | 0,368 | 0,296 | 0,233 | 0,321 | — |
| Game QA (200 preguntas) | 1,5% | 3,4% | no medido | 3,3% | 7,5% |
| Respuestas en bucle (juez White Circle, 100 respuestas) | 43% | — | — | 12% | — |

Para la variante concreta de este repositorio (25 pasos sobre las 150 respuestas más cortas con el prompt de física), el autor indica una puntuación de 0,102 contra el bot (base 0,004), 118 de 240 partidas terminadas por movimiento inválido propio y transferencia de 0,284 (base 0,368). El autor advierte de que estas puntuaciones no son comparables con las del linaje principal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del repo (7,7 GB) y el modelo base de 3B, se espera que quepa en GPU de consumo con cuantización, pero no se documentan cifras.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: no confirmado en la información; el modelo base es de 3B parámetros, lo que sugiere viabilidad en GPU consumer, pero no hay datos publicados.
- Opciones de despliegue: la evaluación se realiza con `python3 crater-live/tools/eval_fresh.py --model CKL/agent-armageddon-t2p-ckpts@ckpt/step-NNNN --seed 1` desde el repositorio de código. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el juego | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CKL/crater-t2p-ckpts (esta variante) | 3B | No disponible | 0,102 vs bot; 118/240 partidas inválidas; transferencia 0,284 | Apache 2.0 | Hugging Face |
| CKL/Ministral-3B-Armageddon-0.1 (linaje principal) | 3B | No disponible | 0,167 vs bot; 0,9% inválidas; transferencia 0,321 | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-3B-Base-2512 (base) | 3B | No disponible | 0,004 vs bot; 77% inválidas; transferencia 0,368 | Apache 2.0 | Hugging Face |
| Mistral Small 4 (profesor) | 119B | No disponible | 0,129 vs bot; 4,2% inválidas | No disponible | No disponible |

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo "no está ajustado para uso general"; su uso fuera del juego no está respaldado por resultados.
- No hay transferencia positiva a benchmarks de razonamiento: la transferencia cae de 0,368 (base) a 0,321 (linaje principal) y a 0,284 en esta variante, con pérdida en matemáticas (0,62 a 0,48).
- Tasa elevada de movimientos inválidos en esta variante concreta: 118 de 240 partidas terminan por movimiento inválido propio.
- Las puntuaciones de esta variante no son comparables con las del linaje principal, según el propio autor.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado fuera del dominio del juego; el 43% de respuestas en bucle en el modelo base y el 12% en el linaje principal indican fragilidad en la generación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no está diseñado ni validado para producción.
- El repositorio contiene únicamente pesos por checkpoint (`ckpt/step-NNNN/`), sin configuración de inferencia documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CKL/crater-t2p-ckpts
- Modelo del linaje principal: https://huggingface.co/CKL/Ministral-3B-Armageddon-0.1
- Informe interactivo y demo: https://huggingface.co/spaces/CKL/agent-armageddon-report
- Demo jugable: https://huggingface.co/spaces/CKL/agent-armageddon-play
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Referencias citadas en la model card: arXiv 2506.24119, 2610.13995, 2506.08011, 2604.17696, 2505.19914, 2604.11805, 2505.24760, 2609.34214, 2510.15414, 2610.06204, 2601.16276, 2601.08584
