# MouseWurX/Wicked-Dory2.0-4B-Nvidia-GGUF

## Resumen
Wicked-Dory2.0-4B-Nvidia-GGUF es una cuantización en formato GGUF del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario MouseWurX mediante su método propio denominado WickTrim. El modelo original es un transformer denso de 4.116.202.816 parámetros (unos 4,1 mil millones) con arquitectura looped, es decir, con bloques que repiten operaciones internas para aumentar la profundidad efectiva sin incrementar el número de parámetros. NVIDIA desarrolló el modelo base, pero esta publicación no es una release oficial y NVIDIA no la respalda.

El objetivo de esta versión es ofrecer pesos lo suficientemente pequeños como para caber en tarjetas gráficas de consumo, con cuantizaciones mixtas e imatrix generadas por WickTrim para minimizar la divergencia respecto al modelo BF16 original. Los archivos van desde 1,5 GB (IQ2_S) hasta 3,0 GB (Q5_K_M), y el autor reporta métricas de coincidencia de siguiente token con el modelo original en varios dominios. Está diseñado para inferencia con llama.cpp y modelos conversationales de texto en inglés. Su relevancia radica en hacer accesible un modelo de razonamiento y tool calling en hardware muy limitado.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con arquitectura "looped" (bloques recurrentes internos) |
| Parametros totales | 4.116.202.816 (aprox. 4,1 mil millones) |
| Parametros activos | No aplica (denso; no es MoE) |
| Longitud de contexto | No disponible (no indicada en la información proporcionada) |
| Tipos de cuantizacion | IQ2_S, IQ2_M, IQ3_XXS, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M (cuantización mixta con imatrix, método WickTrim) |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 (etiquetada como "other" con license_name openmdw-1.1) |
| Formato de pesos | GGUF (safetensors para el modelo base BF16) |

## Arquitectura y entrenamiento
El modelo base NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 es un transformer denso con arquitectura looped, una variante en la que ciertos bloques se repiten internamente para incrementar la profundidad efectiva sin aumentar el contador de parámetros. La model card de la cuantización indica que el modelo "piensa antes de responder", lo que apunta a un modo de razonamiento interno con etiquetas think. No se proporciona información detallada sobre el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas como RLHF o DPO.

La cuantización WickTrim de MouseWurX emplea precisión mixta junto con matrices de importancia (imatrix) y un procedimiento propio (WickTrim) destinado a reducir la divergencia en la distribución del siguiente token respecto al modelo BF16 original. El autor reporta la probabilidad de coincidencia del siguiente token frente al modelo de NVIDIA: por ejemplo, IQ2_S (1,5 GB) alcanza un 87,0% de coincidencia media, IQ2_M (1,6 GB) un 88,9%, IQ3_XXS (1,8 GB) un 91,6%, e IQ3_M (2,1 GB) un 93,8%. Para IQ4_XS, Q4_K_M y Q5_K_M no se reportan métricas de coincidencia. Los modelos con arquitectura densa requieren que todos los pesos, salvo las embeddings, residan en VRAM para ejecutarse a velocidad completa.

## Capacidades
- Generación de texto en inglés (pipeline text-generation, uso conversational).
- Razonamiento interno con etiquetas think antes de responder, según la model card del autor.
- Soporte de tool calling / function calling (reportado en las métricas de evaluación de WickTrim, con coincidencias de 93,6% a 96,9% en los archivos IQ).
- Capacidad de razonamiento matemático (la evaluación de WickTrim incluye una categoría "math").
- Capacidad de código (categoría "code" en la evaluación de coincidencia).
- Conocimiento en ciencia, ingeniería y medicina (categorías evaluadas: "science and engineering" y "medicine").
- Uso con llama.cpp (etiqueta "llama.cpp", librería gguf).
- Modelo denso, sin mezcla de expertos, por lo que no requiere offload de expertos a memoria RAM.
- Según la model card: "Text Only", no soporta modalidad de imagen.

## Casos de uso
- Razonamiento y resolución de problemas en máquinas de gama media: el modelo ejecuta razonamiento interno con etiquetas think y puede desplegarse en GPUs de consumo con archivos de 2,1 a 2,7 GB, ideal para probar capacidades de razonamiento sin gran presupuesto.
- Atención al cliente automatizada en inglés: al ser un modelo conversational, puede gestionar conversaciones multi-turno; el despliegue con llama.cpp permite integrarlo en entornos sin infraestructura de datacenter.
- Generación de código con tool calling: la evaluación de WickTrim reporta coincidencias de hasta 96,9% en tool calls, lo que lo hace adecuado para asistentes de código que invocan funciones en pipelines de desarrollo.
- Evaluación de matemáticas y ciencia en entornos de investigación: los archivos cuantizados mantienen altas tasas de coincidencia (por ejemplo, 95,1% en math para IQ3_M), suficiente para experimentos locales con hardware limitado.
- Prototipado de agentes en equipos de desarrollo: la combinación de razonamiento interno y tool calling permite construir prototipos de agentes multi-paso en portátiles con GPU de 4-8 GB.
- Distribución en entornos edge o sin conexión: el tamaño reducido (1,5-3,0 GB) y el formato GGUF compatibles con llama.cpp permiten ejecutar el modelo en estaciones de trabajo con poca VRAM o en máquinas sin internet.
- Fine-tuning y benchmarking de cuantizaciones: los archivos IQ y Q pueden usarse para comparar métodos de cuantización en proyectos de investigación, como demuestra la publicación de las métricas de coincidencia del autor.

## Benchmarks y rendimiento
La información proporcionada no incluye resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K), pero sí métricas de coincidencia de siguiente token frente al modelo BF16 de NVIDIA por categoría:

| Archivo | Descarga | VRAM | Media | Wikipedia | Código | Medicina | Ciencia e ingeniería | Matemáticas | Tool calls |
|---|---|---|---|---|---|---|---|---|---|
| 1.5GB-IQ2_S | 1,5 GB | 1,4 GB | 87,0% | 81,4% | 88,4% | 84,8% | 83,8% | 89,9% | 93,6% |
| 1.6GB-IQ2_M | 1,6 GB | 1,5 GB | 88,9% | 84,0% | 90,0% | 87,0% | 86,3% | 91,4% | 94,5% |
| 1.8GB-IQ3_XXS | 1,8 GB | 1,7 GB | 91,6% | 88,1% | 92,4% | 90,0% | 89,8% | 93,5% | 95,7% |
| 2.1GB-IQ3_M | 2,1 GB | 1,9 GB | 93,8% | 91,2% | 94,4% | 92,6% | 92,6% | 95,1% | 96,9% |
| 2.4GB-IQ4_XS | 2,4 GB | 2,2 GB | no disponible | — | — | — | — | — | — |
| 2.7GB-Q4_K_M | 2,7 GB | 2,5 GB | no disponible | — | — | — | — | — | — |
| 3.0GB-Q5_K_M | 3,0 GB | 2,8 GB | no disponible | — | — | — | — | — | — |

Nota del autor: en texto de Wikipedia, los archivos de Xylolabs son mejores que los de esta versión en los tamaños de 1,8, 2,1, 2,7 y 3,0 GB (con un 8%, 5%, 17% y 26% más de error, respectivamente).

## Requisitos de hardware
- VRAM estimada para inferencia: de 1,4 GB (archivo 1.5GB-IQ2_S) a 2,8 GB (archivo 3.0GB-Q5_K_M) solo para los pesos; hay que añadir espacio para el contexto de chat.
- Al ser un modelo denso (sin expertos), todos los pesos salvo las embeddings deben residir en VRAM para ejecutarse a velocidad completa.
- Cabe en GPU de consumo: es compatible con cualquier GPU moderna con 4-6 GB de VRAM (por ejemplo, GTX 1650 4 GB con cuantizaciones IQ2, RTX 3060 12 GB o RTX 4060 8 GB con Q4/Q5 sobrado).
- GPU recomendadas: no se indican modelos concretos de datacenter en la información; por tamaño, cualquier GPU profesional (A100, H100) puede ejecutarlo, aunque el modelo está orientado a hardware modesto.
- Opciones de despliegue: llama.cpp (etiqueta y librería gguf), Ollama y LM Studio deberían poder cargarlo por ser GGUF; endpoints compatibles (etiqueta endpoints_compatible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento (coincidencia con BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wicked-Dory2.0-4B-Nvidia-GGUF (MouseWurX) | 4,1 mil millones | no disponible | 87,0%-93,8% (IQ2-IQ3M); IQ4/Q4/Q5 sin datos | OpenMDW-1.1 | Hugging Face, GGUF |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (modelo base) | 4,1 mil millones | no disponible | Referencia (100%) | OpenMDW-1.1 (según la cuantización) | Hugging Face, BF16 |
| Xylolabs NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF | 4,1 mil millones | no disponible | Mejor en Wikipedia en 1,8/2,1/2,7/3,0 GB según el autor | no disponible | Hugging Face, GGUF |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada; como modelo entrenado en inglés, puede presentar sesgos típicos de corpus en ese idioma.
- Riesgo de alucinación: no se han publicado tasas de alucinación; al ser una cuantización de un modelo con razonamiento, la calidad puede degradarse en las cuantizaciones más agresivas (IQ2_S tiene un 87,0% de coincidencia media y hasta 81,4% en Wikipedia).
- La model card advierte de que la cuantización introduce diferencias en las respuestas respecto al original (mayor error en archivos pequeños).
- Limitación de idioma: solo inglés (en).
- Limitación de modalidad: text only, sin soporte de imagen.
- Restricciones de licencia: OpenMDW-1.1 (etiquetada como "other"); conviene revisar los términos del archivo LICENSE del repositorio antes de uso comercial. NVIDIA no respalda esta versión no oficial.
- Para uso en producción: el autor señala que en texto de Wikipedia los archivos de Xylolabs tienen menos error en los tamaños de 1,8, 2,1, 2,7 y 3,0 GB.
- Longitud de contexto no especificada: no se puede asumir una ventana concreta sin consultar el modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/MouseWurX/Wicked-Dory2.0-4B-Nvidia-GGUF
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Cuantización alternativa de Xylolabs: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Documentación WickTrim (paper): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Código WickTrim en GitHub: https://github.com/MouseWurX/WickTrim
- Perfil de MouseWurX en Hugging Face: https://huggingface.co/MouseWurX
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Paper Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Repositorio Lamplight: https://github.com/MouseWurX/lamplight
- Repositorio Lightsmith: https://github.com/MouseWurX/Lightsmith
- Licencia (archivo): https://huggingface.co/MouseWurX/Wicked-Dory2.0-4B-GGUF/blob/main/LICENSE
