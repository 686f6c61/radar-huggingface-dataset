# hsan12/digits-mlp-numpy

## Resumen

`hsan12/digits-mlp-numpy` es un clasificador de dígitos manuscritos implementado íntegramente en NumPy, sin dependencias de frameworks de deep learning como PyTorch o TensorFlow. Lo publica el usuario hsan12 como proyecto educativo: el objetivo declarado es mostrar de forma transparente cómo funcionan el forward pass, la retropropagación y el descenso de gradiente estocástico (SGD) sobre una red neuronal pequeña.

El modelo es un perceptrón multicapa (MLP) de tres capas que toma imágenes de 8x8 píxeles en escala de grises y devuelve una de diez clases (dígitos 0-9). Con 4.810 parámetros totales, no compite con modelos de visión modernos; su valor está en la legibilidad del código y en servir como referencia didáctica reproducible.

Es relevante en el contexto de la formación en machine learning porque permite inspeccionar cada operación matemática del entrenamiento sin capas de abstracción, y porque se distribuye con pesos en formato `safetensors` y scripts de entrenamiento e inferencia autocontenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP): 64 entradas, 64 unidades ReLU ocultas, 10 salidas softmax |
| Parametros totales | 4.810 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imágenes de 8x8 píxeles) |
| Tipos de cuantizacion | No disponible (pesos en precisión nativa de NumPy, sin cuantización documentada) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |
| Libreria | numpy |
| Pipeline | image-classification |
| Datos de entrenamiento | 1.437 imágenes de entrenamiento, 360 de test (split estratificado 80/20 de `load_digits` de scikit-learn) |
| Funcion de perdida | Entropía cruzada |
| Optimizador | Mini-batch SGD (learning rate 0.1, batch size 32, 100 épocas, weight decay L2 1e-4) |

## Arquitectura y entrenamiento

La red es un MLP clásico de una sola capa oculta: 64 entradas (los 64 píxeles de cada imagen de 8x8), 64 neuronas ocultas con activación ReLU y 10 salidas con softmax. El forward pass, la retropropagación y la actualización de pesos por SGD están escritos directamente en NumPy, sin autograd ni frameworks de deep learning. Los pesos se almacenan en `model.safetensors`.

El entrenamiento usa entropía cruzada como función de pérdida, SGD con learning rate 0.1, batch size 32, 100 épocas y regularización L2 con weight decay 1e-4. Los hiperparámetros se fijaron de antemano sin búsqueda sobre un conjunto de validación. El dataset es el `load_digits` de scikit-learn (versión de 8x8 del Optical Recognition of Handwritten Digits de UCI), dividido de forma estratificada 80/20 en 1.437 imágenes de entrenamiento y 360 de test.

## Capacidades

- Clasificación de imágenes de dígitos manuscritos de 8x8 píxeles en diez clases (0-9).
- Inferencia en CPU sin dependencias de frameworks de deep learning, solo NumPy.
- Entrenamiento reproducible desde cero mediante `train.py`.
- Generación de métricas de evaluación (`accuracy`, `f1`) en `metrics.json`.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni capacidades multilingües.
- No dispone de modo de razonamiento ni de procesamiento de audio o vídeo.

## Casos de uso

- Docencia de redes neuronales: el código permite seguir paso a paso el forward pass, la retropropagación y la actualización de pesos, por lo que es adecuado para asignaturas introductorias de machine learning donde se quiera evitar el autograd de un framework.
- Validación de implementaciones propias: sirve como referencia para comprobar que una implementación manual de MLP y SGD produce resultados coherentes (en torno al 97 % de accuracy en `load_digits`).
- Prototipado rápido en entornos restringidos: al depender solo de NumPy, puede ejecutarse en contenedores mínimos o sistemas sin GPU ni librerías de deep learning instaladas.
- Pruebas de pipelines de clasificación de imágenes: útil como modelo de juguete para validar el formato de entrada (8x8, píxeles escalados a 0-1) y la integración de `safetensors` en un flujo de inferencia.
- Experimentos de reproducibilidad: los scripts `train.py` e `inference.py` permiten repetir el entrenamiento con distintas semillas y comparar la varianza de resultados (el autor reporta desviación estándar de 0.3 puntos en cinco semillas).
- Análisis de errores y confusiones entre clases: el modelo permite estudiar patrones de error concretos, como la confusión entre los dígitos 1 y 8, en un contexto controlado y de bajo coste computacional.

## Benchmarks y rendimiento

| Modelo | Test accuracy |
|---|---|
| Este modelo (semilla 0) | 96.9 % |
| Misma red, media de 5 semillas | 97.3 % (std 0.3) |
| Línea base de regresión logística | 95.6 % |

El F1 macro del modelo publicado es 0.969. El error más frecuente es la confusión entre los dígitos 1 y 8 (6 de sus 11 errores totales). El conjunto de test tiene 360 imágenes, por lo que diferencias de aproximadamente un punto porcentual no son estadísticamente significativas según el propio autor.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es de 4.810 parámetros y se ejecuta en CPU con NumPy.
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier equipo, incluidos portátiles y entornos sin GPU.
- Opciones de despliegue: ejecución directa con Python y NumPy mediante `inference.py`; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera una inferencia del orden de microsegundos a milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Accuracy en `load_digits` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hsan12/digits-mlp-numpy` | 4.810 | Clasificación de dígitos 8x8 | 96.9 % (test) | Apache 2.0 | Hugging Face |
| Regresión logística (línea base del autor) | No disponible | Clasificación de dígitos 8x8 | 95.6 % (test) | No aplica | Referencia interna del model card |
| Redes convolucionales sobre MNIST (modelos genéricos) | Variable, típicamente cientos de miles | Clasificación de dígitos 28x28 | No comparable directamente (dataset distinto) | Variable | Múltiples repositorios |

No se dispone de comparativas publicadas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo espera imágenes de 8x8 preprocesadas como el dataset de scikit-learn, con píxeles escalados al rango 0-1; no funciona sobre fotografías convencionales ni sobre imágenes de mayor resolución sin un pipeline de reducción y normalización previo.
- El conjunto de test es pequeño (360 imágenes), por lo que diferencias de alrededor de un punto porcentual no son significativas.
- Los hiperparámetros se fijaron de antemano sin búsqueda sobre validación, lo que puede dejar margen de mejora sin explorar.
- Es un proyecto educativo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se documentan sesgos específicos, pero al entrenarse sobre un dataset académico de dígitos manuscritos, su generalización a otros estilos de escritura o dominios queda fuera del alcance declarado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está diseñado ni validado para aplicaciones en producción.
- El autor indica que el código se escribió con ayuda de un asistente de IA; conviene revisarlo antes de reutilizarlo en entornos críticos.

## Enlaces

- Hugging Face: https://huggingface.co/hsan12/digits-mlp-numpy
- Dataset original (UCI, Optical Recognition of Handwritten Digits): https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits
- Documentación de `load_digits` de scikit-learn: no disponible como enlace en la información proporcionada
