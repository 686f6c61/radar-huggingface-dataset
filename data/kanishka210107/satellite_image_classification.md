# kanishka210107/satellite_image_classification

## Resumen

`kanishka210107/satellite_image_classification` es un modelo de clasificación de imágenes satelitales basado en una red neuronal convolucional (CNN) sencilla, implementada con TensorFlow y Keras. Desarrollado por el usuario kanishka210107, el modelo resuelve una tarea de visión por computador supervisada: asignar una imagen satelital a una de cuatro categorías geográficas (nublado, desierto, zona verde y agua).

El modelo se entrenó sobre un conjunto de 5.631 imágenes divididas en 4.505 de entrenamiento y 1.126 de validación, con entradas de 224 × 224 × 3 píxeles, durante 15 épocas con optimizador Adam y pérdida de entropía cruzada categórica. Por su arquitectura ligera (tres bloques convolucionales con 32, 64 y 128 filtros, seguidos de una capa densa de 128 neuronas y una salida softmax de 4 clases), está pensado para fines educativos y de investigación, no para producción a gran escala.

Es relevante ahora como ejemplo reproducible de pipeline de clasificación de imágenes con Keras y como punto de partida para proyectos de teledetección, aunque su alcance es muy limitado frente a modelos de visión de propósito general o a clasificadores de land cover más maduros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (3 bloques Conv2D + MaxPooling, Flatten, Dense 128, salida softmax de 4 clases) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 × 224 × 3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente de texto) |
| Licencia | no disponible |
| Formato de pesos | HDF5 (.h5), cargable con `tensorflow.keras.models.load_model` |

## Arquitectura y entrenamiento

La arquitectura es una CNN secuencial de tres bloques convolucionales: Conv2D de 32 filtros seguida de MaxPooling, Conv2D de 64 filtros seguida de MaxPooling, y Conv2D de 128 filtros seguida de MaxPooling. Tras el aplanado (Flatten), se aplica una capa densa de 128 neuronas y una capa de salida de 4 neuronas con activación softmax. No se especifican el tamaño de kernel, el padding ni las funciones de activación intermedias en la información disponible.

El entrenamiento se realizó con TensorFlow/Keras, tamaño de lote 32, 15 épocas, optimizador Adam y pérdida de entropía cruzada categórica. El dataset consta de 5.631 imágenes repartidas en 4.505 de entrenamiento y 1.126 de validación, con 4 clases balanceadas o no especificadas (Cloudy, Desert, Green Area, Water). No se menciona uso de aumento de datos, regularización, RLHF ni técnicas avanzadas de entrenamiento.

## Capacidades

- Clasificación de imágenes satelitales en 4 categorías: Cloudy, Desert, Green Area y Water.
- Entrada de imagen de 224 × 224 × 3 píxeles; el modelo redimensiona la imagen antes de la predicción.
- Salida de probabilidades por clase mediante softmax.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento, visión generativa, audio ni otras capacidades.

## Casos de uso

- Prototipado educativo de clasificación de imágenes: sirve para demostrar un pipeline completo de carga de imágenes, entrenamiento CNN y predicción con Keras en cursos o talleres.
- Clasificación rápida de recortes satelitales en proyectos de investigación: permite etiquetar automáticamente imágenes en cuatro categorías gruesas para estudios preliminares de cobertura del suelo.
- Monitorización ambiental básica: puede usarse para separar imágenes con presencia de agua o zonas verdes en conjuntos pequeños y controlados.
- Filtrado previo de imágenes nubladas: la clase Cloudy permite descartar automáticamente capturas con nubosidad antes de otros análisis.
- Detección de zonas desérticas en datasets reducidos: útil para experimentos de clasificación binaria o multiclase en entornos académicos.
- Base para transfer learning: al ser una CNN sencilla en Keras, puede servir como punto de partida para reentrenar con un dataset propio de teledetección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB, dado el tamaño reducido de la CNN (tres capas convolucionales y una densa de 128 neuronas); no se dispone de cifra exacta.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también puede ejecutarse en CPU sin problemas.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 1-2 GB de memoria, e incluso en CPU.
- Opciones de despliegue: TensorFlow/Keras nativo (carga del archivo .h5), TensorFlow Serving o exportación a TensorFlow Lite para dispositivos edge.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanishka210107/satellite_image_classification | no disponible | 224 × 224 × 3 | no disponible | no disponible | Hugging Face |
| ResNet-50 (clasificación de imágenes) | ~25,6 M | 224 × 224 × 3 | benchmarks públicos en ImageNet | variable según implementación | Amplia |
| EfficientNet-B0 | ~5,3 M | 224 × 224 × 3 | benchmarks públicos en ImageNet | Apache 2.0 (implementación) | Amplia |
| Modelos de land cover especializados (p. ej. EuroSAT) | variable | variable | variable | variable | variable |

La comparación es orientativa: no se dispone de métricas del modelo evaluado que permitan contrastar su precisión frente a alternativas consolidadas.

## Limitaciones y advertencias

- No se especifica licencia; el uso comercial queda sin autorización explícita.
- El modelo se declara para fines educativos y de investigación, no para producción.
- Solo clasifica 4 categorías gruesas; no cubre clases más finas de cobertura del suelo.
- No hay métricas de precisión, recall ni matriz de confusión publicadas, por lo que se desconoce su fiabilidad real.
- El dataset de entrenamiento (5.631 imágenes) es pequeño y puede introducir sesgos geográficos o de sensor.
- No se documenta el origen ni la composición del dataset, lo que dificulta evaluar su generalización.
- Riesgo de sobreajuste con 15 épocas y sin datos de aumento o regularización documentados.
- No apto para tareas distintas a la clasificación de imágenes en las cuatro clases indicadas.

## Enlaces

- Hugging Face: https://huggingface.co/kanishka210107/satellite_image_classification
