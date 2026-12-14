# alphaedge-ai/Qwen3-Embedding-aze-16384

## Resumen

Qwen3-Embedding-aze-16384 es un modelo de embeddings de texto (pipeline `sentence-similarity`) desarrollado por alphaedge-ai como derivado del modelo base Qwen/Qwen3-Embedding-0.6B. Se trata de una versión podada (trimmed) del modelo original, en la que se ha reducido drásticamente el vocabulario del tokenizador de 151.669 a 16.384 tokens para optimizarlo en el idioma azerbaiyano (`az`), lo que reduce el número de parámetros totales en un 23,25%.

El modelo conserva la arquitectura y el conocimiento del Qwen3-Embedding-0.6B original, pero con una huella de memoria notablemente menor (457.244.672 parámetros frente a 595.776.512 del original). Es relevante para desarrolladores que necesitan generar embeddings de alta calidad en azerbaiyano con menor consumo de recursos, por ejemplo en sistemas de búsqueda semántica, RAG o clustering de documentos en ese idioma.

La reducción del vocabulario se realizó mediante la técnica de trimming documentada por Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del azerbaiyano. El modelo se distribuye con licencia Apache 2.0 y formato safetensors, con soporte para `sentence-transformers` y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-Embedding-0.6B, podado por vocabulario) |
| Parametros totales | 457.244.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | azerbaiyano (`az`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer del Qwen3-Embedding-0.6B, un modelo de embeddings de la familia Qwen3. La modificación principal consiste en la reducción del vocabulario del tokenizador de 151.669 a 16.384 tokens (una reducción del 89,20%), lo que elimina los tokens poco frecuentes en azerbaiyano y reduce el tamaño total del modelo en un 23,25% (de 595.776.512 a 457.244.672 parámetros).

El proceso de trimming se llevó a cabo sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, seleccionando los tokens más relevantes para el azerbaiyano. No se dispone de información sobre el número de tokens de entrenamiento original del modelo base ni sobre si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es precisamente el método de trimming, que permite reducir el tamaño del modelo manteniendo un rendimiento similar al original en el idioma objetivo.

## Capacidades

- Generación de embeddings de texto para similitud semántica y búsqueda.
- Codificación separada de consultas (`encode_query`) y documentos (`encode_document`), lo que permite optimizar la representación según el rol del texto.
- Cálculo de similitudes entre embeddings para tareas de ranking y recuperación.
- Soporte para el pipeline `sentence-similarity` de `sentence-transformers`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Capacidad multilingüe limitada: optimizado para azerbaiyano, con posible degradación en otros idiomas al haberse eliminado tokens no comunes.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica en azerbaiyano: el modelo genera embeddings de consultas y documentos que permiten construir índices vectoriales para recuperar información relevante en corpus en ese idioma, con una huella de memoria reducida respecto al modelo original.
- Sistemas RAG (Retrieval-Augmented Generation): se puede integrar como componente de recuperación en pipelines RAG para documentos en azerbaiyano, gracias a su menor tamaño y a la separación entre embeddings de consulta y de documento.
- Clustering y deduplicación de documentos: los embeddings permiten agrupar textos similares en azerbaiyano para tareas de organización, deduplicación o análisis de corpus.
- Recomendación de contenido: se pueden calcular similitudes entre ítems textuales (noticias, artículos, productos) para generar recomendaciones basadas en contenido en azerbaiyano.
- Clasificación de texto por similitud: comparando el embedding de un texto con embeddings de referencia de cada clase, se puede construir un clasificador simple sin entrenamiento adicional.
- Moderación y filtrado de contenido: detección de textos similares a patrones conocidos mediante similitud coseno, útil para filtrar contenido duplicado o no deseado en azerbaiyano.
- Evaluación de calidad de traducciones: comparar embeddings de textos originales y traducidos para medir similitud semántica en flujos de traducción hacia o desde el azerbaiyano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 457.244.672 parámetros; en precisión completa (fp32) requeriría aproximadamente 1,8 GB de VRAM, en fp16/bf16 alrededor de 0,9 GB, y en cuantización de 8 bits aproximadamente 0,5 GB (estimaciones basadas en el número de parámetros, no en datos publicados).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32; GPU de consumo como RTX 3060, RTX 4060 o superiores son suficientes. Para despliegue en producción se puede usar A100, H100 o GPUs de gama media como L4 o T4.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas de consumo (RTX 3060 en adelante) e incluso en CPU para cargas ligeras.
- Opciones de despliegue: `sentence-transformers`, text-embeddings-inference (TEI), y endpoints compatibles. No se menciona soporte explícito para vLLM, llama.cpp u Ollama, aunque al ser un modelo transformer estándar podría adaptarse.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/Qwen3-Embedding-aze-16384 | 457.244.672 | 16.384 | azerbaiyano | apache-2.0 | no disponible |
| Qwen/Qwen3-Embedding-0.6B | 595.776.512 | 151.669 | multilingüe | apache-2.0 | no disponible |
| Otros modelos de embeddings para azerbaiyano | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo es un 23,25% más pequeño que su base Qwen/Qwen3-Embedding-0.6B y está especializado en azerbaiyano, mientras que el original es multilingüe. No se dispone de información sobre otros modelos comparables específicos para azerbaiyano.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información sobre sesgos específicos; al derivar de un modelo entrenado con datos web, puede heredar sesgos presentes en esos datos.
- Riesgo de alucinación: al ser un modelo de embeddings (no generativo), no produce texto y por tanto no alucina en el sentido habitual; sin embargo, la calidad de los embeddings puede degradarse en dominios muy específicos.
- Limitaciones de contexto o idioma: el modelo está optimizado únicamente para azerbaiyano; su rendimiento en otros idiomas puede ser deficiente porque se eliminaron tokens no comunes durante el trimming. La longitud de contexto no está documentada.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribución y sin restricciones copyleft.
- Caveats para producción: el modelo tiene pocas descargas (23) y ningún like, lo que indica una validación limitada por parte de la comunidad. No se han publicado benchmarks que confirmen el rendimiento en azerbaiyano. La reducción de vocabulario puede afectar a la tokenización de texto con caracteres poco frecuentes o mezclas de idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/Qwen3-Embedding-aze-16384
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Qwen3 Embedding: https://arxiv.org/abs/2506.05176
