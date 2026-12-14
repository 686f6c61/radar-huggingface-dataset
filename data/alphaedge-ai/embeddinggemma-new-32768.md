# alphaedge-ai/embeddinggemma-new-32768

## Resumen

`embeddinggemma-new-32768` es un modelo de embeddings de texto derivado de `google/embeddinggemma-300m` mediante la técnica de *trimming* de vocabulario, orientado a la lengua newari (newar). Lo publica el usuario `alphaedge-ai` y reduce el tamaño del modelo original en un 57,27 %, pasando de unos 307,6 millones de parámetros a unos 131,4 millones, al recortar el vocabulario de 262.144 a 32.768 tokens (una reducción del 87,50 %).

El modelo conserva la arquitectura `gemma3_text` del original y se distribuye en formato `safetensors` para su uso con `sentence-transformers` y Text Embeddings Inference. Está pensado para tareas de similitud semántica y recuperación de información (RAG, búsqueda semántica, clustering) en newari, un idioma de bajos recursos para el que los modelos de embeddings generalistas suelen tener una cobertura léxica deficiente y un coste de almacenamiento de embeddings innecesariamente alto.

Su relevancia radica en que demuestra una vía práctica para adaptar un modelo de embeddings multilingüe grande a un idioma concreto reduciendo drásticamente el vocabulario y, con ello, el tamaño de la matriz de embeddings y el coste de despliegue, manteniendo la arquitectura y el pipeline de inferencia del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer encoder, modelo de embeddings) |
| Parámetros totales | 131.420.928 (según model card); 121.168.896 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar de sentence-transformers/TEI) |
| Idiomas soportados | newari (`new`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (tamaño del repo: 0,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un modelo de embeddings de texto de la familia Gemma 3 con arquitectura `gemma3_text`. Sobre esa base se aplica *trimming* de vocabulario: se reduce el vocabulario de 262.144 a 32.768 tokens, lo que elimina la mayoría de filas de la matriz de embeddings y reduce el número de parámetros totales de 307.581.696 a 131.420.928 (57,27 % menos). La relación con el modelo base es de cuantización/recorte (`base_model_relation: quantized`).

El proceso de selección de tokens se apoya en un corpus de minería de 89.471 textos del dataset `lbourdois/fineweb-2-trimming`, orientado a identificar el vocabulario relevante para el newari. La model card no detalla el número de tokens de entrenamiento, la composición completa del dataset ni si hubo ajuste fino posterior al recorte; esos datos figuran como no disponibles. El método de trimming está documentado en el blog de Hugging Face "Introduction to Trimming" y el modelo base en el paper arXiv:2509.20354 (*EmbeddingGemma: Powerful and Lightweight Text Representations*).

## Capacidades

- Generación de embeddings de texto para similitud semántica (`pipeline: sentence-similarity`).
- Codificación separada de consultas y documentos (`encode_query` / `encode_document`) para recuperación asimétrica.
- Cálculo de similitudes y ranking de documentos para RAG y búsqueda semántica.
- Soporte multilingüe limitado al newari según los metadatos (`language: new`); no se declaran otros idiomas.
- Compatible con `sentence-transformers` y con Text Embeddings Inference (`text-embeddings-inference`, `endpoints_compatible`).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en newari: indexar documentos en newari y recuperar los más relevantes para una consulta mediante `encode_query`/`encode_document` y similitud coseno, aprovechando el vocabulario recortado específicamente para ese idioma.
- RAG sobre corpus en newari: generar embeddings de chunks de documentación o artículos y almacenarlos en una base vectorial para alimentar un LLM generador con contexto recuperado.
- Clasificación y clustering de textos en newari: agrupar noticias, reseñas o registros por similitud de embeddings sin necesidad de etiquetas.
- Deduplicación de contenidos: detectar documentos o fragmentos casi idénticos en un corpus newari comparando embeddings.
- Sistemas de recomendación de contenido: rankear artículos o recursos por similitud con el historial o la consulta del usuario.
- Despliegue en entornos con recursos limitados: al reducir el modelo un 57,27 % respecto al original, es viable servirlo en CPU o en GPUs de gama baja con menor huella de memoria y menor coste de almacenamiento de la matriz de embeddings.
- Filtrado y moderación semántica: comparar mensajes contra una lista de referencias para detectar temas o contenidos similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 131,4 millones de parámetros en fp32 el modelo ocupa aproximadamente 0,5 GB, y en fp16/bf16 alrededor de 0,26 GB, más el overhead de activaciones y del tokenizador.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (por ejemplo RTX 3060, RTX 4090) es más que suficiente, y también es viable en CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño reducido del repositorio (0,5 GB).
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), y cualquier runtime que cargue safetensors; no se mencionan GGUF, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-new-32768` | 131.420.928 (model card) / 121.168.896 (Hub) | 32.768 | newari | Gemma Terms of Use | Hugging Face |
| `google/embeddinggemma-300m` | 307.581.696 | 262.144 | multilingüe (según modelo base) | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para newari | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa es con su modelo base: el recorte reduce parámetros un 57,27 % y vocabulario un 87,50 %, a cambio de perder cobertura léxica fuera del newari. No se dispone de datos de rendimiento comparativo (benchmarks) entre ambos.

## Limitaciones y advertencias

- El vocabulario recortado a 32.768 tokens está optimizado para newari; el rendimiento en otros idiomas puede degradarse respecto al modelo base.
- No hay benchmarks publicados que validen la calidad de los embeddings tras el recorte; conviene evaluar en el caso de uso concreto antes de producción.
- Riesgo de alucinación no aplica directamente (es un modelo de embeddings, no generativo), pero sí existe riesgo de recuperaciones semánticamente pobres si el corpus contiene variantes ortográficas o préstamos fuera del vocabulario recortado.
- La licencia es Gemma Terms of Use, con restricciones de uso comercial y obligaciones de atribución; el modelo no está afiliado ni respaldado por Google.
- Los metadatos del Hub (121.168.896 parámetros) y la model card (131.420.928) no coinciden; conviene verificar el conteo real antes de dimensionar despliegues.
- El modelo tiene muy poca tracción (7 descargas, 0 likes) y fue creado en marzo de 2026; no hay evidencia de mantenimiento ni de validación comunitaria.
- No se especifica la longitud de contexto máxima; para chunks largos habrá que comprobar experimentalmente el límite efectivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-new-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv:2509.20354): https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
