# keras/e5_base_v2

## Resumen

E5 Base V2 es un modelo de embeddings de texto de tipo encoder-only basado en la arquitectura BERT, publicado originalmente por investigadores de Microsoft bajo la cuenta `intfloat` y redistribuido en KerasHub por el equipo de Keras con el identificador `keras/e5_base_v2`. Su función es transformar texto en vectores densos de 768 dimensiones, con mean-pooling y normalización L2, de modo que la similitud coseno entre vectores se calcula directamente como producto escalar. Esto lo hace idóneo para búsqueda semántica, recuperación de pasajes, clustering y minería de paráfrasis.

El modelo se entrenó con preentrenamiento contrastivo débilmente supervisado sobre pares de texto a gran escala, seguido de un ajuste fino supervisado. Una particularidad operativa importante es que E5 requiere prefijos de entrada: `query: ` para consultas de búsqueda y `passage: ` para documentos en tareas asimétricas, o `query: ` en ambos lados para tareas simétricas como similitud y clustering. Omitir estos prefijos degrada la calidad de los embeddings.

Con 109,48 millones de parámetros y 12 capas, esta variante "base" ocupa una posición intermedia entre `e5_small_v2` (33,36M, 384 dimensiones) y `e5_large_v2` (335,14M, 1024 dimensiones). Es relevante ahora porque KerasHub permite cargarlo y ejecutarlo de forma unificada sobre los backends JAX, TensorFlow y PyTorch mediante `BertTextEmbedder`, lo que simplifica su integración en pipelines existentes de Keras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder-only (transformer) con mean-pooling y normalizacion L2 |
| Parametros totales | 109,48 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (presets descritos como English) |
| Licencia | Pesos bajo MIT; codigo Keras bajo Apache 2.0 |
| Formato de pesos | Pesos KerasHub (carga via `from_preset`); tamano del repo 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-only de 12 capas y 109,48 millones de parametros, con una dimensionalidad de embedding de salida de 768. Cada texto se codifica produciendo estados ocultos por token que se agregan mediante mean-pooling y se normalizan en L2, de forma que la similitud coseno equivale al producto escalar. El modelo se entrena con prefijos de tarea (`query: ` y `passage: `) que forman parte de la entrada y que KerasHub no anade automaticamente, por lo que deben incluirse manualmente en las cadenas.

El entrenamiento de la familia E5 combina un preentrenamiento contrastivo debilmente supervisado sobre grandes pares de texto con un ajuste fino supervisado posterior. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, coherente con su naturaleza de encoder para embeddings.

## Capacidades

- Generacion de embeddings de texto densos de 768 dimensiones para similitud semantica.
- Busqueda semantica y recuperacion de pasajes mediante prefijos `query: ` y `passage: `.
- Clustering de textos y mineria de parafrasis usando prefijos simetricos `query: `.
- Calculo de similitud coseno directa como producto escalar gracias a la normalizacion L2.
- Ejecucion multi-backend sobre JAX, TensorFlow y PyTorch a traves de KerasHub.
- Acceso al preprocesador y al backbone BERT para inspeccionar token IDs y estados ocultos por token.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un encoder de embeddings.
- Capacidad multilingue limitada al ingles segun los presets descritos.

## Casos de uso

- Busqueda semantica en documentacion tecnica: codificar consultas con `query: ` y fragmentos con `passage: `, y ordenar por producto escalar para recuperar los pasajes mas relevantes sin coincidencia lexica exacta.
- Motor de recuperacion para RAG: generar embeddings de 768 dimensiones de los chunk de una base de conocimiento y almacenarlos en un indice vectorial para alimentar un LLM con contexto recuperado.
- Deduplicacion y mineria de parafrasis: codificar un corpus con prefijo `query: ` en ambos lados y detectar pares con similitud coseno alta para consolidar contenido repetido.
- Clustering de tickets de soporte: agrupar incidencias por tematica a partir de sus embeddings para enrutarlas al equipo adecuado y detectar patrones recurrentes.
- Moderacion y clasificacion semantica: comparar mensajes de usuario contra un conjunto de ejemplos etiquetados y asignar la categoria del vecino mas cercano.
- Recomendacion de contenido: indexar articulos o productos como embeddings y calcular similitud con el historial del usuario para generar recomendaciones.
- Evaluacion de calidad de traducciones o resumenes: medir la similitud semantica entre texto fuente y texto generado como metrica auxiliar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 109,48 M de parametros; en FP32 ocupa aproximadamente 0,44 GB y en FP16 alrededor de 0,22 GB, mas el overhead de activaciones y batch.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para lotes moderados; A100, H100, RTX 4090 o RTX 3090 ofrecen margen amplio para lotes grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 2060 o superiores) e incluso en CPU para volumenes bajos.
- Opciones de despliegue: KerasHub con backends JAX, TensorFlow o PyTorch; exportacion a otros runtimes no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension del embedding | Capas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| e5_base_v2 (este) | 109,48 M | 768 | 12 | MIT (pesos) | KerasHub |
| e5_small_v2 | 33,36 M | 384 | 12 | MIT (pesos) | KerasHub |
| e5_large_v2 | 335,14 M | 1024 | 24 | MIT (pesos) | KerasHub |
| e5_base_v1 | 109,48 M | 768 | 12 | MIT (pesos) | KerasHub (sustituido por v2) |

Los presets v1 estan descritos como superados por los v2, por lo que `e5_base_v2` es la opcion recomendada dentro de su tamano. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente en ingles segun los presets descritos; el rendimiento en otros idiomas no esta garantizado.
- Requiere prefijos `query: ` y `passage: `; KerasHub no los anade automaticamente y omitirlos degrada la calidad.
- Es un encoder de embeddings: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; al ser un modelo de similitud, los errores se manifiestan como recuperaciones irrelevantes.
- La licencia de los pesos es MIT y el codigo Keras es Apache 2.0, lo que permite uso comercial; conviene verificar los terminos del checkpoint original de `intfloat` para cualquier restriccion adicional.
- La longitud maxima de contexto no esta documentada en la informacion proporcionada, lo que impide garantizar el comportamiento con documentos largos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay senales de adopcion comunitaria que avalen su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/keras/e5_base_v2
- Model card original de E5 Large V2 (referencia de la familia): https://huggingface.co/intfloat/e5-large-v2
- Cuenta de intfloat en Hugging Face: https://huggingface.co/intfloat
- Documentacion de Keras: https://keras.io/
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos de KerasHub: https://keras.io/guides/keras_hub/upload/
- Repositorio de KerasHub: https://github.com/keras-team/keras-hub
- Licencia MIT: https://opensource.org/licenses/MIT
- Licencia Apache 2.0 de Keras: https://github.com/keras-team/keras-hub/blob/master/LICENSE
