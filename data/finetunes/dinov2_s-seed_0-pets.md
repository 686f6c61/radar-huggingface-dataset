# finetunes/dinov2_s-seed_0-pets

## Resumen

`dinov2_s-seed_0-pets` es un modelo de clasificación de imágenes obtenido mediante ajuste fino completo (*full fine-tune*) del backbone `facebook/dinov2-small` sobre el conjunto de datos `timm/oxford-iiit-pet`, que contiene 37 clases de razas de perros y gatos. Lo publica el usuario `finetunes` dentro de una serie de cinco ejecuciones (semillas 0 a 4) con idéntico backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de entrenamiento, con el objetivo de estudiar la multiplicidad predictiva (*predictive multiplicity*) en modelos de visión.

El modelo es relevante no por su rendimiento aislado —que es alto pero esperable para esta tarea— sino por su valor metodológico: al publicar los logits de test (`eval_logits.npy`) y todo el código de entrenamiento con versiones fijadas, permite analizar la variabilidad entre ejecuciones reproducibles y la incertidumbre del modelo en la frontera de decisión. Es un artefacto pensado para investigación en fiabilidad y reproducibilidad más que para despliegue productivo directo.

Con 22.085.029 parámetros totales, una ventana de entrada de 224 píxeles y licencia Apache 2.0, el modelo se puede ejecutar en hardware de consumo con un coste de inferencia muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (DINOv2 small) con cabeza de clasificación lineal nueva |
| Parametros totales | 22.085.029 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen de 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de transformers/PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small`, un Vision Transformer (ViT) auto-supervisado con el método DINOv2, fijado en el commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`. Sobre él se ha realizado un ajuste fino completo con una cabeza de clasificación nueva para las 37 clases del dataset `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), entrenando sobre el split `train` y evaluando sobre `test`.

El preprocesado usa imágenes de 224 px: en entrenamiento, `RandomResizedCrop` con escala [0.5, 1.0] y *horizontal flip*; en evaluación, redimensionado a 256 y recorte central. El entrenamiento consta de 10 épocas con batch 32, optimizador AdamW con learning rate 2e-05, weight decay 0.05 (sin aplicar a sesgos ni capas de normalización), 10 % de *warmup* seguido de decaimiento coseno, *gradient clipping* de 1.0 y autocast en bf16. No se realiza selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento registrado es de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad es una característica central: se documentan la semilla de ajuste fino (`0`, que controla inicialización de la cabeza, aumentación, dropout y orden de datos), el commit del repositorio (`8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`), el entorno de Python 3.13.18 y las versiones exactas de `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1, además de un `uv.lock` y el código completo en el directorio `training/`. Se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en la misma GPU y pila de software.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos (conjunto Oxford-IIIT Pet).
- Extracción de características visuales mediante el backbone DINOv2-small, reutilizable para otras tareas de visión.
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Salida de logits por clase, lo que permite análisis de confianza, calibración y multiplicidad predictiva.
- No soporta *tool calling*, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.
- No dispone de modo de razonamiento (*thinking*) ni de entradas de texto, audio o vídeo.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de test de esta ejecución con los de las semillas 1 a 4 para identificar ejemplos donde el modelo cambia de predicción según la semilla, cuantificando la incertidumbre epistémica del ajuste fino.
- Clasificación de razas de mascotas en aplicaciones de demostración: con un 93,38 % de precisión en test, es adecuado para prototipos de identificación de raza en fotos de perros y gatos.
- Etiquetado asistido de datasets de imágenes de animales: el modelo puede pre-anotar imágenes nuevas y reducir el trabajo manual, revisando después los casos de baja confianza.
- Extracción de características para búsqueda visual: usar el backbone DINOv2-small congelado o ajustado para generar embeddings y construir un índice de similitud sobre un catálogo de imágenes de mascotas.
- Benchmark de reproducibilidad en investigación: servir como referencia para validar que un pipeline de entrenamiento reproduce exactamente los resultados publicados en el mismo hardware.
- Análisis de calibración y umbrales de decisión: aprovechar los logits por clase para ajustar umbrales de rechazo en un sistema de clasificación con abstención.
- Docencia y experimentación en visión por computador: ejemplo completo y ligero (1,2 minutos de entrenamiento) para ilustrar ajuste fino de ViT con transformers y accelerate.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (split `test` de `timm/oxford-iiit-pet`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9338 |
| Macro F1 | 0.9325 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo completo (22 M de parámetros, repo de 0,1 GB); en bf16 o fp16 ronda los 45 MB de pesos más activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti en 1,2 minutos.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: pipeline de `transformers`, `torch.compile`, exportación a ONNX o TensorRT; también es compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada; dado el tamaño del modelo, se espera una latencia de milisegundos por imagen en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_0-pets | 22,1 M | imagen 224x224 px | Accuracy 0.9338, macro F1 0.9325 | Apache 2.0 | Hugging Face |
| facebook/dinov2-small | 22,1 M | imagen 224x224 px | no disponible (backbone sin cabeza de pets) | Apache 2.0 | Hugging Face |
| dinov2_s-seed_1..4-pets | 22,1 M | imagen 224x224 px | no disponible en la información proporcionada | Apache 2.0 | Hugging Face (misma serie) |

No se dispone de datos de rendimiento de otros clasificadores de razas de mascotas en la información proporcionada, por lo que no se incluyen comparaciones numéricas adicionales.

## Limitaciones y advertencias

- El modelo solo clasifica las 37 clases del conjunto Oxford-IIIT Pet; cualquier imagen fuera de ese dominio (otras especies, objetos, escenas) recibirá una etiqueta forzada entre esas 37 clases.
- Riesgo de alucinación de clase: al ser un clasificador cerrado, siempre asigna una probabilidad a alguna raza aunque la imagen no corresponda a ninguna; se recomienda umbral de confianza o abstención.
- Sesgos del dataset: `oxford-iiit-pet` tiene una distribución concreta de razas, poses y condiciones de iluminación; el rendimiento puede degradarse con imágenes de dominio distinto (fotos de móvil, baja resolución, razas poco representadas).
- No se realizó selección de modelo: se publica el estado tras la última época, lo que puede no ser el punto óptimo de generalización.
- La reproducibilidad bit a bit solo está garantizada en la misma GPU (RTX 5070 Ti) y pila de software documentada.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el usuario debe asumir la responsabilidad sobre el uso de las predicciones.
- No es un modelo de propósito general: no genera texto, no razona y no procesa lenguaje; no debe emplearse en tareas fuera de la clasificación de imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_0-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo en Hugging Face
- Otros enlaces relevantes (paper de DINOv2, blog, demo): no disponibles en la información proporcionada
