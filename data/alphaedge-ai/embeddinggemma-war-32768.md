# alphaedge-ai/embeddinggemma-war-32768

## Resumen
`embeddinggemma-war-32768` es un modelo de embeddings de texto derivado de `google/embeddinggemma-300m`, desarrollado por el usuario `alphaedge-ai` mediante la técnica de *trimming* de vocabulario. El modelo está especializado en la lengua waray (war), hablada principalmente en Filipinas, y reduce el tamaño del vocabulario original de 262.144 tokens a 32.768 tokens, lo que supone una reducción del 87,50% en vocabulario y del 57,27% en número de parámetros (de 307.581.696 a 131.420.928).

El propósito del modelo es proporcionar representaciones vectoriales (embeddings) eficientes para tareas de similitud semántica y recuperación de información en waray, con un coste computacional y de almacenamiento mucho menor que el modelo base. Es relevante para aplicaciones de búsqueda semántica, RAG y clustering en un idioma de bajos recursos donde los modelos multilingües genéricos suelen sobredimensionar el vocabulario.

El modelo se distribuye en formato safetensors, es compatible con `sentence-transformers` y `text-embeddings-inference`, y está sujeto a la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text), encoder de embeddings |
| Parametros totales | 131.420.928 (metadatos del Hub: 111.449.088) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base figura como quantized) |
| Idiomas soportados | war (waray) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `google/embeddinggemma-300m`, un modelo de embeddings basado en la arquitectura `gemma3_text`. Sobre ese modelo base se aplica la técnica de *trimming* de vocabulario: se reduce el vocabulario de 262.144 a 32.768 tokens, eliminando los tokens menos relevantes para el waray. Para determinar qué tokens conservar se utilizaron 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming` como corpus de minería.

El resultado es un modelo de 131.420.928 parámetros (frente a los 307.581.696 del original), con una reducción del 57,27% en tamaño y del 87,50% en vocabulario. No se dispone de información sobre el proceso de entrenamiento posterior al trimming (número de tokens de entrenamiento, uso de RLHF/DPO ni innovaciones técnicas adicionales) en la información proporcionada.

## Capacidades
- Generación de embeddings de texto para similitud semántica y recuperación de información.
- Codificación diferenciada de consultas y documentos (`encode_query` y `encode_document`).
- Cálculo de similitudes y ranking entre consultas y documentos.
- Soporte multilingüe limitado al waray (war).
- Compatibilidad con `sentence-transformers` y `text-embeddings-inference`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se dispone de información sobre tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso
- Búsqueda semántica en waray: el modelo genera embeddings de consultas y documentos para recuperar los fragmentos más relevantes en un corpus en waray, aprovechando su vocabulario reducido y especializado.
- Sistemas RAG (generación aumentada por recuperación) en waray: se usa como recuperador denso para alimentar a un modelo generativo con pasajes relevantes en waray, reduciendo el coste de almacenamiento de índices vectoriales.
- Clustering y deduplicación de textos en waray: los embeddings permiten agrupar documentos similares o detectar duplicados en corpus de waray.
- Clasificación de textos por similitud: comparar embeddings de documentos contra prototipos de categorías para clasificación zero-shot en waray.
- Recomendación de contenido en waray: calcular similitudes entre ítems para sugerir contenido relacionado en una aplicación en waray.
- Moderación o filtrado semántico: detectar contenido similar a patrones definidos mediante similitud de embeddings en waray.
- Indexación eficiente en entornos con recursos limitados: al reducir el vocabulario y el tamaño del modelo, es adecuado para desplegar índices vectoriales en infraestructura modesta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 131.420.928 parámetros en safetensors (repo de 0,4 GB), la inferencia en precisión completa requiere aproximadamente 0,5-1 GB de VRAM, y menos con cuantización.
- GPU recomendadas: no disponible; por tamaño, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference`, endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-war-32768 | 131.420.928 | 32.768 | war | gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | multilingüe | gemma | Hugging Face |
| Otros modelos de embeddings para waray | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparado directamente es su base `google/embeddinggemma-300m`, del que reduce parámetros y vocabulario a cambio de especializarse en waray. No se dispone de información sobre otros modelos comparables específicos para waray.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; al derivar de un modelo entrenado con datos multilingües y ajustarse con 200.000 textos de fineweb-2, puede heredar sesgos del corpus.
- Riesgo de alucinación: al ser un modelo de embeddings (no generativo), el riesgo se limita a representaciones sesgadas o imprecisas, no a alucinación de texto.
- Limitaciones de contexto o idioma: el modelo está especializado únicamente en waray (war); su rendimiento en otros idiomas puede degradarse significativamente tras el trimming del vocabulario.
- Restricciones de licencia: sujeto a los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial. El modelo no está afiliado ni respaldado por Google.
- Caveats para producción: el modelo tiene solo 10 descargas y 0 likes en el Hub, lo que indica una validación comunitaria muy limitada; no se han publicado benchmarks que confirmen su calidad frente al modelo base. La longitud de contexto y los tipos de cuantización no están documentados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-war-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv): https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
