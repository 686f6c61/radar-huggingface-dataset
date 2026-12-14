# alphaedge-ai/embeddinggemma-uzs-32768

## Resumen

`embeddinggemma-uzs-32768` es un modelo de embeddings de texto derivado de `google/embeddinggemma-300m`, publicado por el usuario `alphaedge-ai`. Se ha obtenido mediante la tecnica de *trimming* (reduccion del vocabulario) aplicada al modelo base, recortando el vocabulario de 262.144 tokens a 32.768 tokens, lo que reduce el numero de parametros de 307.581.696 a 131.420.928 (un 57,27% menos) y el tamano del repositorio a unos 0,5 GB. El modelo esta especializado en el idioma uzbeko (codigo `uzs`).

El modelo resuelve la tarea de *sentence-similarity*: convierte consultas y documentos en vectores densos comparables mediante similitud coseno, lo que permite construir sistemas de busqueda semantica, RAG o agrupacion de documentos en uzbeko con un coste computacional y de almacenamiento muy inferior al del modelo original. Es relevante porque demuestra como el recorte de vocabulario puede adaptar un modelo multilingue grande a un idioma concreto manteniendo una arquitectura transformer compacta (familia Gemma 3 text) y un formato directamente compatible con `sentence-transformers` y Text Embeddings Inference.

La ficha se basa unicamente en los metadatos del Hub y la model card publicada; no se dispone de informacion sobre datos de entrenamiento adicionales, benchmarks ni hiperparametros de inferencia mas alla de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3 text, `gemma3_text`) |
| Parametros totales | 131.420.928 segun la model card (126.702.336 segun metadatos del Hub) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base es `google/embeddinggemma-300m`, relacion `quantized`) |
| Idiomas soportados | Uzbeko (`uzs`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |
| Dimension del vocabulario | 32.768 tokens (frente a 262.144 del original) |
| Tamano del repositorio | 0,5 GB |
| Pipeline | `sentence-similarity` |
| Libreria | `sentence-transformers` |
| Modelo base | `google/embeddinggemma-300m` |
| Dataset de minado | `lbourdois/fineweb-2-trimming` (20.805 textos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de `google/embeddinggemma-300m`, un modelo de embeddings de la familia Gemma 3 text disenado para generar representaciones de texto densas. La modificacion principal es el *trimming*: se ha reducido el vocabulario de 262.144 a 32.768 tokens, eliminando el 87,50% de las entradas del vocabulario original y recortando las matrices de embedding asociadas. El proceso se apoya en un conjunto de 20.805 textos en uzbeko extraidos del dataset `lbourdois/fineweb-2-trimming`, que se utilizan para determinar que tokens del vocabulario original son relevantes para el idioma y cuales pueden descartarse.

El resultado es un modelo un 57,27% mas pequeno en numero de parametros, con los pesos almacenados en `safetensors` y una relacion `quantized` respecto al modelo base en los metadatos del Hub. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion completa del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO; la model card no detalla hiperparametros de entrenamiento ni el procedimiento exacto de poda mas alla de la referencia al blog de trimming. La innovacion tecnica destacable es precisamente el metodo de trimming, que permite especializar un modelo multilingue a un idioma concreto reduciendo drasticamente el coste de almacenamiento y computo.

## Capacidades

- Generacion de embeddings de texto para tareas de similitud semantica (`sentence-similarity`).
- Codificacion diferenciada de consultas y documentos mediante `encode_query` y `encode_document`.
- Calculo de similitudes y rankings entre consultas y documentos con `model.similarity`.
- Especializacion en uzbeko (`uzs`), con vocabulario reducido a 32.768 tokens orientado a ese idioma.
- Integracion con la libreria `sentence-transformers` y con Text Embeddings Inference (`text-embeddings-inference`).
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- No se describe soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; el modelo es exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en uzbeko: el modelo codifica consultas y documentos en vectores comparables, permitiendo construir un motor de busqueda que recupere documentos relevantes por similitud coseno en lugar de coincidencia exacta de palabras, con un coste de almacenamiento reducido gracias al vocabulario de 32.768 tokens.
- Sistemas RAG (generacion aumentada por recuperacion) para uzbeko: se usa para indexar una base de conocimiento en uzbeko y recuperar los fragmentos mas relevantes antes de pasarlos a un modelo generativo, aprovechando la API `encode_query`/`encode_document` de `sentence-transformers`.
- Agrupacion y deduplicacion de documentos: los embeddings permiten agrupar noticias, articulos o tickets en uzbeko por similitud tematica y detectar duplicados cercanos mediante clustering sobre los vectores generados.
- Clasificacion de textos por similitud con prototipos: se pueden codificar etiquetas o ejemplos representativos y asignar a cada texto nuevo la clase mas cercana, sin necesidad de entrenar un clasificador supervisado.
- Moderacion y filtrado de contenido: comparando los embeddings de mensajes entrantes con embeddings de referencia de contenido no deseado se puede priorizar la revision manual de casos sospechosos.
- Recomendacion de contenido: en un catalogo de articulos o publicaciones en uzbeko, los embeddings permiten calcular articulos similares a uno dado y construir un sistema de recomendacion basado en contenido.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB y tener 131,4 millones de parametros, el modelo puede servirse en infraestructura modesta mediante Text Embeddings Inference o `sentence-transformers`, lo que facilita su uso en produccion para idiomas de bajos recursos como el uzbeko.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 131,4 millones de parametros en safetensors y un repositorio de 0,5 GB, la inferencia en precision completa requiere del orden de 0,5-1 GB de memoria, y menos con cuantizacion (no se documentan formatos de cuantizacion concretos).
- GPU recomendadas: no se especifican; por tamano, el modelo es apto para GPU consumer y para CPU.
- Cabe en GPU consumer: si, por su tamano reducido (131,4 millones de parametros), aunque no se indica una lista concreta de tarjetas.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (`text-embeddings-inference`) y endpoints compatibles del Hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-uzs-32768` | 131.420.928 (model card) / 126.702.336 (Hub) | 32.768 | Uzbeko (`uzs`) | Gemma Terms of Use | Version trimmed del base, 57,27% mas pequena |
| `google/embeddinggemma-300m` | 307.581.696 | 262.144 | Multilingue | Gemma Terms of Use | Modelo base original |
| Otros modelos de embeddings en uzbeko | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables |

La comparativa se limita al modelo base, ya que no se proporcionan datos de otros modelos de embeddings especializados en uzbeko ni resultados de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en uzbeko (`uzs`); su uso en otros idiomas no esta garantizado y probablemente degrade la calidad de los embeddings.
- El recorte de vocabulario al 87,50% puede perder cobertura de tokens poco frecuentes o de caracteres especiales, lo que puede afectar a la calidad en dominios muy especificos.
- No se han publicado benchmarks que validen el rendimiento del modelo trimmed frente al original; se desconoce la perdida de calidad introducida por el trimming.
- Riesgo de alucinacion no aplica directamente por ser un modelo de embeddings, pero los vectores pueden no reflejar matices semanticos finos en textos ambiguos.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; el modelo no esta afiliado ni respaldado por Google.
- El modelo tiene muy pocas descargas (6) y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- No se documentan la longitud de contexto ni los tipos de cuantizacion soportados, lo que dificulta planificar despliegues en produccion.
- Los metadatos del Hub (126.702.336 parametros) y la model card (131.420.928 parametros) no coinciden; conviene verificar el conteo real antes de dimensionar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-uzs-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv:2509.20354): https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
