# alphaedge-ai/Qwen3-Embedding-lit-32768

## Resumen

Qwen3-Embedding-lit-32768 es una versión podada (*trimmed*) del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, publicada por alphaedge-ai y optimizada específicamente para el lituano mediante reducción del vocabulario. El proceso de trimming recorta el vocabulario original de 151.669 tokens a 32.768 tokens, lo que reduce el tamaño del modelo un 20,44 % (de 595.776.512 a 474.021.888 parámetros) y disminuye de forma notable su huella de memoria.

El modelo mantiene la arquitectura y el pipeline de sentence-transformers del original, orientado a similitud semántica y recuperación de información (sentence-similarity). Es relevante porque permite desplegar un encoder de embeddings en entornos con recursos limitados y para un único idioma, a cambio de perder cobertura multilingüe. La poda se realizó con 200.000 textos del dataset lbourdois/fineweb-2-trimming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de Qwen3-Embedding-0.6B) |
| Parametros totales | 474.021.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | lituano (lt) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia Qwen3-Embedding, reentrenado o ajustado tras aplicar trimming de vocabulario: se eliminaron los tokens poco frecuentes en lituano, pasando de 151.669 a 32.768 entradas en el vocabulario. El proceso de minería de tokens se realizó sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming. La reducción de vocabulario afecta a la matriz de embeddings de entrada, que es la responsable principal del descenso de parámetros (20,44 %).

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se aplicaron técnicas de RLHF/DPO. El modelo base Qwen3-Embedding-0.6B está documentado en el artículo arXiv:2506.05176.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información.
- Codificación diferenciada de consultas y documentos (`encode_query` / `encode_document`).
- Cálculo de similitudes y ranking entre consultas y pasajes.
- Soporte de integración con sentence-transformers y text-embeddings-inference.
- Compatible con endpoints de Hugging Face (endpoints_compatible).
- Capacidad multilingüe limitada: el vocabulario podado está optimizado para lituano, por lo que el rendimiento en otros idiomas puede degradarse.
- No dispone de tool calling, agentes ni modo de razonamiento (es un modelo de embeddings, no generativo).

## Casos de uso

- Búsqueda semántica en lituano: indexar documentos en lituano y recuperar los pasajes más relevantes mediante similitud de embeddings, aprovechando el vocabulario optimizado para ese idioma.
- Sistemas de preguntas y respuestas (RAG) en lituano: usar el modelo para codificar consultas y fragmentos de documentos en un pipeline de recuperación aumentada.
- Clasificación y agrupamiento de textos en lituano: generar embeddings y aplicar clustering o clasificación por similitud.
- Deduplicación de contenidos: detectar documentos o pasajes duplicados o casi duplicados en corpus lituanos.
- Recomendación de contenido: calcular similitud entre ítems textuales para sistemas de recomendación basados en contenido.
- Despliegue en entornos con recursos limitados: al ser un 20,44 % más pequeño que el original y con un vocabulario reducido, es adecuado para servidores con poca memoria o para inferencia en CPU/GPU modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 474 millones de parámetros en safetensors (repo de 0,9 GB), la inferencia en fp32 requeriría aproximadamente 1,9 GB y en fp16/bf16 alrededor de 1 GB, sin contar overhead de activaciones.
- GPU recomendadas: no disponible; por tamaño, cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, así como en A100/H100 para despliegues de mayor escala.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (TGI), endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Embedding-lit-32768 | 474.021.888 | no disponible | lituano | apache-2.0 | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B | 595.776.512 | no disponible | multilingüe | apache-2.0 | Hugging Face |
| Otros modelos de embeddings de ~0.5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el modelo base original: el podado reduce un 20,44 % los parámetros y un 78,40 % el vocabulario, a cambio de especializarse en lituano.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del lituano, ya que se eliminaron tokens poco frecuentes fuera de ese idioma.
- Posible aumento de la tasa de tokens desconocidos (UNK) o de fragmentación en textos con caracteres o idiomas no cubiertos por el vocabulario podado.
- Riesgo de alucinación no aplica directamente (es un modelo de embeddings), pero la calidad de la recuperación depende de la representación semántica.
- La licencia apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-Embedding-0.6B.
- No se han publicado benchmarks que validen el rendimiento tras el trimming; conviene evaluar en el dominio concreto antes de producción.
- Longitud de contexto no documentada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/Qwen3-Embedding-lit-32768
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Artículo Qwen3 Embedding: https://arxiv.org/abs/2506.05176
