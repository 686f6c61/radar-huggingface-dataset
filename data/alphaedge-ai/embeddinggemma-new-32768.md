# alphaedge-ai/embeddinggemma-new-32768

## Resumen

`alphaedge-ai/embeddinggemma-new-32768` es un modelo de embeddings de texto derivado de `google/embeddinggemma-300m`, especializado en la lengua newari (Nepal Bhasa) mediante la tecnica de *trimming* de vocabulario. El autor, alphaedge-ai, ha reducido el vocabulario original de 262.144 tokens a 25.563 tokens, lo que supone una reduccion del 90,25% en el vocabulario y del 59,07% en el numero total de parametros (de 307.581.696 a 125.887.488). A pesar de que el nombre del repositorio indica 32768, el modelo final tiene 25.563 tokens porque el corpus de mineria en newari solo contenia 21.216 tokens distintos.

El modelo se usa con la libreria `sentence-transformers` para tareas de similitud semantica y recuperacion de informacion (pipeline `sentence-similarity`). Su proposito es ofrecer un encoder de texto ligero y especializado en newari, un idioma de bajos recursos, manteniendo la arquitectura y el comportamiento del modelo base EmbeddingGemma de Google. Al reducir el vocabulario a los tokens relevantes para newari, se disminuye el tamano del modelo y se facilita su despliegue en entornos con recursos limitados, a costa de perder cobertura en otros idiomas.

La relevancia actual radica en que demuestra una metodologia reproducible (trimming) para adaptar modelos de embeddings multilingues a idiomas de bajos recursos sin reentrenar desde cero, reduciendo el coste computacional y de almacenamiento. El modelo esta publicado bajo licencia Gemma y no esta afiliado ni respaldado por Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer encoder, derivado de google/embeddinggemma-300m) |
| Parametros totales | 125.887.488 (metadatos del Hub: 121.168.896) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | newari (etiqueta de idioma: `new`) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un encoder de texto basado en la arquitectura `gemma3_text` disenado para generar representaciones vectoriales de frases y documentos. Sobre ese modelo base se aplica la tecnica de *trimming* descrita en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario del tokenizador a los tokens presentes en un corpus de mineria del idioma objetivo, conservando ademas los tokens especiales, los tokens de fallback de bytes y los tokens intermedios de merge BPE necesarios para reproducir el vocabulario final.

El corpus de mineria utilizado es `lbourdois/fineweb-2-trimming`, con 89.471 textos en newari. De ellos se extrajeron 21.216 tokens distintos; junto con los tokens especiales y de soporte se llego a 25.563 tokens. El vocabulario original de 262.144 tokens se reduce asi un 90,25%, y el modelo pasa de 307.581.696 a 125.887.488 parametros (reduccion del 59,07%). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni si hubo etapas de RLHF o DPO; la model card no detalla estos datos.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion (`sentence-similarity`).
- Codificacion separada de consultas y documentos mediante `encode_query` y `encode_document`.
- Calculo de similitudes y ranking entre consultas y documentos con `model.similarity`.
- Especializacion en la lengua newari (Nepal Bhasa), con vocabulario adaptado a ese idioma.
- Integracion con `sentence-transformers` y con Text Embeddings Inference (`text-embeddings-inference`), lo que permite despliegue como endpoint compatible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo de embeddings, no generativo).
- Capacidades multilingues: limitadas al idioma newari tras el trimming; no disponible para otros idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Busqueda semantica en newari: el modelo genera embeddings de consultas y documentos en newari para construir un indice vectorial y recuperar los fragmentos mas relevantes por similitud coseno. Es adecuado porque su vocabulario esta adaptado al idioma y reduce el tamano del modelo frente al original.
- Sistemas de preguntas y respuestas sobre corpus en newari: se indexan pasajes de un corpus (por ejemplo, articulos o documentacion) y se recuperan los mas cercanos a la pregunta del usuario antes de pasarlos a un modelo generativo.
- Clasificacion y agrupacion de textos en newari: los embeddings permiten clustering de noticias o documentos y clasificacion por similitud con prototipos, sin necesidad de entrenar un clasificador desde cero.
- Deduplicacion de contenidos en newari: comparar embeddings de documentos para detectar duplicados o casi duplicados en un corpus, usando la similitud entre vectores.
- Recomendacion de contenido: calcular la similitud entre el historial de lectura de un usuario y el catalogo de articulos en newari para sugerir contenidos relacionados.
- Integracion en pipelines de RAG para idiomas de bajos recursos: el modelo actua como retriever ligero en un sistema de generacion aumentada por recuperacion, desplegado con Text Embeddings Inference y consumido como endpoint compatible.
- Analisis de opinion y moderacion basica: agrupar mensajes por similitud semantica para detectar temas recurrentes o contenido duplicado en foros y redes en newari.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 125.887.488 parametros (aproximadamente 126 M). En precision FP32 ocuparia unos 0,5 GB de pesos; en FP16 unos 0,25 GB; en cuantizacion de 8 bits unos 0,13 GB. El tamano del repositorio en el Hub es de 0,5 GB.
- GPU recomendadas: al ser un encoder pequeno, puede ejecutarse en GPU consumer como RTX 3060, RTX 4070 o RTX 4090, asi como en GPUs de datacenter (A100, H100) para cargas de alto throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers` (Python), Text Embeddings Inference (TEI) para servir como endpoint compatible, y despliegue en CPU o GPU segun la latencia requerida.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-new-32768 | 125.887.488 | 25.563 tokens | no disponible | newari | gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | 262.144 tokens | no disponible | multilingue | gemma | Hugging Face |
| Otros modelos de embeddings para idiomas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo es un 59,07% mas pequeno en parametros y un 90,25% mas pequeno en vocabulario que su modelo base, a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks para comparar el rendimiento en newari frente a alternativas.

## Limitaciones y advertencias

- El trimming del vocabulario elimina la mayor parte de tokens de otros idiomas, por lo que el modelo no es adecuado para tareas multilingues fuera del newari.
- El nombre del repositorio (32768) no coincide con el vocabulario real (25.563 tokens); hay que tenerlo en cuenta al configurar el tokenizador y los pipelines.
- Riesgo de alucinacion: no aplica directamente porque es un modelo de embeddings y no genera texto; sin embargo, la calidad de la recuperacion depende de la representacion semantica y puede degradarse en dominios fuera del corpus de mineria.
- Sesgos conocidos: no disponible; el modelo hereda los sesgos del modelo base y del corpus de mineria `lbourdois/fineweb-2-trimming`.
- Restricciones de licencia: uso gobernado por los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial y redistribucion. El modelo no esta afiliado ni respaldado por Google.
- Caveat para produccion: al ser un modelo derivado y con pocas descargas (40) y 0 likes en el Hub, conviene validar su calidad en el dominio concreto antes de desplegarlo.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre cuantizaciones oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-new-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv): https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
