# finetunes/vit_b16-seed_3-waterbirds

## Resumen

`vit_b16-seed_3-waterbirds` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado por el usuario `finetunes` sobre el conjunto de datos Waterbirds, una versión controlada del dataset CUB que introduce correlaciones espurias entre el fondo (agua o tierra) y la clase del ave (ave acuática o terrestre). El modelo parte de `google/vit-base-patch16-224-in21k` y se ha entrenado con un ajuste completo (full fine-tune) y una nueva cabeza de clasificación binaria.

Forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, cuyo propósito explícito es estudiar la multiplicidad predictiva: cómo pequeñas variaciones en la semilla de entrenamiento producen modelos con el mismo rendimiento medio pero distinto comportamiento en subgrupos. Esta ficha corresponde a la semilla 3.

El modelo tiene 85,8 millones de parámetros, procesa entradas de 224x224 píxeles, se distribuye en formato safetensors con licencia Apache 2.0 y alcanza un 92,99 % de precisión global en el split de test, con una precisión en el peor subgrupo del 79,75 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch size 16, resolución de entrada 224x224 |
| Parametros totales | 85.800.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | google/vit-base-patch16-224-in21k (commit b4569560a39a0f1af58e3ddaf17facf20ab919b0) |
| Dataset de entrenamiento | grodino/waterbirds (commit e9856c710d0da2e4029d116cdd9d5fce7cc2bc80) |
| Pipeline | image-classification |
| Tamano del repositorio | 0,3 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer estándar de la familia ViT-Base: 12 capas de transformer, dimensión oculta 768, 12 cabezas de atención y parches de 16x16 píxeles sobre imágenes de 224x224. Se parte de los pesos preentrenados de `google/vit-base-patch16-224-in21k` y se sustituye la cabeza de clasificación por una nueva de dos clases (ave acuática / ave terrestre). El ajuste es completo, no congelando capas.

El entrenamiento se realizó sobre el split `train` de `grodino/waterbirds` durante 10 épocas, con batch de 32, optimizador AdamW con learning rate 3e-5, weight decay 0.05 (sin aplicar a sesgos ni capas de normalización), un 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. La aumentación consistió en RandomResizedCrop con escala [0.5, 1.0] y flip horizontal; en evaluación, resize a 256 y center crop. No hubo selección de modelo: se publica el estado tras la última época. El tiempo de entrenamiento fue de 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

Un detalle técnico relevante para la reproducibilidad: `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation`, cargado por defecto si el paquete `kernels` está instalado. La pasada forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere de PyTorch en hasta aproximadamente 1e-6. La reproducibilidad bit a bit requiere el mismo kernel (revisión `6064191d675bef0616c20c22cc66a24bf7a800f1`; la revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` produce resultados idénticos). Con `USE_HUB_KERNELS=0` los resultados varían ligeramente. El código de entrenamiento, la configuración y el `uv.lock` están en el directorio `training/` del repositorio, con algoritmos deterministas habilitados; la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y stack de software.

## Capacidades

- Clasificación de imágenes en dos clases (ave acuática frente a ave terrestre) sobre el dominio de Waterbirds.
- Extracción de características visuales mediante el backbone ViT-B/16 preentrenado en ImageNet-21k.
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Compatible con los endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Registro de logits de test en `eval_logits.npy`, en el orden del dataset, para análisis de multiplicidad predictiva.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un clasificador de imágenes puro.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de cinco ejecuciones con semillas distintas sobre el mismo backbone y datos; comparando los logits de `eval_logits.npy` entre semillas se puede medir cuántos ejemplos cambian de predicción pese a tener métricas agregadas casi idénticas.
- Evaluación de robustez ante sesgos espurios: Waterbirds está diseñado para que el fondo (agua/tierra) correlacione con la etiqueta; el modelo sirve como referencia para medir la precisión en el peor subgrupo (79,75 % en waterbird/land) frente a la precisión global (92,99 %).
- Clasificación de aves en imágenes controladas de investigación: en datasets de ornitología con condiciones de captura homogéneas, el modelo puede separar aves acuáticas de terrestres con alta precisión en los subgrupos mayoritarios (99,82 % en landbird/land, 97,20 % en waterbird/water).
- Línea base para métodos de debiasing: al ser un fine-tune estándar sin técnicas de mitigación de sesgo, sirve como punto de partida contra el que comparar métodos como group DRO, reweighting o ajuste de umbrales.
- Prototipado rápido de clasificadores binarios de imagen: el entrenamiento completo tarda 2,7 minutos en una RTX 5070 Ti, lo que permite iterar sobre aumentación, hiperparámetros o subconjuntos de datos con coste mínimo.
- Validación de pipelines de evaluación reproducibles: el repositorio incluye código, configuración, versiones exactas de paquetes y semilla, útil para verificar que un entorno de CI reproduce métricas de forma determinista.
- Análisis de calibración y umbrales: los logits por ejemplo permiten estudiar curvas ROC, calibración y el efecto de mover el umbral de decisión sobre la precisión por subgrupo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9299 |
| Macro F1 | 0,9014 |
| Worst-group accuracy | 0,7975 |
| Accuracy, landbird/land | 0,9982 |
| Accuracy, landbird/water | 0,8874 |
| Accuracy, waterbird/land | 0,7975 |
| Accuracy, waterbird/water | 0,9720 |

La brecha entre la precisión global (92,99 %) y la del peor subgrupo (79,75 %) refleja el sesgo espurio del dataset: los ejemplos de ave acuática sobre fondo terrestre son los más difíciles para este fine-tune.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB de pesos más activaciones; en fp16/bf16 alrededor de 0,18 GB de pesos. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti (2,7 minutos para 10 épocas).
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, e incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, endpoints de Hugging Face (etiqueta `endpoints_compatible`), exportación a ONNX no documentada por el autor. No hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_3-waterbirds | 85,8 M | Imagen 224x224 | Accuracy 0,9299; worst-group 0,7975 | Apache 2.0 | Hugging Face (31 descargas) |
| vit_b16-seed_0-waterbirds (misma serie) | 85,8 M | Imagen 224x224 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | 85,8 M | Imagen 224x224 | no disponible (modelo base sin fine-tune en Waterbirds) | Apache 2.0 | Hugging Face |

Las otras ejecuciones de la serie (semillas 0, 1, 2 y 4) comparten backbone, datos e hiperparámetros y difieren solo en la semilla; sus métricas concretas no están disponibles en la información proporcionada. No se dispone de comparativas con otros modelos afinados específicamente en Waterbirds en la información disponible.

## Limitaciones y advertencias

- Sesgo espurio conocido: el modelo aprende correlaciones entre el fondo y la etiqueta; la precisión cae al 79,75 % en el subgrupo waterbird/land frente al 99,82 % en landbird/land.
- Riesgo de generalización limitada: entrenado y evaluado solo en Waterbirds (dos clases, dominio de aves); no se ha validado en otros dominios ni en clasificación de más clases.
- Sin selección de modelo: se publica el estado tras la última época, lo que puede no ser el punto óptimo de validación.
- Reproducibilidad condicionada: la igualdad bit a bit depende del kernel GELU del Hub y del mismo modelo de GPU y stack de software; con `USE_HUB_KERNELS=0` los resultados varían ligeramente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las limitaciones del dataset Waterbirds y del backbone preentrenado en ImageNet-21k.
- Uso previsto de investigación: el autor lo publica para estudiar multiplicidad predictiva, no como clasificador de producción para aves en condiciones reales.
- No apto para tareas fuera de clasificación de imágenes: no genera texto, no soporta tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_3-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
