# FINAL-Bench/Darwin-35B-ZTC-Vision

## Resumen

Darwin-35B-ZTC-Vision es un modelo de decisión visual desarrollado por FINAL-Bench. A diferencia de un modelo generativo al uso, no produce texto: recibe una o varias imágenes, un estado y una pregunta tipada, y devuelve en un único forward pass una probabilidad calibrada para cada opción de respuesta. Admite tres formatos de pregunta: binaria sí/no (`noul`), elección entre varias opciones (`choice`) y puntuación en una escala ordenada (`score`). Puede procesar hasta cuatro imágenes por petición, lo que habilita tareas como comparar la calidad de dos fotografías o detectar defectos en una pieza.

Técnicamente es un modelo de mezcla de expertos (MoE) de aproximadamente 35B parámetros totales con unos 3B activos por token, construido sobre el backbone Darwin-35B-A3B-Opus al que se le añade la cabeza de decisión ZTC (Zero-Token Classification) de la familia Darwin. Es el miembro de visión de la serie ZTC; el miembro de texto es Darwin-27B-ZTC-v9. Emplea la arquitectura `qwen3_5_moe` según los tags del repositorio y se distribuye con pesos en safetensors y código propio en el directorio `autojev/`.

Su relevancia radica en el enfoque: en lugar de generar respuestas abiertas, ofrece clasificación multimodal calibrada y determinista en una sola pasada, lo que encaja en pipelines de control de calidad, verificación y evaluación automática. En la primera versión del benchmark S1MB vision-v1 alcanzó el primer puesto con una puntuación Borda de 91,00 sobre los resultados publicados el 17 de octubre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre backbone Darwin-35B-A3B-Opus, tag `qwen3_5_moe`, con cabeza de decisión ZTC |
| Parámetros totales | 34.598.622.576 (≈34,6B) |
| Parámetros activos | ≈3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16; existe una build POCKET en GGUF de un modelo hermano, no de este) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 69,2 GB), código propio `autojev/` |
| Pipeline | image-classification |
| Imágenes por petición | hasta 4 |
| Tipos de decisión | `noul` (sí/no), `choice` (opción múltiple), `score` (escala ordenada) |

## Arquitectura y entrenamiento

El modelo parte de Darwin-35B-A3B-Opus, un transformer MoE de unos 35B parámetros totales con aproximadamente 3B activos por token, y le incorpora la lectura de decisión ZTC. En lugar de una cabeza generativa, el modelo produce distribuciones de probabilidad calibradas sobre un conjunto finito de opciones definidas en la pregunta. La inferencia se realiza en un único forward pass, sin decodificación autoregresiva, lo que reduce la latencia y hace la salida determinista. El repositorio incluye el código de carga y predicción en el paquete `autojev` y un servidor `decide_server.py` que expone `POST /v1/systemone` con imágenes en data URLs.

El entrenamiento consistió en un fine-tuning de pesos completos con la cabeza de decisión sobre splits públicos de entrenamiento y datos sintéticos propios. Se usaron imágenes de COCO train2017 (subconjunto con licencia) para tareas de verificación, conteo, relaciones y preguntas espaciales multihop derivadas de las anotaciones, además de degradaciones de calidad sintéticas puntuadas en una escala de cinco niveles. También se emplearon imágenes normales de VisA del split oficial de entrenamiento (CC BY 4.0) con defectos superficiales sintéticos y texturas procedurales, junto con splits públicos de datasets de decisión de texto y gráficos y los datos de decisión de texto de la serie Darwin ZTC. Según el autor, no se utilizó texto de preguntas de S1MB durante el entrenamiento.

## Capacidades

- Clasificación binaria calibrada (`noul`): determinar si una imagen muestra un defecto, si un objeto está presente o si se cumple una condición.
- Elección entre opciones (`choice`): seleccionar la mejor opción entre varias, incluidas comparaciones entre imágenes.
- Puntuación en escala ordenada (`score`): asignar un nivel en una escala definida, por ejemplo calidad de imagen en cinco niveles.
- Procesamiento de hasta cuatro imágenes por petición, lo que permite comparaciones y preguntas de similitud perceptual.
- Conteo de objetos y verificación de atributos a partir de anotaciones.
- Detección de anomalías y defectos superficiales (scratch, crack, hole, stain).
- Estimación de calidad de imagen (benchmark koniq-score).
- Razonamiento sobre relaciones espaciales y preguntas multihop espaciales.
- Detección de alucinación de objetos (benchmark pope-noul).
- Decisiones sobre texto y gráficos (datos de decisión de texto de la serie ZTC).
- No genera texto libre; no soporta tool calling ni razonamiento multi-step generativo.

## Casos de uso

- Control de calidad industrial: el modelo recibe la foto de una pieza y una pregunta `noul` sobre la presencia de defectos (arañazo, grieta, agujero o mancha), devolviendo una probabilidad calibrada que puede umbralizarse en una línea de inspección automatizada. Encaja por su salida determinista y su entrenamiento específico con defectos sintéticos sobre VisA.
- Triaje de calidad de imagen en pipelines de datos: con la pregunta `score` sobre una escala de cinco niveles, se puede filtrar o priorizar imágenes de un dataset según su calidad estimada, útil antes de entrenar otros modelos.
- Comparación de imágenes en sistemas de recomendación o selección: con `choice` sobre dos o más imágenes, el modelo responde qué foto tiene mayor calidad o cuál se parece más a una referencia, gracias al soporte de hasta cuatro imágenes por petición.
- Verificación automática en evaluación de modelos generativos: usar el modelo como juez visual para comprobar si una imagen generada cumple una condición (presencia de objeto, relación espacial) mediante preguntas `noul` y `choice`.
- Moderación y detección de contenido anómalo: preguntas binarias calibradas sobre imágenes para marcar casos dudosos, integrables en un servidor HTTP mediante `POST /v1/systemone`.
- Análisis de gráficos y documentos visuales: los datos de entrenamiento incluyen decisiones sobre gráficos, lo que permite responder preguntas tipadas sobre charts en pipelines de extracción y validación.
- Conteo y auditoría de inventario visual: preguntas de conteo derivadas de COCO permiten estimar el número de objetos en una escena para tareas de verificación.

## Benchmarks y rendimiento

Resultados en S1MB (System One Mosaic Benchmark), vision-v1. Las 20 tareas de visión requeridas completadas, cero decisiones fallidas. Ranking sobre los resultados publicados el 17 de octubre de 2026 (16 modelos completos más este modelo, recalculado con el método Borda del leaderboard):

| Puesto | Modelo | Borda | Media ajustada por baseline |
|---|---|---|---|
| 1 | Darwin-35B-ZTC-Vision | 91,00 | 73,98 |
| 2 | Jev 1.14 (Preview) | 90,00 | 74,64 |
| 3 | Perplexity Decider Flash 1.2 | 77,50 | 67,35 |
| 4 | Imajev 4B | 67,83 | 69,29 |
| 5 | Clef-Flash | 63,50 | 63,70 |

Sobre los resultados publicados el 19 de octubre de 2026 (32 modelos completos), el mismo recálculo lo sitúa en quinto puesto con 81,80. El leaderboard en vivo es la referencia autoritativa.

Benchmarks seleccionados (puntuación ajustada por baseline):

| Benchmark | Darwin-35B-ZTC-Vision | Jev 1.14 (Preview) |
|---|---|---|
| tallyqa-score (conteo) | 0,720 | 0,546 |
| visa-noul (detección de anomalías) | 0,603 | 0,467 |
| koniq-score (calidad de imagen) | 0,196 | 0,143 |
| cvbench-relation-choice | 0,965 | 0,944 |
| pope-noul (alucinación de objetos) | 0,793 | 0,767 |
| nights-choice (similitud perceptual, 3 imágenes) | 0,886 | 0,866 |
| vsr-noul (relaciones espaciales) | 0,775 | 0,768 |
| generalization-vision-easy-choice | 0,976 | 0,967 |

## Requisitos de hardware

- VRAM estimada: unos 75 GB de memoria libre en GPU para los pesos en BF16, según la model card.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU que sumen al menos 75 GB.
- No cabe en GPU de consumo (RTX 4090 con 24 GB, RTX 3090 con 24 GB) en BF16; no se documentan cuantizaciones para este modelo.
- Despliegue: el repositorio incluye código propio (`autojev/`) y un servidor `decide_server.py` con endpoint `POST /v1/systemone`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Requisitos de software: Python 3.12 y GPU CUDA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Borda S1MB vision-v1 (17-10-2026) | Licencia |
|---|---|---|---|---|
| Darwin-35B-ZTC-Vision | ≈34,6B (≈3B activos) | no disponible | 91,00 | Apache 2.0 |
| Jev 1.14 (Preview) | no disponible | no disponible | 90,00 | no disponible |
| Perplexity Decider Flash 1.2 | no disponible | no disponible | 77,50 | no disponible |
| Imajev 4B | ≈4B | no disponible | 67,83 | no disponible |
| Clef-Flash | no disponible | no disponible | 63,50 | no disponible |

Los modelos comparables pertenecen a la misma categoría de modelos de decisión visual evaluados en S1MB. No se dispone de datos de parámetros, contexto ni licencia para la mayoría de ellos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-step; solo emite probabilidades sobre opciones predefinidas.
- Las tareas opcionales Box de S1MB no están soportadas.
- El contexto máximo y los idiomas soportados no están documentados; el uso con texto en idiomas distintos del inglés no está garantizado.
- Riesgo de alucinación reducido por diseño (salida cerrada sobre opciones), pero las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento; la puntuación en koniq-score (0,196) sugiere margen de mejora en calidad de imagen.
- El entrenamiento usó datos sintéticos (defectos, degradaciones), lo que puede introducir sesgos hacia esos patrones y limitar la generalización a defectos reales no representados.
- El puesto en el leaderboard cayó del primero al quinto al incorporarse más modelos; el rendimiento relativo debe revisarse contra el leaderboard en vivo.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni cláusulas adicionales; conviene revisar el repositorio antes de producción.
- Requiere unos 75 GB de VRAM en BF16, lo que excluye el despliegue en GPU de consumo sin cuantización, y no se documentan cuantizaciones para este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-Vision
- Organización FINAL-Bench: https://huggingface.co/FINAL-Bench
- Backbone Darwin-35B-A3B-Opus: https://huggingface.co/FINAL-Bench/Darwin-35B-A3B-Opus
- Modelo de texto de la serie, Darwin-27B-ZTC-v9: https://huggingface.co/FINAL-Bench/Darwin-27B-ZTC-v9
- Serie Darwin-27B-ZTC-v5: https://huggingface.co/FINAL-Bench/Darwin-27B-ZTC-v5
- Variante Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Build POCKET (GGUF) de ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Leaderboard S1MB vision-v1: https://huggingface.co/spaces/hotchpotch/S1MB-leaderboard?category=vision-v1
- Discusión de resultados S1MB (PR #76): https://huggingface.co/datasets/hotchpotch/s1mb-result/discussions/76
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
