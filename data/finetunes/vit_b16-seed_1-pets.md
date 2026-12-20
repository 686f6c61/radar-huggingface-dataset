# finetunes/vit_b16-seed_1-pets

## Resumen

`vit_b16-seed_1-pets` es un modelo de clasificación de imágenes basado en el Vision Transformer `google/vit-base-patch16-224-in21k`, afinado por el usuario `finetunes` sobre el conjunto de datos `timm/oxford-iiit-pet` (37 razas de mascotas). El modelo se ha entrenado con ajuste fino completo y una nueva cabeza de clasificación, alcanzando un 93,13 % de accuracy y un 93,03 % de macro F1 en el split de test.

Su relevancia no reside tanto en el rendimiento aislado como en su propósito experimental: forma parte de una serie de 5 ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, variando únicamente la semilla de ajuste fino. Este diseño permite estudiar la multiplicidad predictiva, es decir, cómo modelos funcionalmente equivalentes pueden discrepar en sus predicciones individuales. El repositorio incluye además `eval_logits.npy` con los logits de cada ejemplo de test en orden del dataset, lo que facilita análisis comparativos entre semillas.

El modelo tiene 85,8 millones de parámetros, ocupa 0,3 GB en el repositorio y está publicado bajo licencia Apache 2.0 en formato safetensors, listo para usarse con la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16, patch size 16, resolución 224 px) |
| Parametros totales | 85.827.109 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`), un ViT-Base con parches de 16x16 píxeles y resolución de entrada de 224x224, preentrenado en ImageNet-21k. Sobre esta base se realiza un ajuste fino completo con una nueva cabeza de clasificación para las 37 clases de `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), entrenando con el split `train` y evaluando en `test`.

El preprocesado de entrenamiento emplea `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal; en evaluación se redimensiona a 256 px y se aplica un center crop. El entrenamiento se ejecuta durante 10 épocas con batch de 32, optimizador AdamW con learning rate 3e-05, weight decay 0.05 (sin aplicar a sesgos ni capas de normalización), 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. No se realiza selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti.

El aspecto diferencial es la reproducibilidad y el control de la semilla: la semilla de ajuste fino (inicialización de la cabeza, aumento de datos, dropout y orden de los datos) es `1`, y se han habilitado algoritmos deterministas. La igualdad bit a bit solo se garantiza en la misma GPU y stack de software. Las versiones exactas de dependencias (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, entre otras) y el código de entrenamiento completo están en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de mascotas (perros y gatos) del dataset Oxford-IIIT Pet.
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Ajuste fino completo sobre un backbone ViT preentrenado en ImageNet-21k, lo que facilita reutilizarlo como punto de partida para otras tareas de clasificación.
- Salida de logits por clase, útil para análisis de incertidumbre y multiplicidad predictiva.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imágenes puro.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación automática de razas de mascotas en aplicaciones de refugios o clínicas veterinarias: el modelo asigna una de las 37 clases a una imagen de 224x224 px con un 93,13 % de accuracy en test, suficiente para triaje preliminar y organización de registros.
- Estudio de multiplicidad predictiva en investigación: al existir 5 semillas con el mismo backbone y datos, se pueden comparar los logits almacenados en `eval_logits.npy` para medir el desacuerdo entre modelos equivalentes, un fenómeno relevante en entornos de alto riesgo.
- Validación de pipelines de entrenamiento reproducibles: el repositorio documenta versiones exactas de paquetes, commits de dataset y modelo base, y semilla, lo que permite reproducir el experimento y verificar la estabilidad del proceso.
- Prototipado rápido de clasificadores de imagen: con 2 minutos de entrenamiento en una GPU consumer, el flujo completo sirve como plantilla para afinar ViT-B/16 en otros datasets de clasificación de 37 clases o menos.
- Filtrado y moderación de contenido en plataformas de imágenes de mascotas: el modelo puede etiquetar automáticamente imágenes subidas por usuarios para organizar galerías o detectar contenido fuera de categoría.
- Benchmark interno de cuantización y despliegue: al ser un modelo pequeño (85,8 M de parámetros, 0,3 GB), es adecuado para comparar latencias y precisión entre formatos de despliegue (ONNX, TensorRT, etc.) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor | Dataset / split |
|---|---|---|
| Accuracy | 0.9313 | timm/oxford-iiit-pet, test |
| Macro F1 | 0.9303 | timm/oxford-iiit-pet, test |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros backbones o con las otras semillas de la serie) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 85,8 M de parámetros (aproximadamente 343 MB en fp32 y 172 MB en fp16/bf16). Con batch pequeño cabe holgadamente en cualquier GPU consumer; en CPU también es viable para inferencia puntual.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16. El entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, en 2,0 minutos.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o superiores, e incluso en GPUs integradas para inferencia de baja latencia.
- Opciones de despliegue: pipeline `image-classification` de `transformers`; exportación a ONNX o TensorRT no está documentada en la información disponible; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_1-pets | 85,8 M | imagen 224x224 px | 93,13 % accuracy, 93,03 % macro F1 (test) | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | 85,8 M | imagen 224x224 px | no disponible (preentrenado en ImageNet-21k, sin cabeza de pets) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (seeds 0, 2, 3, 4) | 85,8 M | imagen 224x224 px | no disponible en la información proporcionada | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de modelos alternativos de clasificación de razas de mascotas en la información proporcionada, por lo que la comparativa se limita al modelo base y a las variantes de la propia serie.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo en la model card; al entrenarse sobre Oxford-IIIT Pet, el modelo puede tener un rendimiento desigual entre razas con menos ejemplos o con variaciones de iluminación y fondo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo siempre asigna una de las 37 clases, incluso ante imágenes que no son mascotas; no se documenta una clase de rechazo.
- Limitaciones de contexto o idioma: no aplica; es un modelo de visión sin componente textual. La entrada está restringida a imágenes de 224x224 px tras el preprocesado.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero conviene revisar las condiciones del dataset Oxford-IIIT Pet y del modelo base.
- Caveats para producción: los resultados de benchmark no están verificados (`verified: false`); el modelo se publica tras la última época sin selección de modelo, por lo que no hay garantía de que sea el mejor checkpoint de la serie; la reproducibilidad bit a bit solo se garantiza en la misma GPU y stack de software; las métricas corresponden al split de test del dataset y pueden no generalizar a dominios distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_1-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/vit_b16-seed_1-pets/tree/main/training)
- Logits de evaluación: archivo `eval_logits.npy` en el repositorio del modelo
