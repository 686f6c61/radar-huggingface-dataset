# alphaedge-ai/embeddinggemma-nds-32768

## Resumen
embeddinggemma-nds-32768 es un modelo de embeddings de frases derivado de google/embeddinggemma-300m y publicado por alphaedge-ai. Se trata de una version "trimmed" (podada en vocabulario) optimizada para bajo aleman (nds, Low German), en la que el vocabulario original de 262.144 tokens se reduce a 32.768, lo que disminuye el tamano del modelo un 57,27% (de 307.581.696 a 131.420.928 parametros).

El modelo conserva la arquitectura gemma3_text del original y se distribuye en formato safetensors bajo la libreria sentence-transformers, con pipeline sentence-similarity. Su proposito es generar embeddings de consultas y documentos para tareas de recuperacion y similitud semantica en bajo aleman, con una huella mucho menor que el modelo base.

Es relevante porque demuestra la viabilidad del enfoque de trimming para adaptar modelos multilingues grandes a idiomas de bajos recursos, reduciendo costes de almacenamiento e inferencia sin reentrenar desde cero. El modelo tiene un uso muy limitado (8 descargas, 0 likes) y fue creado en diciembre de 2025.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer encoder para embeddings) |
| Parametros totales | 131.420.928 (metadatos del Hub: 126.702.336) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como quantized) |
| Idiomas soportados | nds (bajo aleman) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de google/embeddinggemma-300m, un modelo de embeddings basado en la arquitectura gemma3_text. La modificacion principal es la reduccion del vocabulario de 262.144 a 32.768 tokens (una reduccion del 87,50%), aplicada mediante el metodo de trimming descrito en el blog de Hugging Face "Introduction to Trimming". Esta poda elimina tokens poco relevantes para el bajo aleman y reduce el numero de parametros del modelo un 57,27%, pasando de 307.581.696 a 131.420.928 parametros.

El proceso de minado del vocabulario utilizo 64.948 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases de ajuste adicional (RLHF, DPO u otras) tras el trimming. El modelo se etiqueta como "quantized" respecto a su base en los metadatos del Hub.

## Capacidades
- Generacion de embeddings de texto para consultas y documentos (encode_query y encode_document).
- Calculo de similitud semantica y ranking de documentos (metodo similarity de sentence-transformers).
- Recuperacion de informacion y busqueda semantica en bajo aleman.
- Compatible con text-embeddings-inference y endpoints compatibles.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es un modelo exclusivamente de embeddings.
- Capacidad multilingue limitada al bajo aleman segun la etiqueta de idioma.

## Casos de uso
- Busqueda semantica en bajo aleman: indexar documentos en bajo aleman y recuperar los mas relevantes para una consulta mediante similitud de embeddings, aprovechando el vocabulario reducido especifico del idioma.
- Sistemas de preguntas y respuestas (RAG) para bajo aleman: usar el modelo como codificador de consultas y fragmentos en un pipeline de recuperacion aumentada por generacion, reduciendo el coste de almacenamiento de embeddings frente al modelo base.
- Clasificacion y agrupamiento de textos en bajo aleman: generar embeddings y aplicar clustering o clasificacion por similitud para organizar corpus de este idioma de bajos recursos.
- Deduplicacion de documentos: comparar embeddings de fragmentos para detectar contenido duplicado o casi duplicado en colecciones en bajo aleman.
- Recomendacion de contenido: calcular similitudes entre articulos o entradas para sugerir contenido relacionado en portales en bajo aleman.
- Despliegue en entornos con recursos limitados: al ser un 57,27% mas pequeno que el original, es adecuado para servir embeddings en CPU o GPUs modestas con text-embeddings-inference.
- Investigacion sobre trimming de vocabulario: servir como referencia reproducible para estudiar el impacto de la reduccion de vocabulario en modelos de embeddings para idiomas de bajos recursos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 131,4 millones de parametros, en fp32 ocuparia aproximadamente 0,5 GB de pesos, y en fp16/bf16 alrededor de 0,25 GB, mas overhead de activaciones.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre, segun el tamano de pesos.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference y endpoints compatibles (segun los tags del Hub).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-nds-32768 | 131.420.928 | 32.768 | nds | gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | multilingue | gemma | Hugging Face |
| Otros modelos de embeddings para bajo aleman | no disponible | no disponible | nds | no disponible | no disponible |

Frente al modelo base google/embeddinggemma-300m, esta version reduce parametros un 57,27% y vocabulario un 87,50%, a cambio de especializarse en bajo aleman. No se dispone de datos de rendimiento comparativo ni de otros modelos equivalentes para bajo aleman en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo esta especializado unicamente en bajo aleman (nds); su rendimiento en otros idiomas no esta documentado y probablemente sea degradado tras el trimming.
- No hay benchmarks publicados que validen la calidad de los embeddings tras la reduccion de vocabulario.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero la calidad de la recuperacion depende de la representacion aprendida y no hay evaluacion disponible.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; el modelo no esta afiliado ni respaldado por Google.
- El uso es muy bajo (8 descargas, 0 likes), por lo que no hay evidencia comunitaria de robustez en produccion.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de fragmentos largos.
- El modelo se etiqueta como quantized respecto a su base; no se detallan los tipos de cuantizacion disponibles.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-nds-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv): https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
