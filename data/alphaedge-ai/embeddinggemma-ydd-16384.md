# alphaedge-ai/embeddinggemma-ydd-16384

## Resumen

`alphaedge-ai/embeddinggemma-ydd-16384` es un modelo de embeddings de texto para similitud semantica en yiddish, derivado de `google/embeddinggemma-300m` mediante la tecnica de *trimming* (reduccion del vocabulario). El autor, `alphaedge-ai`, reduce el vocabulario original de 262.144 tokens a 16.384 (un 93,75 % menos), lo que rebaja el total de parametros de 307.581.696 a 118.838.016 (un 61,36 % menos) y el tamano del repositorio a unos 0,5 GB.

El modelo conserva la arquitectura `gemma3_text` del original y se distribuye en formato `safetensors` para su uso con `sentence-transformers`. Su relevancia radica en ofrecer una alternativa ligera y especializada para tareas de recuperacion y busqueda semantica en un idioma de bajos recursos como el yiddish, con un coste de almacenamiento e inferencia muy inferior al del modelo base.

La mineria del vocabulario se realizo sobre 125.061 textos del dataset `lbourdois/fineweb-2-trimming`. El modelo esta etiquetado con el idioma `ydd` (yiddish) y se publica bajo la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer encoder, derivado de google/embeddinggemma-300m) |
| Parametros totales | 118.838.016 (modelo recortado); 114.119.424 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se etiqueta como `quantized`) |
| Idiomas soportados | yiddish (`ydd`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un modelo de embeddings de texto de la familia Gemma 3 con arquitectura `gemma3_text`. Sobre esa base se aplica la tecnica de *trimming* descrita en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario del tokenizador de 262.144 a 16.384 tokens, eliminando los tokens poco relevantes para el yiddish, y se recortan las matrices de embedding correspondientes. El resultado es un modelo de 118.838.016 parametros frente a los 307.581.696 del original.

La seleccion de tokens se realizo mediante mineria sobre 125.061 textos del dataset `lbourdois/fineweb-2-trimming`. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla del propio proceso de trimming.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion.
- Soporte de `encode_query` y `encode_document` mediante `sentence-transformers`, orientado a busqueda query-documento.
- Calculo de similitudes entre embeddings para ranking de documentos.
- Especializacion en yiddish (`ydd`) gracias al vocabulario recortado.
- Compatible con `text-embeddings-inference` y endpoints compatibles del Hub.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; se trata exclusivamente de un modelo de embeddings.

## Casos de uso

- Busqueda semantica en yiddish: indexar un corpus de documentos en yiddish y recuperar los fragmentos mas relevantes para una consulta mediante `encode_query` y `encode_document` con `model.similarity`.
- Sistemas de preguntas y respuestas sobre documentacion en yiddish: generar embeddings de fragmentos y emparejarlos con la pregunta del usuario para alimentar un pipeline RAG.
- Deduplicacion de textos en yiddish: calcular similitudes entre embeddings para detectar documentos o parrafos duplicados o casi duplicados en un corpus.
- Clasificacion y agrupamiento de textos: usar los embeddings como caracteristicas para clustering o clasificacion de documentos en yiddish.
- Moderacion o filtrado de contenido: comparar embeddings de mensajes con embeddings de referencia para detectar contenido similar a patrones conocidos.
- Despliegue ligero en produccion: al ocupar unos 0,5 GB y 118,8 M de parametros, puede servirse con `text-embeddings-inference` en infraestructura modesta para servicios de recuperacion en yiddish.
- Recomendacion de contenido: generar embeddings de articulos o publicaciones en yiddish y recomendar items similares a partir de la similitud coseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 118,8 M de parametros en safetensors (repo de 0,5 GB), la inferencia en precision completa requiere del orden de 0,5 GB de memoria, y menos con cuantizacion.
- GPU recomendadas: no disponible; por tamano, el modelo cabe en GPUs consumer de gama media y baja.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1 GB de VRAM libre, aunque no se proporcionan datos oficiales.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` y endpoints compatibles del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-ydd-16384 | 118.838.016 | no disponible | yiddish (`ydd`) | Gemma | Version recortada del base, vocabulario de 16.384 tokens |
| google/embeddinggemma-300m | 307.581.696 | no disponible | multilingue | Gemma | Modelo base original, vocabulario de 262.144 tokens |
| Otros modelos de embeddings para yiddish | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El recorte de vocabulario a 16.384 tokens puede degradar la calidad en textos con caracteres o terminos fuera del vocabulario seleccionado, incluso dentro del yiddish.
- No se han publicado benchmarks que permitan verificar la calidad de los embeddings frente al modelo base.
- El modelo esta especializado en yiddish; su uso en otros idiomas no esta soportado ni documentado.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero los resultados de similitud pueden ser poco fiables en dominios o registros alejados de los datos de mineria.
- La licencia Gemma Terms of Use impone restricciones de uso; es necesario revisar sus condiciones antes de un uso comercial.
- El modelo no esta afiliado ni respaldado por Google, segun indica la model card.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre cuantizaciones disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-ydd-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
