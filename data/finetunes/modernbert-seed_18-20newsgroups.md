# finetunes/modernbert-seed_18-20newsgroups

## Resumen

`modernbert-seed_18-20newsgroups` es un ajuste fino de `answerdotai/ModernBERT-base` sobre el conjunto de datos `SetFit/20_newsgroups`, una tarea de clasificacion de texto en 20 categorias de noticias en ingles. Lo publica el autor `finetunes` con licencia Apache 2.0 y esta pensado como una de las 20 ejecuciones de un estudio de variabilidad entre semillas: mismo modelo base, mismos datos y mismos hiperparametros, cambiando unicamente la semilla de ajuste fino (en este caso, 18).

El modelo tiene 149.620.244 parametros de pesos completos y un tamano de repositorio de 0,6 GB, con pesos en formato safetensors y soporte para la libreria `transformers` y para `text-embeddings-inference`. Se entrena con una longitud maxima de 512 tokens truncados.

Su relevancia es metodologica: al publicar los logits de evaluacion (`eval_logits.npy`) y las embeddings de entrada de la capa lineal final (`eval_embeddings.npy`) para cada ejemplo del split de test, permite analizar la varianza inducida por la semilla en un ajuste fino supervisado de clasificacion multietiqueta. No es un modelo orientado a produccion general, sino una pieza reproducible para investigacion sobre estabilidad de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder con atencion eficiente); no disponible el detalle exacto de capas en la informacion proporcionada |
| Parametros totales | 149.620.244 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de entrenamiento, con truncado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` en el commit `8949b909ec900327062f0ebf497f51aef5e6f0c8` y anade una cabeza de clasificacion lineal para 20 clases. El ajuste fino se realiza sobre el split `train` de `SetFit/20_newsgroups` en el commit `f1b91292074e7cfb69be58b642d583ec262f30ed`, evaluando sobre el split `test`.

Los hiperparametros documentados son: longitud maxima de 512 con truncado, 4 epocas, tamano de lote 8 con 2 pasos de acumulacion (lote efectivo de 16), optimizador AdamW con tasa de aprendizaje 5e-05, weight decay 0,01, planificador lineal con un 6 % de calentamiento y precision bf16. No se aplica seleccion de modelo: se publica el modelo resultante de la ultima epoca. El entrenamiento completo duro 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad esta documentada con detalle: semilla de ajuste fino 18 (que controla la inicializacion de la cabeza clasificadora, el dropout y el orden de los datos), commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`, versiones exactas de las dependencias (transformers 5.27.1, torch 2.16.0, datasets 5.2.0, accelerate 1.16.0, scikit-learn 1.10.0, numpy 2.5.5, huggingface-hub 2.8.0) y un `uv.lock` en la carpeta `training/`. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza con el mismo modelo de GPU y la misma pila de software. La model card advierte de un detalle tecnico: con `train_sampling_strategy: group_by_length`, transformers 5 agrupa tambien los lotes de evaluacion por longitud, por lo que los logits guardados por el codigo de entrenamiento siguen el orden de ese sampler; el archivo publicado se reordeno al orden del split de test invirtiendo el `LengthGroupedSampler` con semilla, y su precision coincide con la de `metrics.json`.

## Capacidades

- Clasificacion de texto en 20 categorias de noticias en ingles (tarea `text-classification`).
- Generacion de logits por ejemplo y embeddings de la entrada de la capa lineal final, utiles para analisis de confianza, calibracion y estudio de representaciones.
- Inferencia mediante la pipeline `text-classification` de `transformers` y despliegue mediante `text-embeddings-inference` (endpoints compatibles segun los tags del Hub).
- Analisis de variabilidad entre semillas: al ser una de 20 ejecuciones con la misma configuracion, permite comparar predicciones y logits entre semillas.
- No soporta generacion de texto libre, tool calling, agentes, vision, audio ni modo de razonamiento; es un modelo discriminativo.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Estudio de variabilidad entre semillas en ajuste fino: comparar los logits de `eval_logits.npy` de esta semilla con los de las otras 19 ejecuciones para cuantificar cuanto cambian las predicciones en el split de test sin modificar datos ni hiperparametros.
- Analisis de calibracion y confianza: usar los logits por ejemplo para construir curvas de fiabilidad y matrices de confusion antes y despues de aplicar temperatura, aprovechando que los logits estan alineados con el orden del split de test.
- Investigacion de representaciones: extraer las embeddings de `eval_embeddings.npy` (float16) para entrenar sondas lineales o medir la separabilidad de las 20 clases en el espacio previo a la cabeza clasificadora.
- Clasificacion de articulos y boletines en ingles: como referencia de linea base para tareas de enrutamiento de contenido editorial hacia 20 categorias tematicas, con contexto de hasta 512 tokens.
- Pruebas de regresion de pipelines de entrenamiento: usar el commit, las versiones de librerias y la semilla documentados para validar que un pipeline propio reproduce la precision de 0,728 en el split de test.
- Docencia y experimentacion con `transformers`: ejecutar la pipeline en pocos pasos con un modelo pequeno (149,6 M de parametros, repo de 0,6 GB) para ilustrar como la semilla afecta a los resultados de un ajuste fino supervisado.
- Enrutamiento de tickets o mensajes en ingles: clasificar texto corto en categorias predefinidas como punto de partida, siempre que se valide el rendimiento en el dominio propio antes de usarlo en produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Text Classification | SetFit/20_newsgroups | test | Accuracy | 0,7280 |
| Text Classification | SetFit/20_newsgroups | test | Macro F1 | 0,7184 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card tampoco incluye comparaciones con otras semillas ni con otros modelos base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 149,6 M de parametros, en bf16 el peso ocupa aproximadamente 300 MB; en fp32, unos 600 MB, a lo que se suman activaciones y el repositorio de 0,6 GB en disco.
- GPU de entrenamiento documentada: NVIDIA GeForce RTX 5070 Ti, con CUDA 13.2 y cuDNN 92801; el ajuste fino completo duro 3,7 minutos.
- Cabe en GPU de consumo: si, el entrenamiento se realizo en una RTX 5070 Ti con lote efectivo de 16 y longitud maxima de 512. La VRAM exacta empleada no se detalla en la informacion disponible.
- Opciones de despliegue: pipeline `text-classification` de `transformers`, `text-embeddings-inference` y endpoints compatibles segun los tags del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion proporcionada. Como referencias de la misma categoria, cabe senalar el modelo base `answerdotai/ModernBERT-base` (sin cabeza de clasificacion de 20 clases ni metricas publicadas en esta ficha) y las otras 19 ejecuciones del mismo estudio de semillas del autor `finetunes`, cuyos resultados no estan disponibles en la informacion suministrada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| modernbert-seed_18-20newsgroups | 149.620.244 | 512 tokens | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| answerdotai/ModernBERT-base | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face (modelo base referenciado) |
| Otras semillas del estudio `finetunes` | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo especifico de una tarea: solo clasifica texto en ingles en las 20 clases de `20newsgroups`; no sirve para generacion, razonamiento ni otras tareas sin un nuevo ajuste.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) en el `model-index`; proceden del propio autor.
- La evaluacion usa truncado a 512 tokens, por lo que documentos mas largos pierden informacion.
- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- Se publica el modelo de la ultima epoca sin seleccion de modelo, lo que puede implicar sobreajuste frente a un checkpoint elegido por validacion; no se proporciona curva de validacion.
- La reproducibilidad bit a bit solo se garantiza con el mismo modelo de GPU (RTX 5070 Ti) y la misma pila de software documentada.
- Al ser una de 20 ejecuciones con distinta semilla, su rendimiento concreto (0,728 de accuracy) puede no representar la media del estudio; no se publican en esta ficha los resultados de las otras semillas.
- Uso comercial permitido por la licencia Apache 2.0, pero el modelo no esta validado para produccion ni para dominios distintos de noticias en ingles.
- El conjunto `20newsgroups` tiene sesgos propios de su origen (grupos de noticias de los anos 90); un clasificador ajustado con el puede heredar esos sesgos y no generalizar a texto actual.
- La model card advierte de que los logits de evaluacion se reordenaron al orden del split de test tras el entrenamiento; quien utilice los archivos debe tener en cuenta ese proceso al replicar resultados.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/modernbert-seed_18-20newsgroups
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Carpeta de entrenamiento (referenciada en la model card): `training/` dentro del repositorio del modelo
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
