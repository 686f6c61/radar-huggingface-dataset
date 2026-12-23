# Decizez/yolov-corrosion-detection

## Resumen

YOLOv corrosion detection es un paquete de dos modelos de segmentación de instancias YOLO publicados por el usuario Decizez en Hugging Face, entrenados para detectar y segmentar regiones corroídas u oxidadas en superficies metálicas. El repositorio incluye un modelo YOLO11-L (`Basic_YOLO11_v1.pt`) orientado a máxima precisión y un modelo YOLOv8-N (`Lite_YOLO8_v1.pt`) pensado para inferencia ligera en CPU y dispositivos de borde. Ambos derivan de checkpoints preentrenados en COCO de Ultralytics y se han ajustado sobre el conjunto de datos `roboflow/rust-detection-38s6e`.

La relevancia del modelo radica en que produce máscaras a nivel de píxel, lo que permite cuantificar el porcentaje de área corroída de una pieza o superficie, no solo localizar la región. Además, varias de las 10 clases codifican una severidad aproximada (leve, moderada y severa), lo que facilita priorizar inspecciones. El repositorio ocupa 0,2 GB, está etiquetado con la librería `ultralytics` y se distribuye bajo licencia AGPL-3.0.

La ficha se basa exclusivamente en la información publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO de segmentación de instancias (Ultralytics): YOLO11-L y YOLOv8-N |
| Parametros totales | No disponible cifrado en número; tamaños de checkpoint: ~56 MB (YOLO11-L) y ~7 MB (YOLOv8-N) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión); resolución de entrada: 1280 px (YOLO11-L) y 640 px (YOLOv8-N) |
| Tipos de cuantizacion | No disponible explícitamente; se distribuyen pesos PyTorch `.pt` compatibles con el flujo de Ultralytics |
| Idiomas soportados | No aplica (modelo de visión); la model card declara `en` para documentación |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) |

## Arquitectura y entrenamiento

Ambos modelos son redes YOLO de segmentación de instancias de Ultralytics. El modelo principal emplea el backbone y la cabeza de segmentación de `yolo11l-seg` (variante Large) con entrada de 1280 px; el modelo ligero emplea `yolov8n-seg` (variante Nano) con entrada de 640 px. La diferencia de rendimiento entre ambos combina el tamaño del modelo y la resolución de entrada, por lo que la model card advierte explícitamente de que no debe interpretarse como una comparación pura entre YOLO11 y YOLOv8.

El entrenamiento se realizó con Ultralytics 8.3.248 partiendo de pesos preentrenados en COCO, con aumentos por defecto (mosaic 1.0, flip horizontal 0.5 y mosaic desactivado en las últimas 10 épocas), optimizador `auto`, `lr0` 0.01 y semilla 0. El YOLO11-L se entrenó con tamaño de imagen 1280, batch 12, 150 épocas planificadas y 104 ejecutadas (~12,1 h en NVIDIA A100), con mejor checkpoint en la época 104 mientras la mAP de validación aún subía ligeramente. El YOLOv8-N se entrenó con tamaño 640, batch 32, 100 épocas planificadas y 83 ejecutadas por early stopping con paciencia 20 (~1,6 h en A100), con mejor checkpoint en la época 63. El conjunto de datos fuente es `roboflow/rust-detection-38s6e`, con 10 clases: `Rust`, `car`, `copper corrosion`, `corroded-part`, `corrosion`, `iron rust`, `mild-corrosion`, `moderate-corrosion`, `rust` y `severe-corrosion`.

## Capacidades

- Segmentación de instancias a nivel de píxel de regiones corroídas u oxidadas en superficies metálicas.
- Detección de cajas delimitadoras asociadas a cada máscara.
- Clasificación en 10 clases del conjunto de datos fuente, con clases de severidad aproximada (`mild-corrosion`, `moderate-corrosion`, `severe-corrosion`).
- Cálculo del porcentaje de área corroída de una imagen a partir de las máscaras predichas.
- Inferencia en GPU para el modelo YOLO11-L y en CPU o dispositivos de borde para el modelo YOLOv8-N.
- Integración con el flujo de Ultralytics (`from ultralytics import YOLO`) y descarga directa desde Hugging Face mediante `huggingface_hub`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de texto o audio.

## Casos de uso

- Inspección visual de infraestructura metálica: el modelo genera máscaras de las zonas oxidadas en fotografías de puentes, tuberías o estructuras, y el porcentaje de área corroída calculado a partir de las máscaras sirve como indicador cuantitativo para priorizar revisiones.
- Mantenimiento predictivo en industria: integrando el modelo en un pipeline de captura de imágenes de equipos, se pueden registrar series temporales del porcentaje de corrosión por pieza y detectar incrementos que justifiquen una intervención.
- Control de calidad en fabricación: el modelo YOLOv8-N puede ejecutarse en dispositivos de borde junto a la línea de producción para descartar o marcar piezas con corrosión superficial usando umbrales de confianza ajustados.
- Procesamiento por lotes de inventarios fotográficos: el modelo YOLO11-L, con entrada de 1280 px, es adecuado para analizar grandes volúmenes de fotografías almacenadas y clasificar activos por severidad (`mild`, `moderate`, `severe`) en un informe.
- Asistencia a inspectores en campo: una aplicación que ejecute el modelo ligero en local puede resaltar visualmente las regiones oxidadas sobre la imagen capturada y mostrar el porcentaje afectado, sirviendo de apoyo a la inspección manual.
- Investigación y docencia en visión por computador: los dos checkpoints permiten comparar el efecto del tamaño del modelo y de la resolución de entrada sobre la mAP de segmentación en una tarea real de detección de corrosión.
- Monitorización de vehículos y equipos expuestos a la intemperie: la clase `car` del conjunto de datos permite aplicar el modelo a imágenes de vehículos para localizar corrosión en carrocería, siempre con revisión humana por la tasa de falsos positivos.

## Benchmarks y rendimiento

Evaluación sobre el split de validación del conjunto de datos de Roboflow (mejor checkpoint de cada entrenamiento), según la model card.

Máscara (segmentación):

| Modelo | mAP@0.5 | mAP@0.5:0.95 | Precision | Recall |
|---|---|---|---|---|
| YOLO11-L (1280) | 0.560 | 0.383 | 0.491 | 0.601 |
| YOLOv8-N (640) | 0.434 | 0.298 | 0.404 | 0.460 |

Caja (detección):

| Modelo | mAP@0.5 | mAP@0.5:0.95 | Precision | Recall |
|---|---|---|---|---|
| YOLO11-L (1280) | 0.576 | 0.432 | 0.480 | 0.635 |
| YOLOv8-N (640) | 0.440 | 0.348 | 0.391 | 0.466 |

El YOLO11-L obtiene aproximadamente un 29 % más de mAP@0.5 de máscara que el YOLOv8-N de referencia. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la información disponible, dado que se trata de un modelo de visión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card; el modelo YOLO11-L (~56 MB de pesos) con entrada de 1280 px está indicado para GPU, y el YOLOv8-N (~7 MB) puede ejecutarse en CPU y dispositivos de borde.
- GPU recomendadas: NVIDIA A100 para entrenamiento (usada en ambos entrenamientos); para inferencia del YOLO11-L se recomienda una GPU dedicada, sin modelo concreto especificado.
- Cabe en GPU de consumo: el YOLOv8-N está pensado para CPU y borde; el YOLO11-L no tiene una recomendación explícita de GPU de consumo en la información disponible.
- Opciones de despliegue: flujo de Ultralytics mediante `ultralytics` y `huggingface_hub`; existen aplicaciones de código y demostración en el repositorio de GitHub enlazado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tiempos de entrenamiento conocidos: ~12,1 h (YOLO11-L) y ~1,6 h (YOLOv8-N) en NVIDIA A100.

## Comparativa con modelos similares

Comparación interna entre los dos modelos del repositorio:

| Modelo | Base | Entrada | Tamaño | mAP@0.5 máscara | mAP@0.5:0.95 máscara | Licencia | Uso previsto |
|---|---|---|---|---|---|---|---|
| Basic_YOLO11_v1.pt | yolo11l-seg | 1280 px | ~56 MB | 0.560 | 0.383 | AGPL-3.0 | Máxima precisión, GPU |
| Lite_YOLO8_v1.pt | yolov8n-seg | 640 px | ~7 MB | 0.434 | 0.298 | AGPL-3.0 | Rápido, CPU y borde |

No se dispone en la información proporcionada de comparaciones con otros modelos externos de detección de corrosión.

## Limitaciones y advertencias

- Entrenado sobre un único conjunto de datos público con fotografías mayoritariamente diurnas y sobre el agua; no se ha probado en imágenes subacuáticas, nocturnas, térmicas ni de muy baja calidad.
- Los nombres de clase se solapan (`Rust`, `rust`, `iron rust`, `corrosion`), por lo que los resultados por clase son ruidosos; las máscaras de corrosión son más fiables que la etiqueta exacta de clase. Para la mayoría de usos, la model card sugiere tratar las clases 0 y 2-9 como "corrosión" y usar 6-9 cuando se necesite severidad.
- La precisión ronda 0,5, por lo que deben esperarse falsos positivos (pintura de color óxido, suciedad o sombras); es recomendable ajustar el umbral `conf` según el caso de uso.
- No es una herramienta de inspección certificada: no debe usarse como única base para decisiones de seguridad.
- Restricción de licencia: AGPL-3.0. El uso comercial sin abrir el código del proyecto requiere una licencia empresarial de Ultralytics; también debe comprobarse la licencia del conjunto de datos original en Roboflow.
- La model card no documenta sesgos demográficos ni de otro tipo; al ser un modelo de visión, el riesgo de alucinación se traduce en detecciones falsas más que en texto inventado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Decizez/yolov-corrosion-detection
- Código y demo: https://github.com/welovecorrosion/corrosion-segmentation
- Conjunto de datos: https://huggingface.co/datasets/roboflow/rust-detection-38s6e
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Licencia de Ultralytics: https://ultralytics.com/license
