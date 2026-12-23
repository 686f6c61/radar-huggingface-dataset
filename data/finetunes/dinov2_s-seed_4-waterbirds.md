# finetunes/dinov2_s-seed_4-waterbirds

## Resumen

`dinov2_s-seed_4-waterbirds` es un modelo de clasificación de imágenes obtenido mediante fine-tuning completo del backbone `facebook/dinov2-small` sobre el conjunto de datos `grodino/waterbirds`, con dos clases (landbird y waterbird). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (seeds 0 a 4) que comparten backbone, datos e hiperparámetros y difieren únicamente en la semilla de fine-tuning, con el objetivo explícito de estudiar la multiplicidad predictiva: cuánto cambian las predicciones de un modelo ante variaciones mínimas del proceso de entrenamiento.

El modelo tiene 22.058.114 parámetros y un tamaño de repositorio de 0,1 GB, con pesos en formato safetensors y licencia Apache 2.0. Su relevancia no está en el rendimiento absoluto, sino en su valor metodológico: es un artefacto reproducible (se documentan commits, versiones de librerías, hardware y hasta la revisión del kernel GELU empleado) que permite analizar la variabilidad entre semillas y el comportamiento por grupos en un dataset con correlaciones espurias conocidas como Waterbirds.

La model card incluye además `eval_logits.npy` con los logits de cada ejemplo del split de test en el orden del dataset, lo que facilita análisis de calibración, desacuerdo entre semillas y métricas por grupo sin necesidad de reejecutar la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2-small), con cabeza de clasificación lineal nueva |
| Parametros totales | 22.058.114 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`) y aplica un fine-tuning completo con una cabeza de clasificación nueva para dos clases. La entrada es de 224 px; en entrenamiento se usa `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal, y en evaluación resize a 256 con center crop. El entrenamiento dura 10 épocas con batch 32, AdamW con learning rate 2e-05, weight decay 0.05 (no aplicado a biases ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. No hay selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento documentado es de 1,5 minutos sobre una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

El dataset es `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenando con el split `train` y evaluando con `test`. La semilla de fine-tuning (inicialización de la cabeza, aumentos de datos, dropout y orden de datos) es 4. La reproducibilidad está documentada con el commit del repositorio `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`, versiones exactas de `accelerate` (1.16.0), `datasets` (5.2.0), `huggingface-hub` (2.8.0), `numpy` (2.5.5), `scikit-learn` (1.10.0), `torch` (2.16.0) y `transformers` (5.27.1), y algoritmos deterministas activados. Un detalle técnico relevante: `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation` (revisión `6064191d675bef0616c20c22cc66a24bf7a800f1`), cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta aproximadamente 1e-6; la revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` (publicada el 2026-12-21) produce resultados idénticos bit a bit a la usada. Con `USE_HUB_KERNELS=0` el resultado difiere ligeramente. La igualdad bit a bit solo se espera en el mismo modelo de GPU y stack de software.

## Capacidades

- Clasificación de imágenes en dos clases (landbird y waterbird) sobre el dominio de Waterbirds.
- Extracción de características visuales mediante el backbone DINOv2-small, reutilizable para otras tareas de visión si se reemplaza la cabeza.
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Evaluación por grupos: la model card reporta accuracy desglosada por combinación de clase y fondo (landbird/land, landbird/water, waterbird/land, waterbird/water).
- Análisis de multiplicidad predictiva: al ser una de cinco semillas con logits de test publicados (`eval_logits.npy`), permite comparar predicciones entre ejecuciones.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imágenes puro.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de test de esta semilla (4) con los de las semillas 0 a 4 para medir el desacuerdo entre modelos entrenados con idénticos datos e hiperparámetros, usando `eval_logits.npy` sin reejecutar inferencia.
- Auditoría de sesgo por grupo: evaluar la accuracy en la combinación waterbird/land (0,7570) frente a landbird/land (0,9987) para cuantificar el impacto de la correlación espuria fondo-clase en Waterbirds.
- Línea base reproducible en investigación: servir como referencia determinista (commit, versiones, hardware y kernel documentados) para comparar métodos de mitigación de sesgo o de regularización en clasificación de aves.
- Validación de pipelines de entrenamiento: comprobar que un entorno con las versiones indicadas reproduce las métricas publicadas (accuracy 0,9256, macro F1 0,8943) y detectar desviaciones por cambios de kernel o de stack.
- Clasificación de aves en imágenes con fondo natural: uso directo con `pipeline("image-classification", model="finetunes/dinov2_s-seed_4-waterbirds")` para etiquetar imágenes en dos categorías, aceptando el sesgo hacia el fondo documentado.
- Docencia y experimentación en visión por computador: ejemplo compacto (22 M de parámetros, 0,1 GB, 1,5 minutos de entrenamiento en una RTX 5070 Ti) para ilustrar fine-tuning completo de un ViT y análisis de métricas por grupo.
- Generación de características para tareas posteriores: usar el backbone DINOv2-small como extractor congelado y sustituir la cabeza de dos clases por un clasificador específico de otro dominio.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split `test` de `grodino/waterbirds`, métricas no verificadas):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9256 |
| Macro F1 | 0,8943 |
| Worst-group accuracy | 0,7570 |
| Accuracy, landbird/land | 0,9987 |
| Accuracy, landbird/water | 0,8896 |
| Accuracy, waterbird/land | 0,7570 |
| Accuracy, waterbird/water | 0,9642 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,1 GB y el modelo tiene 22 M de parámetros; en fp32 serían aproximadamente 88 MB de pesos, y en bf16/fp16 unos 44 MB, más activaciones mínimas para una imagen de 224 px. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti. Para inferencia son suficientes GPUs de gama baja o incluso CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales (RTX 3060, RTX 4060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`; el tag `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imágenes de este tamaño).
- Latencia y throughput estimados: no disponible; solo se documenta un tiempo de entrenamiento de 1,5 minutos en RTX 5070 Ti para 10 épocas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_4-waterbirds` | 22.058.114 | Imagen 224 px | Accuracy 0,9256; macro F1 0,8943; worst-group 0,7570 (test) | apache-2.0 | Hugging Face, 31 descargas |
| `facebook/dinov2-small` (base) | no disponible en la informacion | Imagen 224 px | no disponible (no es clasificador de Waterbirds) | no disponible en la informacion | Hugging Face |
| Otras semillas de la serie (seeds 0-3) | misma arquitectura | Imagen 224 px | no disponible en la informacion | apache-2.0 (presumible, misma serie) | no disponible en la informacion |

No se dispone de datos de otros clasificadores comparables en la información proporcionada; la comparación con modelos de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Sesgo por correlación espuria: la accuracy cae a 0,7570 en waterbird/land frente a 0,9987 en landbird/land, lo que indica dependencia del fondo para clasificar aves acuáticas sobre tierra.
- Riesgo de generalización limitada: entrenado solo con `grodino/waterbirds` y dos clases; no se ha evaluado en otros dominios ni en más categorías.
- Sin selección de modelo: se publica el checkpoint de la última época, no el mejor según validación, por lo que puede no ser óptimo.
- Métricas no verificadas: los resultados del model-index están marcados como `verified: false`.
- Reproducibilidad condicionada: la igualdad bit a bit solo se espera con el mismo modelo de GPU y stack de software; el uso de `USE_HUB_KERNELS=0` o de otra revisión del kernel GELU altera ligeramente los resultados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `facebook/dinov2-small` y el dataset `grodino/waterbirds` tienen sus propias condiciones que deben revisarse antes de producción.
- Sin capacidades de texto, tool calling ni multilingüismo: no es adecuado para tareas fuera de clasificación de imágenes.
- Uso en producción: al ser un artefacto de investigación sobre multiplicidad predictiva, no se documentan pruebas de robustez, calibración ni despliegue a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_4-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_4-waterbirds/tree/main/training)
