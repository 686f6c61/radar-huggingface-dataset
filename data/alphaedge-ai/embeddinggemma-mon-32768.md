# alphaedge-ai/embeddinggemma-mon-32768

## Resumen

embeddinggemma-mon-32768 es un modelo de embeddings de frases derivado de google/embeddinggemma-300m, publicado por el usuario alphaedge-ai. Se trata de una version "trimmed" (recortada) del modelo original, optimizada especificamente para el idioma mongol (codigo `mn`) mediante la reduccion del vocabulario del tokenizador de 262.144 a 32.768 tokens, lo que reduce el tamano del modelo en un 57,27 % (de 307.581.696 a 131.420.928 parametros).

El modelo conserva la arquitectura Gemma 3 de texto del original y se distribuye en formato safetensors bajo la libreria sentence-transformers, con un pipeline de similitud de frases (sentence-similarity). Su proposito es generar representaciones vectoriales densas de textos en mongol para tareas de recuperacion, busqueda semantica y clustering, con una huella de memoria y almacenamiento mucho menor que el modelo base.

Es relevante porque demuestra una tecnica practica de compresion de modelos de embeddings para idiomas de bajos recursos: al reducir el vocabulario a los tokens realmente utiles para el mongol, se obtiene un modelo mas ligero y rapido de desplegar sin necesidad de reentrenar desde cero. El modelo base cuenta con 126.702.336 parametros de pesos completos segun los metadatos del Hub, y el repositorio ocupa aproximadamente 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text) |
| Parametros totales | 131.420.928 (segun model card); 126.702.336 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag indica relacion "quantized" con el modelo base) |
| Idiomas soportados | mongol (mn) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un modelo de embeddings de texto basado en la arquitectura Gemma 3 de texto (gemma3_text). La modificacion principal consiste en el recorte del vocabulario del tokenizador: se pasa de 262.144 tokens a 32.768 tokens, una reduccion del 87,50 %. Para seleccionar los tokens que se conservan se utilizo un proceso de "mining" sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming, orientado al idioma mongol.

Como consecuencia del recorte de vocabulario, el numero de parametros del modelo baja de 307.581.696 a 131.420.928 (reduccion del 57,27 %). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni sobre si se aplico RLHF o DPO. Tampoco se detalla si el recorte va acompanado de un ajuste fino posterior de los pesos de embedding restantes.

## Capacidades

- Generacion de embeddings de frases y documentos en mongol para tareas de similitud semantica.
- Recuperacion de informacion y ranking de documentos mediante similitud coseno entre query y documentos (metodos `encode_query`, `encode_document` y `similarity` de sentence-transformers).
- Busqueda semantica y clustering de textos en mongol.
- Compatible con text-embeddings-inference y con endpoints compatibles del Hub.
- Soporte multilingue limitado al idioma mongol (etiqueta `mn`); no se declaran otros idiomas.
- No se declaran capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Busqueda semantica en mongol: indexar un corpus de documentos en mongol con `encode_document` y consultar con `encode_query` para recuperar los fragmentos mas relevantes por similitud coseno; el modelo es adecuado por su tamano reducido y su especializacion en el idioma.
- Motor de recuperacion aumentada (RAG) para asistentes en mongol: generar embeddings de chunks de conocimiento y de preguntas de usuario para alimentar un pipeline RAG con un modelo generador; la reduccion del 57,27 % en parametros facilita el despliegue en infraestructura modesta.
- Deduplicacion y clustering de documentos: agrupar noticias, articulos o registros en mongol por similitud de embeddings para detectar duplicados o temas recurrentes.
- Clasificacion de textos por similitud: asignar etiquetas comparando el embedding de un texto con embeddings de prototipos por categoria, sin necesidad de entrenar un clasificador supervisado.
- Sistemas de recomendacion de contenido en mongol: calcular similitud entre el perfil o historial del usuario y el catalogo de articulos para ordenar recomendaciones.
- Moderacion o filtrado semantico: comparar mensajes entrantes con embeddings de referencia de contenido no deseado para priorizar revisiones.
- Evaluacion de calidad de traduccion o parafraseo: medir la similitud semantica entre un texto original en mongol y su traduccion o reformulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 131 millones de parametros en safetensors, la inferencia en precision completa (fp32) requiere del orden de 0,5 GB de pesos; en fp16/bf16 aproximadamente 0,26 GB. No se proporcionan cifras oficiales de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo es apto para GPUs consumer de gama media y para ejecucion en CPU.
- Cabe en GPU consumer: si, por el tamano reducido del modelo (repo de 0,5 GB), aunque no se especifican modelos concretos.
- Opciones de despliegue: sentence-transformers (libreria declarada), text-embeddings-inference y endpoints compatibles del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| embeddinggemma-mon-32768 | 131.420.928 | 32.768 | no disponible | mn | gemma |
| google/embeddinggemma-300m (base) | 307.581.696 | 262.144 | no disponible | multilingue (segun modelo base) | gemma |

No se dispone de informacion sobre otros modelos comparables en la documentacion proporcionada. La comparativa principal es frente al modelo base: el modelo recortado reduce el vocabulario un 87,50 % y los parametros un 57,27 %, a cambio de limitar el soporte al idioma mongol.

## Limitaciones y advertencias

- El modelo esta especializado unicamente en mongol; su rendimiento en otros idiomas no esta garantizado y probablemente sea degradado tras el recorte de vocabulario.
- El recorte de vocabulario puede degradar la calidad de los embeddings frente al modelo base; no se han publicado benchmarks que cuantifiquen la perdida.
- Riesgo de alucinacion: no aplica directamente a un modelo de embeddings, pero los vectores generados pueden reflejar sesgos del corpus de minado (200.000 textos de fineweb-2-trimming).
- Restricciones de licencia: el uso se rige por los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial. El modelo no esta afiliado ni respaldado por Google.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre tipos de cuantizacion probados.
- El modelo tiene un numero muy bajo de descargas (24) y 0 likes, por lo que no cuenta con validacion comunitaria extensa.
- No se declaran capacidades de generacion de texto, tool calling ni agentes; su uso debe limitarse a generacion de embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-mon-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
