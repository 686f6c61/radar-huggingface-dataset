# dronefreak/bdd100k-yolov8s

## Resumen

El modelo `dronefreak/bdd100k-yolov8s` es un detector de objetos YOLOv8s afinado sobre el conjunto de datos BDD100K, un benchmark de conducción autónoma con escenas viales reales. Lo desarrolla el autor identificado como dronefreak como parte de DetectionBench, un marco de trabajo para comparar detectores modernos con recetas de entrenamiento y métricas de evaluación idénticas. El checkpoint se publica con licencia AGPL-3.0 y está pensado para tareas de detección en escenas de tráfico: vehículos, peatones, señales y semáforos.

Arquitecturalmente es una red convolucional de la familia YOLOv8 en su variante "s" (small), con 11.159.502 parámetros totales y un coste de 28,6 GFLOPs a 640 píxeles de resolución de entrada. No es un modelo de lenguaje: no tiene ventana de contexto, no genera texto y no soporta tool calling. Su relevancia radica en que ofrece un punto de referencia reproducible y reproducible sobre BDD100K dentro del ecosistema Ultralytics, con métricas declaradas por el autor y comparación directa contra otros detectores del mismo zoo.

El modelo está orientado a desarrolladores e investigadores que necesitan un detector ligero y desplegable en entornos con recursos limitados (vehículo embebido, edge computing, prototipos de percepción). Su tamaño de repositorio es de 0,1 GB y los pesos se distribuyen en formato PyTorch (`best.pt`) para su uso con la librería Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (CNN, familia Ultralytics YOLOv8) |
| Parametros totales | 11.159.502 (11,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones específicas; Ultralytics soporta exportación a FP16, INT8 y ONNX) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`); safetensors referenciado en los tags del repo |
| Resolución de entrada | 640 px (FLOPs medidos a esa resolución) |
| Coste computacional | 28,6 GFLOPs a 640 px |
| Tarea | Detección de objetos (object-detection) |
| Dataset de evaluación | BDD100K (test split) |
| Framework | Ultralytics YOLO |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

YOLOv8s es una red neuronal convolucional de una sola etapa (single-stage detector) con arquitectura backbone CSPDarknet y cuello PAN-FPN, típica de la familia YOLOv8 de Ultralytics. La variante "s" (small) reduce el número de canales y bloques respecto a las variantes "m" y "l", lo que se traduce en 11,2 M de parámetros y 28,6 GFLOPs a 640 px. El modelo se inicializa desde los pesos preentrenados de `Ultralytics/YOLOv8` y se afina sobre el conjunto BDD100K, que contiene escenas de conducción con anotaciones de vehículos, peatones, señales de tráfico y semáforos.

El autor no detalla en la model card el número exacto de tokens ni la composición del dataset de entrenamiento más allá de referenciar `dronefreak/BDD100K`. Tampoco documenta si hubo aumento de datos específico, número de épocas, tamaño de lote ni estrategia de optimización. La evaluación se realizó con el pipeline estándar de DetectionBench (`detectionbench-evaluate`) sobre el split de test de BDD100K. No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal, ya que no aplican a este tipo de arquitectura.

## Capacidades

- Detección de objetos en imágenes de escenas viales: vehículos (coche, camión, autobús, tren, moto, bici), personas, riders, semáforos y señales de tráfico.
- Inferencia sobre imágenes individuales y vídeo mediante la API `model.predict()` de Ultralytics.
- Soporte de umbral de confianza configurable (`conf`) para ajustar precisión/recall en producción.
- Exportación a formatos de despliegue habituales en Ultralytics (ONNX, TensorRT, OpenVINO, CoreML) aunque el autor no los documenta explícitamente en la model card.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un detector puro.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking" ni capacidades de visión-lenguaje; solo visión por computador clásica.

## Casos de uso

- Percepción en prototipos de conducción autónoma: el modelo detecta coches, peatones y semáforos en fotogramas de cámara frontal, adecuado para validar pipelines de percepción antes de invertir en modelos más pesados.
- Sistemas de asistencia a la conducción (ADAS) en vehículos embebidos: con 11,2 M de parámetros y 28,6 GFLOPs, cabe en placas con GPU integrada o aceleradores edge (Jetson Nano, Coral) para alertas de colisión o detección de peatones.
- Análisis de tráfico urbano a partir de grabaciones de cámaras de vigilancia: detección y conteo de vehículos y peatones en vídeos, con umbral de confianza ajustable para reducir falsos positivos.
- Etiquetado asistido (auto-labeling) de nuevos datasets viales: el modelo pre-anota imágenes y acelera el trabajo de anotación humana, dado su equilibrio entre recall (51,63 %) y precisión (75,38 %).
- Investigación comparativa de detectores: sirve como baseline reproducible dentro de DetectionBench para comparar recetas de entrenamiento y arquitecturas sobre BDD100K.
- Detección de señalización y semáforos en sistemas de navegación aumentada: la clase `traffic light` alcanza 69,54 mAP@50, útil para aplicaciones de asistencia en intersecciones.
- Monitorización de flotas y logística: análisis de imágenes de cámaras de vehículos para detectar presencia de personas u obstáculos en maniobras.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de BDD100K con el pipeline de DetectionBench. No están verificados de forma independiente (`verified: false`).

| Métrica | Valor (%) |
|---|---|
| mAP@50 | 57,93 |
| mAP@50-95 | 33,25 |
| Precision | 75,38 |
| Recall | 51,63 |
| F1 Score | 61,29 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| person | 68,66 | 35,81 |
| rider | 49,98 | 25,82 |
| car | 82,76 | 51,63 |
| truck | 67,84 | 49,79 |
| bus | 65,96 | 51,43 |
| train | 0,21 | 0,13 |
| motor | 49,06 | 23,65 |
| bike | 51,68 | 26,90 |
| traffic light | 69,54 | 27,40 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para lotes pequeños a 640 px; en FP16, por debajo de 500 MB. No se dispone de cifras oficiales del autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada para inferencia en tiempo real; también cabe en GPUs integradas y aceleradores edge.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en placas embebidas tipo Jetson Nano o Raspberry Pi con acelerador.
- Opciones de despliegue: Ultralytics (PyTorch nativo), exportación a ONNX, TensorRT, OpenVINO, CoreML o TFLite mediante las utilidades de Ultralytics. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el coste de 28,6 GFLOPs, se espera tiempo real en GPUs consumer, pero el autor no publica mediciones.

## Comparativa con modelos similares

Comparación con otros detectores del mismo zoo de DetectionBench sobre BDD100K (datos declarados por el autor):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 |
| **YOLOv8s (este modelo)** | **57,93** | **33,25** | **75,38** | **51,63** |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

En la categoría "s" (small), el modelo queda ligeramente por debajo de YOLO26s y muy cerca de YOLOv10s y YOLO11s. Frente a las variantes "n" (nano), la mejora en mAP@50 es de aproximadamente 6 puntos. RF-DETR Nano presenta mayor precisión y recall pero menor mAP@50-95, lo que refleja un perfil de detección distinto. La comparación de licencias no está disponible para todos los modelos del zoo; este checkpoint es AGPL-3.0.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos propietarios requiere cumplir con las obligaciones de copyleft de la AGPL, lo que puede obligar a liberar el código del servicio que utilice el modelo. Es una restricción relevante para producción.
- Clase `train` prácticamente inoperativa: 0,21 mAP@50 y 0,13 mAP@50-95, lo que indica que el modelo no detecta trenes de forma fiable en este dataset.
- Recall moderado (51,63 %): puede perder objetos en escenas densas o con oclusiones; conviene ajustar el umbral de confianza según la aplicación.
- Sesgos del dataset BDD100K: las imágenes provienen de escenas de conducción en entornos y condiciones geográficas concretas; el rendimiento puede degradarse en otros países, condiciones meteorológicas extremas o cámaras con distinta perspectiva.
- Riesgo de falsos positivos y negativos en clases minoritarias (`rider`, `motor`, `bike`), con mAP@50-95 por debajo de 27.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- El autor no documenta el proceso de entrenamiento (épocas, aumentos, hiperparámetros), lo que dificulta la reproducibilidad exacta.
- Métricas no verificadas de forma independiente (`verified: false` en el model-index).
- No se documentan cuantizaciones ni latencias oficiales, por lo que el despliegue en producción requiere medición propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov8s
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Dataset BDD100K referenciado: https://huggingface.co/datasets/dronefreak/BDD100K
- Demo en vídeo (poster): https://huggingface.co/dronefreak/bdd100k-yolov8s/resolve/main/assets/demo_banner_poster.jpg
- Demo en vídeo (mp4): https://huggingface.co/dronefreak/bdd100k-yolov8s/resolve/main/assets/demo_banner.mp4
