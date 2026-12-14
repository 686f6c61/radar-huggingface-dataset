# alphaedge-ai/embeddinggemma-uig-16384

## Resumen

`alphaedge-ai/embeddinggemma-uig-16384` es una variante recortada (trimmed) del modelo de embeddings `google/embeddinggemma-300m`, especializada en el idioma uigur (código ISO `ug`). El autor, `alphaedge-ai`, ha aplicado la técnica de trimming sobre el vocabulario original de 262.144 tokens para reducirlo a 16.384 tokens, lo que supone una reducción del 93,75 % en el vocabulario y del 61,36 % en el número de parámetros (de 307.581.696 a 118.838.016). El resultado es un modelo de 0,5 GB en el repositorio, con 114.119.424 parámetros de pesos completos según los metadatos del Hub.

El modelo se distribuye con la librería `sentence-transformers` y el pipeline `sentence-similarity`, por lo que su uso previsto es la generación de representaciones vectoriales (embeddings) de textos en uigur para tareas de búsqueda semántica, recuperación de información y similitud entre frases. Al derivar de EmbeddingGemma, hereda la arquitectura `gemma3_text` y las etiquetas de razonamiento propias de la familia Gemma, aunque su función principal aquí es la codificación de texto, no la generación.

Su relevancia radica en que permite desplegar un modelo de embeddings multilingüe de la familia Gemma en un tamaño mucho menor y con un vocabulario adaptado a un idioma de bajos recursos como el uigur, lo que reduce los requisitos de memoria y facilita su integración en servicios de recuperación semántica en producción. La ficha se basa únicamente en la información disponible en el Hub y en la model card; no se han publicado benchmarks específicos para esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer, derivado de `google/embeddinggemma-300m`) |
| Parametros totales | 114.119.424 (pesos completos según metadatos del Hub); 118.838.016 según la model card |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos en safetensors; no se detallan cuantizaciones alternativas) |
| Idiomas soportados | uigur (`ug`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors |
| Biblioteca | sentence-transformers |
| Pipeline | sentence-similarity |
| Tamano del repositorio | 0,5 GB |
| Modelo base | `google/embeddinggemma-300m` (relación: quantized) |
| Dataset de minería | `lbourdois/fineweb-2-trimming` |
| Textos usados para minería | 24.729 |
| Vocabulario | 16.384 tokens (frente a 262.144 del original; reducción del 93,75 %) |
| Reducción de parámetros | 61,36 % respecto al modelo base |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un modelo de embeddings de la familia Gemma con arquitectura `gemma3_text`. Sobre esa base se ha aplicado la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario del tokenizador de 262.144 a 16.384 tokens, seleccionando los tokens más relevantes para el uigur mediante minería sobre un corpus de 24.729 textos del dataset `lbourdois/fineweb-2-trimming`. Al eliminar filas de la matriz de embeddings de entrada y de la capa de salida asociadas a los tokens descartados, el número de parámetros baja de 307.581.696 a 118.838.016 (un 61,36 % menos).

No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset de preentrenamiento original de EmbeddingGemma, ni sobre si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio proceso de trimming y de la herencia de la arquitectura `gemma3_text`. La model card no especifica la longitud de contexto soportada ni detalles de la capa de pooling o de las instrucciones de codificación de consultas y documentos, más allá del uso de `encode_query` y `encode_document` de `sentence-transformers`.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información en uigur.
- Codificación diferenciada de consultas (`encode_query`) y documentos (`encode_document`), lo que permite construir rankings de relevancia mediante `model.similarity`.
- Soporte de búsqueda semántica y ranking de fragmentos de texto en uigur.
- Integración directa con `sentence-transformers` y con Text Embeddings Inference (`text-embeddings-inference` aparece en las etiquetas del Hub).
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del Hub).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito para esta variante; las etiquetas de razonamiento de la familia Gemma no se describen en la model card.
- Capacidad multilingüe limitada al uigur según el campo `language: ug`.

## Casos de uso

- Búsqueda semántica en uigur: indexar un corpus de documentos en uigur con `encode_document` y consultar con `encode_query` para recuperar los fragmentos más relevantes mediante similitud coseno. El modelo es adecuado porque su vocabulario está recortado específicamente para uigur, lo que reduce el coste de almacenamiento de embeddings y de inferencia.
- Sistemas de preguntas y respuestas sobre documentación en uigur: usar los embeddings como primer paso de un pipeline RAG, recuperando pasajes relevantes antes de pasarlos a un modelo generativo. El tamaño reducido (0,5 GB) facilita el despliegue junto a otros componentes.
- Deduplicación y agrupación de textos en uigur: calcular embeddings de un conjunto de noticias o comentarios y agruparlos por similitud para detectar duplicados o temas recurrentes.
- Moderación y clasificación de contenido en uigur: generar embeddings de mensajes y entrenar un clasificador ligero encima para detectar spam, toxicidad o categorías temáticas.
- Recomendación de contenido en uigur: representar ítems (artículos, vídeos, publicaciones) como vectores y recomendar los más similares a los que ha consumido un usuario.
- Búsqueda en catálogos o bases de conocimiento internas con contenido en uigur: integrar el modelo en un servicio de Text Embeddings Inference para servir embeddings a baja latencia en una aplicación de búsqueda empresarial.
- Análisis de similitud entre consultas de usuarios: comparar la consulta de un usuario con un conjunto de intenciones predefinidas para enrutar la petición al flujo adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,5 GB en safetensors, por lo que la inferencia en precisión completa requiere aproximadamente 0,5-1 GB de VRAM, incluyendo overhead de activaciones y del runtime. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no disponible. Por el tamaño del modelo, cualquier GPU con al menos 2 GB de VRAM debería ser suficiente, incluidas GPU de consumo como RTX 3060, RTX 4060 o RTX 4090; no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: sí, por el tamaño del repositorio (0,5 GB); no se especifican modelos concretos validados.
- Opciones de despliegue: `sentence-transformers` (uso directo en Python), Text Embeddings Inference (etiqueta `text-embeddings-inference` en el Hub) y endpoints compatibles (`endpoints_compatible`). No se documentan soporte de llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-uig-16384` | 114.119.424 (pesos completos) / 118.838.016 (model card) | no disponible | uigur (`ug`) | Gemma Terms of Use | Hugging Face, 24 descargas, 0 likes |
| `google/embeddinggemma-300m` | 307.581.696 | no disponible | multilingüe (no detallado) | Gemma Terms of Use | Hugging Face (modelo base) |
| Otras variantes trimmed de EmbeddingGemma | no disponible | no disponible | según variante | Gemma Terms of Use | no disponible |

La comparativa se limita al modelo base y a la propia variante, ya que no se han proporcionado datos de otros modelos comparables de la misma categoría (embeddings para uigur). Respecto al modelo base, esta variante reduce el vocabulario un 93,75 % y los parámetros un 61,36 %, a costa de especializarse en un único idioma.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en uigur (`language: ug`); su rendimiento en otros idiomas no está documentado y probablemente sea degradado tras el recorte de vocabulario.
- El recorte de vocabulario a 16.384 tokens puede provocar una mayor fragmentación de palabras en uigur y perder matices semánticos frente al modelo original; no hay benchmarks que cuantifiquen esta pérdida.
- No se han publicado resultados de benchmarks ni evaluaciones de calidad para esta variante, por lo que su rendimiento real en tareas de recuperación no está verificado.
- La licencia es Gemma Terms of Use, con restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de usarlo en producción. El modelo no está afiliado ni respaldado por Google.
- Riesgo de alucinación: al ser un modelo de embeddings, no genera texto, pero los vectores pueden producir recuperaciones incorrectas si el corpus contiene textos ambiguos o si la consulta está fuera de dominio; no hay datos sobre calibración de similitudes.
- La longitud de contexto no está documentada, lo que dificulta planificar el troceado de documentos largos.
- El número de descargas (24) y de likes (0) es muy bajo, lo que indica poca validación comunitaria del modelo.
- No se documentan sesgos conocidos específicos más allá de los heredados del modelo base y del corpus de minería `lbourdois/fineweb-2-trimming`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-uig-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv:2509.20354): https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
