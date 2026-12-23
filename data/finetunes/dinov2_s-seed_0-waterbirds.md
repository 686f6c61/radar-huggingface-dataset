# finetunes/dinov2_s-seed_0-waterbirds

## Resumen

`finetunes/dinov2_s-seed_0-waterbirds` es un modelo de clasificación de imágenes obtenido mediante fine-tuning completo del backbone `facebook/dinov2-small` sobre el dataset `grodino/waterbirds`, con dos clases (ave terrestre y ave acuática). Lo publica la organización `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) que comparten backbone, datos e hiperparámetros y difieren únicamente en la semilla de entrenamiento, con el objetivo de estudiar multiplicidad predictiva.

El modelo tiene 22.058.114 parámetros, se distribuye en formato safetensors y se carga con `transformers` mediante el pipeline `image-classification`. La entrada de trabajo es de 224 px y la evaluación se realiza sobre el split `test` del dataset, donde declara una precisión global de 0,9299 y una precisión en el peor grupo de 0,7928.

Su relevancia es metodológica más que de producto: sirve como referencia reproducible para analizar la variabilidad entre semillas en tareas de clasificación con sesgo de correlación espuria, como Waterbirds, donde la precisión agregada puede enmascarar un rendimiento deficiente en subgrupos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (DINOv2, variante small) con cabeza de clasificación nueva |
| Parametros totales | 22.058.114 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen de 224 px) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (tarea de clasificación de imágenes, sin salida textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer entrenado con el método de auto-supervisión DINOv2. Sobre ese backbone se realiza un fine-tuning completo y se añade una cabeza de clasificación nueva para dos clases.

El entrenamiento usa `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenando con el split `train` y evaluando con `test`. La entrada es de 224 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal, y en evaluación un resize a 256 px seguido de recorte central. Se entrenó durante 10 épocas con batch 32, AdamW con learning rate 2e-05, weight decay 0,05 (excluyendo biases y normas), warmup del 10 % seguido de decaimiento coseno, clipping de gradiente 1,0 y autocast en bf16. No hubo selección de modelo: se publica el modelo resultante de la última época. El tiempo de entrenamiento fue de 1,5 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad es un eje explícito del proyecto: la semilla de fine-tuning es 0 (inicialización de la cabeza, aumento de datos, dropout y orden de datos), se registran las versiones exactas de las dependencias (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, entre otras) y el código completo está en el directorio `training/` del repositorio. Se advierte de un detalle relevante: `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation`, cuya pasada hacia delante coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta aproximadamente 1e-6; la reproducción bit a bit exige el mismo kernel, y con `USE_HUB_KERNELS=0` el resultado varía ligeramente. El repositorio incluye además `eval_logits.npy` con los logits de cada ejemplo de `test` en el orden del dataset.

## Capacidades

- Clasificación de imágenes en dos clases (ave terrestre frente a ave acuática) sobre el dominio de Waterbirds.
- Extracción de características visuales mediante el backbone DINOv2-small, reutilizable para otras tareas de visión si se reemplaza la cabeza.
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Evaluación desagregada por subgrupos (combinaciones de tipo de ave y fondo), útil para medir robustez ante correlaciones espurias.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador de imagen, no un modelo de lenguaje.
- No se documentan capacidades multilingües ni modos especiales (thinking, audio, vídeo).

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de `eval_logits.npy` de esta ejecución con los de las semillas 1 a 4 para cuantificar cuánto varían las predicciones entre modelos con idéntico backbone, datos e hiperparámetros.
- Auditoría de sesgo en clasificación visual: usar la precisión por subgrupo (0,9987 en landbird/land frente a 0,7928 en waterbird/land) para ilustrar cómo una precisión global alta puede ocultar fallos sistemáticos en grupos minoritarios.
- Línea base reproducible en investigación: servir como referencia con semilla fija y versiones de dependencias registradas en experimentos de robustez o de reentrenamiento.
- Prototipado rápido de clasificadores binarios de imagen: el fine-tuning completo tarda 1,5 minutos en una GPU de consumo, lo que permite iterar sobre datasets pequeños propios antes de escalar.
- Evaluación de kernels y determinismo: comprobar el efecto del kernel GELU del Hub frente a `torch.nn.functional.gelu` en la reproducibilidad bit a bit de un entrenamiento.
- Docencia y formación en visión por computador: ejemplo autocontenido de fine-tuning de un ViT con pipeline de `transformers`, configuración de aumento de datos y métricas por grupo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split `test` de `grodino/waterbirds`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9299 |
| Macro F1 | 0,9010 |
| Worst-group accuracy | 0,7928 |
| Accuracy, landbird/land | 0,9987 |
| Accuracy, landbird/water | 0,8905 |
| Accuracy, waterbird/land | 0,7928 |
| Accuracy, waterbird/water | 0,9642 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), que por otra parte no aplican a un clasificador de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para los 22,06 M de parámetros, más el overhead de activaciones de un ViT-small a 224 px; el repositorio ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de `transformers`; el tag `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de modelo.
- Latencia y throughput: no disponibles. Como referencia, el entrenamiento completo de 10 épocas tardó 1,5 minutos en una RTX 5070 Ti con bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_0-waterbirds` | 22,06 M | Imagen 224 px | Accuracy 0,9299; worst-group 0,7928 | Apache 2.0 | Hugging Face |
| `facebook/dinov2-small` (backbone base) | 22,06 M | Imagen 224 px | No disponible (no es un clasificador de Waterbirds) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (`seed-1` a `seed-4`) | 22,06 M | Imagen 224 px | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (misma organización) |
| Clasificadores de Waterbirds de la literatura (p. ej. ResNet-50 con group DRO) | No disponible | Imagen 224 px | No disponible en la información proporcionada | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgo de correlación espuria: el modelo aprende asociaciones entre el tipo de ave y el fondo; la precisión en waterbird/land (0,7928) es 20 puntos inferior a la de landbird/land (0,9987), lo que indica dependencia del contexto de fondo.
- Riesgo de sobreajuste al dominio: está entrenado exclusivamente sobre Waterbirds con dos clases; fuera de ese dominio su utilidad como clasificador es nula sin reentrenar la cabeza.
- Métricas no verificadas: los resultados del model-index están marcados como `verified: false`; proceden del autor y no han sido reproducidos por un tercero.
- Sin selección de modelo: se publica el checkpoint de la última época, no el mejor según validación, por lo que no hay garantía de que sea el punto óptimo.
- Reproducción bit a bit condicionada: depende del mismo modelo de GPU, del stack de software registrado y del kernel GELU del Hub en una revisión concreta; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las limitaciones del dataset Waterbirds y no incluye garantías sobre el rendimiento en producción.
- Uso previsto de investigación: el propósito declarado es el estudio de multiplicidad predictiva, no el despliegue como clasificador de aves en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_0-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel de activación del Hub: https://huggingface.co/kernels-community/activation
