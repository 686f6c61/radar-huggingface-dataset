# janit-b/resnet50-crack-severity

## Resumen

ResNet50 Crack Severity es un modelo de clasificación de imágenes desarrollado por el usuario janit-b que detecta y clasifica la severidad de grietas en superficies de hormigón. Se trata de una ResNet50 preentrenada en ImageNet y ajustada de extremo a extremo para una tarea de cuatro clases: `Minor`, `Moderate`, `No_Crack` y `Severe`. El modelo está publicado en Hugging Face bajo licencia MIT y se distribuye en formato Keras/TensorFlow (archivo `.h5`), con un tamaño de repositorio de aproximadamente 0,4 GB.

El modelo aborda un problema práctico de inspección estructural: la clasificación automática de daños en infraestructuras de hormigón a partir de fotografías. Su relevancia radica en que parte de un dataset público amplio (30 000 imágenes) y aplica una estrategia de etiquetado semiautomático mediante clustering de características para derivar niveles de severidad que el dataset original no proporcionaba.

La arquitectura es una CNN clásica (ResNet50) con un cabezal de clasificación personalizado, sin mecanismos de atención ni arquitecturas modernas como transformers visuales. El contexto de entrada es una imagen RGB de 224 x 224 píxeles, y la salida es un vector de cuatro probabilidades softmax.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet50 (CNN) con global average pooling, batch norm, dropout y cabezal denso |
| Parámetros totales | no disponible (ResNet50 estándar: ~25,6 M en el backbone; el cabezal añade capas densas de 256 unidades) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 224 x 224 píxeles RGB) |
| Tipos de cuantización | no disponible (se distribuye en float32; no se documentan versiones cuantizadas) |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | HDF5 (`.h5`) para Keras/TensorFlow |

## Arquitectura y entrenamiento

El modelo es una ResNet50 preentrenada en ImageNet y ajustada de extremo a extremo. Sobre el backbone se añade un global average pooling, una capa de batch normalization, dropout de 0,5, una capa densa de 256 unidades con activación ReLU, otro dropout de 0,4 y una capa final de cuatro unidades con softmax. Toda la red se fine-tunea, no solo el cabezal.

El entrenamiento utilizó 30 000 imágenes del dataset público "Concrete Crack Images for Classification" de Kaggle. Como ese dataset solo indica presencia o ausencia de grieta, el autor generó las etiquetas de severidad mediante clustering de características extraídas de ResNet50 (PCA seguido de MiniBatchKMeans con k = 3, silueta aproximada de 0,30), revisando y nombrando manualmente cada clúster. Se entrenó durante 12 épocas con batch size 32, optimizador Adam a 1e-4 y pesos de clase balanceados (Minor 4,77; Moderate 0,73; No_Crack 0,50; Severe 2,37). El entrenamiento se realizó con precisión mixta en una RTX 3050 Ti; el archivo publicado es una copia en float32 con los mismos pesos.

Una innovación destacable es la corrección de un error en una versión anterior del código de entrenamiento: los pesos de clase estaban mapeados a clases incorrectas, de modo que la clase más rara (Minor) recibía el menor peso. La corrección elevó el recall de Minor de 0,73 a 0,89 y el de Severe de 0,90 a 0,95, a costa de reducir la precisión de Minor de 0,96 a 0,75 y medio punto de accuracy global (de 96,9 % a 96,4 %).

## Capacidades

- Clasificación de imágenes de superficies de hormigón en cuatro categorías: `Minor`, `Moderate`, `No_Crack` y `Severe`.
- Detección de presencia o ausencia de grietas (clase `No_Crack` frente al resto).
- Estimación de severidad de la grieta en tres niveles.
- Entrada de imagen RGB redimensionada a 224 x 224 píxeles con preprocesamiento estándar de ResNet50 (`preprocess_input`).
- Salida de cuatro probabilidades softmax en el orden fijo de clases indicado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión adicional, audio ni otras capacidades especiales.

## Casos de uso

- Inspección preliminar de infraestructuras: el modelo puede procesar fotografías de muros, pilares o losas de hormigón para generar un primer cribado de severidad de grietas, priorizando qué zonas requieren inspección humana detallada.
- Mantenimiento predictivo de edificios: integrado en una aplicación móvil, un operario puede fotografiar una superficie y obtener una clasificación inmediata que alimente un sistema de tickets de mantenimiento.
- Monitorización de obras y túneles: con capturas periódicas de las mismas superficies, el modelo permite detectar cambios en la clasificación de severidad a lo largo del tiempo, aunque con las cautelas propias de las limitaciones del etiquetado.
- Automatización de inventarios de daños: en flujos de trabajo de inspección con dron, las imágenes capturadas pueden clasificarse por lotes para generar mapas de severidad de grietas en grandes superficies de hormigón.
- Docencia e investigación en visión por computador: sirve como ejemplo reproducible de fine-tuning de ResNet50 con etiquetado semiautomático por clustering, útil para estudiar técnicas de clasificación débilmente supervisada.
- Prototipado rápido en aplicaciones de construcción: al estar en formato Keras y licencia MIT, puede integrarse en pipelines de TensorFlow Serving o en aplicaciones de escritorio sin restricciones de uso comercial.
- Filtrado previo en datasets de inspección: puede usarse para separar imágenes con grietas severas de las que no las tienen antes de un análisis más costoso con modelos de segmentación.

## Benchmarks y rendimiento

Resultados en el split de validación (20 %, semilla 42), 6 000 imágenes:

| Clase | Imágenes | Precisión | Recall | F1 |
|---|---|---|---|---|
| No_Crack | 3 016 | 1,00 | 1,00 | 1,00 |
| Minor | 302 | 0,75 | 0,89 | 0,81 |
| Moderate | 1 997 | 0,97 | 0,93 | 0,95 |
| Severe | 685 | 0,91 | 0,95 | 0,93 |

Accuracy global: 96,4 %. Macro F1: 0,92.

No se han publicado resultados de benchmarks en la información disponible más allá de la tabla de validación anterior. No hay comparación con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para una sola imagen (ResNet50 estándar ronda los 100 MB de pesos; el archivo `.h5` ocupa aproximadamente 0,4 GB incluyendo el cabezal y metadatos).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entrenó en una RTX 3050 Ti, lo que confirma que cabe en GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 2 GB o más (GTX 1050 Ti, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: TensorFlow Serving, Keras directo en Python, conversión a TensorFlow Lite para móvil, conversión a ONNX para inferencia con ONNX Runtime, o exportación a TensorRT para optimización en GPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser una ResNet50, en una GPU moderna se espera un throughput alto (cientos de imágenes por segundo en lote), pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| janit-b/resnet50-crack-severity | ResNet50 + cabezal denso | ~25,6 M (backbone) | 224 x 224 RGB | MIT | Hugging Face (Keras `.h5`) |
| ResNet50 ImageNet (base) | ResNet50 | ~25,6 M | 224 x 224 RGB | Apache 2.0 (Keras) | Keras Applications |
| EfficientNet-B0 (ImageNet) | EfficientNet | ~5,3 M | 224 x 224 RGB | Apache 2.0 (Keras) | Keras Applications |
| ViT-B/16 (ImageNet) | Vision Transformer | ~86 M | 224 x 224 RGB | Apache 2.0 | Varios repositorios |

La comparativa con modelos de propósito general no es directa, ya que este modelo está especializado en una tarea concreta (severidad de grietas en hormigón) y los alternativos son backbones genéricos de clasificación. No se dispone de otros modelos públicos especializados en severidad de grietas con los que comparar en la información proporcionada.

## Limitaciones y advertencias

- Los resultados provienen de un split de validación aleatorio, no de un conjunto de test independiente, por lo que las métricas son optimistas.
- Las etiquetas de severidad se generaron mediante clustering de características, no por juicio de ingenieros; el modelo aprende a reproducir esos clústeres, no una evaluación estructural real. La mayoría de errores se concentran entre Minor y Moderate, donde la frontera del clúster es aproximada.
- Entrenado solo con hormigón desnudo; paredes pintadas, asfalto o iluminación inusual pueden confundir al modelo.
- Es una ayuda de primera opinión, no una evaluación estructural; para una grieta real debe consultarse a un ingeniero civil.
- Sesgos conocidos: no se documentan sesgos demográficos (no aplica), pero sí un posible sesgo hacia las clases mayoritarias del dataset (No_Crack y Moderate concentran la mayoría de imágenes).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Limitaciones de idioma: no aplica (modelo de visión).
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveat para producción: al no haber test set independiente ni validación externa, no se recomienda su uso como único criterio en decisiones de seguridad estructural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/janit-b/resnet50-crack-severity
- Repositorio GitHub con código, notebook de entrenamiento y documentación: https://github.com/JNT-h04/structural-crack-detection
- Dataset utilizado: https://www.kaggle.com/datasets/arnavr10880/concrete-crack-images-for-classification
