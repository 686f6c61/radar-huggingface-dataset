# alphaedge-ai/embeddinggemma-mlt-32768

## Resumen

Embeddinggemma-mlt-32768 es una version podada del modelo de embeddings google/embeddinggemma-300m, desarrollada por alphaedge-ai y optimizada especificamente para el idioma maltes (codigo `mt`). La poda se ha realizado mediante la tecnica de trimming, que reduce el vocabulario original de 262.144 tokens a 32.768 tokens, lo que supone una reduccion del 87,50% en el tamano del vocabulario y del 57,27% en el numero total de parametros (de 307.581.696 a 131.420.928).

El modelo se distribuye como un SentenceTransformer para tareas de similitud semantica y generacion de embeddings de texto. Al derivar de EmbeddingGemma, hereda la arquitectura transformer de tipo `gemma3_text` y la licencia Gemma de Google. Su relevancia actual radica en que demuestra como la poda de vocabulario permite adaptar modelos multilingues grandes a idiomas de bajos recursos como el maltes, reduciendo el coste de despliegue sin cambiar la arquitectura subyacente.

El proceso de minado del vocabulario se realizo sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming, especializado en maltes. El modelo ocupa 0,5 GB en el repositorio de Hugging Face y esta pensado para su uso con sentence-transformers y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text, derivado de google/embeddinggemma-300m) |
| Parametros totales | 131.420.928 (podado); original: 307.581.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base es cuantizable, pero no se detallan formatos) |
| Idiomas soportados | maltes (mt) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 32.768 tokens (original: 262.144) |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un modelo de embeddings de texto basado en la arquitectura Gemma 3 (`gemma3_text`). Sobre esa base se aplica la tecnica de trimming, consistente en reducir el vocabulario del tokenizador y recortar las filas correspondientes de la matriz de embeddings, eliminando tokens poco relevantes para el idioma objetivo. En este caso, el vocabulario se reduce de 262.144 a 32.768 tokens, lo que elimina el 87,50% de las entradas y reduce el total de parametros en un 57,27%.

El minado del vocabulario se realizo sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming, orientado al maltes. No se dispone de informacion sobre el numero de tokens de entrenamiento original de EmbeddingGemma, la composicion completa del dataset ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal; el modelo hereda las caracteristicas del base sin modificaciones arquitectonicas mas alla del recorte de vocabulario.

## Capacidades

- Generacion de embeddings de texto para tareas de similitud semantica y recuperacion de informacion.
- Soporte de codificacion diferenciada de consultas y documentos (`encode_query` y `encode_document`).
- Calculo de similitudes y ranking entre consultas y documentos.
- Uso especializado en maltes, con vocabulario optimizado para ese idioma.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No se dispone de informacion sobre tool calling, capacidades de agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Busqueda semantica en maltes: el modelo genera embeddings de consultas y documentos en maltes para construir indices vectoriales y recuperar pasajes relevantes en sistemas de busqueda interna o motores de recuperacion aumentada (RAG) orientados a contenido en maltes.
- Clasificacion y agrupamiento de textos en maltes: permite agrupar noticias, opiniones o documentos por similitud semantica y alimentar pipelines de clustering o deduplicacion con un modelo de solo 131 millones de parametros.
- Sistemas de recomendacion de contenido: al codificar items y perfiles de usuario como vectores, se pueden calcular similitudes para recomendar articulos o documentos en maltes con un coste de inferencia reducido.
- Moderacion y deteccion de duplicados: la similitud entre embeddings permite identificar mensajes repetidos o casi identicos en foros y plataformas en maltes.
- RAG para asistentes en maltes: integrado en un pipeline de recuperacion, el modelo indexa una base documental maltesa y sirve los fragmentos mas relevantes a un LLM generador, aprovechando su vocabulario reducido para menor huella de memoria.
- Analisis de encuestas y comentarios: la codificacion de respuestas abiertas en maltes permite agrupar temas y medir similitud entre respuestas para informes automatizados.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB y contar con 131 millones de parametros, es adecuado para servir embeddings en CPU o GPUs modestas mediante text-embeddings-inference o sentence-transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 131.420.928 parametros en safetensors, los pesos en precision completa rondan los 0,5 GB, por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 2-4 GB de VRAM es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference y endpoints de Hugging Face (endpoints_compatible). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-mlt-32768 | 131.420.928 | 32.768 | no disponible | Gemma Terms of Use | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | no disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para maltes | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparativo directo es su base, google/embeddinggemma-300m, del que se diferencia por una reduccion del 57,27% en parametros y del 87,50% en vocabulario, a cambio de una especializacion exclusiva en maltes. No se dispone de informacion sobre otros modelos de embeddings especificos para maltes con los que comparar.

## Limitaciones y advertencias

- El modelo esta especializado unicamente en maltes; su rendimiento en otros idiomas no esta garantizado y el vocabulario reducido puede degradar la cobertura de textos con prestamos o terminologia extranjera.
- No se han publicado benchmarks que cuantifiquen la perdida de calidad frente al modelo base tras el trimming.
- Riesgo de alucinacion no aplica de forma directa al ser un modelo de embeddings, pero si puede producir representaciones menos precisas en dominios no cubiertos por el dataset de minado.
- La licencia Gemma Terms of Use impone restricciones y obligaciones para uso comercial; es necesario revisar y aceptar dichos terminos.
- El modelo no esta afiliado ni respaldado por Google, segun indica la model card.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de chunking en pipelines de recuperacion.
- El numero de descargas (30) y likes (0) es bajo, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-mlt-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso Gemma: https://ai.google.dev/gemma/terms
- Imagen de estadisticas: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/embeddingemma-32768.png
