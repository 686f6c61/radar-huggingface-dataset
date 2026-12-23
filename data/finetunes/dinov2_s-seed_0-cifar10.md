# finetunes/dinov2_s-seed_0-cifar10

## Resumen

`finetunes/dinov2_s-seed_0-cifar10` es un modelo de clasificación de imágenes obtenido mediante ajuste fino completo del backbone `facebook/dinov2-small` sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, destinada a estudiar multiplicidad predictiva (predictive multiplicity).

El modelo emplea la arquitectura ViT (Vision Transformer) de DINOv2 en su variante small, con 22.064.266 parámetros en total, y añade una nueva cabeza de clasificación de 10 clases. La entrada es de 224 píxeles y el ajuste fino se realizó durante 3 épocas con AdamW a una tasa de aprendizaje de 2e-05, en aproximadamente 3,2 minutos sobre una NVIDIA GeForce RTX 5070 Ti.

Su relevancia es metodológica más que de producción: al mantener constantes todos los factores salvo la semilla de ajuste fino y publicar los logits del conjunto de test (`eval_logits.npy`), permite analizar la variabilidad de las predicciones entre ejecuciones idénticas. La licencia Apache 2.0 facilita su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) DINOv2 small con cabeza de clasificación de 10 clases |
| Parametros totales | 22.064.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`) y aplica un ajuste fino completo con una nueva cabeza de clasificación para las 10 clases de CIFAR-10 (dataset `uoft-cs/cifar10`, commit `0b2714987fa478483af9968de7c934580d0bb9a2`), entrenando sobre el split `train` y evaluando sobre `test`.

El preprocesado usa imágenes de 224 px: durante el entrenamiento, RandomResizedCrop con escala [0.5, 1.0] y flip horizontal; en evaluación, redimensionado a 256 y recorte central. El entrenamiento consta de 3 épocas, batch 64, optimizador AdamW con lr 2e-05, weight decay 0.05 (no aplicado a biases ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 3,2 minutos sobre una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801) con Python 3.13.18, torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, huggingface-hub 2.8.0, numpy 2.5.5 y scikit-learn 1.10.0.

La reproducibilidad es un elemento central: se fijó la semilla de ajuste fino `0` (inicialización de la cabeza, aumentos de datos, dropout y orden de datos), se habilitaron algoritmos deterministas y se documenta el commit del repositorio (`8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`), el código y el `uv.lock` en `training/`. Cabe señalar que transformers 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation` (revisión `6064191d675bef0616c20c22cc66a24bf7a800f1`), cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta ~1e-6; con `USE_HUB_KERNELS=0` el resultado varía ligeramente, y la revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` (publicada el 2026-12-21) reproduce bit a bit la usada.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Extracción de representaciones visuales mediante el backbone DINOv2 small, reutilizable para otras tareas de visión.
- Inferencia directa con el pipeline `image-classification` de transformers.
- Publicación de logits del conjunto de test (`eval_logits.npy`) para análisis de multiplicidad predictiva y comparación entre semillas.
- No dispone de generación de texto, tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de audio; es un modelo puramente de visión.

## Casos de uso

- Estudio de multiplicidad predictiva: usando los logits de `eval_logits.npy` y los de las otras cuatro semillas (0-4), se pueden medir discrepancias entre predicciones de modelos con idéntico backbone, datos e hiperparámetros, cuantificando la incertidumbre inducida por la semilla.
- Línea base reproducible en experimentos de visión: al documentar commit, semilla, versiones de paquetes y hardware, sirve como punto de referencia verificable para comparar técnicas de ajuste fino sobre DINOv2.
- Clasificación rápida de imágenes de baja resolución: con 22 M de parámetros y una precisión del 98,48 % en CIFAR-10, es adecuado para prototipos de clasificación de imágenes de 32x32 reescaladas a 224 px.
- Docencia y formación en fine-tuning: el coste de entrenamiento (3,2 minutos en una GPU de consumo) y el código completo en `training/` lo hacen idóneo para demostrar el flujo completo de ajuste fino con transformers y accelerate.
- Evaluación de calibración y robustez: los logits por ejemplo permiten calcular métricas de calibración (ECE, temperatura) y comparar su estabilidad entre semillas.
- Benchmark de kernels y determinismo: el caso documenta diferencias de gradiente entre el kernel GELU del Hub y PyTorch, útil para validar pipelines deterministas en transformers 5.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | uoft-cs/cifar10 / test | 0,9848 |
| Macro F1 | uoft-cs/cifar10 / test | 0,9848 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,1 GB en safetensors; con 22 M de parámetros en fp32 se requieren aproximadamente 90 MB de pesos, y en bf16/fp16 unos 45 MB, más el overhead de activaciones para entradas de 224x224 (del orden de unos cientos de MB en total).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente para inferencia; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: pipeline `image-classification` de transformers; exportación a ONNX o TorchScript no documentada en la información disponible; vLLM, llama.cpp, Ollama y TGI no aplican a este modelo de visión.
- Latencia y throughput: no disponibles; el único dato de tiempo es el entrenamiento (3,2 minutos para 3 épocas sobre RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/dinov2_s-seed_0-cifar10 | 22,06 M | Imagen 224x224 px | Accuracy 0,9848 y macro F1 0,9848 en CIFAR-10 test | apache-2.0 | Hugging Face (43 descargas) |
| facebook/dinov2-small | no disponible en la información | Imagen 224x224 px | No disponible (backbone sin cabeza de clasificación CIFAR-10) | no disponible en la información | Hugging Face |
| Otras semillas de la serie (seed 1-4) | 22,06 M (mismo backbone) | Imagen 224x224 px | No disponibles en la información | apache-2.0 (según la serie) | Hugging Face (referenciadas en la model card) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo con CIFAR-10, las predicciones fuera de esas 10 clases carecerán de sentido.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea con confianza alta en imágenes fuera de dominio.
- Limitaciones de contexto o idioma: el modelo no procesa texto; la entrada está fijada a imágenes de 224 px y el espacio de etiquetas se limita a las 10 clases de CIFAR-10.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación del aviso de licencia; conviene verificar la licencia del backbone `facebook/dinov2-small`, no indicada en la información disponible.
- Caveats para producción: el modelo no fue seleccionado por validación (se publica el estado tras la última época), los resultados de benchmarks están marcados como no verificados y la reproducibilidad bit a bit depende del kernel GELU del Hub y del mismo hardware y pila de software (GPU, CUDA, cuDNN, versiones de paquetes).
- El propósito declarado es la investigación de multiplicidad predictiva; no es un modelo optimizado para despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_0-cifar10
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_0-cifar10/tree/main/training)
