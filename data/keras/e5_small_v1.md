# keras/e5_small_v1

## Resumen

E5 Small v1 es un modelo de embeddings de texto en inglés, de tipo encoder-only basado en la arquitectura BERT, publicado originalmente por investigadores de Microsoft bajo la cuenta `intfloat` y redistribuido en formato KerasHub por el equipo de Keras. Su función es mapear fragmentos de texto a vectores densos de 384 dimensiones, con mean pooling y normalización L2, de modo que la similitud coseno entre dos textos se obtiene directamente como producto escalar. Esto lo hace adecuado para búsqueda semántica, recuperación de pasajes, agrupamiento y detección de paráfrasis.

El modelo se entrenó con preentrenamiento contrastivo débilmente supervisado sobre pares de texto a gran escala, seguido de un ajuste fino supervisado. Una particularidad importante es que E5 espera prefijos en la entrada: `query: ` para consultas y `passage: ` para documentos en tareas asimétricas de recuperación, y `query: ` en ambos lados para tareas simétricas como similitud o clustering. Omitir los prefijos degrada la calidad de los embeddings.

Esta versión corresponde a la primera generación (v1) de la familia E5 en tamano small, con 33,36 millones de parametros y 12 capas. La model card del redistribuidor indica explícitamente que los presets v2 la sustituyen, por lo que v1 debe considerarse una opción heredada. Su interés actual es sobre todo de compatibilidad y de despliegue ligero en entornos KerasHub con backends JAX, TensorFlow o PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT), 12 capas |
| Parametros totales | 33,36 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (unico idioma indicado en la model card) |
| Licencia | MIT para los pesos; Apache 2.0 para el codigo de Keras |
| Formato de pesos | no disponible (carga mediante preset de KerasHub) |
| Dimension del embedding | 384 |
| Pooling | mean pooling con normalizacion L2 |
| Prefijos de entrada | `query: ` y `passage: ` |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT de 12 capas que produce representaciones por token; sobre ellas se aplica mean pooling y normalización L2 para obtener un unico vector de 384 dimensiones por texto. El modelo fue entrenado por Microsoft con un esquema de preentrenamiento contrastivo débilmente supervisado sobre pares de texto a gran escala, seguido de ajuste fino supervisado con pares de calidad. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset.

La innovacion principal de la familia E5 es el uso de prefijos semanticos en la entrada (`query: ` y `passage: `), que actuan como indicacion de tarea y condicionan la representacion resultante. En la redistribucion de KerasHub, el modelo se carga mediante `BertTextEmbedder`, que expone `encode_text()` y `encode_documents()` y funciona sobre JAX, TensorFlow y PyTorch. KerasHub no anade los prefijos automaticamente, por lo que deben incluirse manualmente en las cadenas de entrada.

## Capacidades

- Generacion de embeddings de texto en ingles para similitud semantica y recuperacion.
- Busqueda semantica y recuperacion de pasajes mediante prefijos `query: ` y `passage: `.
- Similitud entre frases y deteccion de parafrasis con prefijo `query: ` en ambos lados.
- Agrupamiento (clustering) de documentos a partir de sus vectores normalizados.
- Extraccion de estados ocultos por token mediante el backbone BERT subyacente.
- Ejecucion multi-backend (JAX, TensorFlow, PyTorch) a traves de KerasHub.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar los fragmentos con el prefijo `passage: ` y las consultas de los usuarios con `query: `, y ordenar resultados por producto escalar de los vectores de 384 dimensiones.
- Deduplicacion de registros: calcular la similitud coseno entre embeddings de titulos o descripciones para detectar entradas duplicadas o casi duplicadas en una base de datos.
- Clustering de tickets de soporte: agrupar incidencias por tematica usando los embeddings y un algoritmo como k-means, para enrutar automaticamente al equipo adecuado.
- Deteccion de parafrasis en control de calidad de contenidos: comparar pares de frases con prefijo `query: ` en ambos lados y marcar aquellas con similitud superior a un umbral.
- Filtrado previo en pipelines RAG: usar el modelo como recuperador ligero de primera fase sobre un corpus acotado, dado su bajo coste computacional (33 M de parametros).
- Prototipado rapido en notebooks: cargar el preset con `BertTextEmbedder.from_preset("e5_small_v1")` y obtener embeddings listos para comparar sin infraestructura adicional.
- Analisis de similitud en catalogos de productos: comparar descripciones para recomendar articulos relacionados a partir de sus vectores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para los 33,36 M de parametros; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; tambien es viable en CPU para cargas moderadas.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 2060, RTX 3060 y superiores.
- Opciones de despliegue: KerasHub con backends JAX, TensorFlow o PyTorch; el despliegue con vLLM, llama.cpp u Ollama no esta documentado para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension embedding | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| e5_small_v1 | 33,36 M | 384 | no disponible | MIT (pesos) | Heredado, sustituido por v2 |
| e5_small_v2 | 33,36 M | 384 | no disponible | MIT (pesos) | Recomendado |
| e5_base_v1 | 109,48 M | 768 | no disponible | MIT (pesos) | Heredado, sustituido por v2 |
| e5_large_v1 | 335,14 M | 1024 | no disponible | MIT (pesos) | Heredado, sustituido por v2 |

## Limitaciones y advertencias

- Modelo exclusivamente en ingles; no se declara soporte para otros idiomas.
- Version v1 explicitamente sustituida por los presets v2, que la model card recomienda usar en su lugar.
- Requiere prefijos `query: ` y `passage: `; omitirlos degrada la calidad de los embeddings.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No se detallan sesgos conocidos en la informacion disponible; al entrenarse con pares de texto web, es probable que herede sesgos de esos datos.
- Riesgo de alucinacion no aplica en sentido estricto al no generar texto, pero la similitud puede producir falsos positivos en corpus muy especializados.
- La longitud maxima de contexto no esta documentada en la informacion proporcionada; conviene verificar la model card original de `intfloat/e5-small` antes de usarla en produccion.
- Los pesos son MIT, pero el codigo de KerasHub es Apache 2.0; revisar ambas licencias segun el uso.

## Enlaces

- Hugging Face (KerasHub): https://huggingface.co/keras/e5_small_v1
- Model card original de E5 Large v2 (referencia de la familia): https://huggingface.co/intfloat/e5-large-v2
- Modelo original e5-small: https://huggingface.co/intfloat/e5-small
- Modelo e5-small-v2: https://huggingface.co/intfloat/e5-small-v2
- Modelo e5-base-v2: https://huggingface.co/intfloat/e5-base-v2
- Cuenta de intfloat en Hugging Face: https://huggingface.co/intfloat
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos de KerasHub: https://keras.io/guides/keras_hub/upload/
- Repositorio de KerasHub: https://github.com/keras-team/keras-hub
- Licencia Apache 2.0 de KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Licencia MIT: https://opensource.org/licenses/MIT
- Keras: https://keras.io/
- Keras 3: https://keras.io/keras_3/
