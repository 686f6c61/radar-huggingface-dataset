# alphaedge-ai/embeddinggemma-mri-32768

## Resumen

`alphaedge-ai/embeddinggemma-mri-32768` es un modelo de embeddings de frases derivado de `google/embeddinggemma-300m`, especializado en maorí (código de idioma `mi`) mediante la técnica de *trimming* de vocabulario. El autor, `alphaedge-ai`, reduce el vocabulario original de 262.144 tokens a 32.768 tokens, lo que elimina un 87,50% de las entradas y reduce el número de parámetros del modelo en un 57,27% (de 307.581.696 a 131.420.928 parámetros según la model card; los metadatos del Hub reportan 126.702.336 parámetros de pesos). El resultado es un encoder de 0,5 GB de repositorio, pensado para tareas de similitud semántica y recuperación en maorí.

La relevancia de este modelo radica en su enfoque de eficiencia: en lugar de reentrenar un modelo multilingüe completo, se recorta el vocabulario a los tokens realmente útiles para el idioma objetivo, manteniendo la arquitectura y el conocimiento del modelo base. El pipeline declarado es `sentence-similarity`, la librería es `sentence-transformers` y los pesos se distribuyen en formato `safetensors`. Está pensado para integrarse en sistemas de búsqueda semántica, RAG o deduplicación de documentos en maorí con un coste de memoria y almacenamiento muy inferior al del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (`gemma3_text`), derivado de `google/embeddinggemma-300m` |
| Parametros totales | 131.420.928 (model card); 126.702.336 (metadatos de pesos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | Maorí (`mi`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (frente a 262.144 del modelo base) |
| Tamano del repositorio | 0,5 GB |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un encoder de la familia Gemma 3 (`gemma3_text`) diseñado para generar representaciones vectoriales de texto. Sobre ese modelo base se aplica la técnica de *trimming* descrita en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario del tokenizador y de la matriz de embeddings a 32.768 tokens seleccionados para el maorí, eliminando el 87,50% del vocabulario original. Este recorte reduce el número total de parámetros en un 57,27%.

La selección de tokens se realizó mediante minería sobre 158.804 textos del conjunto de datos `lbourdois/fineweb-2-trimming`. No se documenta en la información disponible si hubo un proceso adicional de fine-tuning tras el recorte, ni detalles sobre datos de entrenamiento, RLHF/DPO u otras innovaciones técnicas. La relación con el modelo base se declara como `quantized` en los metadatos del Hub.

## Capacidades

- Generación de embeddings de frases y documentos en maorí para tareas de similitud semántica.
- Codificación separada de consultas (`encode_query`) y documentos (`encode_document`), lo que permite configurar prefijos distintos según el rol en un sistema de recuperación.
- Cálculo de similitudes y ranking entre consultas y documentos mediante la API de `sentence-transformers`.
- Compatibilidad con Text Embeddings Inference (TEI) y con endpoints compatibles, según los tags del Hub.
- Uso en pipelines de búsqueda semántica y recuperación aumentada por generación (RAG).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en maorí: indexar un corpus de documentos en maorí y recuperar los fragmentos más relevantes para una consulta dada usando `encode_query` y `encode_document` con similitud coseno. El modelo es adecuado porque su vocabulario está recortado específicamente para maorí, reduciendo ruido de tokens de otros idiomas.
- RAG sobre documentación en maorí: generar embeddings de chunks para alimentar un sistema de recuperación que luego pase el contexto a un LLM generador. Su tamaño reducido (0,5 GB) facilita el despliegue junto al modelo generador.
- Deduplicación de documentos: comparar embeddings de documentos en maorí para detectar duplicados o casi duplicados en un corpus, aprovechando la reducción de vocabulario para un almacenamiento vectorial más compacto.
- Clasificación y agrupamiento de textos: usar los embeddings como características de entrada para clustering (por ejemplo, k-means) o clasificación de documentos en maorí.
- Sistemas de recomendación de contenido en maorí: calcular similitud entre ítems y preferencias del usuario representadas como embeddings.
- Filtrado de relevancia en pipelines de datos: puntuar la similitud entre consultas y candidatos en procesos de curación de datasets en maorí, como el propio dataset de minería utilizado.
- Búsqueda en aplicaciones de bajo recursos: al tener un 57,27% menos de parámetros que el modelo base, es apto para entornos con memoria limitada donde el modelo original de 307 M de parámetros resultaría más costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 126-131 M de parámetros en safetensors (aproximadamente 0,5 GB en fp32/bf16 según el repositorio), la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI) y endpoints compatibles, según los tags del Hub. No se documentan otras opciones como llama.cpp u Ollama (los pesos son safetensors, no GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-mri-32768` | 131.420.928 (model card) | 32.768 | No disponible | Gemma Terms of Use | Hugging Face |
| `google/embeddinggemma-300m` | 307.581.696 | 262.144 | No disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para maorí | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación principal es con el modelo base `google/embeddinggemma-300m`: el modelo recortado tiene un 57,27% menos de parámetros y un 87,50% menos de vocabulario, a cambio de estar especializado exclusivamente en maorí. No se dispone de información sobre otros modelos de embeddings específicos para maorí en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está especializado únicamente en maorí (`mi`); su rendimiento en otros idiomas no está documentado y previsiblemente será degradado tras el recorte de vocabulario.
- No se han publicado benchmarks que validen la calidad de los embeddings tras el trimming; el rendimiento real en tareas de similitud no está cuantificado.
- La longitud de contexto no está documentada, lo que dificulta planificar el tamaño de los chunks en producción.
- La licencia es Gemma Terms of Use, con restricciones de uso comercial que deben revisarse antes de desplegar en producción; el modelo no está afiliado ni respaldado por Google.
- Al derivar de un modelo base y aplicar un recorte de vocabulario, pueden existir sesgos heredados del modelo original y del dataset de minería (`lbourdois/fineweb-2-trimming`).
- Riesgo de alucinación no aplica directamente a un modelo de embeddings, pero sí la posibilidad de representaciones poco fiables para textos fuera de dominio o con vocabulario no cubierto por los 32.768 tokens seleccionados.
- El modelo tiene muy poca tracción en el Hub (26 descargas, 0 likes en el momento de la consulta), por lo que no hay validación comunitaria extensa.
- No se documentan cuantizaciones alternativas ni formatos GGUF, lo que limita su uso en despliegues basados en llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-mri-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv:2509.20354): https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
