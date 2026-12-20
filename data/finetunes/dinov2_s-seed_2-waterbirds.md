# finetunes/dinov2_s-seed_2-waterbirds

## Resumen

`dinov2_s-seed_2-waterbirds` es un modelo de clasificación de imágenes basado en `facebook/dinov2-small` (Vision Transformer auto-supervisado de Meta AI), afinado completamente por el usuario `finetunes` sobre el dataset Waterbirds para una tarea binaria (landbird frente a waterbird). El modelo forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros que difieren únicamente en la semilla de ajuste fino, diseñadas para estudiar multiplicidad predictiva.

Con 22.058.114 parámetros y una licencia Apache 2.0, el modelo es ligero (0,1 GB en el repositorio) y está pensado como artefacto de investigación reproducible más que como un clasificador de producción general. Su interés radica en la documentación exhaustiva del proceso (commits exactos, versiones de paquetes, hardware) y en las métricas desagregadas por grupo, que exponen la brecha entre precisión global (0,928) y precisión en el peor grupo (0,7773).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2-small, ViT-S/14) con cabeza de clasificación lineal nueva |
| Parametros totales | 22.058.114 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de 224 px; el backbone ViT-S/14 usa parches de 14x14) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` en el commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`, un Vision Transformer pequeño preentrenado de forma auto-supervisada con el método DINOv2. Sobre él se ha realizado un ajuste fino completo (full fine-tune) añadiendo una cabeza de clasificación nueva para dos clases.

El ajuste se hizo sobre el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) y se evaluó en `test`. Preprocesado: entrada de 224 px; en entrenamiento `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal; en evaluación, redimensionado a 256 y recorte central. Hiperparámetros: 10 épocas, batch 32, AdamW con lr 2e-05, weight decay 0,05 (sin aplicar a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1,0 y autocast en bf16. No se aplicó selección de modelo: se publica el modelo tras la última época. El entrenamiento completo tardó 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla de ajuste fino (inicialización de la cabeza, aumentación, dropout y orden de datos) es 2. Los algoritmos deterministas estaban activados, con igualdad bit a bit esperada solo en la misma GPU y pila de software.

## Capacidades

- Clasificación de imágenes en dos clases (landbird y waterbird) sobre el dominio de Waterbirds.
- Extracción de características visuales mediante el backbone DINOv2-small, reutilizable para otras tareas de visión si se reemplaza la cabeza.
- Inferencia directa con la librería `transformers` mediante `pipeline("image-classification")`.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni modos especiales de pensamiento o multimodalidad texto-imagen.
- El repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de `test` en el orden del dataset, útil para análisis de multiplicidad predictiva.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de cinco ejecuciones con distinta semilla; comparar sus logits (`eval_logits.npy`) y predicciones permite cuantificar cuánto varía la salida de un mismo backbone y dataset solo por la semilla de ajuste.
- Investigación sobre sesgos de correlación espuria: Waterbirds está diseñado para medir el sesgo fondo-objeto; las métricas por grupo permiten analizar cómo el modelo depende del contexto (agua o tierra) al clasificar aves.
- Referencia reproducible en experimentos de visión: las versiones exactas de paquetes, commits y hardware documentados permiten replicar el ajuste y servir de línea base controlada.
- Evaluación de robustez por subgrupos: la precisión desagregada (landbird/land 0,9991; landbird/water 0,8905; waterbird/land 0,7773; waterbird/water 0,9611) sirve para estudiar el rendimiento en el peor grupo dentro de pipelines de auditoría de modelos.
- Prototipado rápido de clasificadores de imagen: con 22 millones de parámetros y 0,1 GB de pesos, el modelo se puede cargar en una GPU de consumo para experimentos de ajuste fino en minutos.
- Docencia y formación en ajuste fino de ViT: el repositorio incluye el código de entrenamiento completo, configuración y `uv.lock`, lo que lo convierte en un ejemplo práctico de flujo reproducible con `transformers` y `accelerate`.
- Extracción de embeddings visuales para tareas posteriores: el backbone DINOv2-small puede usarse como extractor de características en clasificación, recuperación o agrupamiento de imágenes fuera del dominio Waterbirds.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (split `test` de `grodino/waterbirds`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9280 |
| Macro F1 | 0,8980 |
| Worst-group accuracy | 0,7773 |
| Accuracy, landbird/land | 0,9991 |
| Accuracy, landbird/water | 0,8905 |
| Accuracy, waterbird/land | 0,7773 |
| Accuracy, waterbird/water | 0,9611 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 22 millones de parámetros; aproximadamente 0,2-0,5 GB en bf16/fp16, más el overhead de activaciones de imagen.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti (1,5 minutos para 10 épocas).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), `accelerate`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un ViT de clasificación).
- Latencia y throughput estimados: no disponibles. El único dato temporal es el entrenamiento de 1,5 minutos en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_2-waterbirds | 22,1 M | imagen 224 px | accuracy 0,928; worst-group 0,7773 | apache-2.0 | Hugging Face (`finetunes/dinov2_s-seed_2-waterbirds`) |
| facebook/dinov2-small | 22,1 M | imagen 224 px | no disponible (backbone sin cabeza de clasificación) | apache-2.0 | Hugging Face |
| Otras semillas de la serie (seeds 0, 1, 3, 4) | 22,1 M | imagen 224 px | no disponible en la información proporcionada | apache-2.0 | Hugging Face (repositorio del autor `finetunes`) |

No se dispone de datos de otros clasificadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de correlación espuria: la precisión en `waterbird/land` (0,7773) es muy inferior a la de `landbird/land` (0,9991), lo que indica dependencia del fondo y una brecha de 0,15 puntos entre precisión global y precisión en el peor grupo.
- Riesgo de sobreajuste al dominio Waterbirds: el modelo está ajustado para dos clases concretas y no se ha evaluado su generalización fuera de ese dataset.
- Sin selección de modelo: se publica el estado tras la última época, no el mejor checkpoint según validación.
- Reproducibilidad limitada: la igualdad bit a bit solo se garantiza en la misma GPU y pila de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, Python 3.13.18, torch 2.16.0, transformers 5.27.1).
- Licencia Apache 2.0: permite uso comercial, pero el modelo es un artefacto de investigación; no se documentan garantías de rendimiento en producción.
- Idiomas y contexto de texto: no aplica; es un modelo exclusivamente visual.
- Métricas no verificadas: los resultados del `model-index` figuran con `verified: false`.
- Sin cuantizaciones publicadas ni documentación de latencia o throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_2-waterbirds
- Backbone base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_2-waterbirds/tree/main/training)
