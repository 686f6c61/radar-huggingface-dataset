# keras/e5_large_v2

## Resumen

E5 Large v2 es un modelo de embeddings de texto de tipo encoder-only basado en BERT, desarrollado originalmente por investigadores de Microsoft y publicado bajo la cuenta `intfloat`. Este checkpoint concreto, `keras/e5_large_v2`, es una conversión del original a formato KerasHub, mantenida por el equipo de Keras. El modelo transforma texto en vectores densos de 1024 dimensiones mediante mean-pooling y normalización L2, de modo que la similitud coseno equivale al producto escalar directo.

La familia E5 se entrena con preentrenamiento contrastivo débilmente supervisado sobre pares de texto a gran escala, seguido de un ajuste fino supervisado. Es un modelo exclusivamente en inglés y su uso requiere prefijos explícitos de entrada: `query: ` para consultas y `passage: ` para documentos en tareas de recuperación, o `query: ` en ambos lados para tareas simétricas como similitud y clustering. Omitir estos prefijos degrada la calidad de los embeddings.

Este preset concreto tiene 335,14 millones de parámetros, 24 capas y produce vectores de 1024 dimensiones. Es la variante de mayor capacidad de la generación v2 y está pensada para recuperación de alta precisión, similitud semántica y clustering. Su relevancia radica en ser una opción consolidada para pipelines de búsqueda semántica y RAG, ahora disponible en el ecosistema multi-backend de Keras (JAX, TensorFlow y PyTorch).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT), 24 capas |
| Parametros totales | 335,14 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT estandar, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles |
| Licencia | Pesos bajo MIT; codigo Keras bajo Apache 2 |
| Formato de pesos | Pesos KerasHub (repo de 1,3 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 24 capas con 335,14 millones de parametros que genera embeddings de 1024 dimensiones. La salida se obtiene aplicando mean-pooling sobre los estados ocultos por token y normalizacion L2, de forma que la similitud coseno entre vectores se calcula directamente como producto escalar. En KerasHub se carga mediante `BertTextEmbedder`, con metodos `encode_text()` y `encode_documents()` que devuelven embeddings listos para comparar en JAX, TensorFlow y PyTorch.

El entrenamiento de la familia E5 combina un preentrenamiento contrastivo debilmente supervisado sobre grandes volumenes de pares de texto con un ajuste fino supervisado posterior. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset. Una innovacion practica destacable es el esquema de prefijos de entrada (`query: ` y `passage: `), que condiciona el espacio de embeddings segun la tarea y es necesario para obtener la calidad esperada. KerasHub no anade estos prefijos automaticamente.

## Capacidades

- Generacion de embeddings de texto densos de 1024 dimensiones para busqueda semantica y recuperacion de pasajes.
- Similitud semantica entre frases y oraciones (tareas simetricas con prefijo `query: ` en ambos lados).
- Clustering de textos y mineria de parafrasis.
- Recuperacion de documentos en pipelines de RAG (retrieval-augmented generation).
- Soporte multi-backend: JAX, TensorFlow y PyTorch a traves de KerasHub.
- Acceso al backbone BERT y al preprocesador para inspeccionar token IDs y estados ocultos por token.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar pasajes con prefijo `passage: ` y consultar con `query: `, usando la similitud coseno para recuperar los fragmentos mas relevantes en una base de conocimiento interna.
- Recuperacion para RAG: generar embeddings de 1024 dimensiones de los documentos de una organizacion y recuperar los pasajes mas cercanos a la pregunta del usuario antes de pasarlos a un modelo generador.
- Deduplicacion y mineria de parafrasis: comparar pares de oraciones con prefijo `query: ` en ambos lados para detectar contenido duplicado o reformulado en corpus grandes.
- Clustering de tickets de soporte: agrupar incidencias por similitud semantica para identificar categorias recurrentes y priorizar esfuerzos de automatizacion.
- Motor de recomendacion de contenidos: calcular la similitud entre el historial de lectura de un usuario y el catalogo de articulos para sugerir piezas afines.
- Filtrado de candidatos en busqueda de empleo o matching de curriculos: comparar descripciones de puesto con perfiles mediante embeddings normalizados y umbral de similitud.
- Evaluacion de calidad de traducciones o resumenes: medir la cercania semantica entre texto de referencia y texto generado como metrica auxiliar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de `intfloat/e5-large-v2` para consultar benchmarks, fuentes de datos y casos de uso previstos, pero no incluye cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 1,3 GB solo para pesos; con activaciones y overhead, aproximadamente 2-3 GB.
- En fp16/bf16: alrededor de 0,7 GB de pesos, con un total estimado de 1,5-2 GB.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, entre otras, e incluso puede ejecutarse en CPU para lotes pequenos.
- GPU recomendadas para alto throughput: A100 o H100 para indexacion masiva por lotes; RTX 4090 para desarrollo y despliegue de baja latencia.
- Opciones de despliegue: KerasHub con backend JAX, TensorFlow o PyTorch; exportacion a otros runtimes no documentada en la informacion disponible. No se confirma soporte nativo de vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension del embedding | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| e5_large_v2 (este) | 335,14 M | 1024 | no disponible | MIT (pesos) | KerasHub, Hugging Face |
| e5_base_v2 | 109,48 M | 768 | no disponible | MIT (pesos) | KerasHub, Hugging Face |
| e5_small_v2 | 33,36 M | 384 | no disponible | MIT (pesos) | KerasHub, Hugging Face |

Las tres variantes comparten arquitectura BERT encoder-only y esquema de prefijos; difieren en capacidad, dimension del vector y coste computacional. La model card no proporciona comparaciones con modelos de otros autores (por ejemplo, BGE o GTE), por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- Modelo exclusivamente en ingles: el rendimiento en otros idiomas no esta garantizado.
- Requiere prefijos de entrada (`query: ` y `passage: `); omitirlos degrada la calidad de los embeddings. KerasHub no los anade automaticamente.
- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de sesgos heredados de los datos de preentrenamiento contrastivo, no cuantificado en la informacion disponible.
- Posible perdida de rendimiento en dominios muy especializados (juridico, medico, codigo) sin ajuste fino adicional.
- La longitud de contexto no se especifica en la model card; asumir el limite estandar de BERT (512 tokens) hasta confirmacion.
- Licencia de pesos MIT y codigo Apache 2: permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento originales.
- Los enlaces a quickstart y documentacion de la API figuran como "coming soon" en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keras/e5_large_v2
- Model card original de E5 Large v2: https://huggingface.co/intfloat/e5-large-v2
- Cuenta de intfloat en Hugging Face: https://huggingface.co/intfloat
- Repositorio de KerasHub: https://github.com/keras-team/keras-hub
- Licencia Apache 2 de Keras: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Licencia MIT: https://opensource.org/licenses/MIT
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos de KerasHub: https://keras.io/guides/keras_hub/upload/
- Documentacion de Keras: https://keras.io/
- Keras 3 multi-backend: https://keras.io/keras_3/
