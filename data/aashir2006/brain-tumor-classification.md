# Aashir2006/brain-tumor-classification

## Resumen

Brain Tumor MRI Classifier es un modelo de clasificación de imágenes médicas desarrollado por Aashir Ahmed (usuario Aashir2006 en Hugging Face) que clasifica una imagen de resonancia magnética cerebral en cuatro clases: glioma, meningioma, tumor pituitario y ausencia de tumor. Se basa en una red convolucional ResNet50V2 preentrenada con pesos de ImageNet y ajustada mediante transfer learning sobre el Brain Tumor MRI Dataset de Kaggle.

El modelo cuenta con 24,1 millones de parámetros, acepta imágenes RGB de 224 x 224 píxeles y devuelve cuatro puntuaciones de probabilidad. Alcanza un 95,1% de precisión sobre las 1.486 imágenes de test que no están duplicadas en el conjunto de entrenamiento, aunque el autor advierte de que el modelo no está calibrado y de que su uso debe limitarse a fines de aprendizaje e investigación.

Es relevante como ejemplo práctico de transfer learning aplicado a imagen médica con un pipeline sencillo de TensorFlow/Keras y un repositorio de solo 0,1 GB, aunque sus limitaciones (sin validación externa, sin identificadores de paciente, solo imágenes 2D y cuatro clases) lo descartan para cualquier uso clínico.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet50V2 (CNN con conexiones residuales) + cabeza de clasificación |
| Parámetros totales | 24,1 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes de 224 x 224 RGB) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (etiquetas de clase) |
| Licencia | MIT |
| Formato de pesos | HDF5 (.h5, TensorFlow/Keras) |

## Arquitectura y entrenamiento

El modelo parte de ResNet50V2 con pesos preentrenados en ImageNet y añade una cabeza de clasificación ligera para cuatro clases, sumando un total de 24,1 millones de parámetros. La entrada es una imagen RGB de 224 x 224 píxeles normalizada al rango [0, 1] y la salida es un vector de cuatro probabilidades.

El entrenamiento se realizó en dos fases sobre 4.760 imágenes de entrenamiento y 840 de validación, con igual número de ejemplos por clase. Primero se entrenó solo la cabeza de clasificación hasta 15 épocas (Adam, tasa de aprendizaje 0,001); después se ajustó toda la red con las capas de normalización por lotes congeladas hasta 50 épocas (Adam, tasa de aprendizaje 0,00001). Se aplicó aumento de datos consistente en rotación, desplazamiento, cizalladura, zoom y volteo horizontal, y se seleccionó el modelo con mejor precisión de validación (98,7%).

## Capacidades

- Clasificación de imágenes de resonancia magnética cerebral en cuatro clases: glioma, meningioma, tumor pituitario y ausencia de tumor.
- Devuelve una distribución de probabilidad sobre las cuatro clases, en orden fijo glioma, meningioma, notumor, pituitary.
- Procesamiento de imágenes RGB de 224 x 224 píxeles normalizadas entre 0 y 1.
- Inferencia mediante TensorFlow/Keras cargando pesos .h5 desde Hugging Face Hub.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general fuera de este dominio ni capacidades multilingües.

## Casos de uso

- Apoyo a la docencia en imagen médica: el modelo sirve para ilustrar pipelines de transfer learning con ResNet50V2 sobre datos de resonancia magnética, con métricas por clase y matrices de confusión bien documentadas.
- Validación de técnicas de transfer learning: la model card documenta dos fases de entrenamiento, congelación de normalización por lotes y estrategia de aumento de datos, lo que sirve como referencia reproducible en cursos y proyectos de fin de grado.
- Exploración de datos en investigación preliminar: con 95,1% de precisión sobre datos no duplicados, puede usarse para etiquetado asistido o exploración de conjuntos nuevos antes de una revisión humana, siempre sin valor clínico.
- Prototipado de aplicaciones de clasificación de imágenes médicas: el tamaño reducido del repositorio (0,1 GB) y la carga en una sola línea con `huggingface_hub` permiten integrar el modelo en demos de interfaz web o notebooks.
- Análisis de errores y sesgos en clasificación médica: la matriz de confusión publicada (25 gliomas clasificados como "no tumor", 0 meningiomas clasificados como glioma, etc.) permite estudiar el impacto del desequilibrio de errores en contextos clínicos simulados.
- Evaluación comparativa de modelos de clasificación de imagen: sirve como línea base sencilla para comparar frente a arquitecturas más recientes (ViT, EfficientNet) utilizando el mismo test set de 1.486 imágenes.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el test set del Brain Tumor MRI Dataset.

| Conjunto de evaluación | Imágenes correctas | Precisión (IC 95%) |
|---|---|---|
| Todas las imágenes de test | 1.527 de 1.600 | 95,4% (94,3 a 96,4) |
| Excluyendo duplicados con train | 1.413 de 1.486 | 95,1% (93,9 a 96,1) |

Métricas por clase (1.486 imágenes sin duplicados):

| Clase | Recall | Precisión |
|---|---|---|
| Glioma | 84,1% (332/395) | 100% (332/332) |
| Meningioma | 97,0% (291/300) | 89,3% (291/326) |
| No tumor | 100% (391/391) | 94,0% (391/416) |
| Pituitary | 99,8% (399/400) | 96,8% (399/412) |

El 114 imágenes del test original duplicadas con el entrenamiento (100 de ellas meningioma) inflan la precisión global del primer resultado; el autor recomienda usar el dato de 95,1% como referencia honesta.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para inferencia en fp32 con un batch de 1 imagen; ~500 MB en fp16.
- GPU recomendadas: cualquier GPU moderna; RTX 3060, RTX 4090, A100 o H100 funcionan sin problemas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con 2 GB de VRAM o más, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: TensorFlow/Keras nativo (el formato de pesos es .h5), dentro de un servicio Flask/FastAPI o en Hugging Face Spaces; no se ofrecen pesos GGUF ni compatibilidad directa con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponible en la model card; con ResNet50V2 y batch 1, se espera del orden de decenas de milisegundos por imagen en GPU consumer y cientos de milisegundos en CPU, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Aashir2006/brain-tumor-classification | ResNet50V2 | 24,1 M | 224 x 224 RGB | 95,1% (test sin duplicados) | MIT | Hugging Face |
| Otros clasificadores de tumor cerebral en Hugging Face | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| ResNet50V2 base (ImageNet) | ResNet50V2 | 25,6 M | 224 x 224 RGB | no aplica (clasificación ImageNet) | Apache 2.0 en Keras | Keras/TF |
| Modelos ViT médicos genéricos | ViT | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de comparativas directas con otros clasificadores médicos del mismo dataset.

## Limitaciones y advertencias

- Solo evaluado en un único dataset público; no hay validación con imágenes de otro hospital o escáner, por lo que el rendimiento real fuera de esa distribución es desconocido y probablemente menor.
- El dataset no incluye identificadores de paciente; es posible que imágenes del mismo paciente aparezcan en entrenamiento y test, por lo que la precisión real sobre pacientes nuevos es inferior.
- El autor declara explícitamente que el modelo es para aprendizaje e investigación y no debe usarse para diagnóstico ni para ninguna decisión médica.
- Se pierde aproximadamente 1 de cada 6 gliomas (recall 84,1%); 25 gliomas fueron clasificados como "no tumor", el error más grave según el propio autor.
- Las salidas no están calibradas: un 97% en una clase no implica un 97% de probabilidad real de acierto.
- El modelo siempre asigna una de las cuatro clases, incluso a imágenes que no son resonancias de cerebro.
- Solo cubre cuatro clases; otros tumores, patologías o secuencias de resonancia no están representados.
- Analiza imágenes 2D individuales, no volúmenes completos ni historial clínico del paciente.
- El idioma de las clases y la documentación es inglés; no hay soporte multilingüe.
- Licencia MIT para los archivos del modelo; el dataset de entrenamiento es CC BY 4.0 (Masoud Nickparvar) y las imágenes originales no se redistribuyen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aashir2006/brain-tumor-classification
- Perfil del autor en GitHub: https://github.com/Aashir721
- Dataset de entrenamiento en Kaggle: https://www.kaggle.com/datasets/masoudnickparvar/brain-tumor-mri-dataset
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
