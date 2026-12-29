# dronefreak/brackish-yolov8s

## Resumen

`dronefreak/brackish-yolov8s` es un detector de objetos YOLOv8s afinado por el usuario dronefreak sobre el conjunto de datos Brackish Underwater, un corpus de imágenes submarinas capturadas en agua salobre. El modelo parte de `Ultralytics/YOLOv8` y se ha entrenado con la receta y el marco de evaluación de DetectionBench para detectar seis clases de fauna marina: `crab`, `fish`, `jellyfish`, `shrimp`, `small_fish` y `starfish`. Con 11,16 millones de parámetros, 28,6 GFLOPs a 640 px y una latencia de red de 0,79 ms en TensorRT bf16 sobre una RTX 4070 SUPER, está pensado para inferencia de alta frecuencia en vídeo submarino.

El interés principal reside en su rendimiento sobre el split de test declarado por el autor: 99,3 % de mAP@50, 85,65 % de mAP@50-95, 99,36 % de precisión y 98,53 % de recall. Además, forma parte de un zoo de modelos (YOLOv8, YOLO11, YOLO26 en distintos tamaños) evaluados bajo la misma receta, lo que facilita comparaciones internas. Su relevancia actual es doble: por un lado, demuestra la viabilidad de detectores ligeros para monitorización marina automatizada; por otro, ilustra los riesgos de generalización cuando todo el entrenamiento procede de una única cámara fija a 9 metros de profundidad en el Limfjords (Dinamarca).

La licencia AGPL-3.0 del modelo y la licencia CC BY-SA 4.0 del conjunto de datos condicionan su uso comercial y obligan a compartir derivados, un aspecto crítico antes de integrarlo en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (detector CNN de una etapa, familia Ultralytics) |
| Parametros totales | 11.157.954 (11,2 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión por computador; entrada de imagen a 640 px) |
| Tipos de cuantizacion | No disponibles en la informacion proporcionada; el autor reporta TensorRT bf16 para latencia |
| Idiomas soportados | No disponible (tarea de deteccion de objetos, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (modelo); CC BY-SA 4.0 (dataset Brackish) |
| Formato de pesos | PyTorch (`best.pt`) y safetensors (tag declarado en el Hub) |

## Arquitectura y entrenamiento

El modelo es un YOLOv8s, la variante "small" de la familia YOLOv8 de Ultralytics: un detector de una etapa con backbone CSPDarknet, neck PAN-FPN y cabecera desacoplada de clasificación y regresión sin anclas. El modelo parte de los pesos preentrenados de `Ultralytics/YOLOv8` y se ha afinado sobre el dataset Brackish Underwater convertido a formato YOLO mediante una exportación de terceros de Roboflow, que además redimensionó las imágenes a 1920x1080.

El entrenamiento declarado en la model card emplea 500 épocas con paciencia de 100, lote de 32, resolución de 640 px con selección automática, tasa de aprendizaje de 0,001 y semilla 0. No se mencionan fases de refuerzo como RLHF o DPO, ni decodificación especulativa u otras innovaciones de inferencia; el único detalle de eficiencia reportado es la medición con TensorRT en bf16. El dataset se entrenó con la receta y el script de evaluación de DetectionBench, que el autor usa para todo su zoo de modelos.

## Capacidades

- Detección de objetos en imágenes submarinas en seis clases: `crab`, `fish`, `jellyfish`, `shrimp`, `small_fish` y `starfish`.
- Salida de cajas delimitadoras con puntuaciones de confianza; el umbral recomendado en el ejemplo de arranque rápido es `conf=0.25`.
- Inferencia a 640 px con precisión declarada de 99,3 % mAP@50 y 85,65 % mAP@50-95 en el split de test.
- Alto rendimiento de throughput: 0,79 ms por imagen (≈1260 FPS) en TensorRT bf16, lote 1, RTX 4070 SUPER, sin NMS incluido.
- Integración directa con la librería Ultralytics (`YOLO(...)` y `predict`), que permite usar el modelo como cualquier otro checkpoint de la familia.
- Capacidad de procesamiento de frames con alto porcentaje de fondo vacío: según el autor, cerca del 15 % de las imágenes del dataset no contienen objetos anotados.
- No dispone de soporte de tool calling, razonamiento multi-paso, generación de texto, visión-lenguaje ni ninguna otra capacidad fuera de la detección de objetos.

## Casos de uso

- Monitorización de fauna en acuicultura: el modelo puede procesar continuamente vídeo de cámaras subacuáticas para contar peces, cangrejos y camarones en jaulas o tanques. La combinación de 28,6 GFLOPs y latencias inferiores a 1 ms en GPU de gama media permite analizar varios flujos en tiempo real por nodo.
- Seguimiento de biodiversidad en estuarios y aguas salobres: aunque entrenado en una única localización, sirve como base para experimentos de adaptación a otros entornos; su rendimiento de 99,3 % mAP@50 permite obtener conteos fiables en escenarios visualmente similares al original.
- Control de especies invasoras o poblaciones de medusas: la clase `jellyfish` (98,77 % mAP@50) permite detectar proliferaciones y emitir alertas tempranas cuando la densidad supera un umbral.
- Encuestas ecológicas con drones o ROV: el modelo puede embeberse en pipelines de análisis de grabaciones submarinas que, de otro modo, requerirían revisión manual; su exportación a TensorRT o formatos Ultralytics facilita el despliegue en dispositivos de borde.
- Investigación pesquera y seguimiento de juveniles: la clase `small_fish`, que representa aproximadamente el 30,4 % de las cajas anotadas, permite cuantificar alevines y peces de pequeño tamaño en muestreos de campo.
- Detección de estrellas de mar para estudios de impacto en fondos marinos: la clase `starfish` es la que mejor mAP@50-95 obtiene (99,29 %), lo que la hace especialmente fiable en entornos con fondos similares al Limfjords.
- Automatización de anotaciones para nuevos datasets: el modelo puede usarse como preetiquetador en flujos de trabajo con Roboflow o CVAT, reduciendo el coste de anotación manual en proyectos de visión submarina.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false`) en el split de test, ultralytics `val`, conf 0,001, IoU 0,7, a 640 px:

| Metrica | Valor |
|---|---|
| mAP@50 | 99,3 % |
| mAP@50-95 | 85,65 % |
| Precision (mejor F1) | 99,36 % |
| Recall (mejor F1) | 98,53 % |

Comparativa dentro del zoo Brackish Underwater del autor (misma receta y split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| **YOLOv8s (este)** | **99,3** | **85,65** | **99,36** | **98,53** | **0,79** |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 | 1,93 |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 | 0,86 |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 | 0,53 |
| YOLO11x | 98,89 | 86,3 | 98,84 | 98,25 | 4,32 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 | 0,47 |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 | 1,73 |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 | 0,44 |

Resultados por clase en el split de test:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,5 | 93,93 |
| fish | 99,48 | 89,69 |
| jellyfish | 98,77 | 74,97 |
| shrimp | 99,5 | 79,72 |
| small_fish | 99,08 | 76,31 |
| starfish | 99,5 | 99,29 |

## Requisitos de hardware

- VRAM estimada: no se han publicado mediciones de consumo de VRAM en la información disponible. Con 11,16 M de parámetros, el checkpoint en fp16 ocupa alrededor de 22 MB de pesos, por lo que la huella de memoria viene dominada por las activaciones a 640 px.
- GPU recomendadas: el autor reporta latencias con una RTX 4070 SUPER en TensorRT bf16. Por el tamaño del modelo, cabe en GPUs de consumo como RTX 4060, RTX 4070, RTX 4080, RTX 4090 y equivalentes; también en A100, H100, L4, T4 y Jetson, aunque no hay cifras verificadas para estas plataformas.
- Cabe en GPU de consumo: sí, con margen amplio dado el tamaño de 11,2 M de parámetros; incluso una GPU de gama media-baja es suficiente para inferencia a 640 px.
- Opciones de despliegue: Ultralytics (`pip install ultralytics`), exportación a TensorRT (bf16 como en las mediciones del autor), ONNX y otros formatos que soporte Ultralytics; no se declara compatibilidad con llama.cpp ni Ollama, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: 0,79 ms por imagen (≈1260 FPS) en TensorRT bf16, lote 1, RTX 4070 SUPER, red neuronal sin NMS a 640 px. La precisión se midió en PyTorch, no sobre el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| **YOLOv8s (este)** | 11,16 M | 99,3 | 85,65 | 0,79 | AGPL-3.0 | Hugging Face (`dronefreak/brackish-yolov8s`) |
| YOLOv8m | No disponible | 99,19 | 86,04 | 1,93 | AGPL-3.0 | Zoo del mismo autor / Ultralytics |
| YOLO11x | No disponible | 98,89 | 86,3 | 4,32 | AGPL-3.0 | Zoo del mismo autor / Ultralytics |
| YOLO26s | No disponible | 99,1 | 85,77 | 0,86 | No disponible | Zoo del mismo autor |

No se han encontrado en la información proporcionada otros detectores especializados en fauna submarina comparables fuera del zoo Brackish del autor.

## Limitaciones y advertencias

- Sesgos y distribución: el dataset presenta desequilibrio severo de clases; `crab` (34,6 %) y `small_fish` (30,4 %) dominan las anotaciones, mientras `shrimp` (1,46 %) y `jellyfish` (1,82 %) son clases raras, por lo que las métricas de estas últimas se calculan sobre muy pocos ejemplos.
- Generalización limitada: todo el material procede de una única cámara fija a 9 metros de profundidad en el puente del Limfjords (Dinamarca). No se ha probado la transferencia a otras cámaras, ubicaciones ni otros tipos de agua (dulce o marina).
- Aproximadamente el 15 % de las imágenes no contienen objetos anotados por diseño (escenas de fondo vacío), lo que afecta a interpretar la precisión sin ajustar el umbral.
- Riesgo de falsos positivos fuera de dominio: al no haberse validado en otros entornos, las puntuaciones de confianza pueden degradarse fuertemente en aguas más turbias, con iluminación distinta u otros ángulos de cámara.
- Procedencia indirecta de los datos: el dataset se convirtió a formato YOLO mediante una exportación de terceros de Roboflow, no directamente del release de vídeo anotado original, e imágenes redimensionadas a 1920x1080.
- Licencia restrictiva: AGPL-3.0 obliga a liberar derivados y afecta al uso comercial copyleft; el dataset subyacente está bajo CC BY-SA 4.0, que exige atribución y compartir con la misma licencia.
- Métricas declaradas como `verified: false` en el model-index, lo que significa que no han sido verificadas por el Hub.
- Sin información de cuantizaciones soportadas ni de VRAM; cualquier planificación de despliegue en hardware concreto debe medirse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolov8s
- Dataset Brackish Underwater: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics (YOLOv8): https://github.com/ultralytics/ultralytics
- Paper del dataset Brackish (CVPR Workshops 2019): https://openaccess.thecvf.com/content_CVPRW_2019/html/Underwater/Pedersen_Detection_of_Marine_Animals_in_a_New_Underwater_Dataset_with_Varying_CVPRW_2019_paper.html
