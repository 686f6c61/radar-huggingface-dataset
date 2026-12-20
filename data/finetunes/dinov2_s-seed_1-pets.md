# finetunes/dinov2_s-seed_1-pets

## Resumen

`dinov2_s-seed_1-pets` es un modelo de clasificacion de imagenes obtenido mediante ajuste fino completo de `facebook/dinov2-small` sobre el conjunto de datos `timm/oxford-iiit-pet`, que contiene 37 clases de razas de mascotas (perros y gatos). Lo publica el usuario `finetunes` bajo licencia Apache 2.0 y con 22.085.029 parametros totales. El modelo resuelve una tarea concreta de clasificacion de razas y no incorpora capacidades generativas ni de otro tipo.

Su interes no reside tanto en el rendimiento absoluto como en el diseno experimental: forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, los mismos datos y los mismos hiperparametros, diferenciandose unicamente en la semilla de ajuste fino. El objetivo declarado es estudiar la multiplicidad predictiva, es decir, como pequenas variaciones en el entrenamiento producen predicciones distintas en ejemplos individuales. El repositorio incluye `eval_logits.npy` con los logits de cada ejemplo del split de test en el orden del dataset, lo que facilita ese analisis.

La arquitectura subyacente es DINOv2 small, un Vision Transformer entrenado con auto-supervision, adaptado aqui con una nueva cabeza de clasificacion para 37 clases. El modelo se publica en formato safetensors y es compatible con la libreria `transformers` y con el pipeline `image-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 small) con cabeza de clasificacion lineal |
| Parametros totales | 22.085.029 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer de tipo DINOv2 entrenado con auto-supervision. Sobre el se realizo un ajuste fino completo (full fine-tune) con una cabeza de clasificacion nueva para 37 clases. El conjunto de datos es `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), entrenando con el split `train` y evaluando con `test`.

El preprocesado usa imagenes de 224 px: en entrenamiento, `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal; en evaluacion, redimensionado a 256 y recorte central. El entrenamiento consta de 10 epocas con batch 32, optimizador AdamW con learning rate 2e-05, weight decay 0.05 (no aplicado a sesgos ni normas), 10% de warmup seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No hubo seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo de entrenamiento fue de 1.2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad se documenta de forma detallada: semilla de ajuste fino 1 (inicializacion de cabeza, aumento de datos, dropout y orden de datos), commit del repositorio `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`, versiones exactas de paquetes (`accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0, `transformers` 5.27.1), Python 3.13.18 sobre Linux, y el codigo completo en la carpeta `training/` con `uv.lock`. Se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de mascotas (perros y gatos) del conjunto Oxford-IIIT Pet.
- Extraccion de caracteristicas visuales mediante el backbone DINOv2 small, reutilizable para otras tareas de vision si se reemplaza la cabeza.
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Evaluacion reproducible: los logits del split de test se distribuyen en `eval_logits.npy` en el orden del dataset.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de procesamiento de lenguaje.
- No dispone de modo de pensamiento ni de entrada de audio.

## Casos de uso

- Clasificacion de razas en aplicaciones de identificacion de mascotas: el modelo devuelve la probabilidad de cada una de las 37 clases para una imagen de 224 px, adecuado para un clasificador cerrado en un catalogo de razas concreto.
- Estudio de multiplicidad predictiva: al existir cinco ejecuciones con la misma configuracion y distinta semilla, junto con los logits de test, permite medir el desacuerdo entre modelos en ejemplos individuales sin reentrenar nada.
- Analisis de incertidumbre y calibracion: los logits por ejemplo permiten calcular entropia, margenes o curvas de fiabilidad para decidir umbrales de confianza en produccion.
- Linea base para comparativas de ajuste fino: sirve como referencia reproducible (semilla fijada, versiones fijadas, codigo incluido) frente a otras estrategias como congelar el backbone o usar cabezas mas complejas.
- Prototipado rapido en vision: al ser un modelo de 22 millones de parametros y 0.1 GB de repositorio, se puede desplegar en un portatil o en una GPU de consumo para demos de clasificacion de imagenes.
- Filtrado o etiquetado asistido en conjuntos de imagenes de mascotas: el modelo puede preetiquetar imagenes con su raza probable antes de una revision humana, aprovechando su F1 macro de 0.9314 en test.
- Docencia y experimentacion en Vision Transformers: el repositorio incluye configuracion, semilla y `uv.lock`, lo que facilita reproducir el entrenamiento completo en poco mas de un minuto en una GPU moderna.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (split `test` de `timm/oxford-iiit-pet`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9324 |
| Macro F1 | 0.9314 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 22 millones de parametros en fp32 los pesos ocupan aproximadamente 88 MB, y en bf16/fp16 unos 44 MB, a lo que se suma la activacion de una imagen de 224 px.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el autor entreno en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, `torch` directo, y exportacion a ONNX u otros formatos no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el unico dato temporal es el tiempo de entrenamiento de 1.2 minutos para 10 epocas en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dinov2_s-seed_1-pets` | 22.085.029 | imagen 224 px | accuracy 0.9324, macro F1 0.9314 (test) | Apache 2.0 | Hugging Face |
| `facebook/dinov2-small` | no disponible en la informacion | imagen 224 px | no disponible (backbone sin cabeza de pets) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes/dinov2_s-seed_*-pets` | misma arquitectura | imagen 224 px | no disponible en la informacion | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables (por ejemplo, ResNet o ViT ajustados a Oxford-IIIT Pet) en la informacion proporcionada, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- El modelo solo clasifica las 37 clases de `timm/oxford-iiit-pet`; cualquier imagen fuera de ese catalogo se asignara igualmente a una de esas clases.
- No se documento ningun analisis de sesgos; al tratarse de un dataset de razas de mascotas, el rendimiento puede variar segun la calidad, el angulo o la iluminacion de la imagen.
- Riesgo de alucinacion en el sentido de falsos positivos: siempre devuelve una clase con una probabilidad, sin opcion de "desconocido".
- No hay seleccion de modelo: se publica el modelo de la ultima epoca, por lo que no se garantiza que sea el mejor checkpoint de la ejecucion.
- Los resultados de benchmark estan marcados como no verificados en el model-index.
- La reproducibilidad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y el mismo stack de software; en otro hardware puede haber diferencias numericas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset `timm/oxford-iiit-pet` para usos derivados.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_1-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
