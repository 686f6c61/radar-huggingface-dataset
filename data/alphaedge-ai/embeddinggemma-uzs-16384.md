# alphaedge-ai/embeddinggemma-uzs-16384

## Resumen

`embeddinggemma-uzs-16384` es un modelo de embeddings de frases (pipeline `sentence-similarity`) derivado de `google/embeddinggemma-300m` mediante la técnica de *trimming* de vocabulario, especializado en el idioma uzbeko (código `uzs`). Lo publica el usuario `alphaedge-ai` y reduce el vocabulario original de 262.144 tokens a 16.384 tokens (una reducción del 93,75 %), lo que rebaja el tamaño del modelo de 307.581.696 a 118.838.016 parámetros (un 61,36 % menos). El repositorio ocupa 0,5 GB en formato safetensors y se carga con la librería `sentence-transformers`.

El modelo resuelve el problema de desplegar un encoder de texto multilingüe genérico en un contexto monolingüe (uzbeko) donde la mayor parte del vocabulario original es irrelevante. Al recortar el vocabulario se reduce el número de parámetros de la matriz de embeddings, lo que disminuye el peso en disco y la memoria necesaria para inferencia, manteniendo la arquitectura base `gemma3_text` del modelo original.

Es relevante ahora porque el *trimming* de vocabulario es una técnica reciente (blog de Hugging Face de 2026) que permite adaptar modelos de embeddings de gran vocabulario a idiomas de bajos recursos sin reentrenar desde cero. La minería del vocabulario se realizó sobre 20.805 textos del conjunto `lbourdois/fineweb-2-trimming`. El modelo se publica bajo licencia Gemma y es compatible con Text Embeddings Inference (TEI) y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (encoder transformer, derivado de google/embeddinggemma-300m) |
| Parametros totales | 118.838.016 (metadatos del Hub: 114.119.424) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base tiene relacion `quantized`) |
| Idiomas soportados | `uzs` (uzbeko) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de `google/embeddinggemma-300m`, un encoder transformer diseñado para generar representaciones de texto (embeddings) de frases y documentos. La modificación respecto al original es exclusivamente de vocabulario: se aplicó la técnica de *trimming* descrita en el blog de Hugging Face "Introduction to Trimming", que selecciona un subconjunto de tokens del vocabulario original (262.144) y lo reduce a 16.384 tokens, eliminando las filas correspondientes de la matriz de embeddings. Esto explica la reducción del 61,36 % en parámetros.

La selección de tokens se realizó mediante minería sobre 20.805 textos del conjunto de datos `lbourdois/fineweb-2-trimming`, orientada al idioma uzbeko. No se dispone de información sobre datos de entrenamiento adicionales, número de tokens de entrenamiento, ni sobre si hubo ajuste fino tras el recorte o si se conservaron los pesos originales de las capas no afectadas. El modelo base `embeddinggemma-300m` se asocia al paper arXiv:2509.20354 ("EmbeddingGemma: Powerful and Lightweight Text Representations"), pero la model card no detalla innovaciones técnicas adicionales del proceso de trimming más allá de la reducción de vocabulario.

## Capacidades

- Generación de embeddings de frases y documentos para tareas de similitud semántica (`sentence-similarity`).
- Soporte de codificación diferenciada de consultas y documentos mediante `encode_query` y `encode_document`.
- Cálculo de similitudes y ranking entre consultas y documentos con el método `similarity`.
- Especialización en el idioma uzbeko (`uzs`), con vocabulario optimizado para ese idioma.
- Integración con la librería `sentence-transformers`.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints, según las etiquetas del Hub.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en uzbeko: el modelo genera embeddings de consultas y documentos para recuperar pasajes relevantes mediante similitud coseno, aprovechando el vocabulario recortado específicamente para ese idioma.
- Sistemas de recuperación aumentada por generación (RAG) para corpus en uzbeko: se usaría como encoder de recuperación en una pipeline donde los documentos en uzbeko se indexan con `encode_document` y las preguntas se codifican con `encode_query`.
- Clasificación y agrupamiento de textos en uzbeko: los embeddings permiten clustering de noticias o documentos y clasificación por similitud con prototipos, sin necesidad de un modelo de gran vocabulario multilingüe.
- Deduplicación de contenido en uzbeko: comparar embeddings de documentos para detectar duplicados o casi duplicados en bases de datos de contenido en ese idioma.
- Despliegue en entornos con recursos limitados: al reducir el modelo un 61,36 % respecto al original (0,5 GB en disco), es adecuado para servir embeddings en infraestructura modesta o en el borde, con TEI o sentence-transformers.
- Sistemas de recomendación basados en contenido en uzbeko: representar ítems (artículos, vídeos, productos) como embeddings y calcular similitudes para sugerir contenido relacionado.
- Filtrado y moderación semántica: comparar textos entrantes con embeddings de referencia para detectar contenido similar a patrones conocidos en uzbeko.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 118.838.016 parámetros en safetensors (0,5 GB de repositorio), la inferencia en precisión completa requiere del orden de 0,5 GB de pesos más overhead de activaciones y tokenizador.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo es apto para GPUs consumer, aunque no se especifican modelos concretos.
- Cabe en GPU consumer: sí, por el tamaño reducido (0,5 GB de pesos), aunque no se detallan modelos concretos.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI) y endpoints compatibles (según etiquetas del Hub).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-uzs-16384 | 118.838.016 | 16.384 tokens | No disponible | Gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | 262.144 tokens | No disponible | Gemma | Hugging Face |
| Otros modelos de embeddings para uzbeko | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo es una versión recortada del original `google/embeddinggemma-300m`: reduce parámetros un 61,36 % y vocabulario un 93,75 %, a cambio de perder cobertura multilingüe fuera del uzbeko. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente al original ni frente a alternativas.

## Limitaciones y advertencias

- El vocabulario recortado a 16.384 tokens está optimizado para uzbeko; el rendimiento en otros idiomas puede degradarse significativamente respecto al modelo base.
- No se han publicado benchmarks que validen la calidad de los embeddings tras el trimming; el impacto en la precisión de recuperación es desconocido.
- Riesgo de alucinación no aplica directamente (es un modelo de embeddings, no generativo), pero la calidad de la similitud semántica depende de la cobertura del vocabulario recortado.
- Licencia Gemma: el uso está sujeto a los Gemma Terms of Use; es necesario revisar las restricciones de uso comercial y las obligaciones de atribución.
- El modelo no está afiliado ni respaldado por Google, según indica la model card.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento con textos largos.
- El repositorio tiene muy pocas descargas (9) y 0 likes, lo que indica un modelo reciente y poco validado por la comunidad.
- La model card no detalla si el proceso de trimming incluyó ajuste fino posterior; existe incertidumbre sobre la degradación de calidad frente al original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-uzs-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
