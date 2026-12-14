# alphaedge-ai/embeddinggemma-fry-16384

## Resumen

embeddinggemma-fry-16384 es un modelo de embeddings de frases derivado de google/embeddinggemma-300m, publicado por alphaedge-ai y especializado en el idioma frisón (fy). Se ha obtenido mediante la técnica de trimming, que reduce el vocabulario original de 262.144 tokens a 16.384 tokens, lo que supone una reducción del 93,75 % en el tamaño del vocabulario y del 61,36 % en el número total de parámetros (de 307.581.696 a 118.838.016). El resultado es un modelo de aproximadamente 118,8 millones de parámetros, con formato safetensors y una licencia Gemma.

El modelo resuelve el problema de desplegar representaciones de texto de calidad para un idioma de bajos recursos como el frisón, manteniendo la arquitectura y el conocimiento del modelo base de Google pero con un vocabulario mucho más compacto, lo que reduce el tamaño del repositorio (0,5 GB) y los requisitos de memoria en inferencia. Está pensado para tareas de similitud semántica y recuperación de información (sentence-similarity) en frisón.

Su relevancia radica en que demuestra que el trimming de vocabulario es una vía práctica para adaptar modelos multilingües grandes a idiomas concretos con menos parámetros, y en que se publica como modelo listo para usar con sentence-transformers y text-embeddings-inference, compatible con endpoints. El modelo fue creado el 4 de diciembre de 2025 y actualizado el 14 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | transformer (gemma3_text, según etiquetas del Hub) |
| Parámetros totales | 118.838.016 (metadatos del Hub: 114.119.424) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el modelo base tiene relación "quantized" respecto al original) |
| Idiomas soportados | frisón (fy) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 0,5 GB |
| Biblioteca | sentence-transformers |
| Pipeline | sentence-similarity |
| Modelo base | google/embeddinggemma-300m |

## Arquitectura y entrenamiento

El modelo es un derivado por trimming de google/embeddinggemma-300m. La arquitectura subyacente es la del modelo base, etiquetado como gemma3_text en el Hub, es decir, un transformer de la familia Gemma 3 orientado a generación de representaciones de texto. El proceso de trimming reduce el vocabulario de 262.144 a 16.384 tokens, eliminando los tokens menos relevantes para el frisón y conservando los pesos correspondientes del modelo original. Según la model card, el vocabulario se seleccionó minando 200.000 textos del conjunto de datos lbourdois/fineweb-2-trimming.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento del modelo base ni sobre si hubo etapas de RLHF o DPO; estos datos no aparecen en la información proporcionada. La innovación técnica destacable es precisamente el método de trimming documentado en el blog de Hugging Face "Introduction to Trimming", que permite reducir drásticamente el tamaño del modelo manteniendo su funcionalidad para un idioma específico.

## Capacidades

- Generación de embeddings de texto para tareas de similitud semántica (pipeline sentence-similarity).
- Codificación separada de consultas y documentos mediante encode_query y encode_document.
- Cálculo de similitudes y ranking de documentos mediante la función similarity de sentence-transformers.
- Soporte multilingüe limitado al frisón (fy), según el campo language de la model card.
- Compatibilidad con text-embeddings-inference y con endpoints del Hub.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; el modelo está orientado exclusivamente a embeddings.

## Casos de uso

- Búsqueda semántica en frisón: el modelo permite indexar documentos en frisón y recuperar los más relevantes para una consulta mediante similitud de embeddings, aprovechando su vocabulario reducido y especializado en ese idioma.
- Sistemas de preguntas y respuestas con recuperación (RAG) en frisón: se usaría para codificar fragmentos de documentos y consultas, y alimentar un generador con los pasajes más similares; su tamaño compacto facilita el despliegue en infraestructura modesta.
- Clasificación de textos por similitud: comparar embeddings de textos frisones con prototipos de categorías para tareas de clasificación zero-shot o few-shot sin entrenamiento adicional.
- Deduplicación y agrupamiento de documentos: calcular similitudes entre embeddings para detectar contenidos duplicados o agrupar documentos temáticamente en corpus en frisón.
- Recomendación de contenidos: rankear artículos, noticias o entradas de foros en frisón según la similitud con los intereses del usuario expresados como consulta.
- Moderación y filtrado semántico: comparar mensajes en frisón con embeddings de referencia de contenidos prohibidos o sensibles para priorizar revisiones.
- Evaluación de calidad de traducciones: medir la similitud semántica entre una frase original en frisón y su traducción o paráfrasis para detectar desviaciones de significado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 118,8 millones de parámetros en safetensors, el modelo ocupa del orden de 0,5 GB en precisión de 32 bits y menos en cuantizaciones de 16 u 8 bits, aunque no se documentan cuantizaciones concretas.
- GPU recomendadas: no disponible; por su tamaño, debería caber en GPUs de consumo, pero la información proporcionada no lo confirma.
- Cabe en GPU de consumo: no disponible (no se especifican modelos concretos).
- Opciones de despliegue: sentence-transformers (biblioteca declarada), text-embeddings-inference y endpoints compatibles del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-fry-16384 | 118.838.016 | 16.384 | frisón (fy) | gemma | Hugging Face (alphaedge-ai) |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | multilingüe (según modelo base) | gemma | Hugging Face (Google) |

No se dispone de información sobre otros modelos comparables de embeddings especializados en frisón en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en frisón (fy); su rendimiento en otros idiomas no está documentado y previsiblemente será degradado tras el trimming.
- No se han publicado benchmarks que permitan verificar la pérdida de calidad respecto al modelo base google/embeddinggemma-300m.
- La longitud de contexto no está documentada, lo que dificulta planificar el tamaño de los fragmentos a codificar.
- Riesgo de sesgos y alucinaciones: no hay información específica; al tratarse de un modelo de embeddings, el riesgo se manifiesta como sesgos en las representaciones y en el ranking de resultados.
- Restricciones de licencia: el uso está gobernado por los Gemma Terms of Use; es necesario revisar sus condiciones para uso comercial. El modelo no está afiliado ni respaldado por Google.
- El proceso de trimming puede haber eliminado tokens relevantes para variantes dialectales o terminología especializada del frisón, dado que la selección se basó en 200.000 textos de un único dataset.
- El modelo tiene muy poca tracción en el Hub (29 descargas, 0 likes en el momento de la consulta), por lo que no hay validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-fry-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
