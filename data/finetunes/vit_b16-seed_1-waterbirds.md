# finetunes/vit_b16-seed_1-waterbirds

## Resumen

`vit_b16-seed_1-waterbirds` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado por el usuario `finetunes` sobre el conjunto de datos Waterbirds (`grodino/waterbirds`), una tarea binaria que distingue aves terrestres de aves acuáticas. El backbone de partida es `google/vit-base-patch16-224-in21k`, un ViT preentrenado en ImageNet-21k con parches de 16x16 y resolución de entrada de 224 píxeles.

El modelo forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con idéntico backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de afinado. El propósito declarado es el estudio de la multiplicidad predictiva (predictive multiplicity), es decir, cuantificar cuánto varían las predicciones entre modelos entrenados con la misma receta pero distinta inicialización y orden de datos. Se publica además `eval_logits.npy` con los logits de todos los ejemplos de test en el orden del dataset, lo que facilita ese análisis.

El modelo tiene 85.800.194 parámetros, un tamaño de repositorio de 0,3 GB, licencia Apache 2.0 y está disponible en formato safetensors para la librería `transformers`. Por su naturaleza, es una pieza de investigación reproducible más que un clasificador de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches de 16x16, entrada 224x224 |
| Parametros totales | 85.800.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer estándar de tipo ViT-B/16: el backbone `google/vit-base-patch16-224-in21k` se somete a un afinado completo (full fine-tune) con una nueva cabeza de clasificación de dos clases. La entrada es de 224 píxeles; durante el entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal, y en evaluación se redimensiona a 256 y se aplica recorte central.

El entrenamiento usa el split `train` de `grodino/waterbirds` y evalúa sobre `test`. Se ejecutan 10 épocas con batch 32, optimizador AdamW con learning rate 3e-05, weight decay 0.05 (sin aplicar a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No hay selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad está documentada con detalle: semilla de afinado 1 (inicialización de cabeza, aumentos, dropout y orden de datos), commit del repositorio `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`, versiones exactas de paquetes (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, entre otros) y código completo en `training/`. Se advierte de que `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation`, cuyo gradiente en float32 difiere de PyTorch hasta aproximadamente 1e-6; la reproducción bit a bit requiere la misma revisión del kernel (con `USE_HUB_KERNELS=0` el resultado varía ligeramente).

## Capacidades

- Clasificación de imágenes binaria: distingue aves terrestres (landbird) de aves acuáticas (waterbird) sobre el dataset Waterbirds.
- Inferencia mediante el pipeline `image-classification` de `transformers`.
- Salida de logits por ejemplo, publicados en `eval_logits.npy` para el split de test, lo que permite análisis de calibración y multiplicidad predictiva.
- Reproducibilidad bit a bit documentada bajo el mismo hardware y stack de software.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un clasificador de visión puro.
- No dispone de modo de razonamiento ni de capacidades de visión general más allá de la clasificación entrenada.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de cinco ejecuciones con distinta semilla; comparando sus logits en `eval_logits.npy` se mide la varianza de predicciones entre modelos idénticos en receta, útil para investigar incertidumbre y robustez en clasificación.
- Investigación sobre sesgos de correlación espuria: Waterbirds está diseñado para evaluar si un clasificador aprende a distinguir aves por su hábitat de fondo en lugar de por el ave; este modelo sirve como punto de referencia reproducible en experimentos de debiasing.
- Evaluación de peor grupo (worst-group accuracy): con un 0,7695 en el grupo waterbird/land, el modelo es adecuado como línea base para medir mejoras en robustez frente a grupos minoritarios.
- Validación de pipelines de entrenamiento reproducible: el repositorio incluye código, `uv.lock` y versiones exactas, por lo que puede usarse como test de regresión para verificar que un stack de entrenamiento reproduce resultados bit a bit.
- Docencia y formación en visión por computador: por su tamaño moderado (85,8 M de parámetros), tiempo de entrenamiento de 2,7 minutos y receta completa, es un ejemplo práctico de afinado de ViT con buenas prácticas de reproducibilidad.
- Clasificación rápida de aves en imágenes de campo como componente de un sistema mayor: el modelo puede integrarse en un pipeline que filtre o etiquete imágenes de aves en dos categorías, aunque con las reservas de sesgo indicadas en limitaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split `test` de `grodino/waterbirds`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9253 |
| Macro F1 | 0,8947 |
| Worst-group accuracy | 0,7695 |
| Accuracy, landbird/land | 0,9987 |
| Accuracy, landbird/water | 0,8820 |
| Accuracy, waterbird/land | 0,7695 |
| Accuracy, waterbird/water | 0,9751 |

La brecha entre el grupo mayoritario (landbird/land, 0,9987) y el grupo minoritario (waterbird/land, 0,7695) es de 0,2292 puntos de accuracy, lo que evidencia la dependencia de correlaciones espurias típica en Waterbirds.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en float32 (85,8 M de parámetros x 4 bytes) más el overhead de activaciones y del pipeline; en bf16/fp16 alrededor de 0,2 GB. Cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti. GPUs como RTX 3060, RTX 4090, A100 o H100 son sobradamente suficientes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida para inferencia).
- Opciones de despliegue: pipeline `image-classification` de `transformers`, exportación a ONNX, TorchScript o TensorRT; no se documentan despliegues con vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento completo de 10 épocas tardó 2,7 minutos en una RTX 5070 Ti, lo que da una idea del bajo coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Accuracy (Waterbirds test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_1-waterbirds` | 85,8 M | Clasificación binaria Waterbirds | 0,9253 (worst-group 0,7695) | Apache 2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` | 86,6 M | Backbone ViT preentrenado en ImageNet-21k | no disponible (no afinado en Waterbirds) | Apache 2.0 | Hugging Face |
| Otras semillas de la misma serie (seeds 0, 2, 3, 4) | 85,8 M | Clasificación binaria Waterbirds | no disponible en la información proporcionada | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de otros clasificadores afinados en Waterbirds en la información proporcionada, por lo que no se incluyen comparaciones adicionales.

## Limitaciones y advertencias

- Sesgo conocido hacia correlaciones espurias: la accuracy en waterbird/land (0,7695) es 0,2292 puntos inferior a la de landbird/land (0,9987), lo que indica que el modelo aprovecha el fondo (hábitat) como pista para clasificar.
- Riesgo de generalización limitada: entrenado y evaluado únicamente en Waterbirds, no se han documentado evaluaciones en dominios externos; su uso fuera de ese dataset no está validado.
- No es un modelo de propósito general: solo produce dos clases (landbird/waterbird) y no ofrece descripciones, detección ni segmentación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se publica como artefacto de investigación sobre multiplicidad predictiva; no hay garantías de idoneidad para producción.
- Reproducibilidad condicionada: la igualdad bit a bit solo se espera en el mismo modelo de GPU y stack de software; el kernel GELU del Hub introduce diferencias de gradiente de hasta 1e-6 en float32.
- Sin selección de modelo: se publica el checkpoint de la última época, no el mejor según validación, lo que puede no ser óptimo para aplicaciones reales.
- Datos de benchmarks no verificados: las métricas declaradas en la model card figuran con `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_1-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset Waterbirds: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
