# alphaedge-ai/embeddinggemma-pms-32768

## Resumen

embeddinggemma-pms-32768 es una variante podada (trimmed) de google/embeddinggemma-300m, un modelo de embeddings de texto desarrollado originalmente por Google y adaptado por alphaedge-ai para el idioma piamontés (código ISO 639-3: pms). El modelo reduce el vocabulario original de 262.144 tokens a 32.768 tokens mediante minería de vocabulario sobre el dataset Lumberjackk/fineweb-2-trimming, lo que recorta el número de parámetros de 302.863.104 a 126.702.336 (un 58,2 % menos).

El resultado es un modelo de extracción de características (feature-extraction) y fill-mask de 126,7 millones de parámetros, con arquitectura gemma3_text, pensado para generar embeddings de frases y documentos en piamontés con un coste computacional y de almacenamiento mucho menor que el modelo base. Su interés radica en que demuestra una técnica de compresión agresiva de vocabulario para lenguas de bajos recursos, manteniendo la arquitectura del transformer original pero eliminando tokens irrelevantes para el idioma objetivo.

La ficha se basa únicamente en la información disponible en el Hub de Hugging Face y la model card del autor; no se han publicado resultados de benchmarks ni detalles de entrenamiento adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer, base google/embeddinggemma-300m) |
| Parametros totales | 126.702.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pms (piamontés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura gemma3_text del modelo base google/embeddinggemma-300m, un transformer encoder orientado a la generación de embeddings de texto. La modificación principal consiste en el podado del vocabulario: se pasa de 262.144 tokens a 32.768 tokens (una reducción del 87,5 %), seleccionados mediante minería de vocabulario sobre el dataset Lumberjackk/fineweb-2-trimming. Como consecuencia, el número de parámetros cae de 302.863.104 a 126.702.336 (58,2 % de reducción) y el tamaño del repositorio es de 0,5 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio proceso de trimming del vocabulario. El pipeline declarado en el Hub es fill-mask, aunque la model card muestra un uso típico de SentenceTransformer para generar embeddings de consultas y documentos y calcular similitudes.

## Capacidades

- Generación de embeddings de texto para consultas y documentos (encode_query / encode_document mediante SentenceTransformer).
- Extracción de características (feature-extraction) y relleno de máscaras (fill-mask) según el pipeline declarado.
- Cálculo de similitudes y ranking entre consultas y documentos.
- Soporte multilingüe limitado al piamontés (pms); no se declaran otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- No se documenta modo de razonamiento (thinking) ni etiquetas think.

## Casos de uso

- Búsqueda semántica en piamontés: el modelo genera embeddings de consultas y documentos que permiten recuperar fragmentos relevantes mediante similitud coseno, aprovechando su vocabulario especializado en el idioma.
- Sistemas de recomendación de contenido en piamontés: se pueden indexar artículos, noticias o entradas de blog y recomendar los más similares a un documento de referencia.
- Clasificación de textos por similitud: agrupar documentos piamonteses en clústeres temáticos calculando la similitud entre sus embeddings.
- Deduplicación de corpus: detectar documentos casi idénticos en colecciones de texto piamontés comparando embeddings, útil para limpieza de datasets.
- RAG ligero para lenguas de bajos recursos: integrar el modelo como retriever en un pipeline de generación aumentada por recuperación donde el corpus esté en piamontés, con un coste de almacenamiento reducido gracias a los 32.768 tokens de vocabulario.
- Despliegue en entornos con recursos limitados: al tener 126,7 millones de parámetros y un repositorio de 0,5 GB, es adecuado para servir embeddings en CPU o en GPU de gama media donde el modelo base de 302 millones resultaría más costoso.
- Análisis de similitud entre variantes dialectales: comparar embeddings de frases piamontesas para estudiar proximidad léxica o semántica en trabajos lingüísticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 126,7 millones de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 0,5 GB de pesos, y en fp16/bf16 alrededor de 0,25 GB, más el overhead de activaciones.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre debería poder ejecutarlo, incluidas RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna con 4 GB o más de VRAM, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: transformers y SentenceTransformer según la model card; el Hub declara compatibilidad con text-generation-inference y endpoints_compatible. No se documenta soporte explícito de llama.cpp, Ollama, vLLM o TGI más allá de la etiqueta de endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-pms-32768 | 126.702.336 | no disponible | pms | no disponible | Hugging Face (alphaedge-ai) |
| google/embeddinggemma-300m | 302.863.104 | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (google) |
| Otros modelos de embeddings para lenguas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de información sobre alternativas comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está especializado únicamente en piamontés (pms); su rendimiento en otros idiomas no está documentado y previsiblemente será degradado tras el podado del vocabulario.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base google/embeddinggemma-300m antes de usarlo en producción.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de la calidad de los embeddings tras el trimming del 87,5 % del vocabulario.
- El pipeline declarado es fill-mask, lo que puede no reflejar el uso principal previsto (embeddings); es necesario verificar el comportamiento real en tareas de recuperación.
- Riesgo de alucinación no aplica directamente a un modelo de embeddings, pero sí el riesgo de recuperar documentos poco relevantes si la similitud se degrada por el vocabulario reducido.
- No se documentan sesgos conocidos ni limitaciones de contexto; la longitud de contexto no está disponible.
- El modelo tiene muy pocas descargas (5) y ningún like en el momento de la consulta, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-pms-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de trimming: https://huggingface.co/datasets/Lumberjackk/fineweb-2-trimming
