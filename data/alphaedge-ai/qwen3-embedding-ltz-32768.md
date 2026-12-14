# alphaedge-ai/Qwen3-Embedding-ltz-32768

## Resumen

Qwen3-Embedding-ltz-32768 es una versión podada (trimmed) del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, publicada por el usuario alphaedge-ai. El modelo reduce el vocabulario original de 151.669 tokens a 32.768 tokens, lo que supone una reducción del 78,40% en el tamaño del vocabulario y del 20,44% en el número total de parámetros (de 595.776.512 a 474.021.888). El objetivo es obtener un modelo de embeddings especializado en luxemburgués con una huella de memoria notablemente menor.

La poda se realizó mediante la técnica de trimming descrita en el blog de Hugging Face, utilizando 200.000 textos del conjunto de datos lbourdois/fineweb-2-trimming para determinar qué tokens del vocabulario son relevantes para el luxemburgués. El resultado es un modelo de similitud de frases (pipeline sentence-similarity) compatible con sentence-transformers y con text-embeddings-inference, distribuido bajo licencia Apache 2.0.

Es relevante porque demuestra una vía práctica para adaptar modelos de embeddings multilingües de propósito general a idiomas de bajos recursos como el luxemburgués, reduciendo el coste de despliegue sin necesidad de reentrenar el modelo desde cero. La contrapartida es que el modelo pierde capacidad para otros idiomas cuyos tokens fueron eliminados del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-Embedding-0.6B, con vocabulario podado) |
| Parametros totales | 474.021.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estándar de sentence-transformers/TEI) |
| Idiomas soportados | lb (luxemburgués) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una versión podada del Qwen3-Embedding-0.6B, un modelo de embeddings basado en la familia Qwen3. La modificación principal consiste en la reducción del vocabulario de 151.669 a 32.768 tokens, lo que elimina los tokens poco frecuentes en luxemburgués y reduce el tamaño de la matriz de embeddings y de la capa de salida. El resto de la arquitectura y los pesos se mantienen derivados del modelo base.

El proceso de selección de tokens se realizó con 200.000 textos del dataset lbourdois/fineweb-2-trimming, que se usaron para determinar qué tokens del vocabulario original son relevantes para el luxemburgués. No se indica en la información disponible si hubo un reentrenamiento posterior de los pesos tras la poda, ni detalles sobre el dataset de entrenamiento original del modelo base (número de tokens, composición, RLHF/DPO). El modelo base Qwen3-Embedding se describe en el paper arXiv:2506.05176.

## Capacidades

- Generación de embeddings de texto para similitud de frases y recuperación de información (pipeline sentence-similarity).
- Codificación separada de consultas y documentos mediante `encode_query` y `encode_document`.
- Cálculo de similitudes y rankings entre consultas y documentos.
- Especialización en luxemburgués (código de idioma `lb`).
- Compatible con sentence-transformers y con text-embeddings-inference.
- No se dispone de información sobre soporte de tool calling, agentes, visión, audio o modo de razonamiento; al ser un modelo de embeddings, estas capacidades no aplican.

## Casos de uso

- Búsqueda semántica en luxemburgués: el modelo permite indexar documentos en luxemburgués y recuperar los más relevantes para una consulta mediante similitud de embeddings, con una huella de memoria reducida respecto al modelo base.
- Sistemas de preguntas y respuestas sobre corpus en luxemburgués: se usaría para recuperar fragmentos relevantes (RAG) antes de pasarlos a un modelo generador, aprovechando la especialización del vocabulario en este idioma.
- Clasificación y agrupamiento de textos en luxemburgués: los embeddings generados pueden alimentar algoritmos de clustering o clasificadores ligeros para organizar documentos por temática.
- Detección de duplicados y deduplicación de contenidos: la similitud entre embeddings permite identificar documentos o fragmentos casi idénticos en un corpus en luxemburgués.
- Despliegue en entornos con recursos limitados: al ser un 20,44% más pequeño que el modelo base, es adecuado para servir embeddings en infraestructura modesta o en el borde, siempre que el tráfico sea principalmente en luxemburgués.
- Integración en pipelines de text-embeddings-inference: el modelo es compatible con TEI, lo que facilita su despliegue como servicio de embeddings en producción.
- Recomendación de contenidos: se pueden calcular similitudes entre ítems (artículos, noticias) en luxemburgués para sugerir contenidos relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 474.021.888 parámetros; en precisión completa (fp32) ocuparía aproximadamente 1,9 GB, en fp16/bf16 unos 0,95 GB y en cuantización de 8 bits unos 0,47 GB (estimaciones calculadas a partir del número de parámetros, no datos publicados).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores en fp16.
- Cabe en consumer GPU: sí, por el tamaño del modelo (0,9 GB de repositorio).
- Opciones de despliegue: sentence-transformers (librería declarada), text-embeddings-inference (etiqueta `text-embeddings-inference` y `endpoints_compatible`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/Qwen3-Embedding-ltz-32768 | 474.021.888 | 32.768 | lb | apache-2.0 | Versión podada para luxemburgués |
| Qwen/Qwen3-Embedding-0.6B | 595.776.512 | 151.669 | multilingüe | apache-2.0 | Modelo base, mayor huella de memoria |
| Otros modelos de embeddings para luxemburgués | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- El modelo está especializado en luxemburgués; puede rendir peor en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- No se han publicado benchmarks que confirmen el rendimiento real tras la poda; la model card indica que "debería" comportarse de forma similar al original, pero no lo cuantifica.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero los rankings de similitud pueden ser imprecisos en dominios muy específicos.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y aviso de licencia.
- Limitaciones de contexto: no se especifica la longitud máxima de contexto en la información disponible.
- El modelo tiene pocas descargas (22) y ningún like, por lo que su validación comunitaria es limitada.
- Al ser una poda de vocabulario, la tokenización de textos en otros idiomas puede degradarse de forma significativa.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/Qwen3-Embedding-ltz-32768
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper Qwen3 Embedding: https://arxiv.org/abs/2506.05176
