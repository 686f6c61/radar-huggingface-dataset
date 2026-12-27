# finetunes/resnet50-seed_11-waterbirds

## Resumen

`resnet50-seed_11-waterbirds` es un modelo de clasificación de imágenes basado en `microsoft/resnet-50` y afinado por el usuario `finetunes` sobre el conjunto de datos `grodino/waterbirds`, una versión binaria (2 clases) del conocido benchmark Waterbirds. El modelo resuelve una tarea de clasificación de aves en imágenes de 224 px, pero su verdadero interés no es el rendimiento absoluto sino su papel dentro de un estudio de multiplicidad predictiva: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparámetros que difieren únicamente en la semilla de afinado.

Se trata de un ResNet-50 estándar de 23,5 millones de parámetros, con una cabeza de clasificación nueva de 2 clases, entrenado durante 10 épocas en una RTX 5070 Ti en apenas 1,6 minutos. El repositorio incluye además los logits (`eval_logits.npy`) y las embeddings de la última capa (`eval_embeddings.npy`) de todo el split de test, lo que facilita analizar la variabilidad entre semillas sin necesidad de reejecutar la inferencia.

Su relevancia es metodológica: permite a investigadores estudiar cómo cambian las predicciones de un mismo modelo según la semilla de entrenamiento, y servir de punto de partida reproducible (commit, versiones de librerías y semilla documentados) para experimentos de robustez y sesgo de grupo en visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con bloques residuales) |
| Parametros totales | 23.565.250 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificación de imágenes, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un ResNet-50 clásico de `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`) con ajuste fino completo y una nueva cabeza de clasificación lineal para 2 clases. La entrada es de 224 px; durante el entrenamiento se aplica `RandomResizedCrop` con escala [0,5, 1,0] y flip horizontal, y en evaluación `resize` a 256 px seguido de `center crop`.

El entrenamiento se realizó sobre el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) durante 10 épocas con batch 32, AdamW con lr 0,0003, weight decay 0,05 (sin aplicar a biases ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1,0 y autocast bf16. No hubo selección de modelo: se publica el modelo tras la última época. La semilla de afinado es 11 y afecta a la inicialización de la cabeza, el aumento de datos, el dropout y el orden de los datos. El entrenamiento determinista se ejecutó en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801) en 1,6 minutos.

## Capacidades

- Clasificación de imágenes en 2 clases (aves terrestres y acuáticas) sobre el benchmark Waterbirds.
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Extracción de representaciones: el repositorio publica las embeddings de entrada a la última capa lineal (`eval_embeddings.npy`, float16) para todo el split de test.
- Acceso a logits precomputados de test (`eval_logits.npy`) en el mismo orden del conjunto de datos, útil para análisis comparativo entre semillas.
- Reproducibilidad documentada: commit del repo, versiones exactas de las librerías y `uv.lock` en `training/`.
- No soporta texto, tool calling, agentes, visión generativa, audio ni capacidades multilingües.

## Casos de uso

- Estudio de multiplicidad predictiva: comparación de los logits de esta ejecución con los de las otras 19 semillas para cuantificar cuánto varían las predicciones de un mismo backbone según la semilla de afinado.
- Análisis de robustez por grupos: usando las accuracies por subgrupo (landbird/land, landbird/water, waterbird/land, waterbird/water) se puede medir la brecha entre el peor grupo y el promedio, relevante en investigaciones sobre sesgo de correlación espuria.
- Baseline reproducible en visión por computador: el modelo sirve como punto de partida fijado (commit y semillas) para comparar métodos de mitigación de sesgo como group DRO o reweighting.
- Evaluación rápida de técnicas de extracción de características: al publicar las embeddings de la penúltima capa, se pueden entrenar clasificadores lineales auxiliares o probar técnicas de probing sin reejecutar el backbone.
- Docencia y formación en ML reproducible: por su tamaño (0,1 GB) y su tiempo de entrenamiento (1,6 min en RTX 5070 Ti), es un ejemplo práctico de cómo fijar todos los elementos de una ejecución determinista.
- Prototipado de pipelines de clasificación con `transformers`: el código de uso de dos líneas con `pipeline("image-classification")` permite validar rápidamente flujos de inferencia de imágenes.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Metrica (split test) | Valor |
|---|---|
| Accuracy | 0,9234 |
| Macro F1 | 0,8942 |
| Worst-group accuracy | 0,8255 |
| Accuracy landbird/land | 0,9965 |
| Accuracy landbird/water | 0,8643 |
| Accuracy waterbird/land | 0,8255 |
| Accuracy waterbird/water | 0,9720 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un modelo de 23,5 M de parámetros en fp32 ocupa alrededor de 94 MB de pesos, y el repositorio completo pesa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer reciente es suficiente, incluida la RTX 5070 Ti en la que se entrenó; también caben modelos como RTX 3060, RTX 4090, A100 o H100, aunque serían sobredimensionadas.
- Cabe en GPU consumer: sí, en práctica totalidad de GPUs disponibles, y también en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), exportación a ONNX u otros formatos no documentada, y `endpoints_compatible` según los tags del Hub.
- Latencia y throughput estimados: no disponibles; el único dato de tiempo documentado es el de entrenamiento (1,6 minutos para 10 épocas en RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Metricas en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50-seed_11-waterbirds | 23,5 M | 224x224 px | Accuracy 0,9234; macro F1 0,8942; worst-group 0,8255 | apache-2.0 | Hugging Face |
| microsoft/resnet-50 | 25,6 M | 224x224 px | no disponible en esta ficha | apache-2.0 | Hugging Face |
| Otras semillas de la serie finetunes/resnet50-seed_*-waterbirds (semillas 0–19) | 23,5 M | 224x224 px | no disponible en esta ficha | apache-2.0 | Hugging Face |
| Otras arquitecturas de clasificación de imágenes (ViT, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo específico para el benchmark Waterbirds con 2 clases; no es un clasificador general de imágenes ni de especies de aves.
- El peor grupo (waterbird/land) alcanza 0,8255 frente a 0,9965 del mejor grupo, una brecha de más de 17 puntos que evidencia sensibilidad a la correlación espuria característica de este dataset.
- Los resultados de benchmarks están declarados por el autor y figuran como no verificados en el model-index.
- No hay selección de modelo por validación: se publica el estado tras la última época, por lo que el sobreajuste no se ha mitigado.
- Sin procesamiento de texto ni idiomas: no es aplicable a tareas NLP ni multilingües; la fila de idiomas del Hub aparece vacía.
- La igualdad bit a bit de la reproducibilidad solo está garantizada en el mismo modelo de GPU y el mismo stack de software.
- Licencia Apache 2.0: permite uso comercial, pero la utilidad fuera del benchmark Waterbirds es limitada.
- El repositorio no documenta pasos de cuantización ni despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_11-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Código de entrenamiento: carpeta `training/` en el repositorio del modelo (https://huggingface.co/finetunes/resnet50-seed_11-waterbirds/tree/main/training)
