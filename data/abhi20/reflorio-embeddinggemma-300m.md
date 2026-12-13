# abhi20/reflorio-embeddinggemma-300m

## Resumen

Reflorio-embeddinggemma-300m es un espejo (mirror) de dos ficheros del modelo EmbeddingGemma-300m de Google, empaquetados en formato LiteRT/TFLite para su uso en inferencia on-device dentro de la aplicación Reflorio. No se trata de un fine-tuning ni de un modelo nuevo: el autor (abhi20) copia sin modificar los pesos del modelo de embeddings de Google y los renombra para que el descargador de la app los localice con nombres predecibles. El modelo base es google/embeddinggemma-300m, un modelo de embeddings de 300 millones de parámetros derivado de la familia Gemma.

La relevancia de esta ficha es acotada: el repositorio no aporta pesos en safetensors ni GGUF, sino un único fichero TFLite de precisión mixta con longitud de secuencia fija de 512 tokens (179.132.472 bytes) más el tokenizador SentencePiece (4.683.319 bytes). El tamaño total del repo es de 0,2 GB, coherente con un modelo de 300M en cuantización mixta. No hay información sobre idiomas soportados, pipeline declarado ni resultados de benchmarks en la información disponible.

El interés práctico reside en que permite ejecutar un modelo de embeddings de calidad (EmbeddingGemma) en dispositivos sin GPU dedicada mediante el runtime LiteRT, algo útil para búsqueda semántica local, RAG en el móvil o clasificación de texto offline. La licencia es la Gemma Terms of Use, con las restricciones de uso de la Gemma Prohibited Use Policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/embeddinggemma-300m; pesos empaquetados en LiteRT/TFLite) |
| Parametros totales | 300M (según nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (secuencia fija del fichero TFLite) |
| Tipos de cuantizacion | precisión mixta (mixed-precision) en el fichero TFLite; no se detallan los esquemas exactos |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | TFLite (LiteRT) + tokenizador SentencePiece (.model) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni sobre el proceso de entrenamiento en la información proporcionada. El repositorio es un espejo de ficheros ya convertidos por el proyecto litert-community: concretamente `embeddinggemma-300M_seq512_mixed-precision.tflite` y `sentencepiece.model`, renombrados a `embed-gemma-seq512.tflite` y `embed-gemma-tokenizer.model`. Los hashes SHA-256 declarados permiten verificar la integridad de la copia.

La innovación técnica relevante no está en el modelo en sí, sino en el empaquetado: la conversión a LiteRT/TFLite con precisión mixta y secuencia fija de 512 tokens está pensada para inferencia en dispositivos de recursos limitados (móvil, edge). No hay datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información disponible.

## Capacidades

- Generación de embeddings de texto (modelo de embeddings, no generativo).
- Búsqueda semántica y recuperación de documentos mediante similitud vectorial.
- Agrupamiento (clustering) y clasificación de textos a partir de representaciones densas.
- Deduplicación semántica y detección de near-duplicates.
- Ejecución on-device mediante el runtime LiteRT/TFLite.
- Longitud de entrada limitada a 512 tokens por secuencia.
- Soporte de tool calling / function calling: no disponible (no es un modelo de chat).
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible (no declaradas).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Búsqueda semántica local en aplicaciones móviles: el fichero TFLite permite calcular embeddings en el propio dispositivo con LiteRT, sin enviar texto a un servidor, útil para apps de notas o correo con búsqueda por significado.
- RAG on-device en asistentes personales: indexar documentos locales del usuario (PDF, notas) y recuperar fragmentos relevantes antes de pasarlos a un LLM, manteniendo los datos en el dispositivo.
- Clasificación y enrutado de texto en el edge: usar los embeddings como entrada a un clasificador ligero para categorizar tickets, correos o mensajes sin backend.
- Deduplicación de contenidos en pipelines de datos: calcular embeddings de registros y eliminar duplicados semánticos en procesos ETL con restricciones de privacidad.
- Recomendación de contenido basada en similitud: comparar embeddings de artículos, productos o publicaciones para sugerir elementos relacionados en una app móvil.
- Moderación y filtrado semántico offline: detectar similitud con listas de referencia de contenido no deseado sin depender de servicios externos.
- Prototipado rápido de sistemas de recuperación: al ser un fichero único de ~179 MB, se integra fácilmente en demos y pruebas de concepto con LiteRT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de recuperación (MTEB, BEIR) ni comparativas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; el fichero TFLite ocupa ~179 MB, por lo que el consumo de memoria en inferencia será del orden de cientos de MB, dependiendo del runtime y del tamaño de lote.
- GPU recomendadas: no disponible; el formato LiteRT está orientado a CPU, GPU móvil y aceleradores edge (NNAPI, GPU delegate), no a GPU de servidor.
- Cabe en GPU de consumo: sí, con margen amplio, aunque el formato no está pensado para CUDA.
- Opciones de despliegue: runtime LiteRT/TFLite (incluido el delegado GPU y NNAPI en Android), TensorFlow Lite Interpreter; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abhi20/reflorio-embeddinggemma-300m | 300M | 512 tokens | TFLite | Gemma Terms | Hugging Face (espejo) |
| google/embeddinggemma-300m | 300M | no disponible | safetensors (modelo base) | Gemma Terms | Hugging Face |
| litert-community/embeddinggemma-300m | 300M | 512 tokens | TFLite | Gemma Terms | Hugging Face (upstream) |

No se dispone de datos de rendimiento para comparar; la diferencia principal entre las tres opciones es el empaquetado y los nombres de fichero, no los pesos.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: no aporta mejoras sobre el modelo base ni sobre el repositorio upstream de litert-community.
- Ventana de contexto fija de 512 tokens; textos más largos deben truncarse o dividirse en fragmentos.
- No es un modelo generativo: no produce texto, solo representaciones vectoriales.
- Idiomas soportados no declarados; el rendimiento multilingüe es incierto.
- Riesgo de sesgos heredados del modelo base y de los datos de entrenamiento originales de Google, no documentados en esta ficha.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y la Gemma Prohibited Use Policy; es necesario revisarlas antes de un despliegue en producción.
- Al ser un repositorio con 0 descargas y 0 likes, no hay evidencia de uso ni validación por parte de la comunidad.
- La fecha de creación declarada (2026-12-13) es futura respecto a la información habitual de Hugging Face; conviene verificar la integridad mediante los hashes SHA-256 indicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abhi20/reflorio-embeddinggemma-300m
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Repositorio upstream LiteRT: https://huggingface.co/litert-community/embeddinggemma-300m
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
