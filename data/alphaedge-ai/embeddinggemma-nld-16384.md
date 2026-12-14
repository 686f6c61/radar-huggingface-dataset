# alphaedge-ai/embeddinggemma-nld-16384

## Resumen

embeddinggemma-nld-16384 es un modelo de embeddings de frases derivado de google/embeddinggemma-300m, publicado por el usuario alphaedge-ai. Se trata de una version "trimmed" (poda de vocabulario) optimizada para neerlandes: el vocabulario original de 262.144 tokens se reduce a 16.384, lo que recorta el numero de parametros un 61,36 % (de 307.581.696 a 118.838.016) y el tamano del repositorio a unos 0,5 GB.

El modelo resuelve el problema de desplegar embeddings de calidad en entornos con recursos limitados o con foco en un unico idioma, manteniendo la arquitectura y el conocimiento del modelo base de Google. Es relevante porque la tecnica de trimming permite reducir drastica­mente el coste de almacenamiento, memoria y latencia de inferencia sin cambiar el pipeline de uso (sentence-transformers, text-embeddings-inference) ni el formato de pesos (safetensors).

La ficha se basa en la informacion publicada en el Hub y en la model card; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 3 text (gemma3_text), modelo de embeddings de frases |
| Parametros totales | 118.838.016 (modelo podado); 307.581.696 en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base aparece etiquetado como "quantized" en relacion con el base model) |
| Idiomas soportados | Neerlandes (nl) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un modelo de embeddings de frases de tipo transformer (familia gemma3_text) disenado para generar representaciones vectoriales de consultas y documentos. Sobre ese modelo base se aplica la tecnica de trimming descrita en el blog de Hugging Face: se reduce el vocabulario de 262.144 a 16.384 tokens (una reduccion del 93,75 %) y se eliminan las filas correspondientes de la matriz de embeddings, lo que reduce el total de parametros en un 61,36 %.

Para seleccionar el vocabulario final se utilizaron 200.000 textos de mineria del dataset lbourdois/fineweb-2-trimming, orientado al neerlandes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo fases de RLHF o DPO; la model card no las detalla. La innovacion tecnica destacable es precisamente el trimming como metodo de compresion estructural sin reentrenamiento completo.

## Capacidades

- Generacion de embeddings de frases y documentos para tareas de similitud semantica (pipeline sentence-similarity).
- Separacion entre codificacion de consultas (encode_query) y de documentos (encode_document), orientada a recuperacion de informacion.
- Calculo de similitudes y ranking entre consultas y documentos mediante la API de sentence-transformers.
- Uso en pipelines de text-embeddings-inference y compatibilidad con endpoints (etiqueta endpoints_compatible).
- Especializacion en neerlandes: el vocabulario podado esta optimizado para ese idioma.
- No se declaran capacidades de generacion de texto, tool calling, agentes, vision ni audio; el modelo es unicamente de representaciones.

## Casos de uso

- Busqueda semantica en neerlandes: el modelo genera embeddings de consultas y documentos para un motor de recuperacion; su tamano reducido (0,5 GB) facilita el despliegue en servidores modestos.
- Sistemas de preguntas y respuestas sobre documentacion neerlandesa: encode_query y encode_document permiten indexar fragmentos y recuperar los mas relevantes para cada pregunta.
- Clasificacion y agrupacion de textos neerlandeses: los embeddings sirven como entrada a clasificadores o algoritmos de clustering (k-means, HDBSCAN) en analisis de opiniones o tickets.
- Deduplicacion y deteccion de contenido duplicado: la similitud coseno entre embeddings permite identificar documentos casi identicos en corpus neerlandeses.
- Recomendacion de contenido: ranking de articulos, productos o noticias en neerlandes por similitud semantica con el historial o la consulta del usuario.
- Filtrado previo en pipelines RAG: al ser un modelo ligero, puede actuar como primera etapa de recuperacion (retriever) antes de un reranker o un LLM generativo.
- Despliegue en entornos con memoria limitada: la reduccion del 61,36 % en parametros permite ejecutar el modelo en CPU o GPU de gama baja con menor consumo de RAM/VRAM que el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 118,8 M de parametros en fp32 el modelo ocupa aproximadamente 0,48 GB de pesos, y en fp16/bf16 unos 0,24 GB, a lo que hay que sumar el overhead de activaciones y la longitud de secuencia.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano del repositorio (0,5 GB).
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI) y endpoints compatibles; no se mencionan llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| embeddinggemma-nld-16384 | 118.838.016 | No disponible | Neerlandes | Gemma Terms of Use | Version podada de embeddinggemma-300m, 0,5 GB |
| google/embeddinggemma-300m | 307.581.696 | No disponible | Multilingue (segun modelo base) | Gemma Terms of Use | Modelo base original, vocabulario de 262.144 tokens |
| Otros modelos de embeddings neerlandeses | No disponible | No disponible | No disponible | No disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- El vocabulario se ha reducido a 16.384 tokens; el rendimiento en textos con vocabulario fuera de ese conjunto (prestamos, nombres propios, jerga) puede degradarse frente al modelo base.
- El modelo esta optimizado para neerlandes; su uso en otros idiomas no esta respaldado por la model card.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero si de recuperacion incorrecta si los embeddings no representan bien ciertos dominios.
- La licencia Gemma Terms of Use impone condiciones de uso comercial y de redistribucion; es necesario revisarlas antes de produccion. El modelo no esta afiliado ni respaldado por Google.
- No se dispone de datos de evaluacion (benchmarks) que permitan verificar la perdida de calidad respecto al modelo base.
- El modelo tiene muy pocas descargas (24) y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- La longitud de contexto no esta documentada, lo que limita la planificacion de chunking en pipelines de recuperacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-nld-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv): https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
