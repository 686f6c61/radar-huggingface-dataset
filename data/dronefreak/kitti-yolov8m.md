# dronefreak/kitti-yolov8m

## Resumen

`dronefreak/kitti-yolov8m` es un ajuste fino (fine-tuning) del detector de objetos YOLOv8m de Ultralytics sobre el conjunto de datos KITTI, orientado a detección de objetos en escenas de conducción autónoma. El modelo lo publica el usuario `dronefreak` y se ha entrenado mediante el pipeline DetectionBench, un recetario reproducible que aplica la misma receta de entrenamiento y evaluación a distintas familias de detectores YOLO.

Se trata de una red convolucional de detección en una sola etapa con 25,9 millones de parámetros y 315,6 GFLOPs a 1280 px de resolución de entrada. Detecta ocho clases propias de KITTI: coche, ciclista, misceláneo, peatón, persona sentada, tranvía, camión y furgoneta. Su relevancia radica en que ofrece una línea base reproducible y comparable frente a otros detectores (YOLO11, YOLOv9, YOLO26) bajo la misma receta, lo que facilita la evaluación rápida de arquitecturas en el dominio de conducción autónoma y sistemas ADAS.

El modelo se distribuye en formato `best.pt` (checkpoint de PyTorch para Ultralytics) y también como safetensors en el repositorio. La licencia del modelo es AGPL-3.0, pero el conjunto de datos KITTI subyacente es CC BY-NC-SA 3.0, lo que impone restricciones no comerciales y de compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector convolucional de una etapa, familia Ultralytics YOLOv8) |
| Parametros totales | 25.894.072 (25,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch `best.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | AGPL-3.0 (modelo); datos KITTI: CC BY-NC-SA 3.0 |
| Formato de pesos | `best.pt` (PyTorch/Ultralytics) y safetensors |
| Resolucion de entrenamiento/evaluacion | 1280 px |
| FLOPs | 315,6 GFLOPs @ 1280 px |
| Dataset | KITTI (dronefreak/KITTI), 8 clases |
| Libreria | ultralytics |

## Arquitectura y entrenamiento

YOLOv8m es un detector de objetos de una etapa basado en una red troncal convolucional (backbone CSP) con un cuello de agregación de características tipo PAN-FPN y una cabeza de detección desacoplada (anchor-free). El modelo base es `Ultralytics/YOLOv8` y se ha ajustado sobre KITTI con el pipeline DetectionBench.

El entrenamiento se realizó durante 100 épocas con parada temprana en la época 41, paciencia de 20, tamaño de lote 4, resolución de entrada de 1280 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. La partición utilizada sigue el split estándar de la literatura KITTI (Chen et al. 2015, 3DOP): 3.712 imágenes de entrenamiento y 3.769 de validación. No se emplea el conjunto de test oficial porque KITTI nunca ha publicado etiquetas de ground truth para él. No se documenta el uso de RLHF/DPO (no aplica a un detector) ni técnicas de decodificación especulativa.

## Capacidades

- Detección de objetos en imágenes de escenas de calle en una sola etapa, con cajas delimitadoras y etiquetas de clase.
- Ocho clases KITTI: `Car`, `Cyclist`, `Misc`, `Pedestrian`, `Person_sitting`, `Tram`, `Truck` y `Van`.
- Inferencia sobre imágenes individuales y vídeo mediante la API de Ultralytics (`model.predict`).
- Integración con el ecosistema Ultralytics (entrenamiento, validación, exportación a otros formatos).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión multimodal, tool calling ni agentes; es exclusivamente un detector de objetos.
- No tiene capacidades multilingües (no procesa lenguaje).

## Casos de uso

- Detección de vehículos y peatones en sistemas ADAS: el modelo identifica coches, camiones, furgonetas y peatones en escenas de carretera a 1280 px, lo que permite alimentar módulos de alerta de colisión o de asistencia a la conducción en prototipos de investigación.
- Evaluación comparativa de detectores: al compartir receta con el resto del zoo de KITTI de DetectionBench, sirve como línea base para comparar arquitecturas YOLO (YOLO11, YOLOv9, YOLO26) bajo las mismas condiciones de entrenamiento y validación.
- Análisis de tráfico en vídeo: procesando secuencias de vídeo con la API de Ultralytics, se pueden contar y seguir vehículos y ciclistas en escenas de calle para estudios de movilidad.
- Investigación académica en detección en dominios de conducción: el modelo y su receta reproducible facilitan experimentos sobre desequilibrio de clases (por ejemplo, la clase `Person_sitting` con solo 222 instancias) y sobre el efecto de la relación de aspecto de KITTI (~3,3:1).
- Prototipado de pipelines de visión por computador: al cargarse con `YOLO(hf_hub_download(...))`, se integra rápidamente en notebooks y scripts de experimentación con pocas líneas de código.
- Generación de etiquetas preliminares (pre-anotación): las detecciones pueden usarse como punto de partida para anotar nuevas imágenes de escenas de calle, revisando manualmente las cajas predichas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validación a 1280 px, usando la validación de Ultralytics (confianza 0,001, IoU 0,7). Precisión y recall se miden en la confianza de mejor F1. Los resultados no están verificados de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 40,48 |
| mAP@50-95 (%) | 25,37 |
| Precision (%) | 50,81 |
| Recall (%) | 39,86 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 90,65 | 68,25 |
| Cyclist | 54,92 | 32,30 |
| Misc | 9,34 | 5,13 |
| Pedestrian | 64,68 | 30,68 |
| Person_sitting | 5,38 | 1,62 |
| Tram | 25,97 | 14,78 |
| Truck | 32,15 | 22,48 |
| Van | 40,72 | 27,71 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; con 25,9 M de parámetros en precisión FP32 el checkpoint ocupa aproximadamente 100 MB (tamaño del repo: 0,1 GB), por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPUs recomendadas: no se especifican en la información disponible. Por tamaño del modelo y resolución (1280 px), es apto para GPUs de consumo como RTX 3060/4060 en adelante; para entrenamiento o procesamiento de lotes grandes se recomendarían GPUs de mayor VRAM, aunque el autor no lo documenta.
- Cabe en GPU de consumo: sí, por el tamaño reducido del checkpoint (~0,1 GB) y los 25,9 M de parámetros.
- Opciones de despliegue: la librería `ultralytics` con PyTorch es la vía documentada; el modelo se carga con `YOLO(hf_hub_download("dronefreak/kitti-yolov8m", "best.pt"))`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a un detector de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

El propio autor publica un zoo de modelos KITTI entrenados con la misma receta DetectionBench sobre el mismo split de validación:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 |
| YOLO11s | 42,00 | 25,10 | 47,27 | 43,71 |
| YOLOv8s | 41,99 | 25,20 | 49,02 | 43,66 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 |
| YOLOv9t | 41,60 | 25,73 | 48,30 | 44,20 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 |
| **YOLOv8m (este modelo)** | **40,48** | **25,37** | **50,81** | **39,86** |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 |
| YOLO11x | 39,18 | 23,60 | 46,28 | 41,69 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 |

En mAP@50, este YOLOv8m se sitúa en la zona media-baja del zoo, por debajo de YOLO26x, YOLO26n, YOLO11s, YOLOv8s, YOLO26m, YOLO26s, YOLOv9t y YOLOv9s, y por encima de YOLOv8n, YOLO11x y YOLO11n. En mAP@50-95, los modelos YOLO26s (26,54) y YOLO26x (25,96) superan a este modelo (25,37). No se dispone de datos comparativos con detectores de otras familias (por ejemplo, Faster R-CNN o DETR) en la información proporcionada.

## Limitaciones y advertencias

- Licencia de los datos: KITTI es CC BY-NC-SA 3.0 (no comercial, compartir igual), y esta restricción se aplica a cualquier modelo entrenado con él, no solo a las imágenes originales. Aunque el código y los pesos se publican bajo AGPL-3.0, el uso comercial queda condicionado por la licencia del dataset.
- Sin etiquetas oficiales de test: KITTI no ha publicado ground truth para su conjunto de test; las métricas se calculan sobre el split de validación (3.769 imágenes), no sobre el test.
- Desequilibrio severo de clases: `Car` representa el 70,8 % de todas las cajas, mientras que `Person_sitting` solo tiene 222 instancias (0,5 %) en las 7.481 imágenes. Las métricas de clases minoritarias (por ejemplo, `Person_sitting` con mAP@50 de 5,38) se calculan sobre muy pocos ejemplos y deben interpretarse con cautela.
- Relación de aspecto inusual: los fotogramas de KITTI son de aproximadamente 1242x375 (~3,3:1), por lo que el reescalado cuadrado desperdicia resolución en relleno; la resolución de entrada de 1280 px compensa parcialmente esta pérdida.
- Conjunto de entrenamiento pequeño: solo 3.712 imágenes de entrenamiento para una tarea de detección en escenas reales, lo que explica que los valores absolutos de mAP sean inferiores a los de datasets con más datos.
- El vídeo de demostración no usa datos etiquetados de KITTI: emplea secuencias del benchmark de tracking (0000-0028.mp4) sin ground truth, por lo que las cajas mostradas son predicciones sin verificar.
- Riesgo de alucinación/falsos positivos: como todo detector, puede producir detecciones espurias o confundir clases, especialmente en las clases con pocos ejemplos; no se han documentado análisis de sesgos más allá del desequilibrio de clases.
- Resultados no verificados: las métricas del model-index tienen `verified: false`; proceden del autor y no de una evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolov8m
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper de KITTI (Geiger et al., 2012): https://doi.org/10.1109/CVPR.2012.6248074
- Vídeo de demostración: https://huggingface.co/dronefreak/kitti-yolov8m/resolve/main/assets/demo_banner.mp4
