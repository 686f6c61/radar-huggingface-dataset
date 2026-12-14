# alphaedge-ai/embeddinggemma-asm-16384

## Resumen

`embeddinggemma-asm-16384` es un modelo de embeddings de frases derivado de `google/embeddinggemma-300m` mediante la técnica de trimming de vocabulario, especializado en el idioma asamés (código `as`). Lo publica el usuario `alphaedge-ai` en Hugging Face y reduce el vocabulario original de 262.144 tokens a 16.384 tokens (un 93,75% menos), lo que rebaja el tamaño del modelo de 307.581.696 a 118.838.016 parámetros (un 61,36% menos).

El modelo conserva la arquitectura `gemma3_text` del original y se distribuye en formato safetensors para su uso con `sentence-transformers`, con pipeline `sentence-similarity`. Está pensado para tareas de búsqueda semántica, recuperación de información y ranking de documentos en asamés, y es relevante porque permite desplegar un encoder de calidad en un idioma de bajos recursos con una huella de memoria mucho menor que el modelo base.

El proceso de trimming se apoya en 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para seleccionar qué tokens del vocabulario conservar. El modelo mantiene la licencia Gemma del original y no está afiliado ni respaldado por Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer encoder para embeddings) |
| Parametros totales | 118.838.016 (según model card); 114.119.424 según metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | asamés (`as`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (original: 262.144) |
| Dimension de embedding | no disponible |
| Tamano del repositorio | 0,5 GB |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un encoder de texto basado en la arquitectura `gemma3_text` diseñado para generar representaciones vectoriales de frases y documentos. Sobre ese modelo base se aplica la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario de 262.144 a 16.384 tokens y se recortan las filas correspondientes de la matriz de embeddings de entrada, lo que elimina el 61,36% de los parámetros.

La selección de tokens se realizó mediante mining sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientado al idioma asamés. No se dispone de información sobre si hubo un reentrenamiento posterior, ajuste fino, RLHF o DPO tras el recorte. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal, que no aplican a un modelo encoder de embeddings.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica.
- Recuperación de información y ranking de documentos mediante `encode_query` y `encode_document`.
- Búsqueda semántica en asamés.
- Integración con `sentence-transformers` y con Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- Soporte de la API de similitud del modelo (`model.similarity`).
- Capacidad multilingüe limitada al asamés (`as`); no se declaran otros idiomas.
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento, al ser un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en asamés: indexar un corpus de documentos en asamés con `encode_document` y recuperar los más relevantes ante una consulta con `encode_query`, aprovechando la reducción de tamaño para desplegar el índice en infraestructura modesta.
- Sistemas de preguntas y respuestas sobre documentos (RAG) en asamés: usar los embeddings como recuperador en un pipeline RAG donde el generador sea otro modelo; el encoder reducido ocupa menos memoria y acelera la fase de recuperación.
- Deduplicación y clustering de textos en asamés: calcular similitudes entre documentos para agrupar noticias o detectar contenido duplicado en corpus de baja recursos.
- Moderación y clasificación por similitud: comparar mensajes de usuarios con prototipos de referencia para clasificar contenido en asamés.
- Recomendación de contenido: generar embeddings de artículos o publicaciones en asamés y recomendar los más similares a los que ha consumido un usuario.
- Evaluación de calidad de traducción: medir la similitud semántica entre una traducción al asamés y su referencia para construir métricas automáticas.
- Despliegue en entornos con recursos limitados: al tener 0,5 GB de repositorio y ~114-119 M de parámetros, puede ejecutarse en CPU o en GPU consumer para servicios de búsqueda de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~114-119 M de parámetros en fp32 se sitúa en torno a 0,5 GB de pesos, y en fp16/bf16 alrededor de 0,25 GB, más el overhead de activaciones y del tokenizador.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente, así como GPUs de datacenter (A100, H100) para despliegues a gran escala.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre, y también en CPU.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TGI, según los tags `text-embeddings-inference` y `endpoints_compatible`), y endpoints compatibles de Hugging Face. No se mencionan GGUF, llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-asm-16384 | 118.838.016 (model card) / 114.119.424 (Hub) | 16.384 | no disponible | asamés | Gemma Terms of Use | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | no disponible | multilingüe (no detallado) | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para asamés | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente a su modelo base: el trimmed reduce parámetros un 61,36% y vocabulario un 93,75%, a cambio de perder cobertura multilingüe y centrarse en asamés. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo está especializado únicamente en asamés (`as`); su rendimiento en otros idiomas no está garantizado y probablemente sea degradado tras el recorte de vocabulario.
- El trimming puede degradar la calidad de los embeddings frente al modelo original; no se han publicado métricas que cuantifiquen esa pérdida.
- Riesgo de alucinación no aplica directamente al ser un encoder, pero la similitud semántica puede producir falsos positivos en recuperación si el corpus es ruidoso.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de usar en producción.
- El modelo no está afiliado ni respaldado por Google.
- No se especifica la longitud máxima de contexto ni la dimensión de los embeddings, lo que dificulta planificar el almacenamiento del índice vectorial.
- El repositorio tiene pocas descargas (19) y 0 likes, por lo que no hay validación comunitaria extensa.
- La discrepancia entre el número de parámetros de la model card (118.838.016) y los metadatos del Hub (114.119.424) debe tenerse en cuenta al planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-asm-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv:2509.20354): https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
