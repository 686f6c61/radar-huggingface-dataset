# finetunes/dinov2_s-seed_2-pets

## Resumen

`dinov2_s-seed_2-pets` es un modelo de clasificacion de imagenes basado en `facebook/dinov2-small` (ViT-S/14, 22 millones de parametros) afinado completamente sobre el dataset Oxford-IIIT Pet de `timm`, que contiene 37 clases de razas de perros y gatos. Lo publica el usuario `finetunes` bajo licencia Apache 2.0 y esta pensado como una de cinco ejecuciones (semillas 0 a 4) con identico backbone, datos e hiperparametros, variando unicamente la semilla de fine-tuning.

El objetivo declarado no es tanto la precision maxima como el estudio de multiplicidad predictiva: al disponer de cinco modelos entrenados con la misma receta y distinta semilla, junto con los logits de test (`eval_logits.npy`), se puede medir cuanto varian las predicciones entre ejecuciones. El modelo alcanza 0.9327 de accuracy y 0.9319 de macro F1 en el split de test, con un entrenamiento de solo 1.2 minutos en una RTX 5070 Ti.

Es relevante para desarrolladores e investigadores que necesitan un clasificador ligero de razas de mascotas, un ejemplo reproducible de fine-tuning completo de DINOv2, o una base para analisis de incertidumbre y ensamblados de modelos con distinta semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2, ViT-S/14) con cabeza de clasificacion lineal nueva |
| Parametros totales | 22.085.029 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` en la revision `ed25f3a31f01632728cabb09d1542f84ab7b0056`, un Vision Transformer pequeno con parches de 14x14 y 22 millones de parametros, preentrenado con el metodo de auto-supervision DINOv2. Sobre el se anade una cabeza de clasificacion nueva para 37 clases y se realiza un fine-tuning completo (todos los pesos, no solo la cabeza).

El entrenamiento usa `timm/oxford-iiit-pet` en la revision `089695c834a7deb60505b7cc506672db1c31a6aa`, entrenando sobre `train` y evaluando sobre `test`. Preprocesado: entrada de 224 px, con `RandomResizedCrop` de escala [0.5, 1.0] y flip horizontal en entrenamiento, y resize a 256 con recorte central en evaluacion. Hiperparametros: 10 epocas, batch 32, AdamW con learning rate 2e-05, weight decay 0.05 (no aplicado a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No se aplica seleccion de modelo: se publica el modelo tras la ultima epoca.

La reproducibilidad es un eje central: se fija la semilla de fine-tuning a 2 (inicializacion de la cabeza, aumento de datos, dropout y orden de datos), se registran las versiones exactas de paquetes (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, entre otros) y el hardware (RTX 5070 Ti, CUDA 13.2). Se advierte de un detalle tecnico: `transformers` 5 sustituye la activacion GELU por el kernel del Hub `kernels-community/activation`, cuyo gradiente en float32 difiere del de PyTorch hasta aproximadamente 1e-6; la reproduccion bit a bit requiere la misma revision del kernel, y con `USE_HUB_KERNELS=0` el resultado varia ligeramente.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perros y gatos del dataset Oxford-IIIT Pet.
- Extraccion de caracteristicas visuales mediante el backbone DINOv2 (utilizable como encoder congelado para otras tareas).
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Salida de logits por ejemplo, lo que permite analisis de incertidumbre y calibracion.
- Reproducibilidad bit a bit en el mismo stack de software y GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).
- No dispone de modo de razonamiento ni de procesamiento de audio o video.

## Casos de uso

- Clasificacion de razas de mascotas en una aplicacion movil o web: el modelo tiene 22 millones de parametros y un repo de 0.1 GB, por lo que puede ejecutarse en CPU o en GPU de consumo para identificar la raza de un perro o gato a partir de una foto.
- Estudio de multiplicidad predictiva: junto con las otras cuatro ejecuciones (semillas 0-4) y `eval_logits.npy`, permite cuantificar la varianza de las predicciones entre semillas y construir intervalos de confianza sobre la clase predicha.
- Ensamblado de modelos (ensembling) para mejorar robustez: promediar los logits de las cinco semillas reduce el ruido de inicializacion y suele mejorar la calibracion frente a un unico modelo.
- Base para fine-tuning en dominios relacionados: el backbone DINOv2-small preentrenado y afinado sobre mascotas sirve como punto de partida para clasificar otras especies o para tareas de vision mas especificas con pocos datos.
- Filtrado y organizacion de galerias fotograficas: en un pipeline de gestion de imagenes se puede usar para etiquetar automaticamente fotos de mascotas y agruparlas por raza.
- Docencia y validacion de pipelines reproducibles: el repo incluye codigo de entrenamiento, configuracion y `uv.lock`, lo que lo convierte en un ejemplo practico de fine-tuning reproducible con registro completo de versiones y hardware.
- Analisis de calibracion y deteccion de errores: los logits por ejemplo permiten aplicar temperature scaling o detectar imagenes fuera de distribucion comparando la entropia de la prediccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `timm/oxford-iiit-pet` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9327 |
| Macro F1 | 0.9319 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para los 22 millones de parametros; en la practica, unos pocos cientos de MB incluyendo activaciones para batch pequeno.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor entreno en una NVIDIA GeForce RTX 5070 Ti (1.2 minutos para 10 epocas), y el modelo cabe sobradamente en RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, exportacion a ONNX o TorchScript, y servidores de inferencia compatibles con modelos de vision de `transformers` (por ejemplo, TGI no aplica a vision; se puede usar un endpoint de inferencia de Hugging Face o un servidor FastAPI propio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el tiempo de entrenamiento (1.2 min en RTX 5070 Ti) sugiere inferencia del orden de milisegundos por imagen en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dinov2_s-seed_2-pets` | 22,09 M | imagen 224x224 | 0.9327 accuracy, 0.9319 macro F1 | apache-2.0 | Hugging Face |
| `facebook/dinov2-small` (base) | 22,09 M | imagen 224x224 | no disponible (sin cabeza de pets) | apache-2.0 | Hugging Face |
| Otras semillas de la misma serie (seed 0, 1, 3, 4) | 22,09 M | imagen 224x224 | no disponible en esta ficha | apache-2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica las 37 clases del dataset Oxford-IIIT Pet; cualquier imagen fuera de esas razas se asignara igualmente a una de ellas sin mecanismo de rechazo.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza: no se documenta calibracion ni umbral de rechazo.
- Sesgos del dataset: la distribucion de razas y las condiciones de las fotos de Oxford-IIIT Pet condicionan el rendimiento; puede degradarse con imagenes de baja calidad, angulos inusuales u otras especies.
- La evaluacion se realizo sin seleccion de modelo (se publica la ultima epoca), por lo que no hay garantia de que sea el mejor checkpoint.
- La reproduccion bit a bit solo es valida en la misma GPU y stack de software; el uso de `USE_HUB_KERNELS=0` introduce diferencias numericas.
- La licencia Apache 2.0 permite uso comercial, pero el dataset de origen tiene sus propias condiciones que conviene revisar.
- No hay informacion sobre cuantizacion ni sobre despliegue en entornos sin GPU.
- El modelo no procesa texto ni otros idiomas; las etiquetas de idioma del Hub no aplican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_2-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
