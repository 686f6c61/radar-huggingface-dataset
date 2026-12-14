# alphaedge-ai/embeddinggemma-arg-16384

## Resumen

`embeddinggemma-arg-16384` es un modelo de embeddings de texto derivado de `google/embeddinggemma-300m`, publicado por `alphaedge-ai` y optimizado para el idioma aragonés (código ISO `an`). Se ha obtenido mediante la técnica de *trimming* de vocabulario, reduciendo el vocabulario original de 262.144 tokens a 16.384 tokens (un 93,75 % menos) y el número de parámetros de 307.581.696 a 118.838.016 (un 61,36 % menos). El resultado es un modelo de 114,1 millones de parámetros de pesos completos según los metadatos del Hub, con un tamaño de repositorio de 0,5 GB.

El modelo resuelve el problema de eficiencia en la generación de representaciones vectoriales para una lengua de bajos recursos como el aragonés: al recortar el vocabulario a los tokens realmente relevantes para ese idioma, se reduce drásticamente el tamaño de la matriz de embeddings y el coste computacional, manteniendo la arquitectura base de Gemma 3 text. Es relevante para desarrolladores que necesitan sistemas de búsqueda semántica, recuperación aumentada (RAG) o clustering de documentos en aragonés con un modelo ligero desplegable en hardware modesto.

La tarea principal es `sentence-similarity` (similitud entre frases), con soporte para `text-embeddings-inference` y endpoints compatibles. La licencia es Gemma Terms of Use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text), derivado de google/embeddinggemma-300m |
| Parametros totales | 118.838.016 (según model card); 114.119.424 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base es cuantizado según la relación `base_model:quantized`) |
| Idiomas soportados | aragonés (`an`) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (original: 262.144; reducción del 93,75 %) |
| Librería | sentence-transformers |
| Tamaño del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un modelo de embeddings de texto basado en la arquitectura `gemma3_text`. La modificación principal consiste en la técnica de *trimming* de vocabulario: se minaron 21.977 textos del conjunto de datos `lbourdois/fineweb-2-trimming` para identificar los tokens más relevantes para el aragonés, y se recortó el vocabulario de 262.144 a 16.384 tokens. Esto reduce la matriz de embeddings y, con ello, el total de parámetros en un 61,36 %, sin cambiar la arquitectura del transformer subyacente.

No se dispone de información detallada sobre el proceso de entrenamiento posterior al trimming (número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO o fine-tuning específico) en la información proporcionada. El modelo base EmbeddingGemma se describe en el paper arXiv:2509.20354, pero los detalles de entrenamiento del modelo recortado no están disponibles.

## Capacidades

- Generación de embeddings de texto para similitud entre frases (`sentence-similarity`).
- Codificación separada de consultas y documentos (`encode_query` / `encode_document`).
- Cálculo de similitudes y ranking de documentos relevantes.
- Soporte multilingüe limitado al aragonés (`an`) como idioma declarado.
- Compatible con `text-embeddings-inference` y endpoints compatibles.
- No se declaran capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en aragonés: indexar un corpus de documentos en aragonés y recuperar los fragmentos más similares a una consulta mediante `encode_query` y `encode_document`, aprovechando el vocabulario recortado para reducir el coste de almacenamiento de embeddings.
- Recuperación aumentada (RAG) para asistentes en aragonés: generar embeddings de chunks de documentación y de preguntas de usuario para alimentar un pipeline de recuperación antes de pasar el contexto a un LLM generador.
- Clustering y deduplicación de textos: agrupar noticias, artículos o entradas de foros en aragonés por similitud vectorial para detectar duplicados o temas recurrentes.
- Sistemas de recomendación de contenido: calcular similitud entre ítems textuales (artículos, recursos) para sugerir contenido relacionado en una plataforma en aragonés.
- Clasificación zero-shot por similitud: comparar embeddings de textos con embeddings de etiquetas descriptivas para clasificar documentos sin entrenamiento supervisado.
- Moderación o filtrado temático: detectar textos cercanos a un conjunto de ejemplos de referencia (por ejemplo, spam o contenido no deseado) mediante umbrales de similitud.
- Búsqueda en bases de conocimiento internas: desplegar el modelo con `text-embeddings-inference` para servir embeddings en una API compatible con endpoints, integrándolo en un motor de búsqueda vectorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 114-119 millones de parámetros en safetensors (0,5 GB de repo), la inferencia en precisión completa requiere aproximadamente 0,5-1 GB de VRAM; en cuantización de 8 bits o 4 bits sería aún menor, aunque no se declaran tipos de cuantización específicos.
- GPU recomendadas: cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU; para despliegue en servidor, A100 o H100 son sobredimensionadas para este tamaño.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: `sentence-transformers` (librería declarada), `text-embeddings-inference` (tag `text-embeddings-inference`), endpoints compatibles; no se declara soporte explícito de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-arg-16384 | 118.838.016 | 16.384 | no disponible | gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | no disponible | gemma | Hugging Face |
| Otros modelos de embeddings para lenguas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparativo directo es su base `google/embeddinggemma-300m`, del que reduce parámetros en un 61,36 % y vocabulario en un 93,75 %, a cambio de especializarse en aragonés. No se dispone de datos de rendimiento comparativo ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en aragonés (`an`); su rendimiento en otros idiomas no está garantizado y probablemente se degrade al haber recortado el vocabulario.
- No se han publicado benchmarks que validen la calidad de los embeddings tras el trimming; el rendimiento real en tareas de similitud no está verificado en la información disponible.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de desplegar en producción. El modelo no está afiliado ni respaldado por Google.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la calidad de la recuperación depende de la representación vectorial; umbrales de similitud mal calibrados pueden producir resultados irrelevantes.
- El proceso de trimming se basó en 21.977 textos, una muestra limitada; el vocabulario recortado podría no cubrir dominios especializados en aragonés.
- No se declara longitud de contexto ni tipos de cuantización, lo que limita la planificación de despliegue en entornos con restricciones de memoria o de longitud de entrada.
- El modelo tiene muy pocas descargas (20) y ningún like en el Hub, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-arg-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
