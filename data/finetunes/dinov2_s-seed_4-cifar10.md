# finetunes/dinov2_s-seed_4-cifar10

## Resumen

`finetunes/dinov2_s-seed_4-cifar10` es un modelo de clasificación de imágenes obtenido mediante ajuste fino completo (*full fine-tune*) del backbone `facebook/dinov2-small` sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica el usuario `finetunes` dentro de una serie de cinco ejecuciones idénticas en datos e hiperparámetros que solo difieren en la semilla de ajuste (semillas 0 a 4), concebidas para estudiar la multiplicidad predictiva (*predictive multiplicity*), es decir, la variabilidad de las predicciones entre modelos igualmente válidos.

El modelo sustituye la cabeza original de DINOv2 por una nueva cabeza de clasificación de 10 clases y se ha entrenado durante 3 épocas a resolución 224 px con AdamW (lr 2e-5) y precisión mixta bf16. Con 22.064.266 parámetros y un repositorio de 0,1 GB, es un modelo pequeño y ligero, adecuado para experimentos de reproducibilidad y para tareas de clasificación de imágenes de baja resolución.

Su relevancia actual es metodológica más que de rendimiento bruto: al publicar los logits de evaluación (`eval_logits.npy`) y todos los detalles de entorno y semillas, permite reproducir de forma casi bit a bit un experimento de clasificación de imágenes y analizar la dispersión de predicciones entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2-small) con cabeza de clasificación lineal de 10 clases |
| Parametros totales | 22.064.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (revisión `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer entrenado con el método de auto-supervisión DINOv2. Se realizó un ajuste fino completo del backbone y se añadió una nueva cabeza de clasificación para las 10 clases de CIFAR-10. La entrada es de 224 px; durante el entrenamiento se aplica `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal, y en evaluación se redimensiona a 256 px y se aplica un recorte central.

El entrenamiento usó el split `train` de `uoft-cs/cifar10` (revisión `0b2714987fa478483af9968de7c934580d0bb9a2`) durante 3 épocas, con batch 64, AdamW (lr 2e-5, weight decay 0,05 sin aplicar a biases ni normas), 10 % de warmup seguido de decaimiento coseno, clipping de gradiente 1,0 y autocast bf16. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801), con Python 3.13.18 y `transformers` 5.27.1. Se habilitaron algoritmos deterministas y se documenta que la igualdad bit a bit solo se espera en la misma GPU y pila de software. La model card advierte además de que `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation`, cuyo gradiente en float32 difiere del de PyTorch en hasta ~1e-6; con `USE_HUB_KERNELS=0` el resultado varía ligeramente.

## Capacidades

- Clasificación de imágenes en 10 clases (CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión).
- Inferencia directa mediante la pipeline `image-classification` de `transformers`.
- Extracción de características visuales a partir del backbone DINOv2-small (uso como encoder congelado o ajustado).
- Publicación de logits de evaluación (`eval_logits.npy`) para todos los ejemplos del split `test`, en orden del dataset.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de texto).
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de cinco ejecuciones (semillas 0 a 4) con idénticos datos e hiperparámetros; comparando los logits de cada semilla se cuantifica la dispersión de predicciones y la incertidumbre epistémica en clasificación de imágenes.
- Reproducción de experimentos de aprendizaje profundo: la model card documenta semilla, commits, versiones de paquetes y hardware, lo que permite replicar el resultado casi bit a bit en la misma GPU y pila de software.
- Clasificación rápida de imágenes de baja resolución: con 22 M de parámetros y entrada 224 px, puede ejecutarse en CPU o en GPU de consumo para etiquetar lotes de imágenes de 32x32 reescaladas en tareas de prototipado.
- Extracción de características para transferencia: el backbone DINOv2-small ajustado sirve como encoder para tareas visuales relacionadas (detección de objetos en miniatura, clasificación de escenas simples) con un coste de ajuste muy bajo (3,2 minutos en una RTX 5070 Ti).
- Validación de pipelines de entrenamiento: al ser un experimento pequeño y determinista, es útil como caso de prueba para verificar que un entorno de entrenamiento (versiones de torch, transformers, accelerate y datasets) produce resultados reproducibles.
- Docencia y experimentación con Vision Transformers: el tamaño reducido y el tiempo de entrenamiento de minutos lo hacen adecuado para demostrar ajuste fino completo, aumento de datos y decaimiento coseno en un entorno académico.
- Benchmark interno de clasificación de imágenes: puede usarse como línea base ligera (98,59 % de accuracy en CIFAR-10) frente a modelos más grandes o a clasificadores entrenados desde cero.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Dataset | Split | Métrica | Valor |
|---|---|---|---|
| uoft-cs/cifar10 | test | Accuracy | 0,9859 |
| uoft-cs/cifar10 | test | Macro F1 | 0,9859 |

No se han publicado en la información disponible resultados de benchmarks adicionales ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (22 M de parámetros, ~88 MB de pesos) más el coste de activaciones para lotes pequeños a 224 px; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti en 3,2 minutos.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o inferiores; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, `torch` directo, exportación a ONNX (no documentada en la model card) y despliegue en endpoints compatibles con el Hub (`endpoints_compatible` aparece en los tags).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/dinov2_s-seed_4-cifar10 | 22,06 M | Imagen 224x224 px | Accuracy 0,9859 (test, no verificado) | apache-2.0 | Hugging Face |
| facebook/dinov2-small | ~22 M (backbone) | Imagen 224x224 px | No es clasificador de CIFAR-10; requiere cabeza | apache-2.0 | Hugging Face |
| Otros ajustes de DINOv2-small sobre CIFAR-10 | ~22 M | Imagen 224x224 px | no disponible | variable | no disponible |

No se dispone en la información proporcionada de resultados de benchmarks de alternativas comparables, por lo que la comparativa de rendimiento queda limitada al dato declarado por el autor.

## Limitaciones y advertencias

- El resultado de accuracy (0,9859) está declarado por el autor y marcado como no verificado (`verified: false`).
- El modelo está especializado exclusivamente en las 10 clases de CIFAR-10 y en imágenes de baja resolución reescaladas a 224 px; no generaliza a otras taxonomías sin reentrenamiento.
- No se documentan sesgos conocidos, pero al entrenarse sobre CIFAR-10 hereda los sesgos de composición y etiquetado de ese dataset.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en imágenes fuera de distribución o de baja calidad.
- La reproducibilidad bit a bit depende de la GPU, la versión de CUDA/cuDNN y del kernel GELU del Hub; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- La licencia apache-2.0 permite uso comercial, pero el modelo base `facebook/dinov2-small` también es apache-2.0, por lo que no hay restricciones adicionales conocidas.
- El modelo se publica sin selección de modelo (última época), por lo que no hay garantía de que sea el mejor checkpoint de la ejecución.
- No se proporcionan datos de idiomas ni de cuantizaciones; no es un modelo de texto ni multimodal generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_4-cifar10
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_4-cifar10/tree/main/training)
