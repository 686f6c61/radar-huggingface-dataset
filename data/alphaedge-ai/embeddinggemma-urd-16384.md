# alphaedge-ai/embeddinggemma-urd-16384

## Resumen

embeddinggemma-urd-16384 es un modelo de embeddings de texto para el idioma urdu, publicado por alphaedge-ai y derivado de google/embeddinggemma-300m. Se ha obtenido mediante la técnica de trimming (reducción de vocabulario), que recorta el vocabulario original de 262.144 tokens a 16.384 tokens específicos para urdu, lo que reduce el tamaño del modelo un 61,36% (de 307.581.696 a 118.838.016 parámetros). El resultado es un encoder de arquitectura gemma3_text pensado para tareas de similitud semántica (sentence-similarity), recuperación de información y búsqueda vectorial en urdu.

El modelo es relevante porque demuestra cómo adaptar un embedding multilingüe grande a un idioma concreto reduciendo drásticamente el coste de almacenamiento e inferencia sin cambiar la arquitectura. El repositorio ocupa 0,5 GB, emplea safetensors y es compatible con sentence-transformers y text-embeddings-inference, lo que facilita su despliegue en pipelines de búsqueda semántica y RAG para urdu.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | gemma3_text (encoder transformer para embeddings) |
| Parámetros totales | 118.838.016 (modelo recortado); 307.581.696 en el original |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (base_model_relation: quantized) |
| Idiomas soportados | urdu (ur) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un encoder de la familia Gemma 3 orientado a generar representaciones vectoriales de texto. La modificación aplicada es el trimming de vocabulario: se minaron 119.354 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens más relevantes en urdu y se redujo el vocabulario de 262.144 a 16.384 tokens (una reducción del 93,75%). Esto elimina la matriz de embeddings de tokens poco usados y reduce el número de parámetros un 61,36%.

No se dispone de información sobre el número de tokens de entrenamiento adicionales, el uso de RLHF/DPO ni innovaciones como decodificación especulativa. El modelo se distribuye como sentence-transformers con métodos encode_query y encode_document para generar embeddings de consulta y de documento por separado.

## Capacidades

- Generación de embeddings de texto para similitud semántica en urdu.
- Codificación diferenciada de consultas (encode_query) y documentos (encode_document), adecuada para recuperación.
- Cálculo de similitudes coseno entre consultas y documentos para ranking.
- Integración con sentence-transformers y text-embeddings-inference.
- Compatibilidad con endpoints (endpoints_compatible).
- No es un modelo generativo: no produce texto, código ni razonamiento.
- No soporta tool calling, agentes ni visión.
- Capacidad multilingüe limitada al urdu (idioma declarado: ur).

## Casos de uso

- Búsqueda semántica en urdu: indexar documentos en urdu con encode_document y consultar con encode_query para recuperar los pasajes más relevantes por similitud coseno.
- RAG para urdu: generar embeddings de chunks en urdu para alimentar un sistema de recuperación aumentada que luego pase el contexto a un LLM generativo.
- Deduplicación de contenidos en urdu: comparar embeddings de artículos o publicaciones para detectar duplicados o casi duplicados.
- Clasificación y clustering de textos en urdu: agrupar noticias, reseñas o tickets por similitud semántica sin etiquetas.
- Motor de recomendación de contenidos en urdu: representar ítems y perfiles de usuario como vectores para sugerir contenido relacionado.
- Moderación y detección de similitud de mensajes: comparar mensajes entrantes contra una base de patrones conocidos en urdu.
- Despliegue ligero en edge o servidores modestos: al ocupar 0,5 GB y tener 118,8M de parámetros, es viable en infraestructura con recursos limitados frente al original de 307,6M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 118,8M de parámetros en safetensors y un repo de 0,5 GB, la inferencia en fp32 rondaría los 0,5 GB de pesos, y en fp16/bf16 aproximadamente 0,25 GB, más overhead de activaciones y batch.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo RTX 3060 o superiores) debería ser suficiente, así como GPUs de servidor (A100, H100) para alto throughput.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre, aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, endpoints compatibles; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idioma | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-urd-16384 | 118.838.016 | 16.384 | urdu | gemma | no disponible |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | multilingüe | gemma | no disponible |
| Otros modelos de embeddings para urdu | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base google/embeddinggemma-300m: el recortado reduce parámetros un 61,36% y vocabulario un 93,75%, a cambio de especializarse exclusivamente en urdu. No se dispone de datos de rendimiento comparativo ni de otros modelos de embeddings para urdu en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de un modelo multilingüe recortado, puede heredar sesgos del corpus original.
- Riesgo de alucinación: no aplica como modelo generativo, pero los embeddings pueden producir similitudes engañosas en textos fuera de dominio.
- Limitación de idioma: solo soporta urdu (ur); su uso en otros idiomas no está garantizado y probablemente degrade.
- Limitación de vocabulario: al reducir el vocabulario a 16.384 tokens, puede perder cobertura en urdu con préstamos, nombres propios o dominios especializados.
- Restricciones de licencia: uso gobernado por Gemma Terms of Use; revisar condiciones para uso comercial. El modelo no está afiliado ni respaldado por Google.
- Caveat de producción: no se han publicado benchmarks ni métricas de calidad tras el trimming; conviene evaluar en el dominio objetivo antes de desplegar.
- Longitud de contexto no disponible: no se puede confirmar el máximo de tokens por entrada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-urd-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
