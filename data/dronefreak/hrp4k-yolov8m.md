# dronefreak/hrp4k-yolov8m

## Resumen

hrp4k-yolov8m es un detector de objetos YOLOv8m afinado por el usuario dronefreak sobre el conjunto de datos HRP4K, un corpus de imagenes de carretera en perspectiva de alta resolucion (3840x2160) dedicado a la deteccion de baches. El modelo parte de los pesos preentrenados de Ultralytics YOLOv8 y se entrena con el pipeline DetectionBench para una unica clase (`pothole`), con 25,9 millones de parametros.

El problema que aborda es la inspeccion automatizada de firmes: los baches en imagenes 4K ocupan una fraccion minima del area (la mediana ronda los 61 px de ancho, un 0,05 % de la imagen), lo que exige entrenar y evaluar a resoluciones muy superiores a las habituales en deteccion generica. El autor reporta 47,26 de mAP@50 y 26,77 de mAP@50-95 sobre el split de test a 1536 px.

Es relevante porque forma parte de un zoo de modelos (YOLOv8n/s/m, YOLO26s/m y RF-DETR Nano/Small/Medium) entrenados con la misma receta y evaluados de forma homogenea, lo que permite comparar familias de detectores en un caso de uso industrial concreto (infraestructura viaria) con cifras directamente comparables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector de una etapa basado en CNN, Ultralytics) |
| Parametros totales | 25.890.019 (25,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; resolucion de entrada 1536 px en entrenamiento/evaluacion) |
| Tipos de cuantizacion | No disponible en la informacion; se reporta ejecucion en TensorRT bf16 |
| Idiomas soportados | No disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (metadatos del Hub), `best.pt` (PyTorch) y ejecucion via TensorRT |

## Arquitectura y entrenamiento

YOLOv8m es un detector de una etapa de la familia Ultralytics: backbone convolucional con modulos C2f y cuello PAN-FPN, seguido de cabezas de deteccion desacopladas (anchor-free). El modelo se afinó sobre los pesos preentrenados de Ultralytics/YOLOv8 con el pipeline DetectionBench, que unifica receta y evaluacion para todo el zoo de HRP4K. La configuracion de entrenamiento indicada por el autor es de 150 epocas con parada temprana en la epoca 87 (paciencia 30), `auto batch`, resolucion de 1536 px, optimizador AdamW con learning rate 0,001 y semilla 0.

El conjunto HRP4K contiene imagenes 4K (3840x2160) en vista de perspectiva con una unica clase, baches, y objetivos muy dispersos: aproximadamente 1,2 cajas por imagen y alrededor de un tercio de las imagenes de cada split sin ningun bache. El split de entrenamiento efectivo usado aqui es de 2.286 imagenes y 2.790 cajas, porque el `train.json` oficial referencia 4.203 imagenes pero el archivo publicado solo incluye 2.286 (los splits de validacion y test si estan completos, con 900 imagenes cada uno). No se reporta un articulo de investigacion oficial de YOLOv8; el autor recomienda la citacion de software de Ultralytics.

## Capacidades

- Deteccion de objetos de una sola clase: baches (`pothole`) en imagenes de carretera en perspectiva.
- Deteccion de objetos pequenos en imagenes de muy alta resolucion, entrenado y evaluado a 1536 px.
- Salida estandar de Ultralytics: cajas delimitadoras con coordenadas, clase y puntuacion de confianza, con umbral de confianza configurable (`conf`).
- Integracion directa con el paquete `ultralytics` en Python y carga mediante `huggingface_hub`, con `best.pt`.
- Ejecucion optimizada en TensorRT bf16 (latencia medida a nivel de red, sin NMS).
- No dispone de generacion de texto, razonamiento, tool calling, capacidades de agente ni soporte multilingue: es un modelo estrictamente de vision por computador.

## Casos de uso

- Inspeccion automatizada de firmes con camara vehicular: el modelo localiza baches en fotogramas 4K de camaras montadas en vehiculos de mantenimiento, alimentando un inventario georreferenciado de deterioros por tramo.
- Priorizacion de reparaciones municipales: procesar lotes de imagenes de calle a 1536 px y generar listados ordenados por severidad y frecuencia de deteccion para planificar asfaltado.
- Analisis post-procesado de imagenes de dron o satelite de baja altitud: aunque el entrenamiento es en perspectiva, puede servir de linea base que luego se revalida con datos de otra geometria de camara (generalizacion no probada).
- Pipeline de vision en produccion con TensorRT: el autor reporta 9,13 ms por imagen (110 FPS) a nivel de red en una RTX 4070 SUPER, lo que permite procesar video en tiempo real en inspeccion a velocidad de carretera.
- Etiquetado asistido y preanotacion: usar el modelo como generador de cajas preliminares sobre nuevas imagenes de carretera para acelerar la creacion de datasets propios con revision humana.
- Comparativa interna de detectores: servir como referencia del zoo HRP4K para decidir entre YOLOv8, YOLO26 y RF-DETR segun el compromiso precision/latencia exigido por el proyecto.
- Monitorizacion de flotas de reparto o transporte: detectar baches en imagenes capturadas por camaras de vehiculos comerciales para alertar a los conductores o a los gestores de la via.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, `verified: false`), split de test de HRP4K a 1536 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall al mejor F1:

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 47,26 |
| mAP@50-95 (%) | 26,77 |
| Precision (%) | 59,56 |
| Recall (%) | 44,52 |
| Parametros | 25,9 M |
| FLOPs | 454,5 B a 1536 px |
| Latencia | 9,13 ms (110 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |

Por clase (unica clase `pothole`): mAP@50 47,26 / mAP@50-95 26,77.

Comparativa del zoo HRP4K reportada por el autor:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 56,04 | 31,54 | 62,01 | 55,48 | 4,76 |
| RF-DETR Medium | 55,66 | 31,81 | 64,25 | 51,90 | 6,64 |
| RF-DETR Nano | 52,06 | 28,62 | 62,03 | 47,88 | 3,29 |
| YOLO26m | 51,62 | 29,83 | 57,33 | 49,89 | 9,92 |
| YOLO26s | 48,65 | 27,16 | 60,04 | 46,91 | 4,55 |
| YOLOv8n | 48,58 | 26,24 | 58,00 | 46,58 | 1,68 |
| YOLOv8s | 47,59 | 26,71 | 59,81 | 44,30 | 3,72 |
| YOLOv8m (este modelo) | 47,26 | 26,77 | 59,56 | 44,52 | 9,13 |

Notas de medida del autor: latencias con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 1536 px y RF-DETR Nano/Small/Medium a 768/896/1024 px. La exactitud se midio en PyTorch, no sobre el motor bf16. Con 900 imagenes y 921 cajas en test, diferencias de aproximadamente un punto de mAP estan dentro del ruido.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Por tamano (25,9 M de parametros, unos 100 MB en fp32) el modelo cabe con holgura en cualquier GPU consumer, aunque a 1536 px la memoria de activaciones crece de forma notable.
- GPU de referencia del autor: RTX 4070 SUPER para la medida de latencia con TensorRT bf16 (batch 1).
- Cabe en GPU consumer: si, dado el tamano del modelo y el repo de 0,1 GB; no se especifican cifras de VRAM minimas.
- Opciones de despliegue: `ultralytics` en PyTorch (ejemplo de la model card con `pip install ultralytics huggingface_hub`), exportacion a TensorRT (medida reportada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector YOLO.
- Latencia y throughput: 9,13 ms por imagen y 110 FPS a nivel de red en TensorRT bf16, batch 1, RTX 4070 SUPER, sin incluir NMS.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| hrp4k-yolov8m | 25,9 M | 1536 px | 47,26 | 26,77 | 9,13 | AGPL-3.0 | Hugging Face (205 descargas) |
| RF-DETR Small (HRP4K) | no disponible | 896 px | 56,04 | 31,54 | 4,76 | no disponible | zoo HRP4K |
| YOLO26m (HRP4K) | no disponible | 1536 px | 51,62 | 29,83 | 9,92 | no disponible | zoo HRP4K |
| YOLOv8n (HRP4K) | no disponible | 1536 px | 48,58 | 26,24 | 1,68 | no disponible | zoo HRP4K |
| YOLOv8s (HRP4K) | no disponible | 1536 px | 47,59 | 26,71 | 3,72 | no disponible | zoo HRP4K |

En este conjunto, YOLOv8m queda por debajo de RF-DETR (todas sus variantes) y de YOLO26m en mAP, y solo supera ligeramente a YOLOv8n y YOLOv8s en mAP@50-95, con mayor latencia que ambas.

## Limitaciones y advertencias

- Sesgos y dominio: entrenado exclusivamente con imagenes de carretera en perspectiva 4K; la generalizacion a otras posiciones de camara (aerea, embarcada) no esta probada, y las cajas son muy anchas (mediana 2,9 veces mas ancha que alta) por la perspectiva del dataset.
- Riesgo de falsos positivos: aproximadamente un tercio de las imagenes de cada split no contiene baches, de modo que cualquier deteccion en una carretera limpia penaliza directamente la precision.
- Sensibilidad a la resolucion: a 640 px la mayoria de los baches quedan reducidos a unos pocos pixeles; el rendimiento depende fuertemente de inferir a resoluciones cercanas a 1536 px.
- Datos de entrenamiento incompletos: el split de entrenamiento usado tiene 2.286 imagenes frente a las 4.203 referenciadas en el `train.json` oficial; los resultados podrian mejorar con el conjunto completo.
- Split de test pequeno: 900 imagenes y 921 cajas; diferencias de alrededor de un punto de mAP no son significativas.
- Metrica no verificada: el model-index marca `verified: false`; las cifras son declaraciones del autor y la precision se midio en PyTorch, no sobre el motor TensorRT bf16 usado para la latencia.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo derivado y sobre el uso en red; es necesario revisar su compatibilidad antes de integrarlo en productos comerciales cerrados. La licencia comercial de Ultralytics no se menciona en la informacion disponible.
- Uso fuera de ambito: es un detector de una sola clase; no detecta otros tipos de deterioro (grietas, hundimientos) ni objetos viales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hrp4k-yolov8m
- Dataset HRP4K: https://huggingface.co/datasets/dronefreak/HRP4K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Articulo del dataset HRP4K: Chen, Tu, Zhao y Ye, "A high-resolution perspective-view road image dataset for pothole detection", Scientific Data, vol. 13, pag. 961, 2026, doi:10.1038/s41597-026-07317-w
