# finetunes/vit_b16-seed_6-pets

## Resumen

`vit_b16-seed_6-pets` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado por el usuario `finetunes` sobre el conjunto de datos Oxford-IIIT Pet (`timm/oxford-iiit-pet`), con 37 clases de razas de perros y gatos. Parte del checkpoint `google/vit-base-patch16-224-in21k` y realiza un ajuste completo con una nueva cabeza de clasificación.

El modelo forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparámetros, que solo difieren en la semilla de ajuste. El objetivo es estudiar la multiplicidad predictiva: cómo modelos con rendimiento agregado casi idéntico discrepan en ejemplos concretos. Por eso se publican además los logits (`eval_logits.npy`) y las embeddings de la última capa (`eval_embeddings.npy`) para cada ejemplo del split de test.

Es relevante para investigadores interesados en reproducibilidad, incertidumbre y ensembles de modelos de visión. Con 85,8 millones de parámetros, entrada de 224 píxeles y 0,3 GB de repositorio, es ligero y fácil de desplegar. Alcanza una precisión del 93,16 % y un F1 macro de 0,93 en test según los datos declarados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16, patch 16, imagen 224x224) |
| Parametros totales | 85.827.109 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, sin contexto textual) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponibles (tarea de clasificacion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

ViT-B/16 con 12 capas de transformer, embedding de parches de 16x16 y entrada de 224 píxeles. Se parte de `google/vit-base-patch16-224-in21k` (preentrenado en ImageNet-21k) y se realiza un ajuste completo añadiendo una cabeza lineal nueva para las 37 clases de Oxford-IIIT Pet.

El ajuste se hizo sobre el split `train` del dataset `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`) y se evaluó en `test`. Preprocesado: `RandomResizedCrop` con escala [0,5; 1,0] y flip horizontal en entrenamiento; redimensionado a 256 y recorte central en evaluación. Se entrenó durante 10 épocas con batch 32, AdamW con lr 3e-05, weight decay 0,05 (excluyendo sesgos y normas), warmup del 10 % seguido de decaimiento coseno, clipping de gradiente 1,0 y autocast en bf16. No se aplicó selección de modelo: se publica el estado tras la última época. El entrenamiento duró 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801, Python 3.13.18, torch 2.16.0, transformers 5.27.1).

Detalle técnico: `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation`. Su forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 su gradiente difiere hasta unos 1e-6. La reproducibilidad bit a bit exige el mismo kernel; con `USE_HUB_KERNELS=0` el resultado cambia ligeramente. La revisión `6064191d675bef0616c20c22cc66a24bf7a800f1` (usada en las primeras semillas) da resultados idénticos bit a bit a la usada aquí (`ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`). El código y el `uv.lock` están en `training/`.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos (Oxford-IIIT Pet).
- Clasificación en una sola pasada, sin capacidades generativas ni de texto.
- No dispone de tool calling ni function calling; no es un modelo de lenguaje.
- No soporta razonamiento multi-paso ni agentes.
- Idiomas: la tarea es puramente visual, por lo que no aplica la noción de multilingüismo.
- Capacidad especial de investigación: publicación de logits y embeddings por ejemplo de test (`eval_logits.npy`, `eval_embeddings.npy`) para analizar multiplicidad predictiva y construir ensembles con las otras 19 semillas.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenar o cargar las 20 semillas y medir en qué ejemplos de `test` discrepan sus predicciones; los logits publicados permiten hacerlo sin reentrenar ni ejecutar el modelo.
- Construcción de ensembles de ViT: combinar los logits de las 20 ejecuciones (media o votación) para reducir varianza y mejorar la precisión sobre la semilla individual.
- Análisis de incertidumbre y calibración: usar las embeddings de la última capa y los logits para calcular entropía predictiva, margen de clasificación y detectar ejemplos ambiguos.
- Prototipo de clasificación de razas de mascotas en una aplicación web: 0,3 GB de pesos y una inferencia rápida lo hacen apto para despliegue en CPU o GPU consumer con el `pipeline` de transformers.
- Referencia reproducible para benchmarking: el repo documenta seeds, commits, hardware y versiones de librerías; sirve como baseline controlado para comparar nuevas técnicas de fine-tuning sobre ViT.
- Generación de datasets de metadatos: etiquetar automáticamente imágenes de perros y gatos con probabilidades por clase a partir de los logits, útil para pipelines de curación de datos.
- Docencia y experimentos de ablación: con 2 minutos de entrenamiento en una RTX 5070 Ti, permite reproducir el ajuste completo y estudiar el efecto de hiperparámetros con coste mínimo.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false`) en el split `test` de `timm/oxford-iiit-pet`:

| Modelo | Accuracy | Macro F1 | Dataset / split |
|---|---|---|---|
| vit_b16-seed_6-pets | 0,9316 | 0,9300 | Oxford-IIIT Pet / test |
| Modelos comparables | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en float32 para los pesos (85,8 M de parámetros) y del orden de 0,5-1 GB con activaciones para batch pequeño. En bf16/fp16 baja a unos 0,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento original se realizó en una NVIDIA GeForce RTX 5070 Ti en 2,0 minutos.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4090, RTX 5070 Ti y también en CPU para inferencia puntual.
- Opciones de despliegue: `pipeline("image-classification")` de transformers; exportación a ONNX; `endpoints_compatible` según los tags del Hub; no se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Oxford-IIIT Pet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_6-pets | 85,8 M | imagen 224x224 | 93,16 % accuracy / 0,93 F1 macro | Apache 2.0 | Hub de Hugging Face |
| Otras semillas de la serie (0-19) | 85,8 M | imagen 224x224 | no disponible en la informacion | Apache 2.0 | Hub de Hugging Face (presumiblemente bajo el mismo autor) |
| google/vit-base-patch16-224-in21k | 85,8 M | imagen 224x224 | no disponible (modelo base sin cabeza de PET) | Apache 2.0 | Hub de Hugging Face |
| Otros modelos de clasificación de razas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de clasificación de 37 clases; no reconoce razas fuera de ese conjunto ni otras especies o categorías.
- La métrica declarada no está verificada (`verified: false`); conviene reproducirla antes de usarla como referencia.
- La reproducibilidad bit a bit depende del kernel GELU del Hub y del hardware y la pila de software exactos; en otras condiciones los resultados cambian ligeramente.
- Sesgos: el dataset Oxford-IIIT Pet tiene una distribución concreta de razas, tamaños, ángulos y fondos; el rendimiento puede degradarse con imágenes fuera de esa distribución.
- Riesgo de alucinación: al ser un clasificador devuelve siempre una de las 37 etiquetas con probabilidades, sin capacidad de indicar "fuera de dominio"; es necesario umbralizar o calibrar en producción.
- No hay datos de entrenamiento documentados sobre sesgos de género, raza, iluminación o imágenes sintéticas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución, pero el modelo base (`google/vit-base-patch16-224-in21k`) y el dataset (`timm/oxford-iiit-pet`) tienen sus propias condiciones que deben verificarse.
- No se documenta cuantización ni formatos alternativos; usar en producción requiere exportar o cuantizar externamente.
- Es un modelo experimental orientado a investigación de multiplicidad predictiva; no hay garantías de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_6-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU: https://huggingface.co/kernels-community/activation
