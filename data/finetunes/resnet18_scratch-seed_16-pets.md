# finetunes/resnet18_scratch-seed_16-pets

## Resumen

`finetunes/resnet18_scratch-seed_16-pets` es un modelo de clasificación de imágenes basado en una arquitectura ResNet-18 (`microsoft/resnet-18`) entrenada desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto de datos `timm/oxford-iiit-pet`, con 37 clases de razas de mascotas. Lo publica la cuenta `finetunes` y forma parte de una serie de 20 ejecuciones (semillas 0–19) que comparten arquitectura, datos e hiperparámetros y difieren únicamente en la semilla de entrenamiento, con el objetivo de estudiar la multiplicidad predictiva.

Con 11.205.093 parámetros, es un modelo pequeño y ligero orientado a experimentación reproducible más que a producción de alta precisión. Alcanza una exactitud de 0,6274 y un macro F1 de 0,6273 en el split de test, valores modestos que reflejan el entrenamiento desde cero en un dataset reducido. Su interés principal es metodológico: permite analizar cómo varían las predicciones entre semillas para una misma tarea, y publica logits y embeddings de evaluación para facilitar ese análisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales), configuración `microsoft/resnet-18` commit `65a5785d` |
| Parametros totales | 11.205.093 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen a 128 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificación de imágenes, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ResNet-18 definida en `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`), cargada solo por configuración y con inicialización aleatoria, sin transferencia de pesos preentrenados. Se entrenó sobre `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`) en el split `train` y se evaluó en `test`, con 37 clases objetivo.

La preprocesamiento usa imágenes de 128 px: durante el entrenamiento, RandomResizedCrop con escala [0,35, 1,0] y flip horizontal; en evaluación, redimensionado a 146 px y center crop. El entrenamiento duró 60 épocas con batch de 64, AdamW con learning rate 0,001 y weight decay 0,05 (sin aplicar a sesgos ni capas de normalización), 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No hubo selección de modelo: se publica el peso tras la última época. El entrenamiento completo requirió 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). La semilla de entrenamiento (inicialización, aumentos de datos, dropout y orden de datos) fue 16. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en la misma GPU y pila de software. El código, la configuración y el `uv.lock` completos están en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de mascotas del dataset Oxford-IIIT Pet.
- Inferencia mediante el pipeline `image-classification` de `transformers`.
- Reproducibilidad controlada: semilla fija (16), versiones de dependencias documentadas y algoritmos deterministas.
- Publicación de artefactos de análisis: `eval_logits.npy` con los logits de cada ejemplo de `test` en orden del dataset y `eval_embeddings.npy` (float16) con la entrada de la última capa lineal para esos mismos ejemplos.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Estudio de multiplicidad predictiva: al existir 20 modelos idénticos salvo por la semilla, se pueden comparar sus predicciones sobre el mismo split de test usando los logits publicados para medir el desacuerdo entre ejecuciones.
- Análisis de incertidumbre y calibración: los logits por ejemplo permiten calcular entropía, márgenes y curvas de fiabilidad sin volver a ejecutar el modelo.
- Extracción de características visuales: `eval_embeddings.npy` y el modelo permiten obtener representaciones de la penúltima capa para clustering, búsqueda por similitud o entrenamiento de clasificadores lineales sobre ellas.
- Línea base académica de clasificación de mascotas: sirve como referencia desde cero para comparar con modelos preentrenados ajustados (fine-tuning) en tareas de clasificación de razas.
- Docencia y experimentación con CNN: su tamaño reducido (11,2 M de parámetros) y su entrenamiento en 2,5 minutos lo hacen adecuado para prácticas de entrenamiento reproducible y ajuste de hiperparámetros.
- Validación de pipelines de evaluación: los ficheros de logits y embeddings facilitan comprobar que una implementación de métricas reproduce exactitud 0,6274 y macro F1 0,6273.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `timm/oxford-iiit-pet` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,6274 |
| Macro F1 | 0,6273 |

No se han publicado en la información disponible resultados comparativos con otros modelos para esta tarea.

## Requisitos de hardware

- Inferencia: modelo de 11,2 M de parámetros; con pesos en fp32 ocupa aproximadamente 45 MB, y en bf16 o fp16 unos 22 MB. La VRAM necesaria depende sobre todo del tamaño del batch y de la resolución de entrada (128 px en evaluación).
- Entrenamiento de referencia: 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti con bf16, batch 64 y 60 épocas.
- Cabe con holgura en cualquier GPU de consumo actual e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, integración con `accelerate` (usado en entrenamiento), exportación a ONNX o TorchScript mediante las utilidades estándar de `transformers`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador CNN de este tipo).
- Latencia y throughput estimados: no disponibles; el modelo se entrenó en 2,5 minutos, lo que indica una carga computacional muy baja.

## Comparativa con modelos similares

| Modelo | Parametros | Entrenamiento | Contexto/entrada | Accuracy en pets (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| finetunes/resnet18_scratch-seed_16-pets | 11,2 M | Desde cero, 60 epocas, seed 16 | Imagen 128 px | 0,6274 | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie (seeds 0–19) | 11,2 M | Desde cero, mismo protocolo | Imagen 128 px | no disponible | Apache 2.0 | Hugging Face |
| microsoft/resnet-18 | 11,2 M | Preentrenado en ImageNet | Imagen 224 px | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos adicionales de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Exactitud moderada (0,6274): al entrenarse desde cero con 37 clases y 60 épocas, es esperable una precisión inferior a la de un ResNet-18 preentrenado y ajustado.
- Dominio restringido: solo clasifica las 37 razas de mascotas de Oxford-IIIT Pet; fuera de ese dominio las etiquetas no son fiables.
- Sin model selection: el modelo publicado corresponde a la última época, no al mejor checkpoint validado.
- Riesgo de sobreajuste no cuantificado: no se publican métricas de validación en la información disponible.
- Reproducibilidad bit a bit limitada a la misma GPU (RTX 5070 Ti) y pila de software (CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1).
- Sesgos: no se documentan análisis de sesgo; el dataset de origen puede introducir desequilibrios entre razas.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrecen garantías de rendimiento ni de adecuación a producción.
- No apto para tareas de texto, visión general, agentes, tool calling ni multilingual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_16-pets
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
