# ayatibrahim34/vit-beans

## Resumen

vit-beans es un modelo de clasificación de imágenes obtenido mediante fine-tuning supervisado de google/vit-base-patch16-224-in21k, un Vision Transformer (ViT) de tipo base con parches de 16x16 y resolución de entrada de 224x224 píxeles. Lo publica el usuario ayatibrahim34 en Hugging Face y está pensado, por el nombre y la naturaleza del ajuste, para clasificar imágenes de alubias o judías (beans), probablemente dentro del conocido dataset de hojas de judía con clases de enfermedades foliares. El modelo tiene 85.800.963 parámetros y un peso de repositorio de 0,3 GB en formato safetensors.

Se trata de un modelo pequeño y especializado, no de un modelo generativo: su única tarea es asignar una etiqueta a una imagen. Resulta relevante para desarrolladores que necesiten un clasificador ligero de imágenes vegetales o como ejemplo reproducible de fine-tuning de ViT con la librería Transformers y el Trainer. La model card es automática y muy escasa: no documenta el dataset, las clases ni los usos previstos, y el model-index no incluye resultados de benchmarks más allá de las métricas de validación declaradas.

La licencia es Apache 2.0, lo que permite uso comercial y modificación, pero la falta de documentación sobre el conjunto de entrenamiento limita seriamente la confianza para producción. El contexto de uso es, por tanto, experimental o educativo, y cualquier despliegue real exigiría validar el modelo contra datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolución 224x224) |
| Parametros totales | 85.800.963 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantización estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | image-classification |
| Modelo base | google/vit-base-patch16-224-in21k |
| Numero de clases | no disponible |
| Tamaño del repositorio | 0,3 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un ViT-Base estándar: divide la imagen de entrada en parches de 16x16 píxeles (196 parches para 224x224), los proyecta a un espacio de embeddings y aplica una pila de bloques transformer con atención multi-cabeza. La cabeza de clasificación se ha reemplazado y reentrenada para el número de clases del dataset de destino, que la model card no especifica. El checkpoint base google/vit-base-patch16-224-in21k fue preentrenado en ImageNet-21k y posteriormente ajustado por el autor.

El entrenamiento se realizó con el Trainer de Transformers durante 3 épocas, con learning rate 5e-05, batch de entrenamiento y evaluación de 16, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal, semilla 42 y precisión mixta nativa (AMP). El conjunto de datos se describe como "unknown dataset" en la model card, por lo que no hay información sobre número de imágenes, composición ni clases. No se documenta RLHF, DPO ni ninguna innovación técnica adicional; es un fine-tuning supervisado convencional.

## Capacidades

- Clasificación de imágenes: asigna una etiqueta a una imagen de entrada de 224x224 píxeles.
- Especialización probable en hojas de judía o alubias y sus posibles clases (sanas o con enfermedades), aunque no está confirmado en la documentación.
- Inferencia con la API de Transformers (pipeline image-classification) y compatible con endpoints.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: no procesa lenguaje natural.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación visual.

## Casos de uso

- Clasificación de hojas de judía en agricultura de precisión: el modelo puede etiquetar imágenes de hojas capturadas con móvil o dron para detectar posibles enfermedades foliares, siempre que las clases coincidan con las del dataset de entrenamiento (no documentado).
- Prototipado rápido de clasificadores de imágenes: sirve como plantilla reproducible de fine-tuning de ViT con Transformers, útil en docencia o para validar pipelines de entrenamiento.
- Preetiquetado en anotación de datasets: usar el modelo para generar etiquetas preliminares sobre imágenes nuevas y reducir el trabajo manual de revisión.
- Filtrado de imágenes en aplicaciones móviles: con 85,8 M de parámetros y 0,3 GB en fp32, puede ejecutarse en dispositivos con recursos moderados tras cuantización.
- Investigación en visión por computador: como baseline de comparación frente a otros clasificadores de hojas o de imágenes vegetales.
- Integración en pipelines de MLOps: el formato safetensors y la compatibilidad con Transformers facilitan su despliegue en servicios de inferencia como TGI o endpoints de Hugging Face.
- Demostraciones educativas de clasificación de imágenes: ejemplo sencillo para explicar el flujo de fine-tuning de un ViT.

## Benchmarks y rendimiento

Los datos declarados por el autor en la model card son los siguientes (conjunto de evaluación no especificado):

| Metrica | Valor |
|---|---|
| Loss (evaluación final) | 0.1032 |
| Accuracy (evaluación final) | 0.9766 |

Evolución durante el entrenamiento:

| Epoca | Step | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1.0 | 65 | 0.2318 | 0.1367 | 0.9925 |
| 2.0 | 130 | 0.0916 | 0.0703 | 0.9925 |
| 3.0 | 195 | 0.0455 | 0.0590 | 0.9925 |

El model-index no contiene resultados adicionales (lista vacía). No se han publicado resultados de benchmarks estándar (ImageNet, etc.) en la información disponible, y la accuracy de 0,9766 no es directamente comparable con otros modelos porque se desconoce el conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4-0,6 GB, incluyendo pesos y activaciones para un batch pequeño.
- En fp16 o bf16: alrededor de 0,2-0,3 GB de VRAM.
- Cabe holgadamente en cualquier GPU consumer: GTX 1650, RTX 3060, RTX 4090, así como en CPU para inferencia por lotes pequeños.
- GPU recomendadas para entrenamiento o fine-tuning: RTX 3090, RTX 4090, A100 o H100; con batch 16 y 224x224 el entrenamiento es viable incluso en GPUs de 8 GB.
- Opciones de despliegue: pipeline de Transformers, TGI (Text Generation Inference no aplica; usar Inference Endpoints o servicios de clasificación), TorchServe, ONNX Runtime y exportación a TensorRT.
- Latencia y throughput estimados: no disponibles; para un ViT-Base en una RTX 4090 se espera un throughput del orden de centenares a miles de imágenes por segundo con batching, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ayatibrahim34/vit-beans | 85,8 M | imagen 224x224 | Clasificación de imágenes (beans) | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | 85,8 M | imagen 224x224 | Clasificación de imágenes (ImageNet-21k) | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224 | 85,8 M | imagen 224x224 | Clasificación de imágenes (ImageNet-1k) | Apache 2.0 | Hugging Face |
| microsoft/resnet-50 | 25,6 M | imagen 224x224 | Clasificación de imágenes (ImageNet-1k) | Apache 2.0 | Hugging Face |

La comparación de rendimiento con alternativas no está disponible: el autor no publica métricas sobre un conjunto estándar y el dataset de evaluación es desconocido, por lo que no es posible establecer una comparación rigurosa.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: se desconoce el número de imágenes, las clases y su distribución, lo que impide evaluar la generalización.
- Riesgo alto de sobreajuste al dominio específico: la accuracy de 0,9925 en validación con solo 195 pasos de entrenamiento sugiere un conjunto pequeño y poco diverso.
- Sesgos desconocidos: al no documentarse la procedencia de las imágenes, pueden existir sesgos de iluminación, fondo, cámara o variedad vegetal.
- Riesgo de alucinación de etiquetas: el modelo siempre asignará una de sus clases, incluso ante imágenes fuera de distribución.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no debe usarse para tareas generativas.
- Número de clases no disponible: es imprescindible inspeccionar el config.json del repositorio antes de usarlo.
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentación traslada al usuario toda la responsabilidad sobre la validez del modelo en producción.
- Model card automática y sin revisar: el propio autor indica que debe completarse; los usos previstos y las limitaciones están sin definir.
- Sin métricas publicadas en benchmarks estándar: no se puede comparar objetivamente con otros clasificadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayatibrahim34/vit-beans
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Documentación de ViT en Transformers: https://huggingface.co/docs/transformers/model_doc/vit
- Paper original de ViT (An Image is Worth 16x16 Words): https://arxiv.org/abs/2010.11929
- Documentación del Trainer de Transformers: https://huggingface.co/docs/transformers/main_classes/trainer
