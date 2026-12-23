# finetunes/dinov2_s-seed_1-waterbirds

## Resumen

`dinov2_s-seed_1-waterbirds` es un modelo de clasificación de imágenes obtenido mediante ajuste fino completo (*full fine-tune*) del backbone `facebook/dinov2-small` sobre el conjunto de datos `grodino/waterbirds`, que contiene dos clases (landbird y waterbird). Lo publica el usuario `finetunes` y forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros que difieren únicamente en la semilla de ajuste, diseñadas para estudiar la *predictive multiplicity* (variabilidad de predicciones entre ejecuciones equivalentes).

El modelo tiene 22.058.114 parámetros y un tamaño de repositorio de aproximadamente 0,1 GB, con pesos en formato safetensors y una nueva cabeza de clasificación de dos clases. La relevancia práctica no está en su rendimiento absoluto, sino en su valor metodológico: permite analizar la reproducibilidad y la dispersión de predicciones en modelos de visión por computador, además de servir como referencia para estudiar sesgos de grupo en el dataset Waterbirds (donde la precisión en el peor grupo, 0,7368, es notablemente inferior a la precisión global, 0,9206).

Se distribuye bajo licencia Apache 2.0, es compatible con la librería `transformers` y con *endpoints* de Hugging Face, y su ajuste completo requirió apenas 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv2-small con cabeza de clasificación lineal de 2 clases |
| Parametros totales | 22.058.114 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (revisión `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer auto-supervisado de DINOv2, y se somete a un ajuste fino completo con una nueva cabeza de clasificación para las dos clases de `grodino/waterbirds` (revisión `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`). El entrenamiento usa imágenes de 224 px con `RandomResizedCrop` con escala [0,5, 1,0] y *flip* horizontal durante el entrenamiento, y redimensionado a 256 px con recorte central en evaluación.

Hiperparámetros: 10 épocas, tamaño de lote 32, optimizador AdamW con tasa de aprendizaje 2e-05, *weight decay* 0,05 (no aplicado a sesgos ni normas), 10 % de calentamiento seguido de decaimiento coseno, recorte de gradiente 1,0 y autocast en bf16. No hubo selección de modelo: se publica el modelo tras la última época. El entrenamiento se ejecutó en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, con Python 3.13.18 y `transformers` 5.27.1, y duró 1,5 minutos. La semilla de ajuste (inicialización de la cabeza, aumentos de datos, dropout y orden de los datos) es 1.

Un detalle técnico relevante para la reproducibilidad bit a bit: `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation` (revisión `6064191d675bef0616c20c22cc66a24bf7a800f1`), cuyo pase hacia delante coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere de PyTorch hasta aproximadamente 1e-6. Con `USE_HUB_KERNELS=0` el resultado varía ligeramente; la revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` produce resultados idénticos bit a bit a la usada. Se habilitaron algoritmos deterministas y la igualdad bit a bit solo se espera con la misma GPU y el mismo *stack* de software.

## Capacidades

- Clasificación de imágenes en dos clases (landbird y waterbird) mediante extracción de características DINOv2 y una cabeza lineal.
- Extracción de características visuales de propósito general (el backbone DINOv2-small es reutilizable para otras tareas de visión).
- Inferencia directa con el *pipeline* `image-classification` de `transformers`.
- Evaluación de *predictive multiplicity*: al ser una de cinco ejecuciones con semillas 0–4, permite comparar predicciones entre modelos equivalentes.
- Compatibilidad con *endpoints* de Hugging Face (etiqueta `endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Estudio de *predictive multiplicity*: comparar los logits de este modelo (disponibles en `eval_logits.npy`, en orden del conjunto de test) con los de las semillas 0, 2, 3 y 4 para cuantificar cuánto varían las predicciones entre ejecuciones idénticas salvo por la semilla. Es el uso principal para el que se publicó.
- Análisis de sesgos de grupo en Waterbirds: usar las métricas por grupo (landbird/land 0,9987; landbird/water 0,8834; waterbird/land 0,7368; waterbird/water 0,9611) para estudiar cómo el modelo explota correlaciones espurias entre el fondo (agua o tierra) y la clase del ave.
- Clasificación rápida de aves en imágenes aéreas o de campo: el modelo distingue entre aves terrestres y acuáticas con una precisión global del 92,06 % en el conjunto de test, suficiente para tareas de filtrado o etiquetado preliminar.
- Prototipado de *pipelines* de visión en producción: al cargarse con `transformers.pipeline("image-classification", ...)` y ocupar 0,1 GB, sirve como punto de partida para validar la infraestructura antes de sustituirlo por un modelo específico del dominio.
- Referencia de reproducibilidad en investigación: el repositorio incluye código de entrenamiento, configuración y `uv.lock` en `training/`, lo que permite reproducir el ajuste y verificar la igualdad bit a bit en el mismo *stack* de software.
- Evaluación de kernels de activación: comparar el comportamiento numérico del kernel GELU del Hub frente a `torch.nn.functional.gelu` en un caso concreto con gradientes documentados.
- Docencia y experimentación con DINOv2: ilustra un ajuste fino completo de un ViT pequeño con hiperparámetros explícitos y un coste de entrenamiento de 1,5 minutos en una GPU de consumo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la *model card* (conjunto `grodino/waterbirds`, split `test`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9206 |
| Macro F1 | 0,8872 |
| Worst-group accuracy | 0,7368 |
| Accuracy, landbird/land | 0,9987 |
| Accuracy, landbird/water | 0,8834 |
| Accuracy, waterbird/land | 0,7368 |
| Accuracy, waterbird/water | 0,9611 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (22 millones de parámetros, aproximadamente 88 MB de pesos) más el *overhead* de activaciones para una imagen de 224 px; en bf16 o fp16, alrededor de 44 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), *endpoints* de Hugging Face (etiqueta `endpoints_compatible`), exportación a ONNX o TorchScript no documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el único dato de tiempo es el entrenamiento completo (1,5 minutos en RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_1-waterbirds` | 22.058.114 | Imagen 224 px | Accuracy 0,9206; worst-group 0,7368 | Apache 2.0 | Hugging Face |
| `facebook/dinov2-small` (base, sin ajustar) | 22.058.114 | Imagen 224 px | No disponible (no es clasificador de 2 clases) | Apache 2.0 | Hugging Face |
| Otras semillas de la misma serie (`dinov2_s-seed_0` a `seed_4`) | 22.058.114 | Imagen 224 px | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (serie `finetunes`) |

La comparación con otros clasificadores específicos de Waterbirds (por ejemplo, modelos ResNet o ViT ajustados con técnicas de *group robustness*) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de grupo documentado: la precisión en el peor grupo (waterbird/land) es 0,7368, muy inferior a la precisión global (0,9206), lo que indica dependencia de correlaciones espurias entre el fondo y la clase.
- Riesgo de sobreajuste al dominio de Waterbirds: el modelo está ajustado exclusivamente a dos clases de aves y no generaliza a otras categorías sin un nuevo ajuste.
- Contexto de entrada fijo: imágenes de 224 px con redimensionado a 256 px y recorte central en evaluación; objetos pequeños o recortes distintos pueden degradar el rendimiento.
- Reproducibilidad bit a bit condicionada: solo se garantiza con la misma GPU (RTX 5070 Ti) y el mismo *stack* de software; el kernel GELU del Hub introduce diferencias de gradiente de hasta 1e-6 en float32 respecto a PyTorch.
- Sin selección de modelo: se publica el estado tras la última época, sin validación intermedia, por lo que no hay garantía de que sea el mejor punto de la trayectoria de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las limitaciones del backbone DINOv2-small y del dataset Waterbirds, cuyos términos deben revisarse por separado.
- No apto para tareas de texto, razonamiento, agentes ni tool calling: es exclusivamente un clasificador de imágenes.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_1-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_1-waterbirds/tree/main/training)
