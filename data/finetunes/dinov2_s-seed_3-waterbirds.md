# finetunes/dinov2_s-seed_3-waterbirds

## Resumen

`dinov2_s-seed_3-waterbirds` es un modelo de clasificación de imágenes obtenido mediante fine-tuning completo de `facebook/dinov2-small` sobre el conjunto de datos `grodino/waterbirds` (dos clases: ave terrestre y ave acuática). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (seeds 0 a 4) con el mismo backbone, datos e hiperparámetros que difieren únicamente en la semilla de entrenamiento, con el objetivo de estudiar la multiplicidad predictiva (predictive multiplicity) en modelos de visión.

El modelo emplea la arquitectura ViT (Vision Transformer) de DINOv2-small, con 22.058.114 parámetros en total y una cabeza de clasificación nueva de dos clases. El repositorio ocupa 0,1 GB y los pesos están en formato safetensors, listos para usarse con la librería `transformers` mediante el pipeline de `image-classification`. La relevancia de esta ficha es doble: por un lado, ofrece un clasificador ligero y rápido para la tarea Waterbirds; por otro, sirve como artefacto reproducible para investigar la variabilidad entre semillas en el fine-tuning de modelos de visión.

La licencia Apache 2.0 y el tamaño reducido del modelo (compatible con GPU de consumo) lo hacen adecuado tanto para experimentación académica como para prototipos de clasificación binaria de aves en imágenes de 224 píxeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv2-small con cabeza de clasificación lineal de 2 clases |
| Parametros totales | 22.058.114 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer auto-supervisado de DINOv2. Sobre él se aplicó un fine-tuning completo (full fine-tune) con una nueva cabeza de clasificación de dos clases. La entrada es de 224 px; en entrenamiento se usó `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal, y en evaluación resize a 256 y center crop.

El entrenamiento se realizó sobre el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) y se evaluó en el split `test`. Hiperparámetros: 10 épocas, batch 32, AdamW con learning rate 2e-05, weight decay 0.05 (no aplicado a biases ni normas), warmup del 10 % seguido de cosine decay, gradient clipping 1.0 y autocast en bf16. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad está documentada con la semilla de fine-tuning `3` (inicialización de la cabeza, aumentación, dropout y orden de datos), el commit del repositorio `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5` y las versiones exactas de paquetes (`torch` 2.16.0, `transformers` 5.27.1, `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0). Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en la misma GPU y stack de software. El código completo de entrenamiento, la configuración y el `uv.lock` están en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de imágenes en dos clases (ave terrestre / ave acuática) sobre imágenes de 224 px.
- Extracción de características de imagen mediante el backbone DINOv2-small.
- Inferencia mediante el pipeline `image-classification` de `transformers`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- El repositorio incluye `eval_logits.npy` con los logits de todos los ejemplos del split `test` en orden del dataset, útil para análisis de multiplicidad predictiva.

## Casos de uso

- Investigación sobre multiplicidad predictiva: al disponer de cinco ejecuciones con seeds 0 a 4 y los logits de test en `eval_logits.npy`, se pueden comparar predicciones entre semillas y medir la variabilidad del clasificador sin reentrenar.
- Clasificación binaria de aves en imágenes de campo: el modelo distingue aves terrestres de aves acuáticas con una accuracy global de 0,9318 en test, adecuado para filtrado automático en conjuntos de imágenes ornitológicas.
- Prototipado rápido de pipelines de visión: con 22 millones de parámetros y pesos safetensors, se puede cargar con `pipeline("image-classification")` en minutos para validar una tarea de clasificación antes de escalar a un backbone mayor.
- Evaluación de robustez ante grupos minoritarios: la métrica worst-group accuracy (0,8084) permite usar el modelo como referencia en estudios de sesgo de grupo en Waterbirds.
- Extracción de embeddings para búsqueda o clustering: el backbone DINOv2-small puede reutilizarse para generar representaciones de imagen en sistemas de recuperación visual.
- Docencia y experimentación reproducible: el repositorio documenta seeds, commits, versiones de paquetes y hardware, lo que facilita replicar el experimento en un entorno controlado.
- Baseline en comparativas de fine-tuning: sirve como punto de partida para medir el efecto de cambios en hiperparámetros o aumentación sobre la misma tarea.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (split `test` de `grodino/waterbirds`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9318 |
| Macro F1 | 0,9038 |
| Worst-group accuracy | 0,8084 |
| Accuracy, landbird/land | 0,9991 |
| Accuracy, landbird/water | 0,8918 |
| Accuracy, waterbird/land | 0,8084 |
| Accuracy, waterbird/water | 0,9595 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es exclusivamente de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 22 millones de parámetros; aproximadamente 0,5 GB en fp16/bf16, más el overhead de activaciones de imagen 224x224.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, y en GPUs integradas con suficiente memoria.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, endpoints de Hugging Face (el tag `endpoints_compatible` está presente), y exportación a otros runtimes no documentada.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento completo de 10 épocas tardó 1,5 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dinov2_s-seed_3-waterbirds` | 22.058.114 | Imagen 224x224 | Accuracy 0,9318; macro F1 0,9038; worst-group 0,8084 | apache-2.0 | Hugging Face |
| `facebook/dinov2-small` | no disponible en la información | Imagen 224x224 | no disponible (backbone sin cabeza de clasificación) | no disponible en la información | Hugging Face |
| Otras ejecuciones de la serie (seeds 0, 1, 2, 4) | 22.058.114 | Imagen 224x224 | no disponible en la información | apache-2.0 (según la serie) | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la accuracy en el grupo `waterbird/land` es de 0,8084, muy inferior a la del grupo `landbird/land` (0,9991), lo que indica un sesgo de grupo relevante en el conjunto Waterbirds.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el clasificador puede asignar una de las dos clases con alta confianza a imágenes fuera de distribución.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene capacidades multilingües; solo acepta imágenes de 224 px.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del dataset `grodino/waterbirds` y del backbone `facebook/dinov2-small` para usos derivados.
- Caveat para producción: los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no hubo selección de modelo (se publica el checkpoint de la última época), por lo que no se garantiza que sea el mejor punto de la curva de entrenamiento.
- La reproducibilidad bit a bit solo se garantiza en la misma GPU y stack de software documentados.
- El modelo está entrenado únicamente para dos clases; no generaliza a otras taxonomías sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_3-waterbirds
- Backbone base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Repositorio de entrenamiento: directorio `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_3-waterbirds/tree/main/training)
- Logits de evaluación: `eval_logits.npy` en el repositorio del modelo
