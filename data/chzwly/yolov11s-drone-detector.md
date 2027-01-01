# chzwly/yolov11s-drone-detector

## Resumen

YOLOv11s Drone Detector es un modelo de deteccion de objetos de una sola clase (`drone`) obtenido mediante ajuste fino de Ultralytics YOLO11s sobre el conjunto `pathikg/drone-detection-dataset` (unas 54 000 imagenes RGB procedentes de YouTube). Lo publica el usuario de Hugging Face `chzwly` bajo licencia Apache 2.0 y la libreria `ultralytics`, lo que permite cargarlo directamente con la API de Ultralytics sin conversiones adicionales.

El modelo resuelve la deteccion de drones en video RGB de camaras convencionales, un caso de uso relevante para vigilancia, seguridad perimetral y sistemas anti-UAV. Su interes practico radica en el tamano reducido (19 MB, ~9,4 M de parametros en la variante `s` de YOLO11) y en que se valida sobre un split de test externo, el conjunto Anti-UAV-RGBT de 91 secuencias de video, obteniendo AP@0.5 de 0,741 y F1 de 0,836 con IoU 0,5.

La ficha se basa exclusivamente en la informacion de la model card publicada; no se dispone de datos adicionales sobre cuantizacion, idiomas ni despliegue en servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics, red convolucional de deteccion de un solo estadio) |
| Parametros totales | ~9,4 M (variante `s` de YOLO11; cifra inferida del modelo base y no publicada explicitamente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen fija de 640 px) |
| Tipos de cuantizacion | no disponible en la model card (los pesos son compatibles con la exportacion de Ultralytics a FP16, INT8 y ONNX, pero no se documentan en la ficha del autor) |
| Idiomas soportados | no disponible (no aplica: modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos Ultralytics (`.pt`, 19 MB) |

## Arquitectura y entrenamiento

Se trata de un detector convolucional YOLO11 en su variante `s` (small), con una unica clase de salida (`drone`). El ajuste fino parte de `yolo11s.pt` de Ultralytics y se entrena con imagenes de 640 px, batch 192 repartido en DDP sobre tres GPUs (3x NVIDIA RTX 3090, una de ellas Ti), 25 epocas efectivas (early stopping sobre un maximo de 30), optimizador AdamW con learning rate 4e-4 y scheduler coseno. Las tecnicas de aumento incluyen mosaic, flip y cierre de mosaic (close-mosaic) a partir de la epoca 20.

El conjunto de entrenamiento es el `pathikg/drone-detection-dataset`, con aproximadamente 54 000 imagenes RGB extraidas de YouTube. La validacion se realiza sobre el split de test retenido de Anti-UAV-RGBT (91 secuencias de video), lo que aporta una evaluacion externa al conjunto de entrenamiento. No se documenta uso de RLHF/DPO (no aplica en deteccion) ni detalles adicionales del pipeline como resolucion de las fuentes originales, balance de clases o filtrado de anotaciones.

## Capacidades

- Deteccion de objetos de una unica clase: `drone`, sobre fotogramas RGB.
- Salida de cajas delimitadoras con puntuacion de confianza; metricas reportadas sobre el split de test: Precision 0,929, Recall 0,759, F1 0,836, AP@0.5 0,741 y Mean IoU sobre verdaderos positivos de 0,998.
- Integracion con seguimiento multiobjeto mediante `model.track(..., tracker="bytetrack.yaml")` de Ultralytics, lo que permite obtener trayectorias de video (tambien compatible con BoT-SORT segun caveats de la model card).
- Inferencia por lotes, en imagen fija o en video, con la API de Ultralytics (`.predict`, `.track`).
- No soporta tool calling, razonamiento multi-paso, generacion de texto, vision general ni capacidades multilingues.

## Casos de uso

- Vigilancia de espacios protegidos o perimetros criticos: procesar flujos de camaras RGB fijas con detecciones por fotograma y tracker ByteTrack para anteponer alarmas cuando un dron entra en zona restringida, aprovechando la Precision reportada (0,929) para limitar falsas alarmas.
- Sistemas anti-UAV en aeropuertos o eventos multitudinarios: combinar el detector con un tracker para estimar trayectorias ascendentes y alimentar un modulo de decision de amenaza; el modelo esta validado precisamente sobre Anti-UAV-RGBT.
- Analisis forense de video grabado: localizar y contar drones en horas de metraje RGB sin necesidad de GPU de centro de datos, dado el tamano de 19 MB del modelo.
- Integracion en pipelines de videovigilancia embebida: el modelo `s` de YOLO11 es lo bastante ligero para ejecutarse en NVIDIA Jetson o GPUs de gama media, permitiendo deteccion en el borde del sistema.
- Monitorizacion de actividades agricolas, topografia o entregas con UAV: deteccion de drones propios o ajenos en el espacio aereo de operacion para separacion de trafico operacional.
- Generacion de conjuntos de datos para video: usar las detecciones como preetiquetado automatico e iterar anotaciones humanas, reduciendo el coste de construir nuevos datasets especificos de drones.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de test retenido de Anti-UAV-RGBT (91 secuencias de video), con IoU = 0,5:

| Metrica | Valor |
|---|---|
| Precision | 0,929 |
| Recall | 0,759 |
| F1 | 0,836 |
| Mean IoU en verdaderos positivos | 0,998 |
| AP@0.5 | 0,741 |

El autor afirma que supera a los demas modelos publicos de una sola clase para drones encontrados en Hugging Face en mAP@50 y mAP@50-95 y que pesa menos (19 MB). No se publican cifras concretas de mAP@50-95 ni la lista de modelos comparados, por lo que esas afirmaciones no pueden verificarse con los datos disponibles. No hay resultados de MMLU, HumanEval o GSM8K por no aplicar a un modelo de deteccion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en precision FP16 para batch 1 a 640 px; el modelo pesa 19 MB y sus activaciones son la mayor parte del consumo.
- GPUs recomendadas: suficiente cualquier GPU con >= 2 GB de VRAM; RTX 3050, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. La VRAM sobrante determina el batch.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer reciente (incluso integradas con RoCM/CUDA) y en CPU para inferencia de video a baja tasa.
- Opciones de despliegue: la libreria `ultralytics` (entrada documentada: `YOLO("sapoepsilon/yolov11s-drone-detector")`), y a partir de ahi exportacion a ONNX, TensorRT, OpenVINO, TFLite o CoreML que ofrece Ultralytics. No se documenta soporte especifico para vLLM, TGI, llama.cpp u Ollama (no aplican a un detector convolucional).
- Latencia y throughput: no publicados en la model card. No se han medido cifras de FPS en la informacion disponible.

Nota: el identificador del repositorio en la model card (`sapoepsilon/yolov11s-drone-detector`) no coincide con el ID publico de Hugging Face (`chzwly/yolov11s-drone-detector`); conviene usar el segundo en la carga.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clase | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chzwly/yolov11s-drone-detector | YOLO11s | `drone` | ~9,4 M (19 MB) | Apache 2.0 | Hugging Face |
| Otros detectores de drones de una clase en Hugging Face | YOLO de distintas variantes | `drone` | no disponible | no disponible | Hugging Face |
| Ultralytics YOLO11s base (`yolo11s.pt`) | YOLO11s | 80 clases COCO | ~9,4 M | AGPL-3.0 / Ultralytics | Ultralytics |

No se dispone de datos publicos concretos de los modelos comparables citados en la model card; el autor los menciona sin identificar. Los detectores mencionados se usan solo como referencia de categoria.

## Limitaciones y advertencias

- El modelo detecta una unica clase (`drone`) y no distingue subtipos (multirotor, ala fija, tamano, fabricante).
- Entrenado con imagenes RGB de YouTube: el recall cae en escenarios de vigilancia de largo alcance; en Anti-UAV-RGBT el recall es de aproximadamente 0,76 sobre drones pequenos o lejanos.
- Posible sesgo de dominio: camaras, resoluciones, condiciones de luz y fondos presentes en YouTube no cubren necesariamente el entorno de produccion, especialmente imagenes infrarrojas (el modelo es solo RGB).
- Riesgo de falsos positivos ante objetos con silueta de dron (pajaros, cometas, aeronaves pequenas); se recomienda combinarlo con un tracker y reglas de persistencia temporal.
- La deteccion no aporta trayectoria por si sola: hay que emparejar el modelo con ByteTrack o BoT-SORT para obtener seguimiento.
- Licencia Apache 2.0 permite uso comercial sin restriccion adicional, pero debe verificarse que los datos de origen en YouTube del dataset de entrenamiento cumplan la normativa aplicable al caso de uso.
- El autor no publica informacion de cuantizacion ni resultados de latencia, lo que obliga a medir estos extremos en el entorno de despliegue previo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chzwly/yolov11s-drone-detector
- Dataset de entrenamiento: https://huggingface.co/datasets/pathikg/drone-detection-dataset
- Referencia Anti-UAV-RGBT: no disponible en la model card (conjunto de video citeado para evaluacion)
- Ultralytics (libreria y documentacion): no disponible como URL en la model card
- Repositorio auxiliar citado en la model card: sapoepsilon/yolov11s-drone-detector (identificador mencionado, URL no facilitada)
