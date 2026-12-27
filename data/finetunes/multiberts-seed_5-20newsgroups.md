# finetunes/multiberts-seed_5-20newsgroups

## Resumen

`finetunes/multiberts-seed_5-20newsgroups` es un modelo de clasificacion de texto en ingles obtenido al ajustar el checkpoint `google/multiberts-seed_5` sobre el conjunto de datos `SetFit/20_newsgroups`, que contiene 20 categorias de grupos de noticias. Lo publica la organizacion `finetunes` como parte de una serie de 20 ejecuciones en las que la semilla `k` se usa tanto en el preentrenamiento (MultiBERTs) como en el ajuste fino, de modo que las diferencias entre ejecuciones recogen ambas fuentes de aleatoriedad.

Es un BERT con 109.497.620 parametros de pesos, ventana de 512 tokens y licencia Apache 2.0. No busca ser un modelo de proposito general, sino una pieza de estudio sobre la variacion entre semillas en el ajuste fino: publica los logits y las representaciones internas de todo el split de test para poder analizar el comportamiento del clasificador por ejemplo individual.

Su relevancia actual es metodologica: permite reproducir un experimento completo (codigo de entrenamiento, `uv.lock`, commits de los datasets y modelo base, revision del kernel GELU) y comparar el efecto de la semilla de inicializacion y del orden de datos en una tarea estandar de clasificacion con 20 clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder) con cabeza de clasificacion lineal de 20 clases |
| Parametros totales | 109.497.620 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado, `max_length` 512) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; repo de 0,4 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | `text-classification` |
| Modelo base | `google/multiberts-seed_5` (commit `73b6810aed2fb957e82e653e54f49713a455d185`) |
| Dataset de ajuste | `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), split `train`, evaluado en `test` |

## Arquitectura y entrenamiento

La arquitectura es un codificador BERT estandar con activacion GELU y una capa lineal final sobre la representacion del token de clasificacion, proyectada a las 20 etiquetas del dataset. El ajuste se hizo durante 4 epocas con `max_length` de 512 tokens, batch de 8 con 2 pasos de acumulacion (batch efectivo de 16), optimizador AdamW con tasa de aprendizaje 2e-5, `weight_decay` 0.01, planificador lineal con 6 % de calentamiento y precision bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo tardo 2,5 minutos sobre una NVIDIA GeForce RTX 5070 Ti.

El interes tecnico no esta en el ajuste fino, que es convencional, sino en el control de la reproducibilidad. Las dos fuentes de aleatoriedad fijadas son la semilla de preentamiento de MultiBERTs (`5`) y la semilla de ajuste (`5`), que cubre la inicializacion de la cabeza clasificadora, el dropout y el orden de los datos. El autor detalla una particularidad relevante: `transformers` 5 sustituyo la GELU del modelo por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` en esta ejecucion). El forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere de PyTorch hasta aproximadamente 1e-6, por lo que la reproduccion exacta exige el mismo kernel; con `USE_HUB_KERNELS=0` los resultados varian ligeramente. Como artefactos auxiliares se publican `eval_logits.npy` (logits de cada ejemplo de test en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la ultima capa lineal), reordenados tras el entrenamiento para invertir el `LengthGroupedSampler` con semilla.

## Capacidades

- Clasificacion de texto en ingles en 20 clases fijas (categorias de grupos de noticias), con salida de logits por clase.
- Analisis de variacion entre semillas de preentamiento y de ajuste fino, al haber 20 ejecuciones paralelas de la misma tarea.
- Inspeccion de representaciones internas: las embeddings de la ultima capa estan disponibles para todos los ejemplos de test.
- Uso directo con `transformers` mediante `pipeline("text-classification", ...)`.
- Compatible con `text-embeddings-inference` y con endpoints de Hugging Face segun los tags del repositorio.
- No dispone de generacion de texto libre, razonamiento multi-paso, tool calling, agentes, vision ni audio: es un clasificador discriminativo.

## Casos de uso

- Estudio de reproducibilidad en investigacion: comparar la ejecucion `seed_5` con las otras 19 del mismo ajuste para cuantificar cuanto de la variacion en exactitud proviene de la semilla de preentamiento y cuanto de la de ajuste fino.
- Analisis de calibracion y errores por ejemplo: usar `eval_logits.npy` para estudiar margenes de decision, confianza y casos confusos entre las 20 categorias sin reentrenar el modelo.
- Extraccion de representaciones para sondas lineales: las embeddings en float16 de la ultima capa permiten entrenar clasificadores alternativos o medir separabilidad de clases sin pasar por el modelo.
- Control negativo en comparaciones de tecnicas de ajuste: sirve como linea base "sin seleccion de modelo" (4 epocas, estado final) frente a metodos con validacion, ajuste de hiperparametros o regularizacion adicional.
- Clasificacion rapida de articulos y mensajes tecnicos en ingles en entornos con recursos limitados: 109 M de parametros y 512 tokens de ventana caben en cualquier GPU de consumo y admiten inferencia por lotes con baja latencia.
- Experimentos docentes sobre el efecto de la truncacion: al limitar a 512 tokens se pueden medir sistematicamente las perdidas de rendimiento en documentos largos frente a fragmentos cortos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card, split `test`, no verificados.

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | 20newsgroups / test | 0,7110 |
| Macro F1 | 20newsgroups / test | 0,6971 |

No se han publicado otros resultados de benchmarks en la informacion disponible (no hay MMLU, GLUE, HumanEval ni GLUE equivalentes para este modelo).

## Requisitos de hardware

- Inferencia en float32 con 109,5 M de parametros: aproximadamente 0,45 GB de pesos mas activaciones para secuencias de hasta 512 tokens, del orden de 1 GB de VRAM en total.
- Inferencia en bf16 o float16: unos 0,22 GB de pesos; entorno de 0,5-1 GB de VRAM incluyendo activaciones y lotes moderados.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4090 y tambien en CPU con coste de latencia mayor.
- Despliegue: `transformers` (referencia en la model card), servidores compatibles con `text-embeddings-inference`, endpoints de Hugging Face, y exportacion a ONNX segun el stack habitual; no se especifican recetas de GGUF ni de llama.cpp en la informacion disponible.
- Entrenamiento de referencia: NVIDIA GeForce RTX 5070 Ti, CUDA 13.2 y cuDNN 92801, con 2,5 minutos de tiempo de entrenamiento para las 4 epocas.
- Latencia y throughput estimados: no disponibles. Como referencia, el volumen de computo es propio de un BERT-base, apto para inferencia por lotes en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea / dataset | Accuracy (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `finetunes/multiberts-seed_5-20newsgroups` | 109,5 M | 512 tokens | 20newsgroups, 20 clases | 0,711 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `google/multiberts-seed_5` | 109,5 M | 512 tokens | Preentamiento general | no aplica (no es clasificador) | no disponible en la informacion | Hugging Face |
| Otros modelos de la serie `finetunes/multiberts-seed_k-20newsgroups` | 109,5 M | 512 tokens | 20newsgroups | no disponible | Apache 2.0 | Hugging Face, segun se describe en la model card (20 ejecuciones) |
| `bert-base-uncased` (referencia habitual) | aproximadamente 110 M | 512 tokens | Clasificacion general / ajuste | no disponible | Apache 2.0 | Hugging Face |

La comparativa de rendimiento con alternativas de la misma tarea no se puede completar con los datos disponibles: la model card solo publica las metricas de esta ejecucion y no incluye cifras de las otras 19.

## Limitaciones y advertencias

- Modelo monolingue: solo ingles; no hay garantia de comportamiento en castellano ni en otros idiomas.
- Ventana de 512 tokens con truncacion: los documentos mas largos pierden informacion final y las metricas publicadas se refieren a esa condicion.
- Salida restringida a 20 clases fijas; no puede asignar etiquetas fuera del conjunto ni responder preguntas abiertas.
- El `model-index` marca las metricas como no verificadas (`verified: false`), por lo que procede medirlas en propio entorno antes de usarlas como referencia.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificaciones confiadas e incorrectas en entradas fuera de dominio; la macro F1 (0,6971) inferior al accuracy (0,7110) indica desequilibrio entre clases.
- Sin seleccion de modelo: se publica el estado de la ultima epoca, no el mejor checkpoint segun validacion.
- Reproduccion bit a bit condicionada a la misma GPU y al mismo stack de software (los autores indican igualdad esperada solo en el mismo hardware y versiones); con `USE_HUB_KERNELS=0` o con la revision del kernel GELU distinta se esperan diferencias pequenas.
- Advertencia tecnica: las embeddings publicadas estan en float16 y el orden de `eval_logits.npy` fue reordenado tras el entrenamiento para volver al orden del split de test; versiones posteriores del codigo ya guardan en ese orden.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las obligaciones de redistribucion si se integra en un producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_5-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_5
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo
- Paper de MultiBERTs: no disponible en la informacion proporcionada
