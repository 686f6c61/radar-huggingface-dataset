# alphaedge-ai/embeddinggemma-fra-32768

## Resumen
embeddinggemma-fra-32768 es una versión podada (trimming) de google/embeddinggemma-300m, un modelo de embeddings de texto desarrollado por Google y adaptado por alphaedge-ai para el idioma francés. El ajuste consiste en reducir el vocabulario original de 262.144 tokens a 32.768 tokens, lo que disminuye el tamaño del modelo un 57,27 % (de 307.581.696 a 131.420.928 parámetros) manteniendo la arquitectura Gemma 3 de texto.

El modelo está diseñado para tareas de similitud semántica y recuperación de información en francés, con soporte para codificación diferenciada de consultas y documentos (encode_query / encode_document). Su relevancia radica en que permite desplegar un modelo de embeddings multilingüe reducido en entornos con recursos limitados, manteniendo la compatibilidad con el ecosistema sentence-transformers y text-embeddings-inference.

La reducción de vocabulario se realizó mediante minería sobre 200.000 textos en francés del dataset lbourdois/fineweb-2-trimming, eliminando tokens poco relevantes para ese idioma. El modelo se distribuye bajo licencia Gemma y está orientado a pipelines de búsqueda semántica y RAG en francés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 text), encoder de embeddings |
| Parametros totales | 131.420.928 (metadatos Hub: 126.702.336) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base está cuantizado según metadatos) |
| Idiomas soportados | Francés (fr) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo deriva de google/embeddinggemma-300m, un encoder basado en la arquitectura Gemma 3 de texto orientado a la generación de representaciones vectoriales de texto. La modificación principal es el trimming del vocabulario: se redujo de 262.144 a 32.768 tokens (una reducción del 87,50 %), lo que elimina la matriz de embeddings asociada a los tokens descartados y reduce el número total de parámetros un 57,27 %.

La selección de tokens se realizó mediante minería sobre 200.000 textos en francés del dataset lbourdois/fineweb-2-trimming. No se dispone de información sobre el número total de tokens de entrenamiento original, la composición completa del dataset de preentrenamiento ni si hubo fases de ajuste fino con RLHF o DPO. El método de trimming está documentado en el blog de Hugging Face "Introduction to Trimming".

## Capacidades
- Generación de embeddings de texto para similitud semántica y recuperación de información.
- Codificación diferenciada de consultas y documentos (encode_query y encode_document).
- Cálculo de similitudes y ranking de documentos mediante la API de sentence-transformers.
- Soporte de pipeline sentence-similarity.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Capacidades multilingües limitadas al francés tras el trimming.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso
- Búsqueda semántica en francés: el modelo genera embeddings de consultas y documentos para recuperar pasajes relevantes en un corpus francófono, aprovechando la reducción de vocabulario para menor huella de memoria.
- Sistemas RAG en francés: integración en pipelines de recuperación aumentada para indexar y consultar documentación en francés con un encoder ligero.
- Clasificación y agrupamiento de textos: uso de los embeddings para clustering de documentos o clasificación por similitud en aplicaciones de análisis de contenido francófono.
- Deduplicación de contenidos: comparación de similitud entre documentos para detectar duplicados o near-duplicates en bases de datos en francés.
- Motor de recomendación de contenidos: ranking de artículos o productos mediante similitud entre descripciones y preferencias del usuario en francés.
- Filtrado de moderación semántica: comparación de textos contra listas de referencia para detectar contenidos similares en flujos de moderación en francés.
- Indexación en entornos con recursos limitados: despliegue en CPU o GPU de gama baja gracias a la reducción del 57,27 % de parámetros respecto al modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 131,4 M de parámetros en fp32 el modelo ocupa aproximadamente 0,5 GB, y en fp16 alrededor de 0,25 GB.
- GPU recomendadas: no disponible; por tamaño, cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores, así como en A100/H100 para despliegues a gran escala.
- Cabe en consumer GPU: sí, por el tamaño reducido del modelo.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| embeddinggemma-fra-32768 | 131.420.928 | No disponible | Gemma | Hugging Face (alphaedge-ai) |
| google/embeddinggemma-300m | 307.581.696 | No disponible | Gemma | Hugging Face (google) |
| Otros modelos de embeddings en francés | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El trimming del vocabulario puede degradar el rendimiento en textos con caracteres, símbolos o términos fuera del vocabulario francés seleccionado.
- El modelo está optimizado exclusivamente para francés; su rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación no aplica directamente por ser un modelo de embeddings, pero sí puede producir representaciones poco fiables en dominios muy especializados.
- La licencia Gemma Terms of Use impone restricciones de uso comercial que deben revisarse antes de desplegar en producción.
- El modelo no está afiliado ni respaldado por Google.
- No se dispone de información sobre sesgos conocidos ni sobre la longitud de contexto soportada.
- El número de descargas (30) y likes (0) indica una adopción muy limitada, por lo que la validación comunitaria es escasa.

## Enlaces
- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-fra-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Términos de uso Gemma: https://ai.google.dev/gemma/terms
