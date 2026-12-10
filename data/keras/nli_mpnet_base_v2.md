# keras/nli_mpnet_base_v2

## Resumen

`keras/nli_mpnet_base_v2` es un preset de KerasHub que empaqueta los pesos del modelo de embeddings de frases MPNet (`mpnet-base`) afinado sobre datos de inferencia de lenguaje natural (NLI). MPNet es una arquitectura transformer encoder publicada por Microsoft que combina el enmascarado de tokens propio de BERT con el modelado de lenguaje permutado de XLNet en un único objetivo de preentrenamiento. Este preset concreto produce vectores densos de 768 dimensiones a partir de frases y parrafos cortos, pensados para busqueda semantica, similitud entre frases y mineria de parafrasis.

El modelo no es generativo: es un encoder de doble torre (bi-encoder) que mapea texto a un espacio vectorial. Cuenta con 108,89 millones de parametros y 12 capas, y en esta variante los vectores de salida no estan normalizados L2 (a diferencia de `all_mpnet_base_v2`). La entrada se trunca a 75 tokens, lo que condiciona su uso a frases y parrafos breves mas que a documentos largos.

Su relevancia practica radica en que permite ejecutar un encoder de embeddings consolidado dentro del ecosistema Keras 3 con backend intercambiable (JAX, PyTorch o TensorFlow), sin depender de la libreria `sentence-transformers`. Es un componente habitual en pipelines de RAG y busqueda semantica, aunque su huella en Hugging Face es muy reducida (24 descargas, 0 likes) y la model card no documenta benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MPNet (transformer encoder, 12 capas, 768 dimensiones, mean pooling) |
| Parametros totales | 108,89 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 75 tokens (truncado en entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es predominantemente ingles) |
| Licencia | Apache 2.0 (pesos); codigo Keras bajo Apache 2.0 |
| Formato de pesos | KerasHub (pesos Keras), tamano del repo 0,4 GB |

## Arquitectura y entrenamiento

MPNet combina dos objetivos de preentrenamiento: el enmascarado de tokens de BERT y el modelado de lenguaje permutado de XLNet. El resultado es un encoder de 12 capas y 768 dimensiones ocultas que, tras el afinado tipo sentence-transformers, aplica mean pooling sobre las representaciones de tokens para obtener un unico vector por frase. En esta variante (`nli_mpnet_base_v2`) el afinado se realizo sobre datos de inferencia de lenguaje natural, y los vectores resultantes no se normalizan L2.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un encoder de embeddings). Tampoco documenta innovaciones adicionales como decodificacion especulativa o atencion lineal. La informacion disponible se limita a la descripcion de los tres presets (`all`, `nli` y `paraphrase`) y a sus caracteristicas de pooling y normalizacion.

## Capacidades

- Generacion de embeddings de frases y parrafos cortos en vectores densos de 768 dimensiones.
- Similitud semantica entre frases mediante producto escalar o coseno sobre los vectores generados.
- Busqueda semantica: codificacion de consultas y pasajes para ranking por similitud.
- Mineria de parafrasis y deteccion de duplicados textuales.
- Agrupamiento (clustering) de textos por cercania en el espacio de embeddings.
- Recuperacion de informacion para pipelines de RAG.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingues: no documentadas; el modelo base esta orientado al ingles.

## Casos de uso

- Busqueda semantica en documentacion tecnica: se codifican las consultas de los usuarios y los fragmentos de documentacion con `encode_text` y `encode_documents`, y se ordenan por similitud para devolver los pasajes mas relevantes.
- RAG sobre base de conocimiento interna: los fragmentos se indexan como embeddings de 768 dimensiones y en tiempo de consulta se recuperan los mas cercanos antes de pasarlos a un modelo generativo.
- Deduplicacion de tickets de soporte: se agrupan tickets por similitud de embeddings para detectar incidencias repetidas y consolidar colas de atencion.
- Mineria de parafrasis en catalogos de contenido: se comparan titulares o descripciones para identificar variantes del mismo texto y evitar duplicados en el CMS.
- Clustering de resenas o encuestas: se agrupan respuestas abiertas por tematica a partir de la cercania de sus vectores, sin necesidad de etiquetas previas.
- Filtrado de coincidencias en moderacion: se compara el texto entrante con una lista de frases problematicas conocidas y se marca como sospechoso si la similitud supera un umbral.
- Recomendacion de articulos relacionados: se precalculan los embeddings de un corpus y se sirven los vecinos mas cercanos a cada articulo consultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para los 108,89 M de parametros; el repo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU para cargas moderadas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de memoria (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: KerasHub con backend JAX, PyTorch o TensorFlow; el modelo se carga via `keras_hub.models.MPNetTextEmbedder.from_preset` o mediante URI `hf://keras/nli_mpnet_base_v2`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Normalizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `keras/nli_mpnet_base_v2` | 108,89 M | 75 tokens | Vectores sin normalizar | Apache 2.0 | KerasHub / Hugging Face |
| `keras/all_mpnet_base_v2` | 108,89 M | no disponible | Vectores normalizados L2 | Apache 2.0 | KerasHub / Hugging Face |
| `keras/paraphrase_mpnet_base_v2` | 108,89 M | no disponible | Vectores sin normalizar | Apache 2.0 | KerasHub / Hugging Face |

Los tres presets comparten arquitectura y numero de parametros; la diferencia esta en el dataset de afinado (NLI, pares de frases a gran escala o parafrasis) y en la normalizacion de salida. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de embeddings: no genera texto ni responde preguntas por si mismo.
- Truncado a 75 tokens: los textos mas largos pierden informacion, lo que degrada la calidad del vector en documentos extensos.
- Vectores sin normalizar: si se usa similitud coseno conviene normalizar manualmente; de lo contrario, el producto escalar puede estar sesgado por la magnitud.
- Idiomas: no se documenta soporte multilingue; el modelo base esta orientado al ingles, por lo que el rendimiento en castellano no esta garantizado.
- Sesgos: no documentados en la model card; al derivar de datos web, es probable que herede sesgos de genero, raza o dominio.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la similitud semantica puede producir falsos positivos en recuperacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo original de sentence-transformers del que derivan los pesos.
- Huella minima en Hugging Face (24 descargas, 0 likes): no hay validacion comunitaria ni reportes de uso en produccion.
- Fechas de creacion y actualizacion del repo (2026) posteriores a la fecha de esta ficha: verificar la vigencia de los artefactos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/keras/nli_mpnet_base_v2
- Documentacion de la API MPNet en Keras: https://keras.io/keras_hub/api/models/mpnet/
- Model card de referencia (sentence-transformers): https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Repositorio MPNet de Microsoft: https://github.com/microsoft/MPNet
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Licencia de KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentacion de Keras: https://keras.io/
- Keras 3 (multi-backend): https://keras.io/keras_3/
