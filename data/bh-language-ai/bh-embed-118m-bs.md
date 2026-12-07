# BH-Language-AI/bh-embed-118m-bs

## Resumen

bh-embed-118m-bs es un modelo de embeddings de frases desarrollado por BH-Language-AI, especializado en recuperación de información (retrieval) y similitud semántica para bosnio, croata y serbio. Se trata de un encoder BERT de 117,6 millones de parámetros con salida de 384 dimensiones, obtenido mediante destilación relacional a partir de BAAI/bge-m3 sobre un corpus bosnio, partiendo como base de intfloat/multilingual-e5-small. El modelo resuelve la necesidad de un encoder compacto y ligero para el espacio lingüístico bosnio-croata-serbio (BCS), donde los modelos multilingües genéricos no siempre ofrecen un equilibrio óptimo entre tamaño y calidad en tareas de recuperación.

La relevancia del modelo reside en su transparencia metodológica: el autor publica explícitamente que el modelo queda igualado con su base, no superior, e incluye los resultados negativos de las variantes de entrenamiento que no funcionaron. Con 384 dimensiones y 118M de parámetros, es adecuado para despliegues con restricciones de memoria y latencia, y es compatible con text-embeddings-inference y endpoints de Hugging Face.

El modelo se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones significativas, y está pensado como componente de sistemas de búsqueda semántica, RAG y clustering de documentos en lenguas BCS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), basado en intfloat/multilingual-e5-small |
| Parametros totales | 117.653.760 (117,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bosnio (bs), croata (hr), serbio (sr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 384 |
| Pooling | mean pooling con máscara de atención |
| Prefijos requeridos | `query: ` y `passage: ` (convención e5) |
| Libreria | transformers |
| Compatibilidad | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT con 117,6M de parámetros y dimensión de salida de 384, heredado de la arquitectura de intfloat/multilingual-e5-small. La innovación técnica principal es el método de entrenamiento: destilación relacional desde BAAI/bge-m3 (568M parámetros, 1024 dimensiones) sobre un corpus bosnio, sin emplear la pérdida InfoNCE estándar de contrastive learning. El autor documenta que las variantes con InfoNCE (sobre 511k pares, learning rate 3e-5, 14k pasos) degradaron el modelo hasta −11,2 puntos de nDCG@10 respecto a la base, y que solo la destilación relacional pura preservó y ligeramente mejoró el rendimiento en R@10.

El entrenamiento emplea la convención de prefijos de e5 (`query: ` para consultas y `passage: ` para documentos), que forma parte del proceso y cuya omisión degrada la calidad. El pooling es mean pooling ponderado por la máscara de atención, seguido de normalización L2. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición detallada del corpus bosnio más allá de la referencia al "corpus bosnio" y a la variedad ijekavica.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información.
- Búsqueda semántica densa (dense retrieval) en bosnio, croata y serbio.
- Similitud de frases (sentence-similarity) mediante producto escalar de embeddings normalizados.
- Extracción de características (feature-extraction) para pipelines de NLP.
- Soporte de prefijos query/passage para distinguir consultas de documentos.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un encoder, no un modelo generativo).
- No soporta visión, audio ni modo thinking.

## Casos de uso

- Búsqueda semántica en portales de noticias BCS: indexar artículos como pasajes con prefijo `passage: ` y consultar con `query: `; el modelo devuelve vectores de 384 dimensiones adecuados para índices vectoriales ligeros.
- RAG (retrieval-augmented generation) sobre documentación en bosnio: usar el encoder como recuperador en pipelines que alimentan a un LLM generativo, con la ventaja de su bajo coste computacional (118M parámetros).
- Deduplicación y clustering de documentos: agrupar artículos o registros similares calculando similitud coseno entre embeddings de 384 dimensiones.
- Moderación y clasificación de contenido: usar los embeddings como características de entrada para clasificadores downstream en lenguas BCS.
- Búsqueda en bases de conocimiento internas: desplegar el modelo con text-embeddings-inference para un servicio de embeddings de baja latencia en entornos con recursos limitados.
- Filtrado de candidatos en sistemas de recomendación: comparar perfiles o descripciones de ítems mediante similitud semántica en bosnio/croata/serbio.
- Evaluación de similitud textual en investigación lingüística BCS: medir proximidad semántica entre pares de frases para estudios de variación dialectal (con la cautela de que la ekavica no es el objetivo del entrenamiento).

## Benchmarks y rendimiento

Resultados en BosnianBench-Retrieval (350 consultas, 20.000 candidatos), según la model card:

| Sistema | Dim | Tamaño | R@10 | nDCG@10 | MRR@10 |
|---|---|---|---|---|---|
| BM25 (sin modelo) | — | — | 91,14 | 85,88 | 84,42 |
| intfloat/multilingual-e5-small (base) | 384 | 118M | 92,86 | 87,51 | 85,96 |
| bh-embed-118m-bs (este modelo) | 384 | 118M | 93,43 | 87,41 | 85,65 |
| BAAI/bge-m3 (profesor) | 1024 | 568M | 95,71 | 91,15 | 89,77 |

El intervalo de confianza al 95 % para R@10 es 90,57–95,71 (bootstrap 1.000), por lo que la diferencia de +0,57 en R@10 respecto a la base queda dentro del intervalo y no es estadísticamente significativa. En nDCG@10 y MRR@10 el modelo es ligeramente inferior a su base.

Variantes de entrenamiento probadas y descartadas (nDCG@10):

| Variante | nDCG@10 | Resultado |
|---|---|---|
| InfoNCE en 511k pares, lr 3e-5, 14k pasos | 76,27 | degradó el modelo (−11,2 respecto a la base) |
| InfoNCE + destilación (λ 0,5) | 77,93 | mejor, pero por debajo de la base |
| lr 1e-5, 3k pasos, prefijos e5 | 77,79 | igual |
| lr 1e-5 + consultas tipo título en el mix | 77,79 | idéntico (error de script: mismo mix) |
| λ 1,0 | 76,47 | peor |
| Solo destilación relacional, sin InfoNCE | 87,41 | este modelo |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB (117,6M parámetros × 4 bytes); en fp16 alrededor de 0,24 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 e incluso en CPU para cargas moderadas.
- Cabe en GPU consumer: sí, en todas las GPU modernas, incluidas las integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints de Hugging Face. No se confirma soporte de llama.cpp u Ollama (orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 118M con contexto de 256 tokens, el throughput por lotes es alto en GPU consumer.
- Tamaño del repositorio: 0,5 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Dimensiones | Contexto | R@10 (BosnianBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| bh-embed-118m-bs | 117,6M | 384 | 256 | 93,43 | MIT | Hugging Face |
| intfloat/multilingual-e5-small (base) | 118M | 384 | 512 (entrenamiento típico) | 92,86 | MIT | Hugging Face |
| BAAI/bge-m3 | 568M | 1024 | 8192 | 95,71 | MIT | Hugging Face |

El modelo se posiciona como una alternativa compacta a multilingual-e5-small con un ajuste específico al bosnio, sin superar a bge-m3 en calidad pero con una huella de memoria y latencia muy inferior. La comparación con bge-m3 es especialmente relevante porque este último es el profesor de la destilación y mantiene una ventaja de 2,28 puntos en R@10 con 4,8 veces más parámetros.

## Limitaciones y advertencias

- No es superior a bge-m3 ni a su base en nDCG@10 y MRR@10; la mejora en R@10 (+0,57) queda dentro del intervalo de confianza y no es concluyente.
- Entrenado sobre bosnio (ijekavica); el croata y el serbio provienen del preentrenamiento de la base. La variante ekavica no es objetivo del modelo.
- Contexto limitado a 256 tokens con mean pooling: los documentos más largos se truncan, lo que puede perder información relevante.
- La evaluación es del tipo "título → artículo", un task léxicamente fácil; el comportamiento en consultas semánticamente más difíciles no está medido.
- Riesgo de alucinación no aplica directamente (es un encoder, no genera texto), pero los embeddings pueden reflejar sesgos del corpus bosnio de entrenamiento y de la base multilingüe.
- Requiere el uso de los prefijos `query: ` y `passage: `; sin ellos la calidad decae.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución.
- Para producción, validar el rendimiento en el dominio concreto antes de desplegar, dado que la única evaluación publicada es sobre un benchmark de recuperación de noticias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-embed-118m-bs
- Dataset de benchmark: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo profesor: https://huggingface.co/BAAI/bge-m3
