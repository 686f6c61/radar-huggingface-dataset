# meetara-lab/meetara-embeddinggemma-2-gguf

## Resumen

meeTARA EmbeddingGemma 2 GGUF es una reedición cuantizada en formato GGUF del modelo de embeddings EmbeddingGemma 2 de Google DeepMind, publicada por meeTARA Lab. No es un modelo generativo ni de chat: es un modelo de extracción de características (pipeline `feature-extraction`) que mapea texto, imágenes, vídeo y audio a un espacio vectorial compartido de 768 dimensiones para tareas de recuperación (retrieval), búsqueda semántica y RAG.

El paquete incluye tres artefactos: un backbone de texto cuantizado a Q4_K_M por meeTARA (173 MB), el backbone de texto Q8_0 oficial reempaquetado (310 MB) y un proyector multimodal Q8_0 oficial reempaquetado (555 MB). La conversión original a Q8_0 y el proyector provienen de `ggml-org/embeddinggemma-2-GGUF`; únicamente el Q4_K_M es una cuantización propia realizada con `llama-quantize` sobre el BF16 oficial, sin fine-tuning ni cambios de arquitectura.

La relevancia de esta ficha es práctica: es una alternativa ligera en formato llama.cpp para desplegar embeddings multilingües y multimodales en local, compatible con el ecosistema GGUF y los endpoints estándar, con licencia Apache 2.0. El modelo base completo en su configuración multimodal tiene 740 M de parámetros y 8 K tokens de contexto, frente a los ~271 M de parámetros del backbone de texto que aparece en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (backbone de texto) con proyector multimodal de proyecto; detalles de capas y atención no disponibles |
| Parametros totales | 271.002.648 en el backbone (metadatos del Hub); 740 M en la configuración multimodal completa del modelo upstream |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 8 K tokens de entrada |
| Tipos de cuantizacion | Q4_K_M (backbone de texto), Q8_0 (backbone de texto y proyector multimodal) |
| Idiomas soportados | No disponible de forma explícita; la model card describe el modelo base como multilingüe |
| Licencia | Apache 2.0 (atribución a Google DeepMind) |
| Formato de pesos | GGUF (safetensors no disponible) |

Tamaños de archivo: Q4_K_M 173 MB, Q8_0 310 MB, proyector multimodal Q8_0 555 MB. Tamaño total del repositorio: 1,0 GB.

## Arquitectura y entrenamiento

Se trata de un modelo de embeddings basado en transformer que produce representaciones de 768 dimensiones en un espacio común para texto, imagen, vídeo y audio. El backbone de texto se extrae de la conversión oficial a BF16 de `ggml-org` y se cuantiza a Q4_K_M mediante `llama-quantize`; los archivos Q8_0 y el proyector multimodal son copias exactas reempaquetadas del repositorio oficial, sin recuantizar. No se realizó ningún ajuste fino ni modificación de arquitectura en la distribución de meeTARA.

Los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Tampoco se detallan innovaciones técnicas específicas del backbone más allá del diseño multimodal con proyector y el formato de tareas de recuperación asimétrica (`task: search result | query: ...` para consultas y `title: ... | text: ...` para documentos).

## Capacidades

- Generación de embeddings de texto: representaciones vectoriales de 768 dimensiones con prefijos de tarea para recuperación asimétrica.
- Embeddings multimodales: imágenes, vídeo y audio a través del proyector Q8_0, proyectados al mismo espacio vectorial de 768 dimensiones.
- Recuperación y búsqueda semántica: consultas con formato `SearchQuery` y documentos con formato `Document`.
- Soporte multilingüe (según la descripción del modelo base; lista de idiomas no disponible).
- Contexto de 8 K tokens por entrada, adecuado para pasajes largos y turnos de conversación.
- Ejecución local con llama.cpp mediante el formato GGUF y cuantizaciones reducidas.
- Compatible con endpoints estándar (tag `endpoints_compatible` en el Hub).
- No genera respuestas: es un modelo de extracción de características, no un modelo de chat.

## Casos de uso

- Búsqueda semántica local y RAG: embebe documentos aprobados y almacena los vectores en un índice local (FAISS, Qdrant, Chroma) y, ante una nueva pregunta, recupera los pasajes relevantes para pasarlos a un modelo de chat separado. El Q4_K_M de 173 MB permite desplegarlo en máquinas modestas y sin GPU.
- RAG sobre bases de conocimiento técnicas: el contexto de 8 K tokens permite embeder fragmentos extensos de documentación, manuales o código, reduciendo la fragmentación y la pérdida de contexto en la recuperación.
- Memoria conversacional: embebir turnos previos de una conversación y recuperar los más relevantes para un nuevo mensaje, manteniendo el estado persistente con un modelo específico de embeddings en lugar de un chat model.
- Búsqueda de vídeo y audio en paralelo con texto: usando el proyector Q8_0, las consultas de texto se comparan contra representaciones de imágenes, vídeo y audio en un mismo espacio de 768 dimensiones, lo que permite una búsqueda unificada sin pipelines separados por modalidad.
- Deduplicación y clústeres de documentos: agrupar pasajes similares o detectar duplicados en corpus multilingües mediante similitud de coseno sobre los embeddings.
- Organización de bibliotecas multimedia: etiquetado y clasificación automática de archivos de audio o vídeo por proximidad semántica a una taxonomía de texto predefinida.
- Filtrado previo en pipelines de CI/CD: comparar descripciones de incidencias o mensajes de error contra una base de casos conocidos y recomendar el caso más cercano antes de invocar un modelo de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para Q4_K_M de texto: aproximadamente 0,5–1 GB de memoria en FP16 de activaciones y buffers, dado un archivo de 173 MB; puede ejecutarse íntegramente en CPU.
- Configuración multimodal (Q8_0 + proyector): ~865 MB de pesos, por lo que 1–2 GB de VRAM totales son suficientes en la práctica.
- Incompatibilidad con vLLM para el GGUF; opciones de despliegue: llama.cpp (llama-server), llama-cpp-python, Ollama y bindings compatibles con llama.cpp.
- Ejecutable en GPUs de consumo como RTX 3060/4060 y superiores; en CPU se recomienda al menos 4 hilos y 2–3 GB de RAM.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del hardware, la cuantización y el tamaño del lote.
- El proyector multimodal solo es necesario para entradas multimodales; para texto puro con Q4_K_M no se requiere.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| meeTARA EmbeddingGemma 2 GGUF (Q4_K_M) | 271 M backbone / 740 M multimodal | 8 K | Texto, imagen, vídeo, audio | Q4_K_M, Q8_0 | Apache 2.0 | GGUF en Hugging Face |
| google/embeddinggemma-2 (base) | 740 M multimodal | 8 K | Texto, imagen, vídeo, audio | BF16 (original) | Apache 2.0 | Hugging Face, parámetros completos |
| ggml-org/embeddinggemma-2-GGUF | 740 M equivalente | 8 K | Texto, imagen, vídeo, audio | Q8_0 + proyector | Apache 2.0 | GGUF en Hugging Face |

Rendimiento: no disponible para ninguno de los tres en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce respuestas ni mantiene diálogo; debe combinarse con un modelo de chat y un índice vectorial externo.
- La cuantización Q4_K_M puede degradar la similitud de coseno y la recall de recuperación frente a BF16 o Q8_0; el autor recomienda validar sobre un conjunto de pruebas propio del dominio antes de usar en producción.
- El proyector multimodal solo está disponible en Q8_0; la combinación multimodal no dispone de variante Q4_K_M.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- Riesgo de que las representaciones pierdan precisión en dominios muy específicos (código, jerga técnica, idiomas de bajos recursos); lista de idiomas no disponible para verificar cobertura.
- La licencia del repositorio se declara como Apache 2.0, pero la model card enlaza también la licencia de modelos Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`) como referencia; conviene revisar ambas antes de uso comercial según el modelo base.
- Los archivos Q8_0 y el proyector son reempaquetados del repositorio oficial; el autor proporciona checksums SHA-256 y `provenance.json` para verificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meetara-lab/meetara-embeddinggemma-2-gguf
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Conversión GGUF oficial: https://huggingface.co/ggml-org/embeddinggemma-2-GGUF
- Documentación de EmbeddingGemma: https://ai.google.dev/gemma/docs/embeddinggemma
- Búsqueda de modelos Gemma: https://huggingface.co/models?search=embeddinggemma
- Aplicación meeTARA: https://github.com/rbasina/meetara
- Space meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Gemma: https://ai.google.dev/gemma/docs/gemma_4_license
