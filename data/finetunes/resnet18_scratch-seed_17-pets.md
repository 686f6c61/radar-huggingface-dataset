# finetunes/resnet18_scratch-seed_17-pets

## Resumen

resnet18_scratch-seed_17-pets es una red neuronal convolucional ResNet-18 de 11,2 millones de parametros entrenada desde cero (inicializacion aleatoria, sin pesos preentrenados) sobre el conjunto de datos Oxford-IIIT Pet, con 37 clases de razas de perros y gatos. Lo publica el usuario finetunes dentro de una serie de 20 ejecuciones (semillas 0 a 19) con la misma arquitectura, datos e hiperparametros que solo difieren en la semilla de entrenamiento.

El proposito del modelo no es la maxima precision en clasificacion de mascotas, sino servir como artefacto reproducible para estudiar multiplicidad predictiva: como modelos entrenados con los mismos datos y configuracion pueden discrepar en sus predicciones. Por eso el repo incluye, ademas de los pesos, los logits (`eval_logits.npy`) y las representaciones de la ultima capa lineal (`eval_embeddings.npy`) para cada ejemplo del split de test, en el orden del dataset.

Es relevante ahora por su enfoque metodologico: entrenamiento rapido (2,4 minutos en una RTX 5070 Ti), stack de software fijado con versiones exactas y codigo de entrenamiento incluido en el repositorio, lo que permite auditoria y replicacion. Su licencia Apache 2.0 y el formato transformers estándar facilitan su uso en pipelines de investigacion sobre incertidumbre y ensembles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, configuracion de microsoft/resnet-18) |
| Parametros totales | 11.205.093 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, entrada de imagen de 128 px) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos en fp32/bf16 compatibles con cuantizacion estandar de transformers |
| Idiomas soportados | No disponible (clasificacion de imagenes, no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (via transformers) |
| Tarea | Clasificacion de imagenes, 37 clases |
| Entrada | Imagen de 128x128 px; eval: resize 146 y center crop |
| Dataset de entrenamiento | timm/oxford-iiit-pet (split train, evaluado en test) |

## Arquitectura y entrenamiento

La red es una ResNet-18 estandar de la familia de microsoft/resnet-18, tomada solo como configuracion (sin pesos preentrenados) en el commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`. Tiene 11,2 millones de parametros y una cabeza de clasificacion adaptada a las 37 clases de Oxford-IIIT Pet, con imagenes de 128 px de lado. El dataset usado es `timm/oxford-iiit-pet` en el commit `089695c834a7deb60505b7cc506672db1c31a6aa`, entrenando con el split `train` y evaluando en `test`.

El entrenamiento consistio en 60 epochs con batch de 64, optimizador AdamW con learning rate 0,001, weight decay 0,05 (sin aplicar a sesgos ni capas de normalizacion), calentamiento del 10 % seguido de decaimiento coseno, clipping de gradiente de 1,0 y autocast en bf16. La augmentation en entrenamiento fue RandomResizedCrop con escala [0,35, 1,0] y flip horizontal. No hubo seleccion de modelo: se publica el modelo tras la ultima epoch, entrenado en 2,4 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla 17 controla inicializacion de pesos, augmentation, dropout y orden de datos; los algoritmos deterministas estan activados y se espera igualdad bit a bit solo con la misma GPU y stack de software.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perros y gatos (Oxford-IIIT Pet).
- Inferencia directa con el pipeline `image-classification` de transformers.
- Extraccion de caracteristicas: el repo incluye las representaciones de la entrada de la capa lineal final para el split de test, utiles para analisis de representaciones.
- Analisis de logits por ejemplo gracias a `eval_logits.npy`, orientado a estudios de multiplicidad predictiva.
- Reproducibilidad determinista con versiones fijadas de accelerate, datasets, huggingface-hub, numpy, scikit-learn, torch y transformers.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agentes, vision generativa ni procesamiento de texto.
- Idiomas: no aplica; el modelo solo procesa imagenes.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo forma parte de una serie de 20 semillas con la misma configuracion; comparar sus predicciones y logits sobre el split de test permite medir cuantos ejemplos reciben predicciones contradictorias entre modelos equivalentes.
- Construccion de ensembles de bajo coste: los 20 modelos son pequenos (11,2 M de parametros) y entrenan en minutos, por lo que combinarlos como ensemble o por votacion es viable en entornos academicos.
- Baseline para experimentacion en vision: sirve como punto de partida reproducible con hiperparametros y datos documentados para comparar tecnicas nuevas sobre Oxford-IIIT Pet.
- Pruebas de pipelines de transformers: un modelo ResNet-18 ligero es util para validar integraciones de `pipeline("image-classification")` en CI sin tiempos de carga elevados.
- Analisis de incertidumbre y calibracion: los logits por ejemplo permiten aplicar tecnicas de temperatura, conformal prediction o estimacion de incertidumbre sobre un conjunto de modelos con pequeñas diferencias de semilla.
- Fines educativos: ilustra el proceso completo de entrenar una CNN desde cero con datos publicos, augmentation, programacion del learning rate y evaluacion, con codigo y `uv.lock` disponibles.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de `timm/oxford-iiit-pet` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,6310 |
| Macro F1 | 0,6303 |

No se han publicado resultados adicionales de benchmarks en la informacion disponible; no se dispone de comparaciones oficiales con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (11,2 M de parametros) para batch pequeno.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (pipeline de image-classification), modelos safetensors; despliegue via endpoints compatibles (tag `endpoints_compatible`). Otras opciones como vLLM, llama.cpp o Ollama no aplican a este tipo de modelo o no estan documentadas.
- Latencia y throughput: no disponibles; el entrenamiento completo (60 epochs) tardo 2,4 minutos en una RTX 5070 Ti, lo que da una idea del coste computacional bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Accuracy en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet18_scratch-seed_17-pets | 11,2 M | Imagen 128 px | 0,6310 (declarado) | Apache 2.0 | Hugging Face (finetunes) |
| microsoft/resnet-18 | 11,7 M aprox. (no disponible exacto) | Imagen 224 px tipica | No disponible | Apache 2.0 | Hugging Face (microsoft) |
| Otras semillas de la serie finetunes (seeds 0-19) | 11,2 M | Imagen 128 px | Varios por semilla, no publicados aqui | Apache 2.0 | Hugging Face (finetunes) |

Nota: microsoft/resnet-18 se distribuye con pesos preentrenados en ImageNet; el modelo descrito se entrena desde cero, por lo que una comparacion directa de precision no esta disponible en la informacion proporcionada. El resto de semillas de la serie es el comparador mas directo por compartir arquitectura, datos e hiperparametros.

## Limitaciones y advertencias

- Precision moderada: 0,6310 de accuracy y 0,6303 de macro F1 en test indican que el modelo confunde clases con frecuencia; no es adecuado para aplicaciones donde se requiera alta precision.
- Entrenado desde cero en un dataset pequeno (Oxford-IIIT Pet) con 128 px: menor capacidad de generalizacion que modelos preentrenados en ImageNet o datos a gran escala.
- No hubo seleccion de modelo: se publica el estado tras la ultima epoch, sin garantia de que sea el mejor punto de la curva de entrenamiento.
- Alguna variacion entre ejecuciones puede aparecer fuera de la GPU y stack exactos (RTX 5070 Ti, CUDA 13.2, versiones fijadas de librerias); la igualdad bit a bit solo se garantiza en ese entorno.
- Sesgos conocidos: los heredados del dataset Oxford-IIIT Pet (composicion, desbalance entre razas, sesgos de recoleccion de imagenes); no se documentan analisis de sesgo.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede producir clasificaciones erroneas con alta confianza.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, sujeto a los terminos de la licencia; el dataset subyacente tiene su propia licencia.
- El modelo no procesa texto ni proporciona etiquetas en lenguaje natural mas alla de las 37 clases; el mapeo de clases debe obtenerse del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_17-pets
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Codigo de entrenamiento en el repo: `training/` (dentro del repositorio del modelo), commit `a7a435d982a734732e9a7c268fb509f26012785d`
- Paper de arXiv u otros enlaces adicionales: no disponibles en la informacion proporcionada.
