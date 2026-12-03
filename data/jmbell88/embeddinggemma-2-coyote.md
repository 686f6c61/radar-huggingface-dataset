# jmbell88/EmbeddingGemma-2-Coyote

## Resumen

EmbeddingGemma-2-Coyote es una redistribución sin modificaciones de `google/embeddinggemma-2`, el modelo de embeddings de Google DeepMind, publicada por el usuario jmbell88 para que la aplicación de escritorio Mimir pueda descargar su modelo de embeddings desde la misma cuenta que sus modelos de chat. No se trata de un fine-tuning ni de una versión cuantizada: el autor declara explícitamente que `model.safetensors` y `tokenizer.json` conservan los mismos hashes SHA-256 que los ficheros del repositorio original de Google.

El modelo resuelve tareas de representación vectorial de texto (feature-extraction y similitud semántica entre frases), produciendo embeddings de 768 dimensiones mediante mean pooling. Con 744.371.512 parámetros en BF16 y un repositorio de 1,5 GB, es un modelo compacto orientado a búsqueda semántica, RAG y clustering de documentos.

Su relevancia es limitada para la comunidad general: el propio autor advierte que la copia existe únicamente para el motor de inferencia privado Coyote, que solo funciona en GPUs NVIDIA de la serie RTX 50, y que no está pensada para llama.cpp, vLLM, Transformers, Sentence Transformers, SGLang, TGI, Ollama ni LM Studio. Para cualquier uso ajeno a Mimir, la recomendación del autor es acudir al release original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `embedding_gemma2` (`EmbeddingGemma2Model`), según `config.json` |
| Parametros totales | 744.371.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | ninguno; el build es BF16 sin cuantizar (no existe `hf_quant_config.json`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma de Google) |
| Formato de pesos | safetensors (BF16); `model.safetensors` ocupa 1,49 GB |
| Dimension de embedding | 768 (`embedding_dim`), mean pooling |
| Tamano del repositorio | 1,5 GB |
| Pipeline | feature-extraction |
| Modelo base | `google/embeddinggemma-2` |

## Arquitectura y entrenamiento

La arquitectura declarada en `config.json` es `embedding_gemma2`, implementada como `EmbeddingGemma2Model`, es decir, un transformer encoder adaptado a la producción de embeddings. La salida es un vector de 768 dimensiones obtenido por mean pooling sobre las representaciones del modelo. El repositorio incluye además `chat_template.jinja`, `processor_config.json` y `preprocessor_config.json`, lo que sugiere soporte de plantilla de conversación y de preprocesado multimodal en el diseño original, aunque el catálogo de Mimir marca imágenes y audio como no utilizados.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que el autor remite a la model card de Google para todos los detalles de entrenamiento y capacidades. La única innovación técnica mencionada de forma indirecta es la truncación Matryoshka, citada como característica del modelo original a consultar en la documentación de Google, no descrita en este repositorio.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones con mean pooling, orientados a similitud semántica y recuperación de información.
- Similitud entre frases (etiqueta `sentence-similarity`), apta para búsqueda semántica y deduplicación.
- Truncación Matryoshka, según la model card original de Google (no documentada en este repositorio).
- Prefijos de tarea, según la model card original de Google.
- Otros tipos de entrada contemplados en el diseño original (procesadores incluidos en el repo), aunque Mimir solo usa texto.
- No es un modelo generativo: no produce texto, no soporta tool calling, no implementa razonamiento multi-paso ni modo thinking.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda semántica en la aplicación Mimir: Coyote carga el modelo para calcular embeddings de los documentos del usuario y recuperar fragmentos relevantes por similitud de coseno, que es el uso previsto y único soportado por el autor.
- Indexación de notas y ficheros locales en escritorio: al ejecutarse en una GPU RTX 50 con unos 1,8 GiB de VRAM, permite mantener un índice vectorial en memoria junto al resto de la aplicación sin desplazar a los modelos de chat.
- Deduplicación de contenido en un corpus personal: los embeddings de 768 dimensiones permiten agrupar documentos casi idénticos mediante umbrales de similitud.
- Clustering temático de documentos: agrupar notas o correos por tema usando k-means sobre los vectores generados.
- Filtrado previo en pipelines RAG locales: usar el modelo como retriever de primera etapa antes de pasar los fragmentos a un modelo generativo.
- Clasificación de texto por vecino más cercano: etiquetar consultas o tickets comparándolos contra un conjunto de ejemplos etiquetados previamente embebidos.
- Evaluación de la calidad de recuperación: servir como referencia BF16 sin cuantizar para comparar contra versiones cuantizadas del mismo modelo en experimentos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite explícitamente a la model card de `google/embeddinggemma-2` para consultar los resultados de evaluación del modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GiB según la documentación de Coyote, cifra no re-medida por el autor.
- GPU soportadas: exclusivamente NVIDIA RTX serie 50; Coyote no funciona en otras generaciones.
- Cabe en GPU de consumo: sí, en tarjetas RTX 50 de consumo, que es el único entorno soportado.
- Opciones de despliegue: únicamente el motor Coyote dentro de la aplicación Mimir. El autor declara no dar soporte a llama.cpp, vLLM, Transformers, Sentence Transformers, SGLang, TGI, Ollama ni LM Studio.
- Latencia y throughput: no disponibles.
- Almacenamiento: 1,5 GB de repositorio, de los cuales `model.safetensors` son 1,49 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma-2-Coyote | 744.371.512 | no disponible | 768 | Apache 2.0 | Solo Mimir/Coyote, RTX 50 |
| google/embeddinggemma-2 | 744.371.512 (mismo build) | no disponible | 768 | Apache 2.0 | Hugging Face, uso general |
| Otros modelos de embeddings de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es contra el propio modelo original: este repositorio es idéntico en pesos y tokenizador, por lo que el rendimiento es el mismo, pero la disponibilidad y el soporte de motores de inferencia son mucho más restringidos en la copia Coyote.

## Limitaciones y advertencias

- El autor restringe el uso a Coyote y Mimir; no se ofrece soporte para otros motores de inferencia.
- Solo funciona en GPUs NVIDIA RTX serie 50, lo que excluye A100, H100, RTX 4090 y generaciones anteriores.
- No es un modelo generativo: no puede usarse para chat, código, matemáticas ni razonamiento; solo produce embeddings.
- Sesgos conocidos: no disponibles en la información proporcionada; hay que consultar la model card de Google.
- Riesgo de alucinación: no aplica a la generación de texto, pero los embeddings pueden producir similitudes engañosas en dominios fuera de distribución.
- Limitaciones de contexto e idioma: no disponibles; el repositorio no documenta ventana máxima ni cobertura lingüística.
- Licencia: Apache 2.0 según el autor, aunque el enlace de licencia apunta a la página de licencia de Gemma de Google; conviene verificar los términos aplicables antes de un uso comercial.
- La cifra de VRAM (1,8 GiB) procede de la documentación de Coyote y no ha sido re-medida por el autor.
- El repositorio tiene 36 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jmbell88/EmbeddingGemma-2-Coyote
- Modelo original: https://huggingface.co/google/embeddinggemma-2
- Página de licencia enlazada por el autor: https://ai.google.dev/gemma/docs/gemma_4_license
