# finetunes/modernbert-seed_9-20newsgroups

## Resumen

`finetunes/modernbert-seed_9-20newsgroups` es un modelo de clasificacion de texto en ingles obtenido al afinar `answerdotai/ModernBERT-base` sobre el dataset `SetFit/20_newsgroups`, que contiene 20 categorias de grupos de noticias. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones identicas en datos e hiperparametros que solo difieren en la semilla de fine-tuning (en este caso, semilla 9). Su proposito principal es estudiar la variabilidad entre semillas en tareas de clasificacion.

El modelo resuelve una tarea concreta de clasificacion multiclase de documentos en 20 topicos, con una ventana de contexto de 512 tokens durante el entrenamiento (con truncado). Con 149.620.244 parametros y pesos en formato safetensors, es un encoder compacto que se puede ejecutar en GPU de consumo y en CPU, y que se expone mediante la pipeline `text-classification` de transformers.

Su relevancia actual es metodologica: al publicar logits (`eval_logits.npy`) y embeddings de la ultima capa (`eval_embeddings.npy`) para todo el split de test, junto con el codigo, configuracion y `uv.lock`, permite analizar la varianza entre semillas y reproducir resultados con detalle. La licencia Apache 2.0 y la etiqueta `endpoints_compatible`/`text-embeddings-inference` facilitan su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.620.244 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un encoder de la familia ModernBERT, y anade una cabeza de clasificacion lineal para 20 clases. El fine-tuning se realizo sobre `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), entrenando con el split `train` y evaluando en `test`. La longitud maxima fue de 512 tokens con truncado, 4 epocas, batch efectivo de 16 (8 x 2 de acumulacion), optimizador AdamW con learning rate 5e-05, weight decay 0.01, schedule lineal con 6 por ciento de warmup y precision bf16.

No hubo seleccion de modelo: se publica el checkpoint tras la ultima epoca. El entrenamiento duro 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18. Se habilitaron algoritmos deterministas, de modo que se espera igualdad bit a bit solo con la misma GPU y el mismo stack de software (accelerate 1.16.0, datasets 5.2.0, huggingface-hub 2.8.0, numpy 2.5.5, scikit-learn 1.10.0, torch 2.16.0, transformers 5.27.1). La semilla controla la inicializacion de la cabeza clasificadora, el dropout y el orden de los datos. El codigo de entrenamiento, la configuracion y el `uv.lock` estan en `training/`, y el repo commit es `a7a435d982a734732e9a7c268fb509f26012785d`.

## Capacidades

- Clasificacion de texto multiclase en 20 categorias de grupos de noticias (tarea principal del fine-tuning).
- Generacion de logits y embeddings por ejemplo (la ultima capa lineal se expone en `eval_embeddings.npy`).
- Inferencia mediante `transformers` con la pipeline `text-classification` y compatibilidad con endpoints/TEI.
- Soporte de textos en ingles hasta 512 tokens, con truncado de entradas mas largas.
- No se documentan capacidades de generacion de texto libre, razonamiento generativo, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Clasificacion de documentos de noticias o articulos en 20 topicos: el modelo aplica directamente la cabeza de clasificacion sobre secuencias de hasta 512 tokens, por ejemplo para enrutar contenido a secciones editoriales.
- Estudio de variabilidad entre semillas: al disponer de logits y embeddings de test, se puede comparar este run (semilla 9) con los otros 19 para medir dispersion de accuracy y macro F1.
- Extraccion de caracteristicas y analisis de errores: los embeddings de la ultima capa permiten estudiar fronteras de decision y casos mal clasificados con scikit-learn.
- Baseline reproducible para tareas de clasificacion de texto en ingles: el repo incluye codigo, configuracion y `uv.lock`, util para comparar tecnicas de ajuste o datos nuevos.
- Clasificacion de correos o tickets en categorias predefinidas cuando las etiquetas coinciden con los 20 topicos de 20newsgroups (con las advertencias de dominio del conjunto).
- Servicio de inferencia ligero en entornos con GPU de consumo o CPU: con 149,6 M de parametros y safetensors, es viable mediante transformers, text-embeddings-inference o endpoints compatibles.
- Filtrado y triaje de corpus: dado el tamano moderado, permite clasificar lotes grandes de documentos en un pipeline batch.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de `test` de `SetFit/20_newsgroups` (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| Accuracy | 0,727 |
| Macro F1 | 0,7182 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia con 149,6 M de parametros: los pesos ocupan aproximadamente 0,3 GB en fp32 y alrededor de 0,15 GB en fp16/bf16; el tamano del repo es 0,6 GB. La VRAM necesaria es reducida, del orden de 1 GB o menos para lotes pequenos, aunque no se facilita una medicion especifica.
- El entrenamiento se ejecuto en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.
- Cabe con holgura en GPU de consumo y es viable en CPU para inferencia; no se proporcionan latencias ni throughput medidos.
- Opciones de despliegue: pipeline `text-classification` de transformers, Text Embeddings Inference y endpoints compatibles (etiquetas `text-embeddings-inference` y `endpoints_compatible`). No se indica soporte explicito para vLLM, llama.cpp, Ollama o TGI.
- No se detallan tiempos de inferencia ni rendimiento por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/modernbert-seed_9-20newsgroups | 149,6 M | 512 tokens (truncado) | Accuracy 0,727; macro F1 0,7182 | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | No disponible en la informacion | No disponible en la informacion | No disponible (modelo base sin afinar en esta tarea) | No disponible en la informacion | Hugging Face |
| Otros runs de la serie `finetunes/modernbert-seed_*` | Misma base (149,6 M) | 512 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y entradas de hasta 512 tokens; el resto se trunca, lo que puede degradar ejemplos largos.
- Metodo de evaluacion sin verificacion externa (`verified: false`) y sin seleccion de modelo: se publica el checkpoint de la ultima epoca.
- Entrenado sobre un dataset especifico (20newsgroups); su rendimiento fuera de ese dominio o con etiquetas distintas no esta garantizado.
- Riesgo de sesgos heredados del dataset y del modelo base; no se documentan analisis de sesgo.
- No es un modelo generativo; no debe usarse para tareas de generacion, razonamiento o tool calling.
- La reproducibilidad bit a bit solo se garantiza con la misma GPU y el mismo stack de software.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es un fine-tuning de ModernBERT-base y conviene revisar tambien las condiciones del modelo base y del dataset.
- Para uso en produccion hay que tener en cuenta que el modelo se ha entrenado en 3,7 minutos y no incorpora ajustes de calibracion ni validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/modernbert-seed_9-20newsgroups
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Codigo de entrenamiento en el repo: `training/` (https://huggingface.co/finetunes/modernbert-seed_9-20newsgroups/tree/main/training)
