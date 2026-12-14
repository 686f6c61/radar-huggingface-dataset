# alphaedge-ai/embeddinggemma-arb-16384

## Resumen

`embeddinggemma-arb-16384` es un modelo de embeddings de frases derivado de `google/embeddinggemma-300m` mediante la técnica de *trimming* de vocabulario, especializado en árabe (`arb`). Lo publica el usuario `alphaedge-ai` y reduce el vocabulario original de 262.144 tokens a 16.384 (un 93,75 % menos), lo que rebaja el tamaño del modelo de 307,6 M a 118,8 M de parámetros (61,36 % menos) según la model card.

El modelo conserva la arquitectura `gemma3_text` del original y se distribuye en formato `safetensors` bajo la librería `sentence-transformers`, con pipeline `sentence-similarity`. Su propósito es generar representaciones vectoriales para búsqueda semántica, recuperación de información y ranking de similitud en árabe, con una huella mucho menor que el modelo base.

Es relevante porque demuestra una vía práctica de especialización lingüística: recortar el vocabulario a los tokens realmente usados en un idioma permite reducir drásticamente el número de parámetros y el coste de despliegue sin reentrenar desde cero. El modelo está pensado para entornos con recursos limitados o para despliegues centrados exclusivamente en contenido en árabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer, derivado de google/embeddinggemma-300m) |
| Parametros totales | 118.838.016 según la model card (114.119.424 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe (`arb`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un encoder de texto de la familia Gemma 3 orientado a generación de embeddings. La modificación aplicada es el *trimming* de vocabulario: se seleccionan los 16.384 tokens más relevantes para árabe a partir de un corpus de minería de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y se recorta la matriz de embeddings y la capa de salida en consecuencia. El resultado es un modelo de 118,8 M de parámetros frente a los 307,6 M del original.

No se detalla en la información disponible si hubo un proceso de fine-tuning posterior al recorte, ni el número de tokens de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el modelo base se relaciona como `quantized` y que el método de trimming está documentado en el blog de Hugging Face referenciado.

## Capacidades

- Generación de embeddings de frases y documentos en árabe para tareas de similitud semántica.
- Soporte de `encode_query` y `encode_document`, lo que permite separar representaciones de consulta y de documento (útil en recuperación).
- Cálculo de similitud y ranking entre consultas y documentos mediante `model.similarity`.
- Integración con `sentence-transformers` y con `text-embeddings-inference` (tag `text-embeddings-inference`, `endpoints_compatible`).
- Capacidad multilingüe: limitada al árabe según el campo `language: arb`; no se declaran otros idiomas.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica en árabe: indexar documentos en árabe y recuperar los más relevantes para una consulta mediante similitud coseno, aprovechando la reducción de tamaño para desplegar en infraestructura modesta.
- RAG (retrieval-augmented generation) sobre corpus árabes: usar el modelo como recuperador en pipelines de generación aumentada, con `encode_query` para la pregunta y `encode_document` para los fragmentos.
- Clasificación y clustering de textos árabes: agrupar noticias, reseñas o tickets por similitud de embeddings sin necesidad de un modelo grande.
- Deduplicación de contenidos: detectar documentos o frases casi idénticas en un corpus árabe comparando embeddings.
- Sistemas de recomendación de contenido: rankear artículos o publicaciones en árabe según la similitud con el perfil del usuario.
- Filtrado de spam o moderación: comparar mensajes entrantes con embeddings de referencia de contenido indeseado.
- Despliegue en edge o entornos con poca memoria: al tener ~119 M de parámetros y un repo de 0,5 GB, es viable en CPU o GPU consumer para servicios de embeddings en árabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~119 M de parámetros en fp32 serían ~0,5 GB de pesos, y en fp16 ~0,25 GB, más overhead de activaciones.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, aunque no se confirma en la documentación.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño reducido, aunque no se aportan cifras oficiales.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (según tags). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-arb-16384` | 118,8 M (model card) / 114,1 M (Hub) | no disponible | árabe (`arb`) | Gemma Terms of Use | Hugging Face |
| `google/embeddinggemma-300m` | 307,6 M | no disponible | multilingüe (según modelo base) | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para árabe | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparativo directo es su base `google/embeddinggemma-300m`, del que hereda arquitectura y licencia pero con un 61,36 % menos de parámetros y vocabulario restringido al árabe. No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado a 16.384 tokens está optimizado para árabe; el rendimiento en otros idiomas o en texto mixto con caracteres latinos puede degradarse y no está documentado.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de la pérdida de calidad frente al modelo original.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser un modelo de embeddings, el riesgo se traslada a recuperaciones erróneas o sesgadas.
- Longitud de contexto no especificada: no se puede garantizar el comportamiento con documentos largos.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a dichos términos; el modelo no está afiliado ni respaldado por Google.
- El modelo tiene muy pocas descargas (7) y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria.
- La discrepancia entre el número de parámetros de la model card (118.838.016) y los metadatos del Hub (114.119.424) conviene verificarla antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-arb-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
