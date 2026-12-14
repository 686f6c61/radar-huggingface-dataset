# alphaedge-ai/multilingual-e5-small-sun-16384

## Resumen

`multilingual-e5-small-sun-16384` es una versión recortada (trimmed) del modelo de embeddings `intfloat/multilingual-e5-small`, desarrollada por el usuario `alphaedge-ai` y optimizada específicamente para el idioma sondanés (código ISO `su`). El recorte se ha realizado mediante reducción del vocabulario: de 250.037 tokens originales se ha pasado a 16.384 tokens, lo que reduce el tamaño del modelo un 76,26 % (de 117.653.760 a 27.931.008 parámetros) y el espacio en disco hasta aproximadamente 0,1 GB.

El modelo mantiene la arquitectura BERT subyacente del E5 original y la interfaz de `sentence-transformers` para generar embeddings de frases y documentos, pensados para tareas de similitud semántica y recuperación de información. Su relevancia radica en que permite desplegar un encoder multilingüe de calidad en entornos con recursos muy limitados, a cambio de sacrificar el rendimiento en idiomas distintos del sondanés, ya que los tokens poco frecuentes en ese idioma se han eliminado del vocabulario.

El modelo se publica bajo licencia MIT, con 25 descargas y 0 likes en el momento de la consulta, y está etiquetado como compatible con Text Embeddings Inference (TEI) y con endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base de `intfloat/multilingual-e5-small`) |
| Parametros totales | 27.931.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base es cuantizable, pero no se documentan formatos concretos) |
| Idiomas soportados | Sondanés (`su`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 16.384 tokens (frente a 250.037 del original) |
| Tamano del repositorio | 0,1 GB |
| Pipeline | sentence-similarity |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo BERT derivado de `intfloat/multilingual-e5-small`, que a su vez forma parte de la familia Multilingual E5 descrita en el informe técnico arXiv:2402.05672. La modificación principal respecto al original es el recorte del vocabulario: se han eliminado los tokens menos relevantes para el sondanés, pasando de 250.037 a 16.384 tokens (una reducción del 93,44 % en el vocabulario). Como consecuencia, la matriz de embeddings de entrada se reduce drásticamente, lo que explica la caída del 76,26 % en el número total de parámetros.

El proceso de selección de tokens se realizó mediante minería sobre 102.316 textos del conjunto de datos `lbourdois/fineweb-2-trimming`, siguiendo el método de trimming descrito en el blog de Hugging Face "Introduction to Trimming". No se documenta en la información disponible si hubo un reentrenamiento posterior del modelo tras el recorte, ni detalles sobre datos de entrenamiento adicionales, RLHF o técnicas de ajuste fino. El modelo base E5 original se entrenó con pares de texto multilingües y objetivos contrastivos, pero la model card de esta versión recortada no aporta información específica sobre ese proceso.

## Capacidades

- Generación de embeddings de frases y documentos para tareas de similitud semántica y recuperación de información.
- Codificación diferenciada de consultas (`encode_query`) y documentos (`encode_document`), siguiendo la convención de la familia E5.
- Cálculo de similitudes entre embeddings mediante `model.similarity`.
- Soporte para búsqueda semántica y ranking de documentos en sondanés.
- Integración con la librería `sentence-transformers`.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints de Hugging Face.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, ya que se trata de un modelo de embeddings y no de un modelo generativo.
- Capacidad multilingüe limitada: el recorte del vocabulario está optimizado para sondanés, por lo que el rendimiento en otros idiomas puede degradarse significativamente.

## Casos de uso

- Búsqueda semántica en sondanés: el modelo genera embeddings de consultas y documentos en sondanés, permitiendo construir un índice vectorial y recuperar los fragmentos más relevantes para una consulta dada, con un coste de memoria muy reducido gracias a sus 27,9 millones de parámetros.
- Sistemas de preguntas y respuestas extractivas (RAG): como componente de recuperación en un pipeline RAG para corpus en sondanés, el modelo codifica los chunks del corpus y la pregunta del usuario para seleccionar los pasajes más relevantes antes de pasarlos a un modelo generativo.
- Clasificación y agrupamiento de textos: los embeddings generados pueden alimentar algoritmos de clustering (k-means, HDBSCAN) o clasificadores lineales para organizar documentos en sondanés por temática.
- Deduplicación de documentos: comparando similitudes entre embeddings de documentos se pueden detectar duplicados o casi duplicados en un corpus en sondanés.
- Recomendación de contenido: en una plataforma con artículos o noticias en sondanés, el modelo permite calcular similitud entre el contenido consumido por un usuario y el catálogo disponible para sugerir elementos relacionados.
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente 0,1 GB en disco y requerir poca memoria en inferencia, el modelo puede ejecutarse en dispositivos edge, contenedores pequeños o instancias CPU de bajo coste, algo inviable con el modelo original de 117 millones de parámetros.
- Filtrado de candidatos en pipelines de recuperación: como primera etapa de un sistema de búsqueda de dos fases, el modelo puede recuperar cientos de candidatos rápidamente y dejar el re-ranking a un modelo más grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 27,9 millones de parámetros en precisión FP32, los pesos ocupan aproximadamente 112 MB; en FP16, unos 56 MB. La memoria adicional para activaciones y batches depende de la longitud de las secuencias y del tamaño del batch, pero en cualquier caso es muy reducida.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo puede ejecutarse cómodamente en una RTX 3060, RTX 4090, A100 o H100, aunque su tamaño no justifica el uso de GPUs de gama alta.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), endpoints de Hugging Face. No se documenta soporte explícito para llama.cpp, Ollama o vLLM, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| `alphaedge-ai/multilingual-e5-small-sun-16384` | 27.931.008 | 16.384 | Sondanés (`su`) | MIT | No disponible |
| `intfloat/multilingual-e5-small` (original) | 117.653.760 | 250.037 | Multilingüe | MIT | No disponible |
| `intfloat/multilingual-e5-base` | No disponible en la informacion | No disponible | Multilingüe | MIT | No disponible |

El modelo recortado reduce el tamaño un 76,26 % respecto al original, a cambio de limitar el soporte lingüístico al sondanés. Frente a `multilingual-e5-base`, que es de mayor tamaño y mantiene el vocabulario multilingüe completo, esta versión recortada es mucho más ligera pero no es adecuada para otros idiomas.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens poco frecuentes en sondanés, por lo que el rendimiento en otros idiomas puede ser notablemente inferior al del modelo original.
- La model card advierte explícitamente de que el modelo "puede no funcionar bien para otros idiomas" distintos del sondanés.
- No se han publicado benchmarks que verifiquen el rendimiento tras el recorte; la afirmación de que "debería comportarse de forma similar al original" no está respaldada por datos en la información disponible.
- No se documenta la longitud máxima de contexto soportada en esta versión recortada.
- Riesgo de sesgos y alucinaciones: no disponible en la información proporcionada; al ser un modelo de embeddings, el riesgo de alucinación se manifiesta como recuperaciones semánticamente pobres o sesgadas.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no obstante, conviene revisar las condiciones del modelo base `intfloat/multilingual-e5-small` y del dataset `lbourdois/fineweb-2-trimming`.
- El modelo tiene muy poca adopción en el Hub (25 descargas, 0 likes), lo que implica poca validación comunitaria y escasa documentación adicional.
- No es un modelo generativo: no puede usarse para responder preguntas, generar texto ni ejecutar tareas de razonamiento; solo produce embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-sun-16384
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe técnico Multilingual E5: https://arxiv.org/abs/2402.05672
