# alphaedge-ai/embeddinggemma-urd-32768

## Resumen

embeddinggemma-urd-32768 es un modelo de embeddings de frases derivado de google/embeddinggemma-300m, especializado en el idioma urdu mediante la técnica de trimming (reducción del vocabulario). Lo publica el usuario alphaedge-ai en Hugging Face y está pensado para tareas de similitud semántica y recuperación de información en urdu. El modelo base es un transformer de la familia Gemma 3 (gemma3_text) con 307,6 millones de parámetros y un vocabulario original de 262.144 tokens.

La operación de trimming reduce el vocabulario a 32.768 tokens (una reducción del 87,50 %) y el tamaño total del modelo a 131.420.928 parámetros (57,27 % menos), lo que lo hace mucho más ligero para despliegue en entornos con recursos limitados. Es relevante ahora porque demuestra cómo adaptar un modelo multilingüe grande a un idioma concreto sin reentrenar desde cero, manteniendo la arquitectura y el pipeline de sentence-transformers.

El modelo se distribuye en formato safetensors, con licencia Gemma, y es compatible con text-embeddings-inference y endpoints. Su uso principal es la generación de embeddings para búsqueda semántica, clustering y ranking en urdu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text), modelo de embeddings de frases |
| Parametros totales | 131.420.928 (metadatos del Hub: 126.702.336) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base tiene relación cuantizada según metadatos) |
| Idiomas soportados | Urdu (ur) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura gemma3_text del modelo base google/embeddinggemma-300m, un transformer diseñado para generar representaciones vectoriales de texto. La innovación principal es el proceso de trimming aplicado al vocabulario: se redujo de 262.144 a 32.768 tokens, eliminando los tokens menos relevantes para el urdu. Para determinar qué tokens conservar se utilizó un conjunto de 119.354 textos del dataset lbourdois/fineweb-2-trimming.

El resultado es un modelo un 57,27 % más pequeño que el original, con la misma arquitectura pero un vocabulario adaptado al urdu. No se dispone de información sobre el número de tokens de entrenamiento adicionales, la composición del dataset de entrenamiento ni si hubo etapas de ajuste fino posteriores al trimming. El modelo se publica bajo la relación base_model_relation: quantized respecto al modelo original.

## Capacidades

- Generación de embeddings de frases y documentos en urdu para tareas de similitud semántica.
- Codificación de consultas (encode_query) y documentos (encode_document) mediante la librería sentence-transformers.
- Cálculo de similitudes y ranking entre consultas y documentos.
- Soporte para pipelines de recuperación de información y búsqueda semántica.
- Compatibilidad con text-embeddings-inference y endpoints.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (el modelo es exclusivamente de texto y embeddings).

## Casos de uso

- Búsqueda semántica en urdu: el modelo genera embeddings de consultas y documentos para construir índices vectoriales y recuperar los fragmentos más relevantes en aplicaciones de búsqueda interna o motores de recuperación.
- Clustering de documentos en urdu: los embeddings permiten agrupar noticias, reseñas o tickets por similitud temática sin necesidad de etiquetas previas.
- Sistemas de recomendación basados en contenido: se pueden comparar embeddings de ítems y preferencias del usuario para sugerir contenido en urdu.
- Deduplicación de textos: detectar documentos o registros duplicados o casi duplicados comparando la similitud coseno de sus embeddings.
- Clasificación zero-shot mediante prototipos: comparar embeddings de textos con embeddings de descripciones de categorías para asignar etiquetas sin entrenamiento supervisado.
- Moderación y filtrado de contenido: usar la similitud con embeddings de referencia para detectar mensajes cercanos a categorías prohibidas.
- Enrutamiento de consultas en atención al cliente: clasificar consultas entrantes en urdu hacia el departamento adecuado comparando con embeddings de ejemplo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 131 millones de parámetros en precisión FP32, el peso ocupa aproximadamente 0,5 GB; en FP16 alrededor de 0,25 GB; en cuantización de 8 bits aproximadamente 0,13 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para cargas moderadas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, endpoints compatibles; no se mencionan vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-urd-32768 | 131.420.928 | 32.768 | Urdu | Gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | Multilingüe | Gemma | Hugging Face |
| Otros modelos de embeddings para urdu | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo trimmed reduce el tamaño un 57,27 % respecto al original, a costa de limitar el soporte a un único idioma (urdu) y un vocabulario mucho menor. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en urdu; no se garantiza su rendimiento en otros idiomas.
- La reducción del vocabulario puede degradar la cobertura de términos poco frecuentes o de préstamos lingüísticos en urdu.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la similitud semántica puede producir rankings imprecisos en dominios muy específicos.
- La licencia Gemma impone restricciones de uso comercial según los Gemma Terms of Use; es necesario revisar dichos términos antes de un despliegue en producción.
- El modelo no está afiliado ni respaldado por Google, según indica la model card.
- No se dispone de información sobre la longitud de contexto máxima soportada.
- No se han publicado benchmarks que validen la calidad de los embeddings tras el trimming.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-urd-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
