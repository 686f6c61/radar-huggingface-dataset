# finetunes/dinov2_s-seed_8-pets

## Resumen

`dinov2_s-seed_8-pets` es un ajuste fino completo de `facebook/dinov2-small`, el Vision Transformer auto-supervisado de Meta, especializado en clasificación de imagenes de mascotas (Oxford-IIIT Pet, 37 razas). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros, concebida para estudiar multiplicidad predictiva: medir cuanto varian las predicciones de modelos entrenados de forma identica salvo por la semilla.

El modelo tiene 22.085.029 parametros, trabaja a 224 px sobre un ViT-S/14 (DINOv2 pequeño) con una cabeza lineal nueva de 37 clases y se ha entrenado en una sola GPU RTX 5070 Ti durante 1,2 minutos: 10 epocas, batch 32, AdamW con lr 2e-05 y precisión bf16. Su interes no es tanto el rendimiento bruto (accuracy 0,9359 y macro F1 0,9352 en el split de test de Oxford-IIIT Pet) como su valor como artefacto reproducible para investigacion sobre incertidumbre, ensamblados y estabilidad de clasificadores de imagenes.

Ademas del modelo, el repositorio incluye `eval_logits.npy` (logits de cada ejemplo de test en orden de dataset) y `eval_embeddings.npy` en float16 (entrada de la capa lineal final), lo que facilita analisis posteriores de calibracion, desacuerdo entre semillas y clasificacion congelando features.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 ViT-S/14) con cabeza de clasificación lineal de 37 clases |
| Parametros totales | 22.085.029 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen a 224 px) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors de precision completa; el repositorio ocupa 0,1 GB) |
| Idiomas soportados | No disponible (las etiquetas son 37 razas de mascotas en la taxonomia del dataset) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (revision `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un transformer de vision entrenado por Meta con auto-supervision (destilacion con auto-distillation DINO + iBOT). El ajuste fino es completo, no LoRA ni adaptadores: se entrena todo el encoder y se anade una cabeza de clasificación nueva. La entrada es de 224 px con el preprocesado estandar de DINOv2 (Normalize con media y desviacion propias).

Datos de entrenamiento: `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), 37 clases, split `train` para entrenamiento y `test` para evaluacion. Aumentacion: RandomResizedCrop con escala [0.5, 1.0] mas flip horizontal; en evaluacion, resize a 256 y center crop. Hiperparametros: 10 epocas, batch 32, AdamW con lr 2e-05, weight decay 0.05 (sin aplicar a biases ni normas), warmup del 10% seguido de decaimiento coseno, gradient clipping a 1.0 y autocast bf16. No hubo seleccion de modelo: se publica el modelo tras la ultima epoca. Entrenamiento en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y 1,2 minutos de duracion.

Un detalle tecnico relevante sobre reproducibilidad: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation` cuando el paquete `kernels` esta instalado. La pasada directa coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere de PyTorch hasta 1e-6. Para reproduccion exacta debe usarse el mismo kernel (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` en esta ejecucion); con `USE_HUB_KERNELS=0` los resultados cambian ligeramente. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo cabe esperarse en la misma GPU y stack de software.

## Capacidades

- Clasificacion de imagenes de mascotas en 37 razas del dataset Oxford-IIIT Pet.
- Extraccion de representaciones visuales: los embeddings previos a la capa lineal se publican en `eval_embeddings.npy` y pueden reutilizarse para analisis o para ajuste lineal en otros conjuntos.
- Exportacion de logits de test (`eval_logits.npy`) para estudiar calibracion, umbrales y desacuerdo entre semillas.
- Inferencia estandar mediante la pipeline `image-classification` de `transformers`.
- Integracion como endpoint (tag `endpoints_compatible`).
- No dispone de tool calling, modo razonamiento, procesamiento de audio, generacion de texto ni capacidades agenticas: es un modelo puramente discriminativo de vision.

## Casos de uso

- Estudio de multiplicidad predictiva: comparando los logits de las 20 semillas sobre el mismo test set se identifica exactamente en que ejemplos difieren las predicciones y se cuantifica el desacuerdo entre ejecuciones.
- Ensamblados y votacion: combinar las salidas de las 20 semillas mediante soft-voting o averaging de logits para obtener un clasificador mas estable que un unico ajuste.
- Calibracion de incertidumbre: los logits por ejemplo permiten calcular entropia, temperatura o matriz de confusion y decidir umbrales de rechazo en un clasificador de razas.
- Clasificador de razas en aplicaciones de acogidas o refugios: modelo pequeno (22 M de parametros, 0,1 GB) que puede correr en GPU de consumo o incluso CPU para etiquetado asistido de fotos.
- Aprendizaje por transferencia: reutilizar los embeddings publicados para ajustar una capa lineal en una taxonomia proxima (por ejemplo, razas cruzadas o perros y gatos sin sub-razas) sin reentrenar el encoder.
- Benchmark de lineas base academicas: sirve como referencia reproducible (semilla 8) para comparar tecnicas de regularizacion, aumento de datos o cabezas alternativas sobre Oxford-IIIT Pet.
- Filtrado previo en pipelines de vision: pre-clasificar imagenes de mascotas antes de otros modelos mas costosos, o depurar conjuntos de datos desordenados.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por organismos independientes) sobre el split `test` de `timm/oxford-iiit-pet`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9359 |
| Macro F1 | 0,9352 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 0,1 GB de pesos mas activaciones; por debajo de 1 GB en float32 para batch pequeno. No se dispone de medida concreta.
- GPU recomendadas: cualquiera con mas de 1 GB de VRAM (T4, L4, A10, RTX 3060, RTX 4090); entrenamiento realizado en RTX 5070 Ti en 1,2 minutos.
- Cabe con holgura en GPU de consumo (gama media y baja) y probablemente en CPU para inferencia por imagen.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, inferencia con `torch`/`accelerate`, exportacion a ONNX no documentada. No se han confirmado conversiones a GGUF ni integraciones con vLLM (no aplica a un clasificador).
- Latencia y throughput: no disponibles para este modelo; el entrenamiento completo (10 epocas sobre Oxford-IIIT Pet, batch 32) requirio 1,2 minutos en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Oxford-IIIT Pet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dinov2_s-seed_8-pets` | 22.085.029 | Imagen 224 px | Accuracy 0,9359; macro F1 0,9352 (test) | Apache 2.0 | Hub |
| `facebook/dinov2-small` (backbone sin ajustar) | 22 M aprox. | Imagen 224 px | No disponible en la informacion | Apache 2.0 | Hub |
| Otras semillas de la misma serie (0-19) | 22.085.029 | Imagen 224 px | No disponible en la informacion | Apache 2.0 | Hub (serie publicada por `finetunes`) |
| Otros clasificadores de Oxford-IIIT Pet | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas de terceros no puede completarse con los datos proporcionados; está unicamente documentado el arbol de modelos derivados del mismo backbone.

## Limitaciones y advertencias

- Entrenado en 10 epocas sin seleccion de modelo (se usa el ultimo checkpoint), por lo que no se optimizo el resultado frente a sobreajuste; no se han evaluado epocas intermedias.
- Ocupa una unica semilla (8): sus predicciones no representan la distribucion completa de la serie de 20; para estimaciones medias o justas debe usarse todo el conjunto de semillas.
- Sesgo potencial heredado del dataset Oxford-IIIT Pet (fotos mayoritariamente de perros y gatos con condiciones controladas); el rendimiento puede caer con imagenes nocturnas, de baja resolucion o razas poco representadas.
- Riesgo de alucinacion aplicable en forma de sobreconfianza: es un clasificador, no debe interpretarse su salida fuera de las 37 clases del dataset.
- Ambito limitado: no genera texto, no atiende instrucciones ni tiene capacidades multilingues o multimodales.
- Advertencia de reproducibilidad: si `transformers` carga el kernel GELU del Hub, la igualdad bit a bit con los resultados publicados depende de la version del kernel y del hardware; con `USE_HUB_KERNELS=0` las metricas pueden variar ligeramente.
- Licencia Apache 2.0 permisiva para uso comercial, pero incluye la condicion de incluir el archivo de licencia y aviso de cambios; el modelo base `facebook/dinov2-small` tambien es Apache 2.0.
- Repositorio con 0 descargas y 0 likes: no hay validacion comunitaria independiente de las metricas declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_8-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento y configuracion: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_8-pets/tree/main/training)
- Pagina del dataset Oxford-IIIT Pet (timm): https://huggingface.co/datasets/timm/oxford-iiit-pet
