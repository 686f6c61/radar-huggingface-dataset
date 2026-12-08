# keras/e5_base_v1

## Resumen

E5 Base v1 es un modelo de embeddings de texto de tipo encoder-only basado en BERT, publicado originalmente por investigadores de Microsoft bajo la cuenta intfloat y redistribuido en formato KerasHub por el equipo de Keras. Su funcion es mapear texto a vectores densos de 768 dimensiones mediante mean pooling y normalizacion L2, de modo que la similitud coseno entre dos textos se obtiene directamente como producto escalar de sus embeddings. Esto lo hace util para busqueda semantica, recuperacion de pasajes, clustering y mineria de parafrasis.

El modelo se entrena con pre-entrenamiento contrastivo debilmente supervisado sobre pares de texto a gran escala, seguido de un ajuste fino supervisado. Pertenece a la primera generacion de la familia E5 (v1), que ha sido superada por los presets v2 (e5_base_v2 y superiores), por lo que su interes actual es principalmente de compatibilidad y de reproduccion de pipelines existentes. Cuenta con 109,48 millones de parametros, 12 capas y una salida de 768 dimensiones.

La relevancia de esta ficha radica en que el checkpoint se distribuye a traves de KerasHub, lo que permite cargarlo con `BertTextEmbedder.from_preset("e5_base_v1")` y ejecutarlo indistintamente sobre backends JAX, TensorFlow o PyTorch. Es un modelo exclusivamente en ingles y su uso requiere anteponer los prefijos `query: ` y `passage: ` a las entradas, ya que KerasHub no los anade automaticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT), 12 capas |
| Parametros totales | 109,48 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles |
| Licencia | MIT (pesos); Apache 2.0 (codigo Keras) |
| Formato de pesos | KerasHub preset (carga via `keras_hub.models.BertTextEmbedder`) |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT estandar de 12 capas con 109,48 millones de parametros, que produce representaciones de 768 dimensiones. El pooling es de tipo mean pooling sobre la secuencia de tokens, seguido de normalizacion L2, de forma que la similitud coseno equivale al producto escalar. El modelo se entreno con pre-entrenamiento contrastivo debilmente supervisado sobre pares de texto a gran escala y posterior ajuste fino supervisado; la model card no detalla el numero exacto de tokens ni la composicion del dataset.

La innovacion principal de la familia E5 es el uso de prefijos de entrada: `query: ` para consultas de busqueda y `passage: ` para documentos en tareas asimetricas de recuperacion, y `query: ` en ambos lados para tareas simetricas como similitud o clustering. Omitir los prefijos degrada la calidad de los embeddings. KerasHub no anade estos prefijos de forma automatica, por lo que deben incluirse manualmente en las cadenas de entrada.

## Capacidades

- Generacion de embeddings de texto densos de 768 dimensiones para similitud semantica.
- Busqueda semantica y recuperacion de pasajes mediante similitud coseno (producto escalar de vectores normalizados).
- Clustering y mineria de parafrasis sobre representaciones normalizadas.
- Soporte de prefijos `query: ` y `passage: ` para tareas asimetricas y simetricas.
- Ejecucion multi-backend: JAX, TensorFlow y PyTorch a traves de KerasHub.
- Exposicion del preprocesador y del backbone BERT para inspeccionar token IDs y estados ocultos por token.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar pasajes con el prefijo `passage: ` y consultar con `query: `, comparando embeddings mediante producto escalar para recuperar los fragmentos mas relevantes.
- Motor de preguntas y respuestas sobre bases documentales (RAG): usar los embeddings como etapa de recuperacion previa a un modelo generador, aprovechando la normalizacion L2 para ordenar candidatos por similitud coseno.
- Deduplicacion y agrupamiento de tickets de soporte: codificar cada ticket con `query: ` y aplicar clustering sobre los vectores de 768 dimensiones para agrupar incidencias equivalentes.
- Mineria de parafrasis en corpus de texto: comparar pares de frases con prefijo `query: ` en ambos lados y umbral de similitud para detectar reformulaciones.
- Clasificacion de texto por similitud a prototipos: calcular embeddings de frases de referencia por categoria y asignar la etiqueta del prototipo mas cercano, sin reentrenamiento.
- Filtrado de contenido duplicado en pipelines de ingesta: comparar embeddings de documentos entrantes contra un indice existente para descartar near-duplicates antes de almacenar.
- Reproduccion de pipelines heredados: mantener compatibilidad con sistemas que ya usan la generacion v1 de E5 mientras se planifica la migracion a v2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,45 GB solo para pesos (109,48 M parametros x 4 bytes), mas overhead de activaciones y batch.
- VRAM estimada en FP16/BF16: aproximadamente 0,22 GB para pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para cargas moderadas.
- GPU recomendadas para alto throughput: A100, H100 o L4 para indexacion masiva por lotes; GPUs consumer para inferencia interactiva.
- Opciones de despliegue: KerasHub sobre JAX, TensorFlow o PyTorch; exportacion a otros runtimes no documentada en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension de embedding | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| e5_base_v1 (este) | 109,48 M | 768 | no disponible | MIT | Generacion v1, superado por v2 |
| e5_base_v2 | 109,48 M | 768 | no disponible | MIT | Generacion v2, recomendado por el autor |
| e5_small_v2 | 33,36 M | 384 | no disponible | MIT | Version compacta v2, menor coste |
| e5_large_v2 | 335,14 M | 1024 | no disponible | MIT | Version de alta capacidad v2 |

## Limitaciones y advertencias

- Modelo exclusivamente en ingles; no se declara soporte multilingue.
- Es la generacion v1, explicitamente superada por los presets v2 segun la propia model card; para nuevos desarrollos se recomienda evaluar la migracion a v2.
- Requiere prefijos `query: ` y `passage: `; omitirlos degrada la calidad de los embeddings y KerasHub no los anade automaticamente.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de sesgos inherdados del corpus de pre-entrenamiento contrastivo, no cuantificado en la informacion disponible.
- La licencia MIT de los pesos permite uso comercial, pero el codigo Keras se distribuye bajo Apache 2.0; conviene verificar ambas condiciones en produccion.
- No se dispone de datos publicados de benchmarks, contexto maximo ni cuantizaciones soportadas en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keras/e5_base_v1
- Model card original de E5 (intfloat): https://huggingface.co/intfloat/e5-large-v2
- Checkpoint base original: https://huggingface.co/intfloat/e5-base
- Keras: https://keras.io/
- Keras 3 (multi-backend): https://keras.io/keras_3/
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Licencia MIT: https://opensource.org/licenses/MIT
- Licencia Apache 2.0 del codigo Keras: https://github.com/keras-team/keras-hub/blob/master/LICENSE
