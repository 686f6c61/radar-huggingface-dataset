# alphaedge-ai/embeddinggemma-war-32768

## Resumen

`embeddinggemma-war-32768` es un modelo de embeddings de texto derivado de `google/embeddinggemma-300m`, especializado en la lengua waray (war), hablada principalmente en Filipinas. Lo publica el usuario `alphaedge-ai` aplicando la técnica de *trimming* de vocabulario descrita en el blog de Hugging Face: se reduce el vocabulario original de 262.144 tokens a 12.907, lo que recorta el tamaño del modelo en un 62,23 % (de 307.581.696 a 116.167.680 parámetros) y el tamaño del repositorio a 0,4 GB.

El modelo conserva la arquitectura `gemma3_text` del modelo base y se distribuye en formato `safetensors` para su uso con `sentence-transformers`. Está pensado para tareas de similitud semántica y recuperación de información (RAG, búsqueda semántica, clustering) en waray, un idioma con muy poca cobertura en modelos multilingües generalistas.

Su relevancia radica en que demuestra un flujo de adaptación de bajo coste a idiomas de bajos recursos: en lugar de reentrenar, se poda el vocabulario a partir de un corpus minado de 200.000 textos de `lbourdois/fineweb-2-trimming`, manteniendo los tokens especiales, los de *byte fallback* y los tokens de merge BPE intermedios necesarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer encoder, modelo de embeddings) |
| Parámetros totales | 116.167.680 (metadatos del Hub: 111.449.088) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización GGUF/ONNX no documentada) |
| Idiomas soportados | waray (war) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Vocabulario | 12.907 tokens (frente a 262.144 del original) |
| Dimensión de embedding | no disponible |
| Librería | sentence-transformers |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un modelo de embeddings basado en la arquitectura `gemma3_text` con 307.581.696 parámetros y un vocabulario de 262.144 tokens. La modificación aplicada es exclusivamente de vocabulario: mediante la técnica de *trimming*, se minaron 200.000 textos en waray del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens realmente utilizados en ese idioma. El corpus contenía 9.998 tokens distintos, por debajo del objetivo de 32.768, por lo que se conservaron todos ellos junto con los tokens especiales del modelo, los tokens de *byte fallback* y los tokens de merge BPE intermedios necesarios para generarlos, resultando en 12.907 tokens finales.

No se documenta en la información disponible si hubo un proceso de reentrenamiento posterior, ajuste fino o destilación tras el trimming, ni datos sobre número de tokens de entrenamiento, composición del dataset o uso de RLHF/DPO. El modelo base EmbeddingGemma está descrito en el paper arXiv:2509.20354 (Vera et al., 2025), pero la ficha no detalla innovaciones técnicas específicas de esta variante más allá de la reducción de vocabulario.

## Capacidades

- Generación de embeddings de texto para similitud semántica (`encode_query` y `encode_document`).
- Recuperación de información y ranking de documentos mediante `model.similarity`.
- Búsqueda semántica y RAG en waray.
- Clustering y deduplicación de textos en waray.
- Soporte de la API de `sentence-transformers` (query/document embeddings diferenciados).
- Compatible con `text-embeddings-inference` y *endpoints* de Hugging Face.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en waray: indexar un corpus de documentos en waray y recuperar los más relevantes ante una consulta del usuario, usando `encode_query` para la consulta y `encode_document` para los fragmentos.
- RAG para asistentes en waray: generar embeddings de fragmentos de conocimiento en waray para alimentar un sistema de recuperación aumentada que responda preguntas en ese idioma.
- Deduplicación de corpus: calcular similitudes entre documentos de un dataset en waray para eliminar duplicados o casi duplicados antes de entrenar otros modelos.
- Clustering temático de noticias o textos en waray: agrupar documentos por similitud de embeddings para análisis de contenido o clasificación no supervisada.
- Moderación y clasificación de contenido: comparar mensajes de usuarios en waray contra una lista de ejemplos etiquetados para detectar spam o contenido no deseado.
- Sistemas de recomendación de contenido en waray: representar ítems (artículos, vídeos, publicaciones) como vectores y recomendar por similitud.
- Evaluación de calidad de traducción: comparar embeddings de traducciones candidatas en waray para medir proximidad semántica con la referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 116 millones de parámetros en safetensors; en FP32 ocuparía aproximadamente 0,46 GB de pesos, y en FP16/BF16 unos 0,23 GB, más el overhead de activaciones y del tokenizador. Con batch pequeño cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). En CPU también es viable para cargas moderadas.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer modernas.
- Opciones de despliegue: `sentence-transformers` (Python), `text-embeddings-inference` (TGI para embeddings), *endpoints* de Hugging Face. No se documenta soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-war-32768` | 116.167.680 | 12.907 | no disponible | Gemma Terms of Use | Hugging Face |
| `google/embeddinggemma-300m` | 307.581.696 | 262.144 | no disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings multilingües (p. ej. familia BGE-M3, E5) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparación principal es con su modelo base: la variante trimmeada reduce parámetros en un 62,23 % y vocabulario en un 95,08 %, a costa de perder cobertura de idiomas distintos del waray. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en waray; su rendimiento en otros idiomas, incluido el español, no está documentado y previsiblemente será degradado tras el trimming de vocabulario.
- No se han publicado benchmarks que validen la calidad de los embeddings tras la reducción de vocabulario; el impacto en la precisión de recuperación es desconocido.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero los sistemas RAG que lo usen heredan los riesgos del generador que acompañe.
- Sesgos conocidos: no documentados; el corpus de minado (`lbourdois/fineweb-2-trimming`) puede introducir sesgos de dominio.
- Restricciones de licencia: uso gobernado por los Gemma Terms of Use; es necesario revisar las condiciones de uso comercial y de redistribución. El modelo no está afiliado ni respaldado por Google.
- El nombre del repositorio indica "32768" pero el vocabulario real es de 12.907 tokens; hay que tenerlo en cuenta al integrarlo.
- Longitud de contexto y dimensión de embedding no documentadas: es necesario consultar la configuración del modelo base para planificar la chunking de documentos.
- El modelo tiene muy pocas descargas (33) y ningún "like", lo que sugiere validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-war-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
