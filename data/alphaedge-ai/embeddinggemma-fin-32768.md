# alphaedge-ai/embeddinggemma-fin-32768

## Resumen
embeddinggemma-fin-32768 es un modelo de embeddings de texto derivado de google/embeddinggemma-300m, publicado por alphaedge-ai y especializado en finés. Se ha obtenido mediante la técnica de trimming (reducción de vocabulario), pasando de un vocabulario original de 262.144 tokens a 32.768 tokens, lo que reduce el número de parámetros un 57,27 % (de 307.581.696 a 131.420.928) y el tamaño del repositorio a 0,5 GB. La arquitectura subyacente es gemma3_text, un transformer de tipo encoder, orientado a la generación de representaciones vectoriales para tareas de similitud semántica.

El modelo resuelve el problema de desplegar un sistema de recuperación de información o búsqueda semántica en finés con un modelo mucho más ligero que el original, manteniendo la compatibilidad con la librería sentence-transformers y con Text Embeddings Inference. Es relevante porque permite ejecutar embeddings multilingües de alta calidad en hardware modesto, reduciendo el coste de memoria y de almacenamiento en pipelines de RAG y búsqueda vectorial.

La información disponible no detalla el contexto máximo efectivo ni los idiomas adicionales al finés; la model card solo declara el idioma fi y la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer encoder) |
| Parametros totales | 131.420.928 (modelo trimmeado); 126.702.336 según metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finés (fi) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de google/embeddinggemma-300m, un transformer encoder de la familia Gemma 3 orientado a la generación de embeddings de texto. Sobre esa base se aplica trimming, una técnica que reduce el tamaño del vocabulario eliminando tokens poco relevantes para el idioma objetivo. En este caso, el vocabulario se recorta de 262.144 a 32.768 tokens (una reducción del 87,50 %), lo que elimina gran parte de las filas de la matriz de embeddings y reduce el número total de parámetros en un 57,27 %.

El proceso de minería para seleccionar los tokens que se conservan utilizó 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original de EmbeddingGemma, ni sobre si se aplicó RLHF, DPO u otras técnicas de ajuste. Tampoco se documentan innovaciones técnicas adicionales más allá del propio trimming.

## Capacidades
- Generación de embeddings de texto para similitud semántica y recuperación de información.
- Codificación separada de consultas y documentos mediante encode_query y encode_document.
- Cálculo de similitudes y ranking entre consultas y fragmentos de documento.
- Especialización en finés, con vocabulario adaptado a ese idioma.
- Compatibilidad con la librería sentence-transformers.
- Compatibilidad con Text Embeddings Inference (endpoints_compatible).
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes, al tratarse de un modelo de embeddings.

## Casos de uso
- Búsqueda semántica en finés: el modelo permite indexar documentos en finés y recuperar los fragmentos más relevantes para una consulta, usando encode_query y encode_document y ordenando por similitud.
- Sistemas RAG sobre corpus finlandeses: al ser un modelo de 0,5 GB, puede desplegarse en servidores modestos para generar embeddings de chunks de documentación, normativa o artículos en finés.
- Clasificación y deduplicación de textos: los embeddings permiten agrupar documentos similares o detectar duplicados en grandes colecciones en finés.
- Recomendación de contenidos: se pueden calcular similitudes entre ítems (noticias, productos, preguntas de foro) para sugerir contenidos relacionados.
- Moderación y clustering de tickets de soporte: agrupar consultas de usuarios en finés por temática para enrutarlas o priorizarlas.
- Búsqueda interna empresarial: indexar manuales, políticas y wikis en finés y ofrecer búsqueda semántica con baja huella de memoria.
- Evaluación de similitud entre pares de frases: útil para tareas de paráfrasis o control de calidad de traducciones en finés.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 131 millones de parámetros en safetensors (unos 0,5 GB en fp32), la inferencia en fp16 ronda los 0,3-0,5 GB de VRAM; en cuantización de 8 bits o 4 bits sería aún menor, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también cabe en CPU para cargas moderadas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (endpoints_compatible); no se documenta soporte explícito para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-fin-32768 | 131.420.928 | no disponible | fi | Gemma Terms of Use | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | no disponible | multilingüe (no detallado) | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para finés | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo está especializado únicamente en finés; su rendimiento en otros idiomas no está documentado y probablemente sea degradado tras el recorte de vocabulario.
- El trimming reduce el vocabulario a 32.768 tokens, lo que puede aumentar la fragmentación de tokens en textos con caracteres o términos poco frecuentes.
- No se han publicado benchmarks que permitan verificar la pérdida de calidad frente al modelo original.
- La licencia Gemma Terms of Use impone condiciones de uso comercial y de redistribución que deben revisarse antes de integrar el modelo en producción.
- El modelo no está afiliado ni respaldado por Google, según indica la propia model card.
- Al ser un modelo de embeddings, no genera texto ni responde preguntas; su uso está limitado a representaciones vectoriales.
- No se documenta la longitud máxima de secuencia soportada, lo que supone un riesgo al procesar documentos largos.
- Riesgo de sesgos heredados del modelo base y del corpus de minería (fineweb-2-trimming), no evaluado en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-fin-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv): https://arxiv.org/abs/2509.20354
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
