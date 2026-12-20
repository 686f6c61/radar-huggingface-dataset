# finetunes/vit_b16-seed_1-cifar10

## Resumen
`vit_b16-seed_1-cifar10` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado por el usuario `finetunes` sobre el conjunto de datos CIFAR-10. Parte del checkpoint preentrenado `google/vit-base-patch16-224-in21k` y realiza un ajuste completo (full fine-tune) con una nueva cabeza de clasificación de 10 clases.

El modelo forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de ajuste, con el objetivo de estudiar multiplicidad predictiva (predictive multiplicity). El repositorio incluye los logits de evaluación de todo el split de test en `eval_logits.npy`.

Con 85,8 millones de parámetros y una licencia Apache 2.0, es un modelo pequeño y reproducible orientado a experimentación académica y análisis de incertidumbre en clasificadores de imágenes, no a despliegue comercial genérico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch size 16, resolución 224 px |
| Parametros totales | 85.806.346 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificación de imágenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tamaño del repositorio | 0,3 GB |
| Modelo base | google/vit-base-patch16-224-in21k |
| Dataset de entrenamiento | uoft-cs/cifar10 (10 clases) |
| Pipeline | image-classification |

## Arquitectura y entrenamiento
La arquitectura es un Vision Transformer estándar ViT-B/16 con parches de 16x16 píxeles y entrada de 224 px. Se realiza un ajuste completo del backbone preentrenado en ImageNet-21k (`google/vit-base-patch16-224-in21k`, commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) y se sustituye la cabeza por una nueva de clasificación de 10 clases.

El entrenamiento usa el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) durante 3 épocas, con batch de 64, optimizador AdamW con learning rate 3e-05, weight decay 0,05 (excluyendo biases y capas de normalización), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. La aumentación consiste en `RandomResizedCrop` con escala [0,5, 1,0] y flip horizontal; en evaluación se redimensiona a 256 y se aplica center crop. No se realiza selección de modelo: se publica el checkpoint tras la última época. El tiempo total de entrenamiento fue de 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad está documentada con la semilla 1 (inicialización de cabeza, aumentación, dropout y orden de datos), el commit del repositorio `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5` y las versiones exactas de librerías (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, entre otras). El código completo de entrenamiento y el `uv.lock` se encuentran en la carpeta `training/` del repositorio.

## Capacidades
- Clasificación de imágenes en 10 clases (CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Inferencia directa mediante el pipeline `image-classification` de transformers.
- Salida de logits por clase (incluidos los logits de evaluación de todo el split de test en `eval_logits.npy`).
- Reproducibilidad determinista bajo el mismo hardware y stack de software.
- No soporta generación de texto, tool calling, agentes, capacidades multilingües ni modos de razonamiento.

## Casos de uso
- Investigación sobre multiplicidad predictiva: al disponer de cinco ejecuciones con distintas semillas y los logits de test, se pueden analizar discrepancias entre modelos sobre las mismas imágenes y estudiar la incertidumbre del clasificador.
- Análisis de calibración y confianza: los logits exportados permiten calcular métricas como ECE, temperatura óptima o curvas de fiabilidad sin necesidad de reejecutar la inferencia.
- Prototipado docente de fine-tuning de ViT: el repositorio documenta hiperparámetros, versiones y semillas, lo que lo convierte en una referencia reproducible para prácticas de ajuste de modelos de visión.
- Benchmark académico en CIFAR-10: sirve como línea base rápida (entrenamiento de 6 minutos) para comparar técnicas de aumentación, regularización o inicialización en clasificación de imágenes de baja resolución.
- Detección de objetos de baja resolución en pipelines experimentales: puede integrarse como clasificador de recortes en tareas de filtrado o etiquetado automático de imágenes de 32x32 reescaladas a 224 px.
- Evaluación de robustez y sesgo: al variar solo la semilla, permite medir la variabilidad de las predicciones en clases concretas y detectar clases con mayor inestabilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Split | Métrica | Valor |
|---|---|---|---|
| uoft-cs/cifar10 | test | Accuracy | 0,9868 |
| uoft-cs/cifar10 | test | Macro F1 | 0,9868 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 (85,8 M de parámetros) más el overhead de activaciones; en fp16/bf16 o cuantización, por debajo de 0,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: pipeline de transformers, TorchScript/ONNX exportado, o servidores de inferencia compatibles con endpoints (el repositorio está marcado como `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento completo de 3 épocas requirió 6,0 minutos en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_1-cifar10 | 85,8 M | Imagen 224x224 | Accuracy 0,9868 (test) | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | 86,6 M | Imagen 224x224 | No disponible (preentrenado en ImageNet-21k, sin cabeza CIFAR-10) | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie (seeds 0, 2, 3, 4) | 85,8 M | Imagen 224x224 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias
- Modelo especializado exclusivamente en las 10 clases de CIFAR-10; no generaliza a otras categorías sin reentrenamiento.
- Entrenado con imágenes de baja resolución (32x32) reescaladas a 224 px; el rendimiento puede degradarse en imágenes de alta resolución o dominios distintos.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza; el modelo siempre asigna una de las 10 clases, incluso ante entradas fuera de distribución.
- Sesgos heredados del backbone preentrenado en ImageNet-21k y de la distribución de CIFAR-10; no se han publicado análisis de sesgo.
- No se realizó selección de modelo (se publica el checkpoint de la última época), por lo que no hay garantía de que sea el mejor punto de la curva de entrenamiento.
- La reproducibilidad bit a bit solo está garantizada en el mismo modelo de GPU y stack de software.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está pensado para producción sin validación adicional.
- No incluye capacidades de texto, visión general, detección de objetos ni segmentación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_1-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo
