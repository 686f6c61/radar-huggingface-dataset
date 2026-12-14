# alphaedge-ai/Qwen3-Embedding-ydd-16384

## Resumen

Qwen3-Embedding-ydd-16384 es un modelo de embeddings de texto derivado de Qwen/Qwen3-Embedding-0.6B, publicado por alphaedge-ai y optimizado para yiddish mediante reducción de vocabulario (trimming). El modelo conserva la arquitectura y el conocimiento del modelo base, pero reduce el vocabulario de 151.669 a 16.384 tokens (una reducción del 89,20%), lo que se traduce en un 23,25% menos de parámetros (457.244.672 frente a 595.776.512). El pipeline declarado es `sentence-similarity`, orientado a recuperación de información y búsqueda semántica.

La relevancia de este modelo radica en su menor huella de memoria y en su especialización en un idioma de bajos recursos como el yiddish, lo que permite desplegarlo en entornos con recursos limitados. Sin embargo, al eliminar los tokens poco frecuentes del vocabulario original, el rendimiento fuera del yiddish puede degradarse notablemente. La reducción se realizó con el método de trimming descrito en el blog de Hugging Face, minando 125.061 textos del dataset `lbourdois/fineweb-2-trimming`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (derivada de Qwen3-Embedding-0.6B) |
| Parametros totales | 457.244.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion, pero no se detalla en la ficha) |
| Idiomas soportados | yiddish (`ydd`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (reduccion del 89,20% respecto al original) |
| Libreria | sentence-transformers |
| Tamano del repo | 0,9 GB |
| Modelo base | Qwen/Qwen3-Embedding-0.6B |

## Arquitectura y entrenamiento

El modelo es una versión "trimmed" del Qwen3-Embedding-0.6B: se parte de los pesos del modelo base y se reduce el vocabulario a 16.384 tokens, eliminando los tokens menos relevantes para el yiddish. Este proceso reduce el tamaño de la matriz de embeddings y de la capa de salida, lo que explica la reducción del 23,25% en parámetros totales. El método de trimming se documenta en el blog de Hugging Face "Introduction to Trimming" (2026), y la selección de tokens se realizó minando 125.061 textos del dataset `lbourdois/fineweb-2-trimming`.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino, RLHF o DPO posteriores al trimming. Tampoco se detallan innovaciones técnicas específicas más allá de la reducción de vocabulario. El modelo base Qwen3-Embedding-0.6B se describe en el paper arXiv:2506.05176, pero la ficha no aporta detalles adicionales sobre su entrenamiento.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información.
- Codificación diferenciada de consultas y documentos (`encode_query` y `encode_document`), pensada para tareas de búsqueda.
- Cálculo de similitudes entre consultas y documentos para ranking.
- Soporte de `sentence-transformers` como librería principal.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles según los tags del Hub.
- Especialización en yiddish, con vocabulario reducido a 16.384 tokens.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, audio, tool calling ni agentes; el pipeline es exclusivamente `sentence-similarity`.

## Casos de uso

- Búsqueda semántica en yiddish: el modelo permite indexar documentos en yiddish y recuperar los más relevantes para una consulta, usando `encode_query` y `encode_document` con similitud coseno. Es adecuado por su especialización y menor huella de memoria.
- Sistemas de preguntas y respuestas sobre corpus en yiddish: se puede usar como recuperador en un pipeline RAG, codificando fragmentos de documentos y consultas para seleccionar el contexto más relevante antes de pasarlo a un modelo generador.
- Clasificación y agrupamiento de textos en yiddish: los embeddings permiten agrupar documentos por temática o entrenar clasificadores ligeros sobre las representaciones generadas.
- Deduplicación de contenidos en yiddish: comparar embeddings de documentos para detectar duplicados o near-duplicates en corpus grandes, con menor coste de memoria que el modelo original.
- Recomendación de contenidos: calcular similitudes entre ítems (artículos, noticias, entradas de foros) para sugerir contenidos relacionados en yiddish.
- Despliegue en entornos con recursos limitados: al ser un 23,25% más pequeño que el modelo base, es adecuado para servidores modestos o contenedores con poca memoria, siempre que el dominio sea yiddish.
- Filtrado de relevancia en pipelines de datos: usar el modelo para puntuar la similitud entre consultas y documentos en yiddish antes de procesos posteriores, reduciendo el volumen a procesar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 457 millones de parámetros en fp32 se requieren aproximadamente 1,8 GB solo para pesos, y en fp16/bf16 alrededor de 0,9 GB, más el overhead de activaciones y del tokenizador. El tamaño del repo es de 0,9 GB.
- GPU recomendadas: no disponible. Por tamaño, el modelo cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 en fp16, y también en GPUs de datacenter como A100 o H100.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos 2-3 GB de VRAM libre en fp16, aunque no se aportan cifras oficiales.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (según los tags del Hub) y endpoints compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Embedding-ydd-16384 | 457.244.672 | 16.384 | no disponible | Apache 2.0 | Hugging Face (alphaedge-ai) |
| Qwen/Qwen3-Embedding-0.6B | 595.776.512 | 151.669 | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| Otros modelos de embeddings para yiddish | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es con el modelo base Qwen/Qwen3-Embedding-0.6B: el modelo trimmed reduce el vocabulario un 89,20% y los parámetros un 23,25%, a costa de un posible peor rendimiento fuera del yiddish. No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente al modelo base ni frente a alternativas.

## Limitaciones y advertencias

- El modelo está especializado en yiddish; el autor advierte de que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco usados en el idioma seleccionado.
- Al reducir el vocabulario a 16.384 tokens, cualquier texto con caracteres o subpalabras fuera de ese vocabulario se tokenizará de forma subóptima, lo que puede degradar la calidad de los embeddings.
- Riesgo de alucinación no aplica directamente (es un modelo de embeddings, no generativo), pero sí existe riesgo de recuperaciones pobres si el dominio o el idioma no coinciden con el yiddish.
- No se han publicado benchmarks que validen el rendimiento del modelo trimmed frente al original.
- La longitud de contexto no está documentada en la ficha, lo que dificulta planificar el tamaño de los fragmentos a codificar.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de minado.
- El modelo tiene muy pocas descargas (11) y ningún "like", lo que sugiere poca validación comunitaria.
- No se documentan métodos de cuantizacion ni formatos alternativos a safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/Qwen3-Embedding-ydd-16384
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Qwen3 Embedding: https://arxiv.org/abs/2506.05176
