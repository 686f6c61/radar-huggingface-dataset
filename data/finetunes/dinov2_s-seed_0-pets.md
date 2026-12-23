# finetunes/dinov2_s-seed_0-pets

## Resumen

`dinov2_s-seed_0-pets` es un modelo de clasificación de imágenes basado en DINOv2-small (`facebook/dinov2-small`), afinado completamente sobre el conjunto de datos Oxford-IIIT Pet (`timm/oxford-iiit-pet`), que contiene 37 clases de razas de perros y gatos. Lo publica el usuario `finetunes` y forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, diseñadas para estudiar multiplicidad predictiva: cómo cambian las predicciones de un modelo ante variaciones mínimas en la inicialización y el orden de los datos.

El modelo tiene 22.085.029 parámetros, un tamaño de repositorio de 0,1 GB y se distribuye en formato safetensors con licencia Apache 2.0. Su relevancia es doble: por un lado, ofrece un clasificador de razas de mascotas con una precisión del 93,38 % en el split de test; por otro, sirve como artefacto reproducible para investigación sobre incertidumbre y variabilidad entre semillas, ya que incluye los logits de test (`eval_logits.npy`) y todo el código de entrenamiento.

No es un modelo generativo ni multimodal: es un encoder de visión con una cabeza de clasificación lineal añadida, orientado exclusivamente a la tarea de clasificación de imágenes de mascotas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2-small, ViT-S/14) con cabeza de clasificación lineal |
| Parametros totales | 22.085.029 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen de 224 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer pequeño preentrenado con el método DINOv2 de autosupervisión. Sobre él se realiza un ajuste fino completo (full fine-tune) y se añade una nueva cabeza de clasificación para las 37 clases del dataset Oxford-IIIT Pet (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), entrenando con el split `train` y evaluando con `test`.

El preprocesamiento usa imágenes de 224 px: durante el entrenamiento, `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal; en evaluación, redimensionado a 256 px y recorte central. El entrenamiento duró 10 épocas con batch 32, optimizador AdamW con learning rate 2e-05, weight decay 0.05 (sin aplicar a biases ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. No hubo selección de modelo: se publica el modelo de la última época. El tiempo total de entrenamiento fue de 1,2 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

Un detalle técnico relevante para la reproducibilidad: `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation`, cargado por defecto si el paquete `kernels` está instalado. Su forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere de PyTorch en hasta aproximadamente 1e-6. La reproducción bit a bit requiere el mismo kernel; con `USE_HUB_KERNELS=0` el resultado varía ligeramente. La revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` (publicada el 2026-12-21) produce resultados idénticos bit a bit a la usada en el entrenamiento.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos del dataset Oxford-IIIT Pet.
- Extracción de características visuales mediante el backbone DINOv2-small (representaciones de imagen de propósito general).
- Inferencia directa con la pipeline `image-classification` de `transformers`.
- Salida de logits por clase, lo que permite análisis de incertidumbre y calibración (el repo incluye `eval_logits.npy` con los logits de todo el split de test en orden del dataset).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de pensamiento, visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación automática de razas de mascotas en aplicaciones de adopción o refugios: el modelo distingue 37 clases de perros y gatos con un 93,38 % de precisión, suficiente para preetiquetar fotos de animales y reducir el trabajo manual de revisión.
- Etiquetado asistido de datasets de imágenes de mascotas: puede usarse como primer paso para anotar grandes volúmenes de fotos y luego corregir manualmente los casos de baja confianza usando los logits exportados.
- Investigación sobre multiplicidad predictiva: al ser una de cinco ejecuciones con semillas distintas, permite comparar predicciones entre semillas y medir la variabilidad del modelo ante cambios mínimos de entrenamiento, usando `eval_logits.npy` para el análisis.
- Validación de pipelines de entrenamiento reproducibles: el repositorio incluye código completo, configuración, `uv.lock`, versiones exactas de paquetes y hardware, lo que lo convierte en una referencia para verificar que un pipeline de fine-tuning produce resultados reproducibles.
- Filtrado o moderación de contenido en plataformas de mascotas: clasificar imágenes subidas por usuarios para detectar si contienen perros o gatos y enrutarlas a la categoría correcta.
- Extracción de embeddings para búsqueda visual: el backbone DINOv2-small puede usarse sin la cabeza de clasificación para generar representaciones de imagen y construir índices de búsqueda por similitud en catálogos de mascotas.
- Prototipado rápido en entornos con recursos limitados: con 22 millones de parámetros y 0,1 GB de pesos, el modelo cabe en cualquier GPU consumer y permite experimentar con clasificación de imágenes sin infraestructura pesada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor | Split | Dataset |
|---|---|---|---|
| Accuracy | 0,9338 | test | timm/oxford-iiit-pet |
| Macro F1 | 0,9325 | test | timm/oxford-iiit-pet |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es exclusivamente de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22 millones de parámetros, unos 88 MB de pesos) más el overhead de activaciones de una imagen de 224 px; en la práctica, menos de 1 GB en cualquier GPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti, pero la inferencia funciona en GPUs muy modestas.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas o CPU.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, exportación a ONNX, o uso directo del backbone DINOv2-small con `timm`. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento completo (10 épocas) tardó 1,2 minutos en una RTX 5070 Ti, lo que sugiere una inferencia del orden de milisegundos por imagen en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_0-pets | 22,1 M | Imagen 224 px | Accuracy 0,9338; macro F1 0,9325 | Apache 2.0 | Hugging Face |
| facebook/dinov2-small (base sin fine-tune) | 22,1 M | Imagen 224 px | No disponible (modelo de propósito general, sin cabeza de clasificación) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (seed 1-4) | 22,1 M | Imagen 224 px | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de otros clasificadores específicos de Oxford-IIIT Pet en la información proporcionada, por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al estar entrenado solo con Oxford-IIIT Pet, hereda la distribución de ese dataset (fotos de razas de perros y gatos en condiciones controladas) y puede fallar con imágenes fuera de dominio.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar una clase con alta confianza a imágenes que no contienen mascotas; conviene calibrar con los logits.
- Limitaciones de contexto o idioma: no procesa texto ni tiene capacidades multilingües; solo acepta imágenes de 224 px (redimensionadas a 256 px y recorte central en evaluación).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Caveats para producción: el modelo se publica sin selección de modelo (última época), no se han verificado los resultados de benchmark (`verified: false`), y la reproducción bit a bit depende de la GPU, la pila de software y la revisión exacta del kernel GELU del Hub. Con `USE_HUB_KERNELS=0` los resultados varían ligeramente.
- El modelo es una de cinco semillas para estudiar multiplicidad predictiva; no debe asumirse que sea la mejor de la serie ni que generalice fuera del dataset de mascotas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_0-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
