# alphaedge-ai/embeddinggemma-mya-32768

## Resumen

`embeddinggemma-mya-32768` es un modelo de embeddings de texto derivado de `google/embeddinggemma-300m`, publicado por el usuario `alphaedge-ai` y optimizado para el idioma birmano (codigo `my`). Se ha obtenido mediante la tecnica de *trimming* de vocabulario: se reduce el vocabulario original de 262.144 tokens a 32.768 tokens, lo que elimina el 87,50% de las entradas del vocabulario y reduce el numero de parametros del modelo en un 57,27% (de unos 307,6 millones a unos 131,4 millones).

El modelo conserva la arquitectura `gemma3_text` del modelo base y se distribuye como un modelo de `sentence-transformers` para la tarea de similitud de frases (`sentence-similarity`). Su proposito es generar representaciones vectoriales densas de textos en birmano para busqueda semantica, recuperacion de informacion y clasificacion, con un coste de inferencia y de almacenamiento notablemente menor que el modelo original.

Es relevante porque el birmano es un idioma de bajos recursos en el ecosistema de embeddings, y este modelo demuestra que el recorte de vocabulario permite adaptar un modelo multilingue grande a un idioma concreto manteniendo una fraccion del tamano original. El repositorio ocupa 0,5 GB y el modelo tiene 27 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer, modelo base `google/embeddinggemma-300m`) |
| Parametros totales | 131.420.928 (segun model card); 126.702.336 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base se distribuye en safetensors; el tag indica `base_model:quantized`) |
| Idiomas soportados | birmano (`my`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un modelo de embeddings de texto de la familia Gemma 3 con arquitectura `gemma3_text`. La modificacion principal es el *trimming* de vocabulario: se seleccionan las 32.768 entradas mas relevantes para el birmano a partir de un conjunto de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y se recortan las matrices de embedding y de proyeccion de salida en consecuencia. El resultado conserva la profundidad y las dimensiones internas del transformer, pero reduce drasticamente el numero de parametros asociados al vocabulario.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original, ni sobre si se aplico RLHF, DPO u otra fase de alineamiento. El metodo de trimming esta documentado en el blog de Hugging Face "Introduction to trimming" (2026) y el modelo base en el paper arXiv:2509.20354 ("EmbeddingGemma: Powerful and Lightweight Text Representations").

## Capacidades

- Generacion de embeddings de texto densos para similitud de frases (`sentence-similarity`).
- Codificacion diferenciada de consultas y documentos mediante `encode_query` y `encode_document`, disenada para tareas de recuperacion.
- Calculo de similitudes y ranking de documentos (`model.similarity`).
- Soporte de inferencia con `sentence-transformers` y con `text-embeddings-inference` (tag `text-embeddings-inference` y `endpoints_compatible`).
- Especializacion en birmano (`my`); no se declaran otros idiomas.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio.

## Casos de uso

- Busqueda semantica en birmano: indexar documentos en birmano con `encode_document` y consultar con `encode_query` para recuperar los fragmentos mas relevantes por similitud coseno, aprovechando que el modelo esta especializado en ese idioma.
- Recuperacion aumentada por generacion (RAG) para asistentes en birmano: usar el modelo como componente de recuperacion en un pipeline RAG, con un coste de memoria y latencia reducido frente al modelo base de 300M.
- Clasificacion de textos en birmano: generar embeddings de noticias, reseñas o mensajes y entrenar un clasificador ligero (regresion logistica, SVM) sobre ellos para tareas de moderacion o etiquetado.
- Deduplicacion y agrupacion de contenidos: calcular embeddings de un corpus en birmano y agrupar documentos casi identicos o detectar duplicados en bases de datos editoriales.
- Sistemas de recomendacion de contenido: representar articulos o publicaciones en birmano y recomendar items similares a partir de la similitud entre embeddings.
- Busqueda interna en aplicaciones empresariales: integrar el modelo en un endpoint compatible con `text-embeddings-inference` para ofrecer busqueda semantica sobre documentacion interna en birmano.
- Analisis de similitud entre consultas y respuestas: medir la cercania semantica entre preguntas y respuestas en conjuntos de datos de evaluacion en birmano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene unos 126-131 millones de parametros. En precision FP32 (4 bytes por parametro) ocuparia aproximadamente 0,5 GB; en FP16/BF16 unos 0,25 GB; en cuantizacion de 8 bits unos 0,13 GB. El repositorio completo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. El modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100, H100 y similares; tambien puede ejecutarse en CPU para cargas por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: `sentence-transformers` (libreria declarada), `text-embeddings-inference` (tag `text-embeddings-inference` y `endpoints_compatible`), y en general cualquier runtime que cargue safetensors. No se declara soporte explicito de GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-mya-32768` | ~131,4M (model card) / ~126,7M (Hub) | no disponible | birmano (`my`) | Gemma Terms of Use | Version recortada del vocabulario de `embeddinggemma-300m` para birmano |
| `google/embeddinggemma-300m` | ~307,6M | no disponible | multilingue (segun modelo base) | Gemma Terms of Use | Modelo base original, sin recorte de vocabulario |
| Otros modelos de embeddings para birmano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El recorte de vocabulario a 32.768 tokens puede degradar la cobertura de caracteres, subpalabras o terminos poco frecuentes en birmano; no se han publicado evaluaciones que cuantifiquen esta perdida.
- El modelo esta especializado exclusivamente en birmano (`my`); su rendimiento en otros idiomas no esta garantizado y probablemente sea pobre tras el trimming.
- No se dispone de datos de benchmarks, por lo que no se puede verificar su calidad frente al modelo base ni frente a alternativas.
- La licencia es Gemma Terms of Use: su uso comercial esta sujeto a dichos terminos y el modelo no esta afiliado ni respaldado por Google.
- El modelo se distribuye con muy pocas descargas (27) y 0 likes, lo que indica poca validacion por parte de la comunidad.
- No se declara la longitud de contexto soportada; para documentos largos habra que trocear el texto en fragmentos.
- Al ser un modelo de embeddings, no genera texto ni razona: no debe usarse para tareas generativas.
- Riesgo de sesgos y alucinacion: no disponible en la informacion proporcionada; al tratarse de un modelo de representacion, el riesgo principal es la recuperacion de documentos irrelevantes si los embeddings no discriminan bien.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-mya-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
