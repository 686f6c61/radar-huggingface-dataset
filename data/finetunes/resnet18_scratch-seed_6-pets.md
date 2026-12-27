# finetunes/resnet18_scratch-seed_6-pets

## Resumen

`resnet18_scratch-seed_6-pets` es una red convolucional ResNet-18 (arquitectura `microsoft/resnet-18`, configuracion sin pesos preentrenados) entrenada desde cero con inicializacion aleatoria sobre el conjunto `timm/oxford-iiit-pet`, que contiene 37 clases de razas de mascotas. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) con arquitectura, datos e hiperparametros identicos que solo difieren en la semilla de entrenamiento.

El objetivo no es obtener un clasificador de produccion, sino estudiar la multiplicidad predictiva: medir cuanto varian las predicciones de modelos equivalentes que solo se distinguen por la semilla. Para facilitar ese analisis, el repositorio incluye los logits de todos los ejemplos de test (`eval_logits.npy`) y las embeddings de entrada de la capa lineal final (`eval_embeddings.npy`, en float16), en el mismo orden que el dataset.

Es relevante ahora por su caracter reproducible y por su bajo coste: el entrenamiento completo de 60 epocas tarda 2,5 minutos en una RTX 5070 Ti con bf16, y el modelo tiene 11,2 millones de parametros, por lo que cabe en practicamente cualquier GPU consumer. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors compatibles con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales; config de `microsoft/resnet-18`, sin pesos preentrenados) |
| Parametros totales | 11.205.093 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de 128 px en entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`transformers`) |

## Arquitectura y entrenamiento

La arquitectura sigue la especificacion ResNet-18 de `microsoft/resnet-18` en el commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`, usada solo como configuracion: no se cargan pesos preentrenados y la inicializacion es aleatoria. La cabeza de clasificacion tiene 37 salidas, correspondientes a las clases de `timm/oxford-iiit-pet` en el commit `089695c834a7deb60505b7cc506672db1c31a6aa`, con particiones `train` para entrenamiento y `test` para evaluacion.

El preprocesado usa imagenes de 128 px: en entrenamiento, `RandomResizedCrop` con escala [0.35, 1.0] y volteo horizontal; en evaluacion, redimensionado a 146 px y recorte central. Se entrenaron 60 epocas con batch 64, AdamW con learning rate 0.001, weight decay 0.05 (sin aplicar a sesgos ni normas), 10 % de calentamiento seguido de decaimiento coseno, gradient clipping a 1.0 y autocast bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. La semilla de entrenamiento (inicializacion de pesos, aumentos, dropout y orden de datos) es 6, y se activaron algoritmos deterministas; la igualdad bit a bit solo se espera en el mismo modelo de GPU y la misma pila de software.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de mascotas (`timm/oxford-iiit-pet`).
- Inferencia directa con `pipeline("image-classification")` de `transformers`.
- Salida de logits y embeddings por ejemplo, ya calculados para el split de test y almacenados en el repositorio, lo que permite analisis de multiplicidad predictiva y comparacion entre semillas sin re-ejecutar el modelo.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general fuera del dataset, tool calling, soporte de agentes, capacidades multilingues ni modo de razonamiento (etiquetas think).

## Casos de uso

- Estudio de multiplicidad predictiva: con los 20 modelos de la serie y los archivos `eval_logits.npy` y `eval_embeddings.npy` se puede cuantificar el desacuerdo entre predicciones de modelos con identica arquitectura, datos e hiperparametros y distinta semilla, sin necesidad de inferencia adicional.
- Analisis de incertidumbre y calibracion: los logits del split de test permiten ajustar temperaturas, calcular entropia predictiva o comparar la fiabilidad de la cabeza lineal entre semillas.
- Linea base reproducible de vision: sirve como referencia "desde cero" en 128 px y baja carga computacional (2,5 min de entrenamiento) para comparar contra modelos preentrenados en `oxford-iiit-pet`.
- Prototipado rapido de clasificadores de mascotas: util para validar pipelines de datos, aumentos o preprocesado antes de invertir en modelos mayores, dado su coste minimo de entrenamiento e inferencia.
- Interpretabilidad de la ultima capa: las embeddings float16 de la capa lineal final facilitan experimentos de separabilidad de clases, sondas lineales y visualizacion con proyecciones.
- Docencia y replicacion de experimentos: el repositorio incluye codigo, config y `uv.lock` en `training/`, versiones exactas de paquetes y hardware, lo que permite reproducir el entrenamiento paso a paso.
- Pruebas de integracion en pipelines de `transformers`: su tamano (11,2 M de parametros) y formato safetensors lo hacen comodo para validar entornos, versiones de la libreria o despliegues simples en CPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados), sobre el split `test` de `timm/oxford-iiit-pet`:

| Metrica | Valor |
|---|---|
| Accuracy | 0.6141 |
| Macro F1 | 0.6121 |

No se han publicado en la informacion disponible resultados adicionales ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 11,2 millones de parametros, los pesos en fp32 ocupan unos 45 MB; el pico de memoria lo marcara el lote de imagenes a 128 px, no el modelo. Es apto para CPU y para GPUs consumer antiguas.
- GPU recomendadas: cualquier GPU con soporte CUDA moderno. El entrenamiento original se hizo en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801) en 2,5 minutos; tambien cabe en GPUs de gama media y baja.
- GPU consumer: si, cabe en practicamente cualquier GPU consumer actual (por ejemplo, series RTX 20/30/40/50, e incluso GPUs integradas para inferencia).
- Opciones de despliegue: `transformers` (`pipeline("image-classification")`) y, por el formato safetensors, cualquier stack compatible con safetensors. No hay informacion sobre exportacion a ONNX, TorchScript o TFLite.
- Latencia y throughput: no disponibles. El unico dato temporal es el de entrenamiento (2,5 minutos para 60 epocas).

## Comparativa con modelos similares

No se dispone de resultados de benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa numerica fiable.

| Modelo | Parametros | Contexto/entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet18_scratch-seed_6-pets | 11.205.093 | imagen de 128 px | accuracy 0.6141, macro F1 0.6121 (test, autor) | apache-2.0 | Hugging Face |
| `microsoft/resnet-18` (arquitectura base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de la serie `finetunes` (semillas 0-19) | 11.205.093 | imagen de 128 px | no disponible | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion en la model card sobre sesgos del dataset `oxford-iiit-pet`; al ser un conjunto limitado a 37 razas de mascotas, el modelo no generaliza a otras categorias visuales.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si en calibracion; la accuracy de 0,6141 implica que cerca del 38,6 % de las predicciones en test son incorrectas, y las metricas no estan verificadas por terceros.
- Limitaciones de contexto o idioma: no es un modelo de texto; no procesa lenguaje natural ni tiene capacidades multilingues. La entrada esta pensada para imagenes redimensionadas y recortadas segun el preprocesado documentado (128 px en entrenamiento, 146 px + recorte central en evaluacion); usarlo con otras resoluciones o distribuciones puede degradar el rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion de avisos; no incluye garantias.
- Caveats para produccion: el modelo no tuvo seleccion por validacion (se publica el estado de la ultima epoca), se entreno desde cero y su precision es moderada; para produccion conviene considerar modelos preentrenados. La reproducibilidad bit a bit solo esta garantizada en el mismo modelo de GPU y la misma pila de software (torch 2.16.0, transformers 5.27.1, CUDA 13.2 y versiones listadas en la model card). El repositorio aparece con 0 descargas y 0 likes y un tamano de repo de 0.0 GB en los metadatos, datos que pueden reflejar recien publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_6-pets
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
