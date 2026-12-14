# alphaedge-ai/embeddinggemma-fil-32768

## Resumen

embeddinggemma-fil-32768 es un modelo de embeddings de texto derivado de google/embeddinggemma-300m, publicado por alphaedge-ai y optimizado específicamente para el idioma filipino (tagalo). Se ha obtenido mediante la técnica de trimming, que reduce el vocabulario original de 262.144 tokens a 32.768 tokens, eliminando los tokens menos relevantes para el filipino y recortando las filas correspondientes de la matriz de embeddings. El resultado es un modelo un 57,27 % más pequeño en parámetros (131.420.928 frente a 307.581.696) y con un vocabulario un 87,50 % menor.

El modelo conserva la arquitectura gemma3_text del original y se distribuye en formato sentence-transformers con pesos safetensors, orientado a tareas de similitud semántica y recuperación de información (sentence-similarity). Su relevancia radica en que permite desplegar un modelo de embeddings multilingüe de calidad en entornos con recursos limitados para el idioma filipino, reduciendo el coste de memoria y almacenamiento sin necesidad de reentrenar desde cero. El contexto de 32.768 tokens (indicado en el nombre del modelo) lo hace adecuado para documentos largos, aunque la model card no detalla explícitamente la longitud de contexto efectiva tras el trimming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer encoder) |
| Parametros totales | 131.420.928 (metadatos del Hub: 126.702.336) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (según nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fil (filipino/tagalo) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un modelo de embeddings basado en la arquitectura gemma3_text. La modificación principal es el trimming del vocabulario: se minaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens más relevantes en filipino, se redujo el vocabulario de 262.144 a 32.768 tokens y se recortaron las filas correspondientes de la matriz de embeddings. Esta operación reduce el tamaño del modelo un 57,27 % y el vocabulario un 87,50 %.

No se dispone de información sobre el proceso de entrenamiento posterior al trimming (fine-tuning, destilación o ajuste de la capa de salida) ni sobre el número total de tokens de entrenamiento del modelo base. La model card tampoco detalla si hubo RLHF, DPO u otras técnicas de alineación. La innovación técnica destacable es precisamente el método de trimming, documentado en el blog de Hugging Face "Introduction to Trimming", que permite especializar un modelo multilingüe a un idioma concreto reduciendo drásticamente el tamaño del vocabulario y de los parámetros.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información (pipeline sentence-similarity).
- Codificación separada de consultas y documentos mediante encode_query y encode_document.
- Cálculo de similitudes coseno entre consultas y documentos para ranking.
- Soporte del idioma filipino (fil) como idioma principal tras el trimming.
- Compatible con text-embeddings-inference y endpoints_compatible según los tags del Hub.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, ya que es un modelo exclusivamente de embeddings.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Búsqueda semántica en filipino: el modelo genera embeddings de consultas y documentos para un motor de recuperación; su vocabulario reducido a 32.768 tokens lo hace más ligero de desplegar en entornos con memoria limitada.
- Sistemas de preguntas y respuestas (RAG) sobre corpus en filipino: se usa para recuperar los fragmentos más relevantes antes de pasarlos a un modelo generador, aprovechando el contexto de 32.768 tokens del nombre del modelo para documentos largos.
- Clasificación y clustering de textos en filipino: los embeddings permiten agrupar noticias, reseñas o tickets por similitud semántica sin entrenar un clasificador específico.
- Deduplicación de documentos: comparando embeddings de pares de textos se detectan duplicados o near-duplicates en bases de datos en filipino.
- Recomendación de contenido: se calculan similitudes entre el historial del usuario y el catálogo de artículos para sugerir contenido relevante en filipino.
- Moderación y filtrado semántico: se comparan mensajes entrantes con embeddings de referencia de contenido no deseado para detectar coincidencias semánticas.
- Integración en pipelines de text-embeddings-inference: el tag endpoints_compatible permite desplegarlo como servicio de embeddings en infraestructura compatible con endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,6 GB en fp32 (131,4 M de parámetros), y del orden de 0,25-0,3 GB en fp16/bf16. No se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o superiores, así como en A100, H100 y T4.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (tag text-embeddings-inference), endpoints_compatible. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-fil-32768 | 131,4 M | 32.768 (según nombre) | fil | gemma | Hugging Face |
| google/embeddinggemma-300m | 307,6 M | no disponible | multilingüe | gemma | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base google/embeddinggemma-300m es la referencia directa: tiene más del doble de parámetros y un vocabulario de 262.144 tokens, pero no está especializado en filipino. El modelo trimmed reduce el tamaño un 57,27 % a cambio de cubrir únicamente el idioma filipino. No se dispone de información sobre otros modelos comparables de embeddings para filipino.

## Limitaciones y advertencias

- El trimming reduce el vocabulario a 32.768 tokens, por lo que el modelo puede degradarse en textos con caracteres, idiomas o dominios poco representados en el corpus de minado (200.000 textos de fineweb-2-trimming).
- El modelo está especializado únicamente en filipino; su uso en otros idiomas no está garantizado y probablemente rinda peor que el modelo base.
- Riesgo de alucinación: al ser un modelo de embeddings no genera texto, pero los rankings de similitud pueden ser imprecisos en dominios fuera de la distribución de entrenamiento.
- La longitud de contexto de 32.768 tokens solo aparece en el nombre del modelo; no está confirmada explícitamente en la model card.
- Restricciones de licencia: el uso está gobernado por los Gemma Terms of Use, que incluyen condiciones específicas para uso comercial y redistribución; el modelo no está afiliado ni respaldado por Google.
- No se documentan cuantizaciones oficiales, por lo que el despliegue en entornos con memoria muy limitada requiere cuantizar manualmente.
- El modelo tiene muy pocas descargas (7) y ningún like en el Hub, lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-fil-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
