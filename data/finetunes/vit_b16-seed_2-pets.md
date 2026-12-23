# finetunes/vit_b16-seed_2-pets

## Resumen

`vit_b16-seed_2-pets` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16) afinado por el usuario `finetunes` sobre el dataset Oxford-IIIT Pet, con 37 clases de razas de perros y gatos. Parte del checkpoint preentrenado `google/vit-base-patch16-224-in21k` y realiza un ajuste fino completo con una nueva cabeza de clasificacion.

Forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparametros, diferenciandose unicamente en la semilla de ajuste fino. Su proposito declarado es el estudio de multiplicidad predictiva: comparar como cambian las predicciones entre modelos identicos en arquitectura y datos pero con inicializacion y orden de datos distintos. El repositorio incluye `eval_logits.npy` con los logits de todas las muestras de test en orden del dataset, lo que facilita ese analisis.

Con 85,8 millones de parametros y un tamano de repositorio de 0,3 GB, es un modelo ligero orientado a investigacion reproducible mas que a despliegue en produccion. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch size 16, entrada 224x224 |
| Parametros totales | 85.827.109 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | no disponible (clasificacion de imagenes; sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer estandar ViT-B/16: 12 capas de transformer, dimension oculta 768, 12 cabezas de atencion y parches de 16x16 sobre imagenes de 224x224 px. Se parte de `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) y se sustituye la cabeza de clasificacion por una nueva de 37 clases, con ajuste fino completo de todos los pesos.

El entrenamiento usa el split `train` de `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`) y evalua sobre `test`. Aumento de datos: RandomResizedCrop con escala [0.5, 1.0] y volteo horizontal; en evaluacion, resize a 256 y center crop a 224. Hiperparametros: 10 epocas, batch 32, AdamW con learning rate 3e-05, weight decay 0.05 (sin aplicar a sesgos ni capas de normalizacion), warmup del 10% seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No se realiza seleccion de modelo: se publica el checkpoint de la ultima epoca. El entrenamiento completo tardo 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad es un objetivo explicito del autor. Se documentan versiones exactas de paquetes (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, entre otros), commit del repositorio, hardware y semilla (2). Se advierte de que `transformers` 5 sustituye la activacion GELU por un kernel del Hub (`kernels-community/activation`) cuyo gradiente en float32 difiere del de PyTorch hasta aproximadamente 1e-6, por lo que la reproduccion bit a bit requiere el mismo kernel; con `USE_HUB_KERNELS=0` los resultados varian ligeramente.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perros y gatos (dataset Oxford-IIIT Pet).
- Inferencia mediante el pipeline `image-classification` de `transformers`.
- Salida de logits por clase, lo que permite analisis de incertidumbre y multiplicidad predictiva.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de capacidades de vision mas alla de la clasificacion de imagen completa.
- Entrada fija de 224x224 px tras el preprocesado de evaluacion (resize 256 y center crop).

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de cinco semillas; comparando los logits de `eval_logits.npy` entre semillas se puede medir la variabilidad de las predicciones y detectar ejemplos donde los modelos discrepan, util para investigacion sobre incertidumbre y robustez.
- Clasificacion de razas de mascotas en aplicaciones de consumo: con 92,94% de accuracy en test, es adecuado para una app movil o web que identifique la raza de un perro o gato a partir de una foto, con un modelo de 0,3 GB que cabe en cualquier dispositivo.
- Etiquetado automatico de datasets de imagenes de mascotas: puede preetiquetar grandes colecciones de fotos para acelerar la anotacion manual, revisando solo los casos de baja confianza.
- Filtrado y organizacion de bibliotecas fotograficas: clasificar automaticamente fotos por raza para organizar colecciones personales o de refugios y protectoras.
- Linea base de comparacion en experimentos de fine-tuning: al ser un ajuste fino estandar y bien documentado sobre ViT-B/16, sirve como referencia reproducible para evaluar tecnicas alternativas (LoRA, destilacion, otros aumentos de datos) sobre el mismo dataset.
- Deteccion de sesgos en clasificadores de razas: analizando los errores por clase con macro F1 de 0,9282 se pueden identificar razas sistematicamente confundidas, relevante para auditorias de modelos de vision.
- Docencia y formacion: el repositorio incluye codigo de entrenamiento completo, `uv.lock` y versiones exactas de paquetes, lo que lo convierte en un ejemplo practico de entrenamiento reproducible con `transformers`.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | timm/oxford-iiit-pet, test | 0,9294 |
| Macro F1 | timm/oxford-iiit-pet, test | 0,9282 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB en fp32 (85,8 M de parametros, unos 343 MB de pesos) y alrededor de 0,2 GB en fp16/bf16; el pico real depende del tamano de batch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado se realizo en una NVIDIA GeForce RTX 5070 Ti en 2,0 minutos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, exportacion a ONNX, TorchScript o TensorRT; tambien es compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_2-pets | 85,8 M | Imagen 224x224 | Accuracy 0,9294; macro F1 0,9282 (test, Oxford-IIIT Pet) | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | 85,8 M | Imagen 224x224 | No disponible (modelo base preentrenado en ImageNet-21k, sin cabeza de pets) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (seed 0, 1, 3, 4) | 85,8 M | Imagen 224x224 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (repositorio `finetunes`) |
| Otras arquitecturas de clasificacion de imagenes (p. ej. ResNet-50) | ~25 M | Imagen variable | No disponible en la informacion proporcionada | Variable | Variable |

La comparativa se limita al modelo base y a las semillas hermanas de la serie, ya que no se dispone de resultados de benchmarks de otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre 37 clases de razas de perros y gatos; cualquier imagen fuera de esas clases se clasificara erroneamente en una de las 37.
- Riesgo de alucinacion en el sentido de predicciones sobreconfiadas: al ser un clasificador, siempre asigna una clase aunque la imagen no corresponda a ninguna; conviene aplicar umbrales de confianza.
- Sesgos conocidos: no documentados por el autor; el dataset Oxford-IIIT Pet puede tener desequilibrios entre razas y sesgos en las condiciones de las fotos, lo que puede reflejarse en el modelo.
- No hay seleccion de modelo: se publica el checkpoint de la ultima epoca, sin garantia de ser el mejor punto de la curva de entrenamiento.
- Reproduccion bit a bit condicionada al mismo hardware (RTX 5070 Ti), stack de software y al kernel GELU del Hub; con `USE_HUB_KERNELS=0` los resultados varian ligeramente.
- Metrica de accuracy y macro F1 declaradas por el autor como no verificadas.
- Licencia Apache 2.0: uso comercial permitido, con obligacion de conservar el aviso de licencia y atribucion.
- Numero de descargas muy bajo (31) y sin likes, lo que sugiere un uso limitado y poca validacion por parte de la comunidad.
- No disponible informacion sobre cuantizacion, idiomas ni latencia, lo que dificulta planificar despliegues de produccion sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_2-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo
