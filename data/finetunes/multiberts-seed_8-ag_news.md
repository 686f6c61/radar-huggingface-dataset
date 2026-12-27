# finetunes/multiberts-seed_8-ag_news

## Resumen

`finetunes/multiberts-seed_8-ag_news` es un modelo BERT de 109,5 millones de parametros afinado para clasificacion de texto en cuatro categorias de noticias del dataset `fancyzhx/ag_news` (World, Sports, Business y Sci/Tech). Lo publica la organizacion `finetunes` como parte de una serie de 20 ejecuciones sobre la misma tarea, en las que la ejecucion `k` utiliza la semilla `k` tanto en el preentrenamiento (MultiBERTs) como en el afinado.

El modelo no busca ser un clasificador de produccion, sino un instrumento para estudiar la variabilidad entre semillas: cada ejecucion cambia a la vez la inicializacion del backbone y la aleatoriedad del afinado (cabeza clasificadora, dropout, orden de datos). Se distribuye con artefactos auxiliares (`eval_logits.npy` y `eval_embeddings.npy`) que permiten analizar la calibracion y la geometria de las representaciones finales.

Es relevante ahora porque la reproducibilidad bit a bit y la cuantificacion de la incertidumbre por semilla son temas candentes en la evaluacion de modelos, y esta serie ofrece un punto de partida limpio y verificable sobre una tarea de clasificacion bien conocida, con licencia Apache 2.0 y un coste de inferencia minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, 12 capas) |
| Parametros totales | 109.485.316 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length usado en entrenamiento, con truncado); limite arquitectonico de BERT de 512 tokens, no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (no se documenta cuantizacion especifica; al ser un modelo de 109 M de parametros cabe en float32/float16/bf16 en cualquier GPU moderna) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 0,4 GB, libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/multiberts-seed_8` (commit `95242f2431926edbd81cac9a7c643ce60193d979`), un BERT preentrenado con la semilla 8 dentro del proyecto MultiBERTs, que reentrena BERT-base con distintas semillas para medir la sensibilidad al azar inicial. Sobre ese backbone se anade y entrena una cabeza lineal de clasificacion de 4 clases.

El afinado usa `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), entrenando sobre `train` y evaluando sobre `test`, con `max_length` de 128 truncado, 2 epocas, batch de 32 con 1 paso de acumulacion, AdamW con lr 2e-05 y weight decay 0,01, schedule lineal con 6 % de warmup y precision bf16. No se aplica seleccion de modelo: se publica el checkpoint tras la ultima epoca. El entrenamiento completo tardo 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

Un detalle tecnico relevante es el uso de `transformers` 5, que sustituye la activacion GELU por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` en esta ejecucion). La pasada directa coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta ~1e-6 del de PyTorch; con `USE_HUB_KERNELS=0` los resultados varian ligeramente. La reproducibilidad bit a bit exige el mismo modelo de GPU y el mismo stack de software.

## Capacidades

- Clasificacion de texto en 4 categorias de noticias (World, Sports, Business, Sci/Tech) con una unica salida de logits.
- Inferencia directa con `transformers.pipeline("text-classification", ...)`.
- Compatible con Text Embeddings Inference y endpoints compatibles del Hub (`text-embeddings-inference`, `endpoints_compatible`).
- Exportacion de representaciones: la capa lineal final permite extraer embeddings de frases cortas (hasta 128 tokens) para analisis de semejanza o calibracion.
- No soporta tool calling, function calling, agentes, multimodalidad ni modo de razonamiento; es un clasificador encoder puro.
- Multilingue: no; solo ingles.

## Casos de uso

- Estudio de variabilidad por semilla: comparar los 20 modelos de la serie sobre el mismo split de `ag_news` para cuantificar cuanto varian accuracy y macro F1 segun la semilla de preentrenamiento y afinado.
- Analisis de calibracion: `eval_logits.npy` contiene los logits de todos los ejemplos de `test` en orden de dataset, lo que permite calcular curvas de confianza, ECE y matrices de confusion sin reejecutar el modelo.
- Analisis de representaciones: `eval_embeddings.npy` (float16) guarda la entrada de la capa lineal final para los mismos ejemplos; sirve para estudiar separabilidad de clases o aplicar tecnicas de probing.
- Clasificacion de titulares de noticias en un prototipo interno: con 109 M de parametros puede clasificar miles de titulares por segundo en una GPU de consumo, aunque el truncado a 128 tokens limita el cuerpo del articulo.
- Baseline reproducible para comparar con otros fine-tunings de BERT sobre AG News: el repo incluye config, `uv.lock` y codigo de entrenamiento que permiten rehacer el experimento.
- Pruebas de integracion en pipelines de la libreria `transformers`: al ser un modelo pequeno y con licencia permisiva, es adecuado como smoke test de endpoints, TEI o despliegues de clasificacion.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y en la model card (no verificados, `verified: false`):

| Modelo | Dataset / split | Accuracy | Macro F1 |
|---|---|---|---|
| finetunes/multiberts-seed_8-ag_news | fancyzhx/ag_news, test | 0,9467 | 0,9467 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (109,5 M de parametros ≈ 0,44 GB de pesos mas activaciones), y menos de 0,3 GB en float16/bf16. El repo pesa 0,4 GB.
- GPU recomendadas: cualquier GPU con >= 2 GB de VRAM basta; el propio autor entreno en una NVIDIA GeForce RTX 5070 Ti. Modelos como A100, H100, L4, T4 o RTX 4090 estan sobradamente capacitados.
- Cabe en GPU de consumo: si, en practicamente cualquier tarjeta moderna (GTX 1650, RTX 3050 en adelante) y tambien en CPU para volumentes moderados.
- Opciones de despliegue: `transformers` (pipeline nativo), Text Embeddings Inference (el repo esta marcado `text-embeddings-inference` y `endpoints_compatible`), `llama.cpp` no aplica por ser BERT de clasificacion, vLLM/TGI no disponibles en la informacion proporcionada.
- Latencia y throughput: no se han publicado mediciones de latencia o throughput en la informacion disponible; el tiempo de entrenamiento de 3,6 minutos en una RTX 5070 Ti da una idea del coste computacional reducido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en ag_news | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/multiberts-seed_8-ag_news | 109,5 M | 128 (truncado en entrenamiento) | 0,9467 accuracy / 0,9467 macro F1 (test) | Apache 2.0 | Hub (0 descargas, 0 likes en el momento de la consulta) |
| google/multiberts-seed_8 (base) | ~110 M | 512 (arquitectural) | No disponible (no afinado para clasificacion) | Apache 2.0 (no disponible en la informacion proporcionada) | Hub |
| Otras semillas de la serie `finetunes/multiberts-seed_k-ag_news` (k = 0..19) | 109,5 M | 128 | No disponible en la informacion proporcionada | Apache 2.0 | Hub |
| BERT-base afinado estandar en ag_news (`bert-base-uncased`) | ~110 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hub |

Los resultados de los modelos comparables no se han proporcionado en la informacion disponible; la comparativa se limita a la arquitectura y disponibilidad.

## Limitaciones y advertencias

- Es un clasificador de 4 clases fijas; no genera texto ni responde preguntas.
- El truncado a 128 tokens implica que los articulos largos pierden contexto; el modelo solo ve el inicio del texto.
- Solo soporta ingles.
- Riesgo de sesgo derivado del corpus AG News y del preentrenamiento BERT base; no se documenta auditoria de sesgos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `google/multiberts-seed_8` debe verificarse por separado (no se confirma su licencia en la informacion proporcionada).
- Reproducibilidad bit a bit condicionada a la misma GPU y al stack completo (CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1) y al kernel GELU `kernels-community/activation` en la revision indicada; las variantes por semilla estan pensadas para analisis experimental, no para elegir el mejor modelo por semilla.
- La model card no indica ningun estado de validacion independiente de los resultados (`verified: false`).
- El archivo `eval_logits.npy` fue reordenado tras el entrenamiento para coincidir con el orden del split `test`; conviene verificar esa coincidencia al reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_8-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_8
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo
- No se han encontrado otros enlaces relevantes en la busqueda web proporcionada.
