# iky1e/LibreYOLO26n-pose

## Resumen

LibreYOLO26n-pose (Core ML) es la conversión a Core ML en precisión FP16 del modelo PyTorch LibreYOLO/LibreYOLO26n-pose, un detector de pose humana de la familia LibreYOLO26 en su variante nano. Lo convierte Kyle Howells a partir del modelo original de Xuban Ceccon y lo publica el usuario iky1e en Hugging Face. Resuelve la estimación de pose humana en dispositivos Apple: detecta personas y estima 17 puntos clave del cuerpo (incluidas muñecas, rodillas y tobillos) con una puntuación de visibilidad por punto y una caja envolvente por persona.

El modelo es relevante porque permite ejecutar inferencia de pose en iOS 17+ y macOS 14+ mediante la librería LibreYOLO26 for Swift, sin depender de Python ni de frameworks de aprendizaje profundo en el dispositivo. El paquete Core ML acepta imágenes de 640 × 640 y, según las mediciones del autor, alcanza 4,40 ms de latencia mediana en un Apple M4 con 16 GB de memoria unificada, frente a 22,08 ms del modelo PyTorch FP32 ejecutado con MPS en el mismo hardware.

La arquitectura subyacente es la de LibreYOLO26 en versión nano, entrenada sobre COCO para una única clase (persona) con 17 keypoints. La información disponible no detalla el número de parámetros, la composición del dataset ni el número de tokens de entrenamiento, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de detección de keypoints derivada de LibreYOLO26 (variante nano); grafo dividido en red principal y decodificador de landmarks |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 640 × 640 píxeles) |
| Tipos de cuantizacion | FP16 (Core ML); el modelo base se distribuye además en otros formatos no detallados aquí |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage -> .mlmodelc); modelo base en PyTorch (.pt) |
| Tarea | keypoint-detection (detección de pose humana) |
| Clases | 1 clase (persona) |
| Keypoints | 17 landmarks por persona con puntuación de visibilidad |
| Resolución de entrada | 640 × 640 píxeles, dimensiones fijas |
| Tamaño de los paquetes | 9,04 MB en total (dos paquetes Core ML) |
| Plataformas objetivo | iOS 17+ y macOS 14+ |
| Repositorio | 0.0 GB según Hugging Face (paquetes comprimidos) |
| Descargas / likes | 0 / 0 en el momento de la consulta |

## Arquitectura y entrenamiento

El modelo es una red de detección de pose de una sola etapa basada en la arquitectura LibreYOLO26 en escala nano, especializada en la clase persona de COCO y en 17 puntos clave del esqueleto humano. La conversión a Core ML separa la red en dos grafos: un grafo principal que produce las detecciones y un decodificador de keypoints llamado `LibreYOLO26n-keypoints`. La librería Swift decodifica los keypoints en lotes de ocho tras la supresión no máxima (NMS) y devuelve, por persona, la caja envolvente y la posición y visibilidad de cada landmark, mapeando las coordenadas a píxeles de la imagen original desde la esquina superior izquierda.

No se dispone de información sobre el número de parámetros, el número de tokens o imágenes de entrenamiento, la composición exacta del dataset, ni sobre el uso de técnicas de ajuste como RLHF o DPO (no aplicables habitualmente a un modelo de visión de este tipo). Tampoco se documentan innovaciones de inferencia como decodificación especulativa. El modelo base sí tiene un repositorio upstream para entrenamiento y fine-tuning (LibreYOLO26), que el autor indica explícitamente que debe usarse para esas tareas, ya que los pesos convertidos están pensados solo para inferencia.

## Capacidades

- Detección de personas en imagen: devuelve una caja envolvente por cada persona detectada.
- Estimación de pose con 17 puntos clave por persona, incluidas muñecas, rodillas y tobillos.
- Puntuación de visibilidad por cada landmark.
- Inferencia en dispositivo en iOS 17+ y macOS 14+ mediante Core ML y la librería Swift LibreYOLO26.
- Procesamiento por lotes tras NMS (lotes de ocho keypoints en la decodificación de la librería Swift).
- Preprocesado y postprocesado gestionados por la API Swift: las coordenadas se mapean a píxeles de la imagen origen.
- Modelo de una sola clase y sin funciones de texto, tool calling, agentes ni capacidades multilingües.
- No se documentan capacidades de segmentación, seguimiento temporal ni estimación 3D.

## Casos de uso

- Aplicaciones de fitness y ejercicios en iOS: captura de vídeo o fotogramas con la cámara del dispositivo y detección de articulaciones para contar repeticiones o corregir postura; los 17 keypoints y la visibilidad permiten descartar poses ambiguas y la latencia de 4,40 ms en M4 facilita el procesamiento en tiempo real.
- Análisis de ergonomía en puesto de trabajo: procesar grabaciones en macOS para estimar ángulos de hombros, codos y rodillas a partir de los keypoints y detectar posturas mantenidas; el procesado local evita enviar vídeo a la nube.
- Seguimiento de aforo y ocupación: detección de personas con cajas envolventes en escenas de interior sin necesidad de identificar individuos, útil cuando se requiere privacidad y ejecución on-device.
- Rehabilitación y fisioterapia asistida: medir rangos de movimiento de extremidades comparando posiciones de muñeca, rodilla y tobillo entre sesiones, con la ventaja de que el modelo cabe en 9,04 MB y funciona sin conexión.
- Prototipado de aplicaciones de interacción corporal en macOS: usar la API Swift (`YOLO26Pose`) para acceder a las posiciones de landmarks concretos (por ejemplo `leftWrist`) y construir controles o visualizaciones.
- Integración en apps de análisis deportivo: encadenar frame a frame las detecciones para estimar trayectorias de extremidades, aprovechando la reutilización del modelo cargado entre frames que recomienda la documentación.

## Benchmarks y rendimiento

Mediciones publicadas por el autor de la conversión (100 imágenes de validación de COCO etiquetadas, latencia mediana de 30 llamadas en caliente de una sola imagen en un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado y excluyendo decodificación de fichero y carga):

| Pipeline | Latencia | keypoint AP |
|---|---:|---:|
| Swift · Core ML FP16 | 4,40 ms | 54,90 |
| Python · PyTorch FP32 on MPS | 22,08 ms | 54,91 |

El autor advierte de que estas puntuaciones son de subconjunto y las latencias específicas de hardware, y que pueden diferir de la validación completa y del rendimiento en otros dispositivos. No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, no aplicables a un modelo de pose) en la información disponible.

## Requisitos de hardware

- Tamaño de los paquetes Core ML: 9,04 MB en total; el tamaño de memoria en ejecución no está documentado.
- Latencia de referencia: 4,40 ms por imagen de 640 × 640 en Apple M4 con 16 GB de memoria unificada (mediana de 30 llamadas en caliente).
- Latencia del modelo base en PyTorch FP32 con MPS: 22,08 ms en el mismo hardware.
- Cabe en los chips Apple que soportan iOS 17+ o macOS 14+ con Core ML; no se especifican requisitos mínimos de NPU/ANE.
- No está pensado para GPU NVIDIA ni para despliegue en servidores con CUDA; el modelo base en PyTorch podría ejecutarse en otros backends, pero no hay datos de rendimiento publicados para ellos.
- Opciones de despliegue: Core ML en iOS/macOS mediante el paquete Swift LibreYOLO26 versión 0.1.0; para entrenamiento o fine-tuning, el repositorio upstream LibreYOLO26 en PyTorch.
- Integración: descargar con `hf download iky1e/LibreYOLO26n-pose --local-dir LibreYOLO26n-pose` y añadir los dos paquetes `.mlpackage` al proyecto de Xcode con «Core ML Model Class Generation Language» en «None».
- Throughput: no disponible más allá de la latencia por imagen publicada.

## Comparativa con modelos similares

No hay datos publicados en la información disponible que permitan comparar este modelo con alternativas concretas como YOLOv8-pose o YOLO11-pose en formato Core ML. La tabla siguiente recoge únicamente la comparación interna documentada por el autor entre la conversión Core ML y el modelo base en PyTorch:

| Modelo / pipeline | Formato | Latencia (M4) | keypoint AP |
|---|---|---:|---:|
| LibreYOLO26n-pose Core ML FP16 | Core ML (.mlmodelc) | 4,40 ms | 54,90 |
| LibreYOLO26n-pose PyTorch FP32 (MPS) | PyTorch (.pt) | 22,08 ms | 54,91 |

Comparativa con otros modelos de detección de pose: no disponible.

## Limitaciones y advertencias

- Modelo de una sola clase y 17 keypoints: no detecta objetos distintos de personas ni otros esquemas de puntos clave.
- Resolución de entrada fija de 640 × 640 píxeles; animales lejanos, personas pequeñas u ocluidas pueden degradar la detección de landmarks.
- No hay datos sobre sesgos del modelo base (por ejemplo, sesgo por tono de piel, ropa, iluminación o tipo de cuerpo); deben evaluarse antes de uso en producción sanitaria o de vigilancia.
- La precisión de los keypoints está sujeta a riesgo de error en oclusiones y posturas atípicas; el autor recomienda usar la puntuación de visibilidad por landmark.
- Las puntuaciones AP publicadas son de un subconjunto de 100 imágenes de validación de COCO, no de la validación completa; pueden no ser representativas.
- Las latencias corresponden a un Apple M4 con 16 GB; el rendimiento en otros dispositivos y generaciones de chips no está documentado.
- Los pesos convertidos están destinados solo a inferencia; el fine-tuning debe hacerse con el repositorio upstream LibreYOLO26.
- Licencia Apache 2.0: uso comercial permitido sujeto a los términos de la licencia; revisar el fichero NOTICE con los créditos antes de redistribuir.
- La librería Swift se documenta en la versión 0.1.0; la API puede cambiar en versiones posteriores.
- Requiere conservar los nombres originales de los dos paquetes (grafo principal y decodificador de keypoints) para que la decodificación funcione.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; sí aplica el riesgo de falsos positivos y landmarks mal localizados en imágenes ambiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iky1e/LibreYOLO26n-pose
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26n-pose
- Colección con los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
- Librería LibreYOLO26 for Swift: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo y benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmarks: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream LibreYOLO26 (entrenamiento y fine-tuning): https://github.com/LibreYOLO/libreyolo26/tree/47873d71d1b95d3c06532a5bb1ac725984bb1e7c
