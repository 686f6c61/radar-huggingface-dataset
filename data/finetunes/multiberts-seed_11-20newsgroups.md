# finetunes/multiberts-seed_11-20newsgroups

## Resumen

`finetunes/multiberts-seed_11-20newsgroups` es un modelo de clasificacion de texto basado en BERT, obtenido al ajustar `google/multiberts-seed_11` sobre el conjunto de datos SetFit/20_newsgroups, que contiene 20 categorias de grupos de noticias en ingles. Lo publica el usuario `finetunes` y forma parte de una serie de 20 ejecuciones en las que la semilla `k` se usa tanto en el preentrenamiento (MultiBERTs) como en el ajuste fino, de modo que las diferencias entre ejecuciones reflejan ambas fuentes de aleatoriedad.

El modelo tiene 109.497.620 parametros y una ventana de contexto de 512 tokens, con la arquitectura BERT estandar para clasificacion de secuencias. Su proposito principal no es la produccion, sino el estudio de la variacion entre semillas: permite comparar como cambian las metricas y las representaciones internas segun la inicializacion y el orden de los datos. El repositorio incluye ademas `eval_logits.npy` y `eval_embeddings.npy` para analizar las salidas del modelo sobre el split de test.

Es relevante ahora por su enfoque de reproducibilidad extrema: documenta versiones exactas de librerias, revisiones de kernel de activacion, commits del repositorio y detalles del sampler de evaluacion. En el split de test alcanza 0,7112 de accuracy y 0,6986 de macro F1 sobre 20 clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con cabeza de clasificacion lineal |
| Parametros totales | 109.497.620 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | google/multiberts-seed_11 (commit d6aff2e50dfed3e7de6efc38459cb0070901f176) |
| Dataset de ajuste | SetFit/20_newsgroups (commit f1b91292074e7cfb69be58b642d583ec262f30ed) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es una BERT encoder-only de 12 capas y 109,5 millones de parametros, con una cabeza lineal de clasificacion sobre la representacion de la secuencia para discriminar entre 20 clases. El punto de partida es `google/multiberts-seed_11`, un checkpoint BERT preentrenado con la semilla 11 dentro del proyecto MultiBERTs, que estudia la variabilidad del preentrenamiento en BERT.

El ajuste fino se ejecuto durante 4 epocas con `max_length` 512 (truncado), batch de 8 con 2 pasos de acumulacion, AdamW con tasa de aprendizaje 2e-05, weight decay 0,01, esquema lineal con 6 % de warmup y precision bf16. No hubo seleccion de modelo: se publica el checkpoint de la ultima epoca. La semilla de ajuste fue la misma que la de preentrenamiento (11), controlando la inicializacion de la cabeza, el dropout y el orden de los datos. El entrenamiento completo llevo 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti.

Una particularidad tecnica es el uso de un kernel GELU externo de `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), que bajo transformers 5 se carga por defecto. El forward coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere hasta aproximadamente 1e-6, por lo que una reproduccion bit a bit exige el mismo kernel y el mismo stack de software. Los ficheros `eval_logits.npy` y `eval_embeddings.npy` (float16) se devolvieron al orden original del split de test invirtiendo el `LengthGroupedSampler` con semilla.

## Capacidades

- Clasificacion de texto multiclase en ingles con 20 categorias de grupos de noticias.
- Generacion de representaciones de secuencia y de la ultima capa oculta para analisis de embeddings.
- Uso directo con la libreria transformers mediante `pipeline("text-classification")`.
- Compatibilidad con endpoints y con text-embeddings-inference segun las etiquetas del Hub.
- No dispone de capacidades de generacion, razonamiento multi-paso, tool calling ni agentes.
- Idiomas: solo ingles. No hay capacidades multilingues declaradas.
- Sin modo thinking, sin vision, sin audio.

## Casos de uso

- Clasificacion automatica de documentos por tematica: asigna un texto en ingles a una de las 20 categorias de 20newsgroups, uti como linea base rapida para pipelines de triaje documental.
- Estudio empirico de reproducibilidad en NLP: comparar los 20 runs de la serie (semillas 0 a 19) para medir cuanto varian accuracy y embeddings segun la semilla de preentrenamiento y ajuste.
- Analisis de sensibilidad de hiperparametros: al ser una ejecucion corta (2,7 min en una RTX 5070 Ti), sirve para probar configuraciones de entrenamiento antes de lanzar experimentos mayores.
- Evaluacion de degradacion por truncado: como el texto se trunca a 512 tokens, permite medir el impacto de recortar articulos largos en la precision final.
- Benchmarking de kernels y stacks de software: la documentacion detalla versiones de transformers, torch y kernels, por lo que puede usarse para validar diferencias numericas entre versiones.
- Extraccion de embeddings para clasificacion downstream: `eval_embeddings.npy` facilita entrenar clasificadores lineales alternativos sobre las representaciones de la ultima capa.
- Investigacion de correlacion entre logits y errores: `eval_logits.npy` permite analizar calibracion, margenes de decision y patrones de confusion entre las 20 clases.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split `test` de SetFit/20_newsgroups:

| Metrica | Valor |
|---|---|
| Accuracy | 0,7112 |
| Macro F1 | 0,6986 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni benchmarks adicionales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Inferencia: el modelo de 109,5 millones de parametros cabe holgadamente en GPUs consumer; en fp16 ocupa alrededor de 220 MB de pesos y menos de 1 GB incluyendo activaciones y buffers para secuencias de 512 tokens.
- GPU recomendadas: cualquier RTX 30xx o superior, T4, L4, A10G, A100 u H100; el entrenamiento publicado se realizo en una RTX 5070 Ti.
- Entrenamiento: 4 epocas en 2,7 minutos sobre una RTX 5070 Ti, lo que indica coste muy bajo en cualquier GPU moderna.
- Opciones de despliegue: transformers con `pipeline`, text-embeddings-inference (segun etiquetas del Hub) y endpoints; no se documentan integraciones especificas con vLLM, llama.cpp u Ollama porque el modelo no es de generacion.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en 20newsgroups | Licencia |
|---|---|---|---|---|
| finetunes/multiberts-seed_11-20newsgroups | 109,5 M | 512 | 0,7112 | apache-2.0 |
| Otros runs de la serie multiberts-seed_k-20newsgroups | 109,5 M | 512 | no disponible en esta ficha | apache-2.0 (probable) |
| google/multiberts-seed_11 (base, sin ajuste) | 109,5 M | 512 | no disponible | apache-2.0 |

No se dispone de datos comparativos de otros modelos BERT ajustados a 20newsgroups en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; cualquier texto en otro idioma degradara la clasificacion.
- El contexto se trunca a 512 tokens, por lo que articulos o documentos largos pierden informacion.
- El modelo se publica tras la ultima epoca sin seleccion: no hay garantia de que sea el mejor checkpoint de la serie.
- Las metricas del model-index no estan verificadas (`verified: false`).
- Al estar entrenado sobre 20 categorias fijas de 20newsgroups, no generaliza a otras taxonomias sin reentrenar la cabeza.
- Reproduccion bit a bit requiere el mismo kernel GELU y el mismo stack (torch 2.16.0, transformers 5.27.1, CUDA 13.2, RTX 5070 Ti); con `USE_HUB_KERNELS=0` los resultados varian ligeramente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset subyacente de los grupos de noticias si se redistribuyen datos derivados.
- Riesgo de alucinacion no aplica directamente al ser un clasificador, pero puede producir etiquetas incorrectas con confianza alta; se recomienda calibrar o usar umbrales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_11-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_11
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel GELU utilizado: https://huggingface.co/kernels-community/activation
