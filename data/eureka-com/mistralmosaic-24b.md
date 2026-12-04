# Eureka-COM/MistralMosaic-24B

## Resumen

MistralMosaic-24B es un modelo base de investigación desarrollado por Eureka-COM que sustituye el mecanismo de atención de Mistral-Small-24B-Base-2501 por las memorias de Two-stage Memory Mosaics+, una arquitectura propuesta por Zhang y Bottou en el artículo "Open-world AI: a tale of three requirements" (arXiv:2610.20782). El modelo conserva los FFN, embeddings y normalizaciones originales de Mistral, pero reemplaza la atención de las 40 capas por tres memorias: una de ventana corta (256 tokens, copia congelada de los pesos de atención de Mistral), una de documento largo y una de clúster que abarca documentos anteriores del mismo input.

Se trata de un modelo destilado del Mistral-Small-24B-Base-2501 original (el profesor) sobre 99.991.552 tokens, y no está ajustado por instrucciones. Su relevancia radica en que evalúa experimentalmente si una memoria asociativa de Mosaics puede sustituir a la atención estándar manteniendo un rendimiento cercano al profesor, con un interés particular en el manejo de contexto largo y en la reutilización de memorias entre documentos.

El modelo tiene 31.145.308.800 parámetros totales según los pesos en safetensors y se distribuye en formato bf16 (63 GB en GPU), con variantes de 8 bits (33,2 GB) y 4 bits (18,3 GB), además de una versión GGUF para llama.cpp. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención sustituida por Two-stage Memory Mosaics+ (memorias short, long y cluster) |
| Parametros totales | 31.145.308.800 (según safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la memoria corta cubre 256 tokens y la larga el documento completo salvo los últimos 64 tokens; se han evaluado documentos de hasta 16.384 tokens |
| Tipos de cuantizacion | bf16, 8 bits (bitsandbytes), 4 bits (bitsandbytes), GGUF Q4_K_M; caché de mosaico en int8 opcional |
| Idiomas soportados | Inglés y japonés (según model card); el tag de idiomas de HF incluye además árabe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

La arquitectura parte de Mistral-Small-24B-Base-2501 y reemplaza cada bloque de atención por las tres memorias de Two-stage Memory Mosaics+. La memoria corta cubre los últimos 256 tokens mediante atención de ventana y utiliza una copia congelada de los 32 cabezas de atención de Mistral; la memoria larga cubre el documento actual excepto los últimos 64 tokens y es una memoria asociativa de Mosaics entrenada; la memoria de clúster cubre documentos anteriores del mismo input y también es una memoria asociativa entrenada. Las memorias larga y de clúster usan 40 cabezas con tamaño de cabeza oficial de 128. Los FFN, embeddings y normas son los de Mistral, sin cambios.

El entrenamiento consistió en destilación desde el modelo original (profesor) sobre 99.991.552 tokens. Hay dos diferencias respecto al diseño oficial de Two-stage Memory Mosaics+: la memoria corta es una copia congelada de las 32 cabezas de Mistral en lugar de entrenarse, y su base RoPE es la de Mistral (10⁸) en vez de una escalada a la ventana, para que los pesos copiados y las posiciones coincidan. El repositorio incluye el código oficial de facebookresearch/MemoryMosaics sin modificar (commit `c2ca0e8`) y verifica su SHA-256 antes de importarlo. La versión 2 del código de carga añade un camino en PyTorch puro sin FlexAttention, soporte de padding izquierdo y generación por lotes con caché, y una caché más pequeña (0,78 MiB por token, o 0,40 MiB con `config.mosaic_cache_quant = "int8"`).

## Capacidades

- Generación de texto autoregresiva como modelo base, sin ajuste por instrucciones.
- Razonamiento y conocimiento general evaluados en MMLU y JCommonsenseQA.
- Recuperación de información a larga distancia dentro de un documento (recall de valores a 512–14.000 tokens).
- Manejo de múltiples documentos en un mismo input mediante la memoria de clúster.
- Capacidades multilingües en inglés y japonés, con evaluaciones específicas en Wikipedia en ambos idiomas.
- Soporte de tool calling: no disponible (modelo base no instruido).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades especiales: memorias asociativas de Mosaics, caché de mosaico cuantizable en int8, y una variante v3 que permite transportar una memoria entre conversaciones.

## Casos de uso

- Investigación sobre arquitecturas alternativas a la atención: el modelo permite comparar directamente el rendimiento de Memory Mosaics+ frente a la atención estándar de Mistral sobre el mismo corpus, con el profesor como referencia.
- Procesamiento de documentos largos con recuperación de datos: la memoria larga cubre el documento completo y el modelo alcanza un 97,9% de recall de valores a 512–14.000 tokens, útil para extracción de datos en informes extensos.
- Análisis de colecciones de documentos relacionados: la memoria de clúster permite que el modelo aproveche documentos anteriores del mismo input, adecuado para resúmenes de corpus o preguntas sobre varios documentos.
- Destilación y experimentación con modelos de 24B: sirve como base para estudiar técnicas de destilación y para reproducir los resultados del artículo con el código oficial incluido.
- Evaluación de cuantización: las variantes de 8 y 4 bits permiten medir el impacto de la cuantización en la pérdida y en la coincidencia top-1, con datos publicados de referencia.
- Despliegue en llama.cpp: la versión GGUF Q4_K_M (unos 19 GB) permite ejecutar el modelo en GPU de consumo o en CPU para pruebas de investigación.
- Estudio de memoria persistente entre conversaciones: la variante v3, que transporta una memoria entre conversaciones, es adecuada para experimentos sobre continuidad de contexto.

## Benchmarks y rendimiento

Resultados medidos una vez sobre datos no usados en entrenamiento. Los valores son ratios de pérdida respecto al profesor (1,00 = misma pérdida que Mistral-Small-24B-Base-2501); los corchetes son intervalos del 95% por remuestreo de documentos.

| Datos | Ratio |
|---|---|
| Clústeres reservados del corpus de entrenamiento (filas de 16.384 tokens, 64 filas) | 1,023 (1,019–1,028) |
| Documentos posteriores al primero de cada fila | 1,021 (1,017–1,025) |
| Wikipedia en japonés (2.048 tokens, 128 artículos) | 1,083 (1,078–1,089) |
| Wikipedia en inglés (2.048 tokens, 128 artículos) | 1,134 (1,123–1,147) |
| fineweb-edu en inglés (1.024 tokens, 128 documentos) | 1,062 (1,057–1,069) |
| Cosmopedia en inglés (1.024 tokens, 128 documentos) | 1,028 (1,024–1,032) |

En documentos largos únicos (Wikipedia, 16.384 tokens, 24 por idioma) la brecha con el profesor crece con la distancia al inicio:

| Posición del token predicho | Inglés | Japonés |
|---|---|---|
| 1–256 (dentro de la ventana corta) | 1,045 | 1,008 |
| 257–2.048 | 1,121 | 1,083 |
| 2.049–8.192 | 1,148 | 1,141 |
| 8.193–16.383 | 1,146 | 1,171 |

| Tarea (mismos ítems para ambos) | Mistral-Small-24B-Base | MistralMosaic-24B |
|---|---|---|
| Recall del valor de 5 dígitos de un nombre 512–14.000 tokens después (192 ítems) | 100,0% | 97,9% |
| Ídem con 2 valores distractores (192 ítems) | 100,0% | 19,3% |
| JCommonsenseQA (1.119 ítems, 3-shot) | 94,7% | 94,1% |
| MMLU (1.000 ítems, 5-shot) | 80,7% | 76,1% |
| Pérdida por token del profesor en continuaciones muestreadas (temperatura 0,7, 48 prompts) | 0,866 | 0,930 |

## Requisitos de hardware

- VRAM estimada: 63,0 GB en bf16, 33,2 GB en 8 bits y 18,3 GB en 4 bits (pesos en GPU).
- GPU recomendadas: A100 o H100 para bf16; para 8 y 4 bits, GPU con al menos 33 GB y 19 GB de VRAM respectivamente.
- GPU de consumo: la versión GGUF Q4_K_M (unos 19 GB) puede caber en GPU con 24 GB de VRAM; el modelo completo en bf16 no cabe en GPU de consumo.
- Opciones de despliegue: transformers (con el código de MemoryMosaics incluido), llama.cpp (versión GGUF, Windows/Linux, GPU o CPU) y variantes de 8 y 4 bits con bitsandbytes.
- Latencia y throughput: 1,51 tokens/s en bf16 con A100, 0,86 tokens/s en 8 bits y 1,37 tokens/s en 4 bits.
- Caché: 160 MiB por secuencia para la memoria corta; 0,78 MiB por token (0,40 MiB con caché int8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MistralMosaic-24B | 31,1B | No disponible explícito; evaluado hasta 16.384 tokens | Apache 2.0 | Hugging Face (bf16, 8-bit, 4-bit, GGUF) | Sustituye atención por Memory Mosaics+ |
| Mistral-Small-24B-Base-2501 | 24B (nominal) | No disponible en la información | Apache 2.0 | Hugging Face | Profesor del modelo; MMLU 80,7% frente a 76,1% |
| Modelos Mosaics oficiales (facebookresearch) | No disponible | No disponible | No disponible | Repositorio oficial | Diseño de referencia con memoria corta entrenada |

## Limitaciones y advertencias

- No está ajustado por instrucciones: no es adecuado para uso conversacional directo sin ajuste posterior.
- El recall con distractores cae drásticamente (19,3% frente a 100% del profesor), lo que indica fragilidad en recuperación de información cuando hay valores competidores.
- La brecha de pérdida respecto al profesor crece con la distancia al inicio del documento, especialmente en japonés (ratio 1,171 en posiciones 8.193–16.383).
- MMLU cae 4,6 puntos respecto al profesor (76,1% frente a 80,7%).
- Idiomas limitados a inglés y japonés según la model card; el tag de HF incluye árabe, pero no hay evaluación publicada en ese idioma.
- Es un modelo de investigación: los resultados se midieron una sola vez y no hay garantías de robustez en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el código de terceros (MemoryMosaics, commit `c2ca0e8`) deben verificarse por separado.
- Riesgo de alucinación inherente a un modelo base sin ajuste; no se han publicado evaluaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/Eureka-COM/MistralMosaic-24B
- Versión 8 bits: https://huggingface.co/Eureka-COM/MistralMosaic-24B-v2-8bit
- Versión 4 bits: https://huggingface.co/Eureka-COM/MistralMosaic-24B-v2-4bit
- Versión GGUF: https://huggingface.co/Eureka-COM/MistralMosaic-24B-v2-GGUF
- Versión v3 (memoria entre conversaciones): https://huggingface.co/Eureka-COM/MistralMosaic-24B-v3
- Colección: https://huggingface.co/collections/Eureka-COM/mistralmosaic-24b
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Código oficial de MemoryMosaics: https://github.com/facebookresearch/MemoryMosaics
- Artículo "Open-world AI: a tale of three requirements": arXiv:2610.20782
- Artículo arXiv:2507.03285
- Artículo arXiv:2405.06394
- README en japonés: README_ja.md (en el repositorio de Hugging Face)
