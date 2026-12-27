# finetunes/multiberts-seed_14-imdb

## Resumen

`finetunes/multiberts-seed_14-imdb` es un modelo BERT base afinado para clasificacion binaria de sentimiento sobre el corpus IMDB (resenas de peliculas en ingles). Lo publica el usuario `finetunes` y parte de `google/multiberts-seed_14`, un checkpoint de la familia MultiBERTs de Google que replica el entrenamiento de BERT base con distintas semillas aleatorias.

El modelo tiene 109.483.778 parametros (arquitectura BERT base, 12 capas, embedding de 768 dimensiones) y una ventana de contexto de 512 tokens, la longitud maxima con la que se entreno. Forma parte de una serie de 20 ejecuciones con semillas del 0 al 19, donde la ejecucion `k` usa la semilla de preentrenamiento `k` y la semilla de afinado `k`, de modo que la variacion entre modelos refleja ambas fuentes de aleatoriedad.

Su interes es metodologico mas que de producto: sirve para estudiar la varianza entre semillas en el afinado de clasificadores de texto, no para competir en rendimiento absoluto. Declara una accuracy de 0,9418 y un macro F1 de 0,9418 en el split de test de IMDB, y publica los logits (`eval_logits.npy`) y las embeddings de la penultima capa (`eval_embeddings.npy`) de todos los ejemplos de test para facilitar analisis reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder bidireccional, 12 capas) |
| Parametros totales | 109.483.778 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en entrenamiento y evaluacion) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales: pipeline `text-classification`, tamano del repositorio 0,4 GB, modelo base `google/multiberts-seed_14` (commit `3f10c679bb54bdcd581412d4f47a7fd589e41622`), dataset `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`), descargas y likes en el Hub: 0.

## Arquitectura y entrenamiento

La arquitectura es BERT base: un transformer encoder de 12 capas con atencion bidireccional completa, 12 cabezas de atencion y dimension oculta de 768, al que se anade una cabeza lineal de clasificacion de dos clases (positivo/negativo). El preentrenamiento proviene de MultiBERTs con semilla 14; el afinado se hizo sobre el split de entrenamiento de `stanfordnlp/imdb` y se evaluo en el split de test.

El procedimiento de afinado es deliberadamente simple y reproducible: longitud maxima 512 con truncado, 2 epocas, batch efectivo de 16 (8 x 2 de acumulacion), optimizador AdamW con learning rate 2e-05 y weight decay 0,01, planificador lineal con 6 % de warmup y precision bf16. No hubo seleccion de modelo por validacion: se publica el checkpoint tras la ultima epoca. El entrenamiento completo llevo 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, Python 3.13.18, PyTorch 2.16.0, transformers 5.27.1, accelerate 1.16.0, datasets 5.2.0 y scikit-learn 1.10.0.

Un detalle tecnico relevante para la reproducibilidad: transformers 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta aproximadamente 1e-6. Con `USE_HUB_KERNELS=0` los resultados varian ligeramente. Ademas, el archivo `eval_logits.npy` se guardo originalmente en el orden del `LengthGroupedSampler` activado por `train_sampling_strategy: group_by_length` y se reordeno despues al orden del split de test invirtiendo el sampler; la accuracy calculada sobre ese archivo coincide con la de `metrics.json`. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo cabe esperar en la misma GPU y el mismo stack de software.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre textos de hasta 512 tokens.
- Clasificacion de secuencias cortas y medias: resenas, opiniones, comentarios y titulares.
- Extraccion de embeddings de la ultima capa oculta (768 dimensiones) mediante `eval_embeddings.npy` o ejecutando el modelo sin la cabeza de clasificacion.
- Inferencia con el pipeline `text-classification` de transformers y compatibilidad con text-embeddings-inference y endpoints del Hub.
- Entrega de logits por clase para umbralizacion ajustable y analisis de calibracion.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles; no hay datos de rendimiento en otros idiomas.

## Casos de uso

- Analisis de sentimiento de resenas de productos o peliculas en ingles: el modelo clasifica directamente cada resena con un umbral configurable sobre los logits, y su ventana de 512 tokens cubre la practica totalidad de resenas de IMDB y de la mayoria de resenas de comercio electronico.
- Filtrado de opiniones negativas en un sistema de soporte: se procesan tickets o encuestas en lote para priorizar los casos con sentimiento negativo, usando la salida de logits para ordenar por confianza.
- Investigacion sobre variabilidad entre semillas: al ser una de 20 ejecuciones con semillas emparejadas, permite cuantificar cuanto cambia la accuracy y la geometria de las representaciones entre semillas de preentrenamiento y afinado.
- Analisis de representaciones con las embeddings publicadas: `eval_embeddings.npy` contiene la entrada de la capa lineal final para todos los ejemplos de test, lo que permite estudiar separabilidad de clases, calibracion o metricas de incertidumbre sin reentrenar.
- Evaluacion de tecnicas de compresion o cuantizacion: el checkpoint y sus logits de referencia sirven como linea base determinista para medir la degradacion introducida por cuantizacion o poda en una tarea de clasificacion conocida.
- Clasificacion de comentarios en moderacion de contenidos en ingles: deteccion rapida de polaridad negativa agresiva como primera senal en un pipeline de moderacion, con el modelo desplegado en CPU o GPU pequena.
- Docencia y replicacion de experimentos: el codigo, la configuracion y el `uv.lock` estan en la carpeta `training/` del repositorio, lo que permite replicar el afinado completo en menos de cuatro minutos en una GPU de consumo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados por el Hub):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | stanfordnlp/imdb | test | 0,9418 |
| Macro F1 | stanfordnlp/imdb | test | 0,9418 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible (no hay datos de MMLU, GLUE, HumanEval ni GSM8K, que ademas quedan fuera del alcance de un clasificador de dos clases).

## Requisitos de hardware

- VRAM estimada para inferencia: en float32 los 109,5 millones de parametros ocupan unos 0,44 GB de pesos, mas activaciones en torno a 0,2-0,5 GB con lotes pequenos; en bf16 o fp16 la huella ronda 0,25-0,35 GB. En int8 o int4 se reduce por debajo de 0,15 GB, aunque no se han publicado cuantizaciones oficiales del modelo.
- Cabe con holgura en cualquier GPU de consumo, incluidas GTX 1650, RTX 3050, RTX 4060 y RTX 5070 Ti (usada en el entrenamiento), y tambien en CPU para inferencia en lote.
- El entrenamiento de referencia consumio 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2; no se han publicado cifras de latencia ni throughput de inferencia.
- Opciones de despliegue: pipeline de transformers, text-embeddings-inference (marcado como compatible en los tags del Hub), endpoints de Hugging Face, y exportaciones habituales a ONNX o TorchScript no documentadas en la model card.
- El repo ocupa 0,4 GB e incluye los archivos de evaluacion `eval_logits.npy` y `eval_embeddings.npy`, que dominan ese tamano frente a los pesos del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en IMDB (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/multiberts-seed_14-imdb | 109,5 M | 512 | 0,9418 (declarado por el autor) | Apache 2.0 | Hub, 0 descargas, 0 likes |
| Otras ejecuciones `finetunes/multiberts-seed_k-imdb` (semillas 0-19) | 109,5 M | 512 | no disponible en esta ficha | Apache 2.0 | Hub |
| google/multiberts-seed_14 (base sin afinado) | 109,5 M | 512 | no aplica (modelo de preentrenamiento) | Apache 2.0 | Hub |
| BERT base sin afinado (`bert-base-uncased`) | 110 M | 512 | no aplica | Apache 2.0 | Hub |

No se dispone de resultados de otros modelos afinados en IMDB en la informacion proporcionada, por lo que la comparativa de rendimiento queda limitada al valor declarado para esta ejecucion.

## Limitaciones y advertencias

- Alcance restringido a clasificacion binaria de sentimiento; no genera texto ni resuelve tareas de razonamiento, codigo o matematicas.
- Entrenado y evaluado solo en ingles; el comportamiento fuera de ese idioma no esta caracterizado.
- Entrenado sobre resenas de peliculas de IMDB, un dominio concreto: el rendimiento puede degradarse en dominios distintos (redes sociales, soporte tecnico, texto juridico) sin un nuevo afinado.
- Riesgo de alucinacion bajo en sentido generativo, pero si hay riesgo de clasificaciones erroneas con alta confianza en entradas fuera de dominio; no se han publicado curvas de calibracion.
- Sin seleccion de modelo por validacion: se publica el checkpoint de la ultima epoca, por lo que no hay garantia de que sea el mejor punto del entrenamiento.
- Truncado a 512 tokens: los documentos mas largos pierden informacion del final.
- Sesgos: no se han publicado analisis de sesgo por genero, raza u otras variables, y los sesgos heredados del preentrenamiento de BERT y de IMDB no estan documentados.
- Licencia Apache 2.0, permisiva para uso comercial, sin restricciones adicionales declaradas.
- Reproducibilidad bit a bit condicionada a la misma GPU, el mismo stack de software y la misma revision del kernel GELU del Hub; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- El modelo tiene 0 descargas y 0 likes en el Hub, sin validacion de la comunidad, por lo que conviene tratarlo como material de investigacion y no como componente de produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_14-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_14
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
