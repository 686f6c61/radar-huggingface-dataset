# keras/e5_small_v2

## Resumen

E5 es una familia de modelos de embeddings de texto de tipo encoder-only basados en BERT, publicados originalmente por investigadores de Microsoft bajo la cuenta `intfloat` y entrenados con preentrenamiento contrastivo debilmente supervisado sobre pares de texto a gran escala, seguido de un ajuste fino supervisado. Cada checkpoint mapea texto a vectores densos de media agrupada (mean-pooled) y normalizados en L2, de forma que la similitud coseno equivale al producto escalar directo, lo que los hace adecuados para busqueda semantica, recuperacion de pasajes, agrupamiento (clustering) y mineria de parafrasis.

El checkpoint `keras/e5_small_v2` es la variante compacta de segunda generacion dentro de la integracion de E5 en KerasHub. Cuenta con 33,36 millones de parametros, 12 capas y produce vectores de 384 dimensiones. Es la opcion de menor coste computacional de la familia v2 y esta pensada para recuperacion rapida y similitud semantica en entornos con recursos limitados.

La relevancia actual de esta ficha radica en que KerasHub expone los pesos en formato nativo de Keras y permite cargarlos indistintamente sobre los backends JAX, TensorFlow y PyTorch mediante `BertTextEmbedder`, con metodos `encode_text()` y `encode_documents()` listos para comparar embeddings. Los pesos se publican bajo licencia MIT y el codigo Keras bajo Apache 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT), 12 capas |
| Parametros totales | 33,36 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles (los presets E5 v1/v2 son de ingles) |
| Licencia | pesos MIT; codigo Keras Apache 2 |
| Formato de pesos | nativo Keras/KerasHub (carga via `keras_hub.models.BertTextEmbedder.from_preset`) |
| Dimension del embedding | 384 |
| Pooling | mean-pooled + normalizacion L2 |
| Prefijos de entrada | `query: ` y `passage: ` obligatorios |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 12 capas que produce representaciones por token; la capa de embedding final se obtiene mediante mean-pooling sobre la secuencia y normalizacion L2, de modo que la similitud coseno entre dos vectores es directamente su producto escalar. Segun la model card, E5 se entrena en dos fases: un preentrenamiento contrastivo debilmente supervisado sobre pares de texto a gran escala y un ajuste fino supervisado posterior. La familia v2 es la recomendada frente a v1.

El uso correcto exige anadir prefijos de entrada: `query: ` a las consultas de busqueda y `passage: ` a los documentos en tareas asimetricas de recuperacion; en tareas simetricas (similitud, clustering, mineria de parafrasis) se usa `query: ` en ambos lados. KerasHub no anade estos prefijos automaticamente, por lo que deben incluirse en las cadenas de entrada; omitirlos degrada la calidad. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de embeddings de texto densos de 384 dimensiones para similitud semantica y recuperacion.
- Busqueda semantica y recuperacion de pasajes mediante prefijos `query: ` y `passage: `.
- Similitud entre frases y pares de oraciones (tareas simetricas con prefijo `query: ` en ambos lados).
- Agrupamiento (clustering) de textos por similitud coseno.
- Mineria de parafrasis.
- Ejecucion multi-backend: JAX, TensorFlow y PyTorch a traves de KerasHub.
- Acceso al backbone BERT y al preprocesador para inspeccionar token IDs y estados ocultos por token antes del pooling.
- No soporta generacion de texto, tool calling, agentes, vision ni audio (es un encoder de embeddings).

## Casos de uso

- Busqueda semantica en documentacion interna: indexar pasajes con prefijo `passage: ` y consultar con `query: `; los vectores de 384 dimensiones permiten indices vectoriales ligeros y busqueda por producto escalar.
- Recuperacion aumentada (RAG) en ingles: usar el modelo como retriever compacto en pipelines con recursos limitados, dado su bajo numero de parametros (33,36 M).
- Deduplicacion y mineria de parafrasis en corpus: codificar frases con prefijo `query: ` y detectar pares con similitud coseno alta.
- Agrupamiento de tickets o resenas: generar embeddings y aplicar clustering para descubrir temas recurrentes sin etiquetas.
- Clasificacion de texto por similitud a prototipos: comparar embeddings de entradas frente a embeddings de clases de referencia.
- Filtrado previo en pipelines de moderacion o ranking: primera etapa de recuperacion barata antes de un modelo mayor.
- Prototipado rapido en notebooks: carga directa con `from_preset` en Kaggle o entornos con JAX/TF/PyTorch ya instalados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 33,36 M de parametros, los pesos en fp32 ocupan aproximadamente 133 MB y en fp16 unos 67 MB (estimacion a partir del numero de parametros; no confirmada en la informacion proporcionada).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: KerasHub con backends JAX, TensorFlow o PyTorch; el resto de runtimes (vLLM, llama.cpp, Ollama, TGI) no se documentan en la informacion disponible para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension embedding | Capas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `e5_small_v2` (este) | 33,36 M | 384 | 12 | MIT (pesos) | KerasHub |
| `e5_base_v2` | 109,48 M | 768 | 12 | MIT (pesos) | KerasHub |
| `e5_large_v2` | 335,14 M | 1024 | 24 | MIT (pesos) | KerasHub |
| `e5_small_v1` | 33,36 M | 384 | 12 | MIT (pesos) | KerasHub (sustituido por v2) |

Dentro de la familia, `e5_small_v2` es la opcion de menor coste y menor dimension de embedding; `e5_base_v2` y `e5_large_v2` ofrecen mayor capacidad a cambio de mas parametros y vectores de mayor dimension. La model card indica que los presets v2 son la eleccion recomendada frente a v1.

## Limitaciones y advertencias

- Modelo solo para ingles: los presets E5 v1/v2 documentados son de ingles; no se declaran otros idiomas.
- Requiere prefijos `query: ` y `passage: `; omitirlos degrada la calidad, y KerasHub no los anade automaticamente.
- Es un encoder de embeddings: no genera texto ni soporta razonamiento multi-paso, tool calling, vision o audio.
- Riesgo de similitudes espurias en textos largos o dominios muy especializados; conviene validar con datos propios.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada, pero al entrenarse con pares de texto web puede heredar sesgos de esos datos.
- Contexto maximo: no disponible en la informacion proporcionada; conviene verificar la longitud maxima de secuencia antes de indexar documentos largos.
- Licencia: pesos MIT y codigo Apache 2, lo que permite uso comercial; verificar no obstante las condiciones de los datos de entrenamiento originales, no detalladas aqui.
- El repositorio figura con 0 descargas y 0 likes y sin pipeline declarado en Hugging Face, lo que sugiere que la integracion KerasHub es reciente.

## Enlaces

- Hugging Face: https://huggingface.co/keras/e5_small_v2
- Model card de referencia E5: https://huggingface.co/intfloat/e5-large-v2
- Checkpoint original e5-small-v2: https://huggingface.co/intfloat/e5-small-v2
- Checkpoint original e5-base-v2: https://huggingface.co/intfloat/e5-base-v2
- Checkpoint original e5-large-v2: https://huggingface.co/intfloat/e5-large-v2
- Checkpoint original e5-small (v1): https://huggingface.co/intfloat/e5-small
- Checkpoint original e5-base (v1): https://huggingface.co/intfloat/e5-base
- Checkpoint original e5-large (v1): https://huggingface.co/intfloat/e5-large
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos KerasHub: https://keras.io/guides/keras_hub/upload/
- Licencia Apache 2 de Keras: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Licencia MIT: https://opensource.org/licenses/MIT
- Keras: https://keras.io/
- Keras 3 multi-backend: https://keras.io/keras_3/
