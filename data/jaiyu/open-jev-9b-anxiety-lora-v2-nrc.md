# jaiyu/Open-Jev-9B-anxiety-lora-v2-NRC

## Resumen

Open-Jev-9B-anxiety-lora-v2-NRC es un adaptador LoRA publicado por el usuario jaiyu sobre el modelo base ZefanCai/Open-Jev-9B (a su vez derivado de Qwen/Qwen3.5-9B). No es un modelo generativo de propósito general, sino un checkpoint de inferencia especializado en una tarea de regresión: asignar a una palabra una puntuación de ansiedad en una escala ordinal de 1 a 7, comparable a la media de anotadores humanos.

El adaptador se ha entrenado sobre los datos de WorryWords (puntuaciones de motivación y preocupación) con particiones bloqueadas: 11.659 palabras de entrenamiento, 1.296 de validación y 1.000 de test que el autor declara no haber tocado durante el entrenamiento ni la selección de hiperparámetros. El paquete incluye el adaptador LoRA, una cabeza escalar y un fichero de temperatura de decisión, lo que lo convierte en un artefacto de evaluación cerrado más que en un modelo de chat.

Su relevancia ahora es metodológica: ejemplifica un uso poco habitual de un LLM de 9B como extractor de puntuaciones psicométricas calibradas, con métricas de regresión publicadas (MAE 0,387, RMSE 0,578, Pearson 0,791, Spearman 0,689 en test) y trazabilidad completa de la selección de época. Es útil para equipos que quieran reproducir o auditar ese tipo de pipeline, no para despliegue conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only; modelo base ZefanCai/Open-Jev-9B, derivado de Qwen/Qwen3.5-9B (revisión c202236235762e1c871ad0ccb60c8ee5ba337b9a) |
| Parametros totales | 9B en el modelo base; adaptador LoRA con rango 8 (numéro exacto de parámetros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo publica safetensors sin cuantizar) |
| Idiomas soportados | no disponible en la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); cabeza escalar en head.pt; ficheros auxiliares model.json y temperature.json |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 y alpha 16, sin dropout, insertado sobre el modelo base Open-Jev-9B. Sobre la representación del modelo se acopla una cabeza escalar que produce la puntuación continua de ansiedad, junto con un fichero de temperatura de decisión. La configuración de entrenamiento registra learning rate 1e-4 constante (también para la cabeza), weight decay de Brier de 0,1, acumulación de gradiente 16 con batch efectivo 16, semilla 42 y tres etapas de 729 pasos de optimizador cada una (2.187 pasos en total). Los datos son las particiones NRC de WorryWords: 11.659 ejemplos de entrenamiento, 1.296 de validación y 1.000 de test bloqueado.

La selección de época se realizó de forma conjunta sobre seis ejecuciones (tres modelos por dos tareas), eligiendo la época 3 con MAE medio de validación 0,380 frente a 0,390 en la época 2 y 0,376 en la época 1; el autor reporta además RMSE 0,525 y Pearson 0,8485 en la media de validación de la época elegida. La temperatura se calibró sobre calibration.jsonl (200 filas) obteniendo 0,9466, pero la evaluación final se ejecuta con T = 1,0 sin aplicar dicho escalado. Cabe señalar que, en la historia de validación del propio adaptador, la época 1 y la época 2 obtienen MAE ligeramente mejor (0,375 y 0,376) que la época 3 seleccionada (0,386), por lo que la elección responde a un criterio agregado entre tareas y no al mejor resultado individual de esta tarea.

## Capacidades

- Regresión ordinal de palabras: asigna a una palabra una puntuación de ansiedad en escala 1-7 alineada con la media de anotadores humanos.
- Inferencia calibrada: la cabeza escalar y el fichero de temperatura permiten controlar la escala de salida.
- Evaluación reproducible: métricas de regresión (MAE, RMSE, Pearson, Spearman) con partición de test bloqueada.
- Integración en pipelines de investigación mediante la librería jev y la clase DecisionModel.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, tool calling ni razonamiento multi-paso en el modo de uso previsto.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en psicología computacional: obtener puntuaciones de ansiedad por palabra para construir léxicos emocionales normalizados, comparando la predicción del modelo con las medias humanas mediante MAE y correlaciones de Pearson y Spearman.
- Auditoría de sesgos lingüísticos: analizar cómo varía la puntuación asignada a palabras de distintos campos semánticos, registros o variedades dialectales para detectar sesgos sistemáticos en el léxico entrenado.
- Validación de nuevos léxicos: usar el adaptador como anotador automático preliminar de listas de palabras candidatas antes de someterlas a anotación humana, gracias a un MAE de 0,387 puntos sobre 1.000 palabras de test.
- Réplica y comparación de experimentos: el checkpoint publica la historia completa de validación por época, lo que permite reproducir y contrastar variantes de entrenamiento con la misma configuración (rango 8, lr 1e-4, 729 pasos por etapa).
- Filtrado de estímulos en experimentos conductuales: preseleccionar palabras con puntuación alta o baja en la escala de ansiedad para diseños experimentales, reduciendo el coste de la preanotación humana con una correlación de Spearman de 0,689.
- Benchmark interno de modelos base: dado que la selección se hizo entre tres modelos y dos tareas, este adaptador sirve como referencia para evaluar si un modelo alternativo reproduce el mismo nivel de MAE en tareas de rating.
- No se recomienda su uso directo en chat, atención al cliente, generación de código ni aplicaciones conversacionales: el checkpoint está exportado como cabeza de decisión sobre un adaptador, con la entrada limitada a 4.096 tokens.

## Benchmarks y rendimiento

Resultados sobre la partición de test bloqueada (1.000 palabras), comparando predicción frente a la media de anotadores humanos en la escala 1-7:

| Conjunto | n | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|
| Test (bloqueado) | 1000 | 0,387 | 0,578 | 0,791 | 0,689 |
| Validación, época 1 | 778 | 0,375 | 0,563 | 0,823 | 0,700 |
| Validación, época 2 | 778 | 0,376 | 0,554 | 0,824 | 0,702 |
| Validación, época 3 (seleccionada) | 778 | 0,386 | 0,565 | 0,813 | 0,695 |

La model card aporta además métricas agregadas de validación usadas para la selección común entre seis ejecuciones (tres modelos por dos tareas): MAE 0,380 y RMSE 0,525 con Pearson 0,8485 para la época 3, frente a MAE 0,390 y RMSE 0,541 con Pearson 0,8398 para la época 2. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 9B parámetros; en precisión completa (bf16) el peso ronda los 18 GB, más el adaptador LoRA (rango 8) y la cabeza escalar, que añaden una cantidad marginal. Con cuantización de 8 bits se situaría en torno a 10 GB y con 4 bits alrededor de 6 GB, aunque el repo no publica copias cuantizadas.
- GPU recomendadas: aceleradores con 24 GB o más (A100 40/80 GB, H100, RTX 4090, L40S) para ejecución en bf16 con max_length 4096.
- GPU de consumo: el adaptador y la cabeza no son el cuello de botella; la viabilidad depende del modelo base de 9B, por lo que no cabe en tarjetas de 8-12 GB sin cuantizar.
- Despliegue: el uso documentado es mediante la librería jev (`DecisionModel.load('path/to/checkpoint')`), que espera model.json, head.pt, temperature.json y el directorio adapter/. No se documentan rutas con vLLM, TGI, llama.cpp u Ollama, y la naturaleza de cabeza de regresión descarta un servidor de chat estándar.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Open-Jev-9B-anxiety-lora-v2-NRC | 9B (base) + LoRA r=8 | 4096 | Regresión de ansiedad por palabra (1-7) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| ZefanCai/Open-Jev-9B | 9B | no disponible | Modelo base del adaptador | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B (rev. c2022362...) | 9B | no disponible | LLM generativo general | no disponible | Hugging Face |

No se dispone de resultados publicados frente a otros adaptadores de rating emocional ni a modelos de léxicos afectivos clásicos, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El artefacto es un adaptador LoRA con cabeza escalar; no puede usarse como modelo conversacional ni generar texto. Requiere el modelo base ZefanCai/Open-Jev-9B en la revisión exacta indicada.
- Uso previsto restringido a la tarea de rating 1-7; cualquier uso fuera de esa tarea no está validado.
- La época seleccionada (época 3) presenta peor MAE de validación (0,386) que las épocas 1 y 2 (0,375 y 0,376) en esta tarea concreta, por lo que la elección responde a la media entre tareas.
- La temperatura calibrada (0,9466) no se aplica en la evaluación (T = 1,0); los resultados publicados corresponden a la inferencia sin escalado.
- Riesgo de alucinación no aplica en el sentido de generación libre, pero sí el riesgo de puntuaciones fuera de la escala o inestables si se elicita texto libre en lugar de la tarea de rating.
- Sesgos conocidos: no se documenta ningún análisis de sesgo por género, origen o registro léxico del modelo.
- Idiomas soportados: no disponibles; los datos son NRC/WorryWords, presumiblemente en inglés, pero no se especifica en la model card.
- Licencia Apache 2.0 en el adaptador; la licencia del modelo base no está confirmada en la información disponible y debe verificarse antes de uso comercial.
- Repositorio sin descargas ni likes y con tamaño declarado de 0.0 GB, lo que sugiere un artefacto poco maduro o de uso interno.
- Para producción conviene fijar la revisión del modelo base y la semilla, y reproducir la evaluación con `jev_pipeline.metrics.compare_predictions`.

## Enlaces

- Hugging Face: https://huggingface.co/jaiyu/Open-Jev-9B-anxiety-lora-v2-NRC
- Modelo base: https://huggingface.co/ZefanCai/Open-Jev-9B
- Modelo subyacente referenciado: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de código o paper: no disponible en la información proporcionada.
