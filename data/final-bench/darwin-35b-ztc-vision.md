# FINAL-Bench/Darwin-35B-ZTC-Vision

## Resumen

Darwin-35B-ZTC-Vision es un modelo de decisión visual desarrollado por FINAL-Bench. No es un modelo generativo: no produce texto libre, sino que, dada una o varias imágenes, un estado y una pregunta tipada, devuelve en un único forward pass una probabilidad calibrada para cada opción. Admite tres formatos de pregunta: binaria sí/no (tipo `noul`), elección entre varias opciones (tipo `choice`) y nivel en una escala ordenada (tipo `score`). Puede procesar hasta cuatro imágenes por petición, lo que permite tareas como comparar la calidad de dos fotografías o evaluar si una pieza presenta un defecto.

Técnicamente es un modelo de mezcla de expertos (MoE) de aproximadamente 35B parámetros totales con unos 3B activos por token, construido sobre el backbone Darwin-35B-A3B-Opus y equipado con el mecanismo de lectura de decisión ZTC (Zero-Token Classification) de la serie Darwin. Es el miembro de visión de la familia ZTC; su equivalente de texto es Darwin-27B-ZTC-v9. La arquitectura declarada es `qwen3_5_moe`, con pesos en safetensors y código personalizado incluido en el repositorio.

Su relevancia actual radica en que aborda una tarea distinta de la de los modelos multimodales generativos: la clasificación y decisión visual calibrada con soporte de múltiples imágenes y preguntas estructuradas, un patrón habitual en control de calidad industrial, verificación de contenido y evaluación perceptual. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia `qwen3_5_moe`, con lectura de decisión ZTC sobre el backbone Darwin-35B-A3B-Opus |
| Parametros totales | 34.598.622.576 (aprox. 35B) |
| Parametros activos | Aproximadamente 3B por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16); existe una variante GGUF del modelo hermano ColdWeight en la organización, no de este modelo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch), con código personalizado en `autojev/` |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de tipo transformer con aproximadamente 35B parámetros totales y unos 3B activos por token, derivada del backbone Darwin-35B-A3B-Opus. Sobre esa base se aplica la lectura de decisión ZTC, un cabezal que transforma la representación del estado y la pregunta en una distribución de probabilidad sobre las opciones definidas en la consulta, sin generar tokens de texto. La inferencia se realiza en un único forward pass por petición, con soporte de hasta cuatro imágenes.

El entrenamiento consistió en un ajuste fino de todos los pesos con la lectura de decisión sobre splits de entrenamiento públicos y datos sintéticos propios: imágenes de COCO train2017 (subconjunto con licencia) para preguntas de verificación, conteo, relaciones y espacialidad multihop derivadas de las anotaciones, más degradaciones de calidad sintéticas etiquetadas en una escala de cinco niveles; imágenes normales de VisA del split oficial de entrenamiento (CC BY 4.0) con defectos superficiales sintéticos y texturas procedurales; y splits públicos de entrenamiento de datasets de decisión de texto y gráficos, junto con los datos de decisión textuales de la serie Darwin ZTC. La model card afirma que no se utilizó texto de preguntas de S1MB para el entrenamiento. No se detalla el número de tokens ni la composición exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Decisión visual binaria (tipo `noul`): responde sí/no a preguntas como la presencia de un defecto, con probabilidad calibrada.
- Elección entre opciones (tipo `choice`): selecciona entre varias alternativas, incluidas comparaciones entre imágenes.
- Puntuación en escala ordenada (tipo `score`): asigna un nivel dentro de una escala definida, por ejemplo calidad de imagen en cinco niveles.
- Procesamiento de hasta cuatro imágenes por petición, lo que habilita comparaciones y preguntas de similitud perceptual o relaciones espaciales entre varias imágenes.
- Tareas cubiertas según los benchmarks evaluados: conteo, detección de anomalías, calidad de imagen, relaciones entre imágenes, alucinación de objetos, similitud perceptual y relaciones espaciales.
- Soporte de preguntas de texto y de gráficos (según los datos de entrenamiento declarados).
- Servidor HTTP incluido (`decide_server.py`) con endpoint `POST /v1/systemone`, imágenes como data URLs.
- Adaptador de evaluación S1MB incluido (`s1mb_adapter/ztc_http.py`).
- No genera texto libre; no se documentan tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Control de calidad industrial: el modelo responde a preguntas binarias sobre la presencia de defectos (arañazos, grietas, agujeros, manchas) en imágenes de piezas, usando el tipo `noul` con criterios explícitos. Es adecuado porque devuelve una probabilidad calibrada en lugar de texto, lo que simplifica el umbralizado en líneas de inspección.
- Comparación de calidad entre imágenes: con hasta cuatro imágenes por petición y el tipo `choice`, permite decidir cuál de dos fotografías tiene mayor calidad o qué versión de un activo es preferible.
- Detección de anomalías en superficies: entrenado con imágenes normales de VisA y defectos sintéticos, puede puntuar anomalías mediante el tipo `noul` o `score`, útil en mantenimiento predictivo y auditoría visual.
- Verificación de contenido multimodal: preguntas de tipo `choice` sobre relaciones entre imágenes o coherencia visual, aplicables a moderación y validación de pares imagen-texto.
- Evaluación perceptual y de similitud: los benchmarks de similitud perceptual con tres imágenes y de relaciones espaciales indican uso en tareas de ordenación y agrupación visual.
- Conteo y verificación de objetos: preguntas de conteo y de presencia de objetos derivadas de anotaciones de COCO, útiles en inventario visual y verificación de pedidos.
- Puntuación de calidad de imagen en pipelines de datos: el tipo `score` permite etiquetar lotes de imágenes con un nivel de calidad en una escala ordenada, por ejemplo para filtrar datasets de entrenamiento.

## Benchmarks y rendimiento

Resultados de S1MB (System One Mosaic Benchmark), visión v1, con las 20 tareas de visión requeridas completadas y cero decisiones fallidas. La tabla siguiente corresponde a los datos publicados el 2026-10-17 (16 modelos completos) con este modelo añadido, recalculada con el método Borda del leaderboard; según la model card, en los datos del 2026-10-19 (32 modelos completos) la misma recomputación lo sitúa quinto con 81.80.

| Rank (datos 2026-10-17) | Modelo | Borda | Media ajustada a baseline |
|---|---|---|---|
| 1 | Darwin-35B-ZTC-Vision | 91.00 | 73.98 |
| 2 | Jev 1.14 (Preview) | 90.00 | 74.64 |
| 3 | Perplexity Decider Flash 1.2 | 77.50 | 67.35 |
| 4 | Imajev 4B | 67.83 | 69.29 |
| 5 | Clef-Flash | 63.50 | 63.70 |

Benchmarks seleccionados (puntuación ajustada a baseline):

| Benchmark | Darwin-35B-ZTC-Vision | Jev 1.14 (Preview) |
|---|---|---|
| tallyqa-score (conteo) | 0.720 | 0.546 |
| visa-noul (detección de anomalías) | 0.603 | 0.467 |
| koniq-score (calidad de imagen) | 0.196 | 0.143 |
| cvbench-relation-choice | 0.965 | 0.944 |
| pope-noul (alucinación de objetos) | 0.793 | 0.767 |
| nights-choice (similitud perceptual, 3 imágenes) | 0.886 | 0.866 |
| vsr-noul (relaciones espaciales) | 0.775 | 0.768 |
| generalization-vision-easy-choice | 0.976 | 0.967 |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K, coherentes con la naturaleza no generativa del modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 75 GB de memoria libre en GPU para inferencia en BF16, según la model card.
- GPU recomendadas: A100 80 GB, H100 80 GB o equivalentes con al menos 75 GB libres; no cabe en GPUs de consumo como RTX 4090 (24 GB) en BF16.
- No se documentan cuantizaciones para este modelo, por lo que no se puede confirmar su viabilidad en GPUs de consumo mediante GGUF u otros formatos. Existe una variante GGUF del modelo hermano Darwin-35B-ZTC-ColdWeight, no de esta versión.
- Opciones de despliegue: código propio del repositorio (`autojev.model.DecisionModel`) y servidor HTTP incluido (`decide_server.py`, endpoint `POST /v1/systemone`). No se documenta soporte para vLLM, TGI, llama.cpp u Ollama.
- Requisitos de entorno: Python 3.12 y GPU CUDA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La comparación se limita a los modelos de decisión visual presentes en S1MB; no se dispone de datos de parámetros, contexto ni licencia de los competidores en la información proporcionada.

| Modelo | Parámetros | Contexto | Borda S1MB (2026-10-17) | Media ajustada | Licencia |
|---|---|---|---|---|---|
| Darwin-35B-ZTC-Vision | 35B (3B activos) | no disponible | 91.00 | 73.98 | Apache 2.0 |
| Jev 1.14 (Preview) | no disponible | no disponible | 90.00 | 74.64 | no disponible |
| Perplexity Decider Flash 1.2 | no disponible | no disponible | 77.50 | 67.35 | no disponible |
| Imajev 4B | 4B | no disponible | 67.83 | 69.29 | no disponible |
| Clef-Flash | no disponible | no disponible | 63.50 | 63.70 | no disponible |

En la comparación por benchmark individual frente a Jev 1.14 (Preview), Darwin-35B-ZTC-Vision supera en las ocho tareas seleccionadas, con diferencias más amplias en conteo (0.720 frente a 0.546) y detección de anomalías (0.603 frente a 0.467).

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, razonamiento en lenguaje natural ni respuestas abiertas; solo devuelve probabilidades sobre opciones predefinidas.
- No soporta las tareas opcionales Box de S1MB, según la model card.
- El rendimiento en el leaderboard depende de la fecha de los datos: primero con los datos del 2026-10-17 y quinto con los del 2026-10-19, por lo que la posición relativa puede variar con la incorporación de nuevos modelos.
- La puntuación en calidad de imagen (koniq-score) es baja en términos absolutos (0.196 ajustado), lo que sugiere menor fiabilidad en esa tarea concreta.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos específicos de alucinación; al no generar texto, el riesgo de alucinación se manifiesta como clasificaciones erróneas o sobreconfiadas, no como texto inventado.
- No se dispone de información sobre longitud de contexto, por lo que no se puede garantizar el comportamiento con secuencias largas o muchas imágenes más allá de las cuatro documentadas.
- Requiere aproximadamente 75 GB de VRAM en BF16 y no se ofrecen cuantizaciones oficiales, lo que limita el despliegue en hardware de consumo.
- El código de inferencia es personalizado (`autojev/`), lo que implica dependencia del repositorio y ausencia de integración con stacks estándar como vLLM o TGI.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datos de entrenamiento derivados (COCO, VisA) si se redistribuyen derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-Vision
- Organización FINAL-Bench: https://huggingface.co/FINAL-Bench
- Backbone Darwin-35B-A3B-Opus: https://huggingface.co/FINAL-Bench/Darwin-35B-A3B-Opus
- Modelo de texto de la serie ZTC: https://huggingface.co/FINAL-Bench/Darwin-27B-ZTC-v9
- Serie ZTC (Darwin-27B-ZTC-v5): https://huggingface.co/FINAL-Bench/Darwin-27B-ZTC-v5
- Modelo hermano ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Variante GGUF de ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight-GGUF
- Leaderboard S1MB (visión v1): https://huggingface.co/spaces/hotchpotch/S1MB-leaderboard?category=vision-v1
- PR de fusión de resultados S1MB: https://huggingface.co/datasets/hotchpotch/s1mb-result/discussions/76
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
