# jmguthrie/tx_tower_detection_weights

## Resumen

`jmguthrie/tx_tower_detection_weights` es un paquete de siete detectores de objetos especializados en localizar torres de transmisión eléctrica en ortoimágenes aéreas del programa NAIP del USDA (resolución de 0,6 m de distancia de muestreo en el terreno). Lo publica el usuario de Hugging Face `jmguthrie` como artefacto complementario del conjunto de datos `jmguthrie/tx_tower`, compuesto por 1.742 instancias anotadas de torre repartidas en 5.044 parches extraídos de 85 corredores de transmisión en 11 estados de EE. UU.

El repositorio agrupa cuatro variantes de la familia YOLO (v8m, v9m, v10m y v11m), además de Faster R-CNN, RetinaNet y DETR, todas inicializadas desde pesos preentrenados en COCO y ajustadas durante 75 épocas. El objetivo es doble: por un lado, ofrecer un detector operativo para inventariar infraestructura eléctrica a partir de imágenes públicas; por otro, servir de referencia comparativa entre arquitecturas bajo un protocolo de evaluación común a nivel de corredor.

Su relevancia radica en que la evaluación se publica con dos criterios de emparejamiento (distancia de centroide de 15 m e IoU 0,5) y con intervalos bootstrap sobre 1.000 remuestreos, lo que permite separar el rendimiento en detección del rendimiento en localización. El tamaño del repositorio es de 2,4 GB y la licencia de los pesos es CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de siete detectores: YOLOv8m, YOLOv9m, YOLOv10m, YOLOv11m, Faster R-CNN, RetinaNet y DETR (todos con backbone preentrenado en COCO) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión por computador; entrada en parches de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Safetensors (etiqueta del repositorio); ficheros `.pt` para las variantes Ultralytics, directorio `naip_detr_best/` para DETR y `state_dict` de torchvision para Faster R-CNN y RetinaNet |

## Arquitectura y entrenamiento

El paquete reúne siete arquitecturas de detección de objetos de una sola etapa y dos etapas. Las cuatro variantes YOLO (v8m, v9m, v10m, v11m) son detectores densos de talla "medium"; Faster R-CNN y RetinaNet son detectores de dos etapas y una etapa respectivamente, ambos con implementación en torchvision; DETR es un transformer de detección con emparejamiento bipartito, cargado mediante `DetrForObjectDetection` con el procesador de `facebook/detr-resnet-50`. Todas parten de pesos preentrenados en COCO y se ajustan con `num_classes=2` (torre / fondo).

El entrenamiento se realizó durante 75 épocas sin parada temprana, con Python 3.11, PyTorch 2.x y CUDA 12.1. El conjunto de datos `jmguthrie/tx_tower` contiene 1.742 instancias de torre en 5.044 parches, procedentes de 85 corredores en 11 estados, con imágenes NAIP de cuatro vintages (2018, 2021, 2022 y 2023). La partición train/validación/test se hace por corredor, no por operador ni por región: cada split contiene los seis operadores de red y los once estados. La evaluación se realiza sobre 32 corredores reservados (29 con torres, 854 instancias) con bootstrap de 1.000 iteraciones a nivel de corredor.

## Capacidades

- Detección de objetos en imágenes aéreas de alta resolución (0,6 m GSD) con salida de cajas delimitadoras y puntuaciones de confianza.
- Localización de estructuras de transmisión de gran tamaño: torres de celosía (*lattice*) y estructuras en H.
- Siete implementaciones intercambiables que permiten elegir entre coste de inferencia y precisión de localización.
- Evaluación reproducible con dos métricas de emparejamiento: distancia de centroide de 15 m e IoU 0,5.
- Integración con Ultralytics (`YOLO(path)`), con `transformers` (DETR) y con torchvision (`load_state_dict`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Inventario de infraestructura eléctrica: procesar ortofotografías NAIP de un corredor completo y contar torres a partir de las detecciones, usando YOLOv8m como modelo por defecto (85,5 % AP a 15 m de centroide).
- Control de cambios en el corredor: comparar detecciones entre vintages NAIP (2018 frente a 2023) para identificar altas y bajas de estructuras, aprovechando que el modelo está entrenado con imágenes de cuatro años distintos.
- Priorización de inspección de campo: ordenar los corredores por densidad de torres detectadas para asignar recursos de inspección visual o con dron.
- Análisis de exposición a riesgos naturales: cruzar las detecciones con capas de incendio, inundación o vegetación para estimar qué estructuras están en zonas de riesgo.
- Estimación de ocupación de servidumbre: combinar las cajas detectadas con geometría de líneas (por ejemplo, HIFLD) para medir la distancia de las torres a la traza y detectar desviaciones.
- Investigación comparativa de arquitecturas: utilizar los siete pesos como banco de pruebas reproducible para estudiar la diferencia entre detección y localización en imágenes aéreas.
- Procesamiento por lotes en pipelines de teledetección: integrar el detector en flujos que ingieren teselas NAIP y generan capas vectoriales de estructuras.

## Benchmarks y rendimiento

Evaluación a nivel de corredor con bootstrap de 1.000 iteraciones sobre 32 corredores reservados (29 con torres, 854 instancias):

| Modelo | Fichero | AP, centroide 15 m | AP, IoU 0,5 |
|---|---|---|---|
| YOLOv8m | `naip_yolov8m_best.pt` | 85,5 % | 64,6 % |
| YOLOv11m | `naip_yolo11m_best.pt` | 84,4 % | 62,7 % |
| YOLOv9m | `naip_yolov9m_best.pt` | 82,8 % | 59,9 % |
| YOLOv10m | `naip_yolov10m_best.pt` | 78,4 % | 58,5 % |
| Faster R-CNN | `naip_faster_rcnn_best.pt` | 78,3 % | 31,5 % |
| RetinaNet | `naip_retinanet_best.pt` | 72,9 % | 39,2 % |
| DETR | `naip_detr_best/` | 71,2 % | 43,2 % |

La horquilla entre las siete arquitecturas es de 14,3 puntos porcentuales según centroide y de 33,2 puntos según IoU, lo que indica que las diferencias se concentran en la localización más que en la detección. Los cuatro modelos YOLO no se separan estadísticamente entre sí a este tamaño de muestra (sus intervalos bootstrap se solapan), por lo que la elección entre ellos puede hacerse por coste de inferencia. YOLOv8m es el valor por defecto recomendado.

Resultados por cobertura del terreno (YOLOv8m, AP a 15 m de centroide): 0,647 en matorral frente a 0,933 en bosque. En corredores con líneas de menos de 345 kV la detección cae entre 10 y 25 puntos porcentuales respecto a líneas de 345 kV o más, según la arquitectura.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación proporcionada. Como referencia de orden de magnitud, los detectores de talla "medium" de la familia YOLO suelen requerir entre 1 y 2 GB en FP16 para lotes pequeños, pero el dato no está publicado por el autor.
- GPU recomendadas: no disponible. El entrenamiento se realizó con PyTorch 2.x y CUDA 12.1, sin especificar el modelo de GPU.
- Encaje en GPU de consumo: no confirmado por el autor; por el tamaño típico de estos detectores es esperable que quepan en tarjetas de consumo con al menos 4-6 GB de VRAM, pero no hay medición publicada.
- Opciones de despliegue: Ultralytics (para las cuatro variantes YOLO), `transformers` con `DetrForObjectDetection` (para DETR) y torchvision con `load_state_dict` (para Faster R-CNN y RetinaNet). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento en esta tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8m (este paquete) | No disponible | Parches NAIP 0,6 m | 85,5 % AP centroide / 64,6 % AP IoU 0,5 | CC BY 4.0 | Hugging Face |
| YOLOv11m (este paquete) | No disponible | Parches NAIP 0,6 m | 84,4 % / 62,7 % | CC BY 4.0 | Hugging Face |
| Faster R-CNN (este paquete) | No disponible | Parches NAIP 0,6 m | 78,3 % / 31,5 % | CC BY 4.0 | Hugging Face |
| DETR (este paquete) | No disponible | Parches NAIP 0,6 m | 71,2 % / 43,2 % | CC BY 4.0 | Hugging Face |

No se dispone de datos de modelos externos comparables en la información proporcionada; la comparativa se limita a las siete variantes del propio paquete.

## Limitaciones y advertencias

- Alcance estructural: los modelos detectan torres de celosía y estructuras en H de gran tamaño; no están entrenados para postes de distribución de madera, cuyo perfil está en el límite o por debajo de la resolución de 0,6 m.
- Terreno: el rendimiento en matorral es el más bajo de todas las coberturas (0,647 de AP por centroide para YOLOv8m, frente a 0,933 en bosque). En corredores desérticos no hay calle de servidumbre despejada, por lo que falta el contexto que ayuda en otros entornos y la detección depende solo de la estructura y su sombra.
- Tensión de la línea: en corredores con líneas de menos de 345 kV las torres se detectan entre 10 y 25 puntos porcentuales menos que en líneas de 345 kV o más, probablemente por el menor tamaño de las estructuras.
- Generalización: la partición es por corredor, no por operador ni por región; cada split contiene los seis operadores y los once estados. Las puntuaciones deben leerse como generalización a corredores no vistos y como cota superior para transferencia a una región nueva.
- Vintage de las imágenes: el entrenamiento abarca cuatro vintages NAIP (2018, 2021, 2022 y 2023), en gran medida colineales con el estado, lo que puede confundir efectos de año con efectos geográficos.
- No es un banco de descubrimiento: los corredores se muestrearon a partir de la geometría de líneas de HIFLD, por lo que los modelos nunca se han evaluado en su capacidad de encontrar torres ausentes de los registros existentes.
- Licencia: los pesos se publican bajo CC BY 4.0, que permite uso comercial con atribución; las imágenes de origen son del USDA NAIP y son de dominio público.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos en estructuras con silueta similar (torres de telecomunicaciones, grúas, depósitos elevados), no cuantificado en la documentación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmguthrie/tx_tower_detection_weights
- Conjunto de datos: https://huggingface.co/datasets/jmguthrie/tx_tower
- Repositorio de código y scripts de evaluación: https://github.com/justing0909/naip-tower-detection
- Procesador DETR de referencia: https://huggingface.co/facebook/detr-resnet-50
- Cita: Groccia, D., Guthrie, J., Oughton, E., and Tiwari, A. *Deep Learning Detection of Electrical Transmission Towers from Aerial Imagery: A Dataset Contribution and Multi-Architecture Benchmark* (preprint pendiente de publicación; arXiv no disponible).
