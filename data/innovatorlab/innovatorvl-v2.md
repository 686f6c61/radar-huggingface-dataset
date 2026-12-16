# InnovatorLab/InnovatorVL-v2

## Resumen

InnovatorVL-v2 es un modelo multimodal denso de 9.409.813.744 parámetros (aproximadamente 9B) desarrollado por InnovatorLab, construido sobre Qwen3.5-9B-Base y orientado a la comprensión visual científica. Se distribuye en Hugging Face con la librería transformers, formato safetensors y pipeline image-text-to-text, con un tamaño de repositorio de 18,9 GB.

El modelo destaca por su rendimiento en benchmarks de ciencia (media de 59,71 en 8 benchmarks, +12,46 sobre el mejor baseline) y por su capacidad general (80,18 en 12 benchmarks generales), además de obtener la mejor media en la categoría espacial (61,56). Según la model card, supera a Qwen3.5-9B en 21 de los 22 benchmarks evaluados.

Su relevancia actual radica en que combina razonamiento visual, comprensión de documentos, gráficos e infografías con tareas científicas especializadas como el análisis de estructuras moleculares (MolParse 75,40) y la comprensión de reacciones químicas (OpenRxn 56,50), un nicho poco cubierto por modelos multimodales de tamaño similar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5-9B-Base (transformer multimodal denso, según la model card) |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

InnovatorVL-v2 es un modelo multimodal denso de 9B parámetros construido sobre Qwen3.5-9B-Base. La model card no detalla la arquitectura interna del encoder visual ni del proyector, pero sí describe el pipeline de entrenamiento, centrado en la gobernanza sistemática de datos: mejora recursiva automática para puntuación y filtrado de datos, optimización de mezclas basada en rangos, síntesis de datos guiada por fallos y aprendizaje por refuerzo calibrado con evidencia visual (VEC-RL, Visual Evidence-Calibrated Reinforcement Learning).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO más allá del VEC-RL mencionado. Tampoco se detallan innovaciones de inferencia como decodificación especulativa o attention linear.

## Capacidades

- Comprensión de imágenes y texto (image-text-to-text) con razonamiento visual.
- Comprensión científica especializada: parseo de estructuras moleculares (MolParse 75,40) y comprensión de reacciones químicas (OpenRxn 56,50).
- Comprensión de documentos (DocVQA 96,76), gráficos (ChartQA 89,24) e infografías (InfographicVQA 87,69).
- Razonamiento visual general (MMStar 73,15, MMBench EN dev 87,97) y en escenarios del mundo real (MME-RealWorld 71,33).
- Comprensión espacial (EmbSpatial-Bench 77,36, ERQA 45,75).
- Modo de razonamiento con etiquetas think (los benchmarks publicados se evaluaron con thinking desactivado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de documentos técnicos y científicos: el modelo obtiene 96,76 en DocVQA y 88,34 en AI2D, por lo que puede extraer información de artículos, esquemas y diagramas científicos en pipelines de revisión documental.
- Interpretación de gráficos e infografías: con 89,24 en ChartQA y 87,69 en InfographicVQA, es adecuado para extraer datos de gráficos de barras, líneas o infografías en informes financieros o periodísticos.
- Química computacional asistida: MolParse 75,40 y OpenRxn 56,50 permiten parsear estructuras moleculares y comprender reacciones a partir de imágenes, útil para digitalizar literatura química y bases de datos de reacciones.
- Asistencia en educación científica: el modelo puede responder preguntas sobre diagramas de biología, física o química (AI2D 88,34) en plataformas de aprendizaje interactivo.
- Comprensión espacial para robótica o navegación asistida: con EmbSpatial-Bench 77,36 y ERQA 45,75, puede emplearse en tareas de razonamiento sobre relaciones espaciales en imágenes.
- Análisis de escenas del mundo real: MME-RealWorld 71,33 lo hace adecuado para tareas de inspección visual en entornos reales, como verificación de inventario o monitorización.
- Evaluación de calidad de documentos escaneados: OCRBench 88,20 permite integrarlo en flujos de digitalización y verificación de documentos.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación local con thinking desactivado):

| Benchmark | InnovatorVL-v2 | Qwen3.5-9B | Qwen3.5-9B-Base |
|---|---|---|---|
| AI2D | 88,34 | 85,46 | 63,28 |
| ChartQA | 89,24 | 85,28 | 61,04 |
| InfographicVQA (val) | 87,69 | 83,34 | 76,70 |
| DocVQA (val) | 96,76 | 94,98 | 92,60 |
| MMBench (EN dev) | 87,97 | 85,48 | 86,34 |
| MME-RealWorld | 71,33 | 60,08 | 46,79 |
| MMStar | 73,15 | no disponible en el extracto | no disponible en el extracto |
| Media General (12 benchmarks) | 80,18 | no disponible | no disponible |
| Media Science (8 benchmarks) | 59,71 | no disponible | no disponible |
| Media Spatial (2 benchmarks) | 61,56 | no disponible | no disponible |
| MolParse | 75,40 | no disponible | no disponible |
| OpenRxn | 56,50 | no disponible | no disponible |
| EmbSpatial-Bench | 77,36 | no disponible | no disponible |
| ERQA | 45,75 | no disponible | no disponible |
| OCRBench | 88,20 | no disponible | no disponible |
| V*Bench | 90,58 | no disponible | no disponible |

La model card indica que el modelo queda primero en 18 de los 22 benchmarks entre los modelos comparados y supera a Qwen3.5-9B en 21 de 22 (única excepción: SimpleVQA). Los márgenes sobre el mejor baseline son +3,32 en General, +12,46 en Science y +1,17 en Spatial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,41B parámetros, en FP16 se requieren aproximadamente 19 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: no disponible; en FP16 no cabe en GPUs de 16 GB o menos sin cuantización.
- Opciones de despliegue: la model card indica transformers como librería y endpoint compatible; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| InnovatorVL-v2 | 9,41B | no disponible | other | Hugging Face (InnovatorLab) |
| Qwen3.5-9B | ~9B | no disponible | no disponible | no disponible en la información |
| Qwen3-VL-8B | ~8B | no disponible | no disponible | no disponible en la información |
| InternVL3.5-8B | ~8B | no disponible | no disponible | no disponible en la información |
| Gemma4-12B-IT | ~12B | no disponible | no disponible | no disponible en la información |
| Step3-VL-10B | ~10B | no disponible | no disponible | no disponible en la información |

En rendimiento, InnovatorVL-v2 supera a todos los comparados en las medias de General, Science y Spatial según la model card, con especial ventaja en Science (+12,46 sobre el mejor baseline). No se dispone de datos de contexto, licencia ni disponibilidad de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other": las condiciones exactas de uso comercial no están especificadas en la información disponible; es necesario consultar el archivo de licencia del repositorio antes de usarlo en producción.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe.
- Longitud de contexto no disponible: limita la planificación de aplicaciones con documentos extensos.
- Los benchmarks se evaluaron con thinking desactivado; el rendimiento con el modo de razonamiento activado no está documentado.
- Riesgo de alucinación: no se han publicado análisis específicos de tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles.
- El modelo está orientado a comprensión visual científica; su rendimiento en tareas puramente textuales no está documentado.
- La única excepción donde no supera a Qwen3.5-9B es SimpleVQA, lo que sugiere posibles limitaciones en tareas de VQA simple.
- Repositorio con pocas descargas (88) y likes (4): ecosistema de validación por la comunidad limitado.

## Enlaces

- Hugging Face: https://huggingface.co/InnovatorLab/InnovatorVL-v2
- Paper arXiv: https://arxiv.org/abs/2612.21257
- HF Paper: https://huggingface.co/papers/2612.21257
- Homepage: https://turturturturtur.github.io/innovatorVLv2/
- Eval Harness (GitHub): https://github.com/turturturturtur/InnovatorVL-v2-eval-harness
