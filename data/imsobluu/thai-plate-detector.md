# imsobluu/thai-plate-detector

## Resumen

Thai plate detector es un detector de matrículas tailandesas compuesto por dos modelos YOLOv8n exportados a ONNX, desarrollado por el usuario imsobluu. Su función es localizar las matrículas en fotografías de vehículos devolviendo rectángulos delimitadores y puntuaciones de confianza; la lectura de los caracteres requiere un paso OCR independiente que el modelo no incluye. Está pensado para ejecutarse en CPU mediante ONNX Runtime, sin necesidad de GPU.

El modelo se distribuye en cuatro exportaciones: INT8 y FP32 para dos resoluciones de entrada, 320 × 320 y 256 × 256 píxeles. La variante INT8 reduce el peso a unos 3,17 MiB frente a los 11,55 MiB de FP32 y rebaja la latencia media hasta 48,1 ms por imagen en el caso de 320 INT8 y 27,7 ms en el de 256 INT8, medidas sobre Linux ARM64 con un solo hilo de CPU. La resolución de 320 se presenta como opción por defecto por generar menos cajas espurias en el conjunto de validación.

El modelo deriva de Ultralytics YOLOv8n mediante ajuste fino sobre el conjunto CMU Thailand License Plates v1, con un entrenamiento deliberadamente ligero (141 imágenes de entrenamiento, 15 épocas). Su relevancia práctica está en el despliegue en entornos con recursos muy limitados, como dispositivos embebidos o servidores sin GPU, aunque el reducido tamaño del conjunto de evaluación limita la confianza en las métricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de objetos de una etapa), exportado a ONNX |
| Parametros totales | no disponible (deriva de YOLOv8n; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | INT8 (estática, calibrada con imágenes de entrenamiento) y FP32 |
| Idiomas soportados | tailandés (th), referido a matrículas tailandesas |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (cuatro ficheros: 320 INT8, 320 FP32, 256 INT8, 256 FP32) |

## Arquitectura y entrenamiento

La arquitectura es YOLOv8n, un detector de objetos de una sola etapa basado en una red troncal convolucional y una cabeza de detección anclada libre. El autor parte del checkpoint COCO oficial de Ultralytics y realiza ajuste fino independiente para cada resolución (320 y 256), de modo que cada tamaño arranca desde el mismo punto de partida pero entrena por separado. La salida tiene forma 1 × 5 × 2100 para 320 × 320 y 1 × 5 × 1344 para 256 × 256, es decir, cinco valores por caja (cuatro coordenadas más la puntuación de confianza) sobre las celdas de la rejilla.

El entrenamiento usa el conjunto CMU Thailand License Plates v1 en formato YOLOv8, con 141 imágenes de entrenamiento y 52 de validación, 15 épocas, optimizador AdamW, batch de 16 y semilla 17, sobre Ultralytics 8.4.165 y ONNX 1.23.2. Las etiquetas poligonales originales se convirtieron a rectángulos envolventes. La cuantización INT8 se calibra únicamente con fotografías de entrenamiento, lo que evita fuga de datos de validación. No se documenta uso de RLHF ni de técnicas de decodificación especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Detección de matrículas tailandesas en fotografías de vehículos, devolviendo coordenadas xyxy y puntuaciones de confianza.
- Salida en JSON desde la CLI local, sin subir la imagen a ningún servidor.
- Hasta tres detecciones por imagen en la herramienta de línea de comandos.
- Aplicación automática de rotación EXIF antes de la inferencia.
- Dos resoluciones de entrada seleccionables (320 y 256) con dos precisiones (INT8 y FP32).
- Ejecución en CPU con ONNX Runtime, sin requisito de GPU.
- No incluye OCR: la lectura de caracteres de la matrícula debe hacerse con un modelo aparte.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la detección de objetos.

## Casos de uso

- Control de acceso en aparcamientos: el modelo localiza la matrícula en la imagen capturada por la cámara de entrada y un OCR posterior extrae el número para contrastarlo con la lista de vehículos autorizados; la latencia de 48 ms en CPU permite procesar el flujo en tiempo casi real en un servidor modesto.
- Peaje y cobro automático en vías tailandesas: la detección de la placa como primer paso de una cadena de OCR permite registrar el vehículo sin intervención humana, con la ventaja de que el modelo corre en el propio dispositivo del carril.
- Gestión de flotas: procesamiento por lotes de fotografías de vehículos para inventariar matrículas y asociarlas a conductores o rutas, ejecutable en un portátil sin GPU gracias al peso de 3 MiB de la variante INT8.
- Vigilancia de accesos restringidos: detección de la presencia de una matrícula en escenas con vehículos para disparar alertas o registros, con revisión manual de las decisiones sensibles dado el bajo número de imágenes de prueba.
- Despliegue en dispositivos embebidos: el modelo de 256 INT8, con 27,7 ms de latencia media y unos 91 MiB de RSS máximo, cabe en hardware ARM de bajas prestaciones como cámaras inteligentes o gateways de borde.
- Prototipado rápido de pipelines de visión: servir como componente de detección en un sistema mayor de reconocimiento de matrículas, sustituible por un detector más grande si la precisión resulta insuficiente en producción.
- Investigación y docencia: ejemplo reproducible de ajuste fino de YOLOv8n, exportación ONNX y cuantización INT8 con calibración limitada al conjunto de entrenamiento.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre Linux ARM64, 0,5 vCPU, 512 MiB de RAM, sin swap y un hilo de ONNX Runtime 1.31.1. Cada exportación se ejecutó dos veces en contenedores independientes; la latencia agrega 118 muestras por exportación e incluye lectura del ZIP, decodificación JPEG, preprocesado, inferencia y filtrado. Umbral de puntuación 0,05, NMS 0,45 y emparejamiento uno a uno con IoU ≥ 0,50.

| Modelo | Latencia media | p95 | RSS máximo | Aciertos validación | Cajas extra validación | Aciertos test | Cajas extra test |
|---|---:|---:|---:|---:|---:|---:|---:|
| 320 INT8 | 48,1 ms | 102,9 ms | 94,7 MiB | 51/52 | 0 | 7/7 | 0 |
| 320 FP32 | 91,2 ms | 168,5 ms | 109,5 MiB | 50/52 | 0 | 7/7 | 0 |
| 256 INT8 | 27,7 ms | 68,2 ms | 91,1 MiB | 51/52 | 2 | 7/7 | 0 |
| 256 FP32 | 55,2 ms | 91,5 ms | 101,9 MiB | 51/52 | 2 | 7/7 | 0 |

No se publican métricas estándar de detección como mAP, precisión o recall sobre un conjunto amplio. El conjunto de prueba consta de solo siete fotografías, todas con matrícula presente, por lo que estas cifras no permiten estimar la tasa de falsos positivos en escenas vacías ni el rendimiento con matrículas lejanas, ocluidas o no tailandesas.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para CPU y no requiere GPU.
- Memoria RAM: en torno a 91-110 MiB de RSS máximo según variante, medido con 512 MiB de contenedor.
- GPU recomendadas: no necesarias. Cualquier GPU compatible con ONNX Runtime serviría para acelerar, pero el autor no publica cifras en GPU.
- Cabe en cualquier equipo consumer, incluidos dispositivos ARM de bajas prestaciones y contenedores de 512 MiB.
- Opciones de despliegue: ONNX Runtime (probado con la versión 1.31.1 en CPU), con la CLI incluida en el repositorio de GitHub; también puede integrarse en pipelines propios que carguen los ficheros ONNX.
- Latencia y throughput: 27,7-48,1 ms por imagen en INT8 y 55,2-91,2 ms en FP32 sobre el hardware de referencia; el throughput estimado ronda las 20-36 imágenes por segundo en INT8 con un solo hilo, aunque el autor no publica una cifra de throughput agregada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thai plate detector (este) | no disponible (YOLOv8n) | no aplica | 51/52 aciertos en validación, 7/7 en test; 27,7-91,2 ms en CPU | AGPL-3.0 | Hugging Face y GitHub |
| YOLOv8n original (Ultralytics) | 3,2 M aprox. | no aplica | mAP COCO publicado por Ultralytics; no específico de matrículas | AGPL-3.0 | GitHub y Hugging Face |
| Detectores de matrículas genéricos (p. ej. basados en YOLO o SSD) | variable | no aplica | no disponible | variable | variable |

La comparación con alternativas concretas no está disponible en la información proporcionada: el autor no incluye comparaciones con otros detectores de matrículas tailandesas ni con versiones mayores de YOLOv8.

## Limitaciones y advertencias

- El conjunto de evaluación es muy reducido: 52 imágenes de validación y solo 7 de prueba, todas con matrícula presente; no se puede estimar la tasa de falsos positivos en escenas sin matrícula.
- No se han evaluado matrículas lejanas, ocluidas, inusuales o no tailandesas; el rendimiento fuera de ese dominio es desconocido.
- Ambos modelos INT8 fallaron una matrícula de validación, en fotografías distintas, lo que sugiere fragilidad ante ciertas condiciones.
- El umbral de puntuación por defecto (0,05) es exploratorio y debe validarse con imágenes propias antes de usarlo en producción.
- No incluye OCR: sin un paso adicional no se obtiene el texto de la matrícula.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de detecciones espurias en escenas con patrones similares a matrículas.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial en servicios en red puede requerir liberar el código derivado; debe revisarse con atención, y además la licencia de Ultralytics añade sus propias condiciones.
- Las imágenes de vehículos y los números de matrícula deben tratarse como datos potencialmente sensibles; el autor recomienda revisión manual de las decisiones con consecuencias.
- Las diferencias de GPU y de versiones de librerías pueden alterar las salidas respecto a las mediciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imsobluu/thai-plate-detector
- Repositorio GitHub: https://github.com/imsobluu/thai-plate-detector
- Checkpoint base YOLOv8n: https://github.com/ultralytics/assets/releases/download/v8.3.0/yolov8n.pt
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Licencia Ultralytics: https://www.ultralytics.com/license
- Conjunto de datos CMU Thailand License Plates v1: https://universe.roboflow.com/cmu-tbqef/thailand-license-plates-uzyyl
- Licencia CC BY 4.0 del conjunto de datos: https://creativecommons.org/licenses/by/4.0/
- Licencia AGPL v3: https://huggingface.co/imsobluu/thai-plate-detector/blob/main/LICENSE
