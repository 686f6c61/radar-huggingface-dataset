# codingFriends/multilingual-e5-small-coreml

## Resumen

`codingFriends/multilingual-e5-small-coreml` es la conversión a Core ML del modelo de embeddings de frases `intfloat/multilingual-e5-small` de Microsoft, publicada por el usuario codingFriends para su uso en la aplicación macOS Synpose. Se trata de un encoder de tipo transformer (familia E5, "EmbEddings from bidirectional Encoder rEpresentations") que transforma textos en vectores densos de 384 dimensiones aptos para búsqueda semántica, recuperación de información y clustering, sin generar texto.

El modelo no es un LLM generativo: su única salida es un embedding. La conversión está optimizada para ejecutarse casi por completo en el Neural Engine de Apple, en formato FP16 y como `mlprogram` para macOS 15, con entradas fijas de `input_ids` y `attention_mask` de forma `[1, 512]`. El repositorio ocupa aproximadamente 0,3 GB y mantiene la licencia MIT del modelo original.

Su relevancia radica en que permite ejecutar búsqueda semántica multilingüe en local, sin conexión y con bajo consumo, dentro del ecosistema Apple; el modelo base E5-small es una referencia habitual por su equilibrio entre tamaño (unos 118 millones de parámetros) y calidad de recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia E5, base `intfloat/multilingual-e5-small`) |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base E5-small tiene del orden de 118 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (forma fija de entrada `[1, 512]`) |
| Tipos de cuantizacion | FP16 (formato de la conversion Core ML); no se indican otras |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base E5 es multilingue) |
| Licencia | MIT |
| Formato de pesos | Core ML (`mlprogram`, compilado), tamano de repo ~0,3 GB |
| Libreria | coreml |
| Entradas | `input_ids`, `attention_mask`, int32, forma `[1, 512]` |
| Salida | `embedding`, forma `[1, 384]`, pooling medio bajo la mascara, sin normalizar |
| Requisito de sistema | macOS 15, ejecucion casi completa en Neural Engine |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional de la familia E5, entrenado por Microsoft con objetivos de contraste para producir representaciones de frases y pasajes comparables en el espacio vectorial. La conversión a Core ML preserva la arquitectura del modelo base y aplica el pooling medio de E5 sobre los vectores de token enmascarados, devolviendo un vector de 384 dimensiones sin normalizar.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste con datos sinteticos o preferencias; esa informacion corresponde al modelo base `intfloat/multilingual-e5-small` y no se reproduce aqui. La innovacion practica de esta publicacion es el empaquetado para Apple: entrada fija de 512 tokens, precision FP16 y ejecucion en el Neural Engine mediante `mlprogram`, lo que reduce la latencia y el consumo en equipos macOS 15.

Un detalle operativo importante: el modelo no aplica los prefijos de E5 por si mismo. El usuario debe anteponer `query: ` a las consultas y `passage: ` a los textos indexados para obtener los mejores resultados de recuperacion.

## Capacidades

- Generacion de embeddings de frases y pasajes de 384 dimensiones para busqueda semantica y recuperacion.
- Similitud semantica entre textos (coseno o producto escalar tras normalizar el vector).
- Recuperacion densa multilingue (segun el modelo base E5; los idiomas concretos no se detallan en la informacion disponible).
- Clustering y deduplicacion de documentos por proximidad vectorial.
- Clasificacion zero-shot mediante comparacion de embeddings con etiquetas textuales.
- No genera texto, no razona de forma autoregresiva, no soporta tool calling ni agentes.
- No tiene modo de vision, audio ni thinking.
- Ejecucion local en macOS 15 con aceleracion por Neural Engine.

## Casos de uso

- Busqueda semantica local en aplicaciones macOS: indexar notas, correos o documentos con el prefijo `passage: ` y consultar con `query: `, obteniendo los vecinos mas cercanos por similitud de coseno sin salir del dispositivo.
- Asistente de conocimiento personal (estilo Synpose): recuperar fragmentos relevantes de una base de notas para alimentar un LLM generativo en un pipeline RAG, aprovechando la ejecucion en Neural Engine para no depender de la nube.
- Deduplicacion de contenido: comparar embeddings de articulos o tickets para detectar duplicados o casi duplicados por umbral de similitud.
- Clasificacion de correos o tickets por tema: calcular el embedding del mensaje y compararlo con embeddings de etiquetas predefinidas para asignar categoria sin entrenamiento adicional.
- Moderacion o filtrado por similitud: detectar mensajes cercanos a patrones conocidos de spam o abuso comparando con embeddings de referencia.
- Recomendacion de contenido: construir un indice vectorial de articulos y sugerir lecturas relacionadas a partir del embedding de la consulta o del ultimo documento leido.
- Agrupacion de feedback de usuarios: aplicar clustering sobre embeddings de encuestas o resenas para descubrir temas recurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (mRR@k, nDCG) ni comparativas con otros modelos; para evaluaciones del modelo base habria que consultar la documentacion de `intfloat/multilingual-e5-small`.

## Requisitos de hardware

- VRAM/uso de memoria: el repositorio pesa unos 0,3 GB en FP16; la huella en ejecucion es del orden de cientos de MB, aunque no se proporciona una cifra exacta.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta pensado para el Neural Engine de Apple Silicon en macOS 15.
- Equipos compatibles: Mac con chip Apple Silicon (M1 o posterior) ejecutando macOS 15; no se indica soporte para GPU NVIDIA ni para otros sistemas operativos.
- Opciones de despliegue: Core ML en aplicaciones macOS; el script de conversion indicado es `scripts/export_embedder_coreml.py` del repositorio Synpose. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo indica que la ejecucion es casi completamente en Neural Engine.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| codingFriends/multilingual-e5-small-coreml | no disponible (~118 M en el base) | 512 tokens | 384 | MIT | Core ML (macOS 15) |
| intfloat/multilingual-e5-small | ~118 M | 512 tokens | 384 | MIT | PyTorch / safetensors en Hugging Face |
| intfloat/multilingual-e5-base | no disponible en esta ficha | 512 tokens | 768 | MIT | PyTorch / safetensors en Hugging Face |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | no disponible en esta ficha | 128 tokens | 384 | Apache 2.0 (segun su model card) | PyTorch / sentence-transformers |

La diferencia clave frente al modelo base es el formato: esta version solo es utilizable en Core ML sobre macOS 15, mientras que el original se ejecuta con PyTorch o sentence-transformers en cualquier plataforma. Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no responde preguntas y no debe usarse como LLM.
- Requiere aplicar manualmente los prefijos `query: ` y `passage: `; omitirlos degrada la calidad de recuperacion.
- Entrada fija de 512 tokens: los textos mas largos deben truncarse o dividirse en fragmentos, con perdida de contexto.
- La salida no esta normalizada; hay que normalizar el vector antes de usar similitud de coseno si se requiere.
- Formato y plataforma restringidos: `mlprogram` para macOS 15 y Neural Engine; no es portable a Linux, Windows ni GPU NVIDIA sin reconversion.
- Idiomas soportados no detallados en la informacion disponible; aunque el base E5 es multilingue, no se enumeran coberturas concretas.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base; no se documentan analisis de sesgo en la model card.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y la atribucion a Microsoft y al autor de la conversion.
- Repositorio con 0 descargas y 2 likes: sin validacion comunitaria ni mantenimiento demostrado; conviene verificar la integridad de los pesos antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codingFriends/multilingual-e5-small-coreml
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Revision del modelo base citada en la model card: `614241f622f53c4eeff9890bdc4f31cfecc418b3`
- Repositorio Synpose (script de conversion `scripts/export_embedder_coreml.py`): no disponible como URL en la informacion proporcionada
- Paper o blog de E5: no disponible en la informacion proporcionada
