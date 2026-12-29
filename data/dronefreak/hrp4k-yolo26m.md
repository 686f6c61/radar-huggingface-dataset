# dronefreak/hrp4k-yolo26m

## Resumen

hrp4k-yolo26m es un modelo de deteccion de objetos basado en YOLO26m de Ultralytics, afinado por el usuario dronefreak sobre el dataset HRP4K para detectar baches (potholes) en imagenes de carretera de alta resolucion. Resuelve un problema concreto de inspeccion de infraestructura: localizar danos en el firme en capturas 4K de perspectiva rasante, donde los objetivos son pequenos y dispersos. La relevancia actual radica en que el modelo viene acompanado de una receta reproducible (DetectionBench) y de una comparativa homogenea frente a RF-DETR y la familia YOLOv8 sobre el mismo split de test.

El modelo tiene 21.830.622 parametros (21,9 M), un coste de 434,3 GFLOPs a 1536 px y una latencia de red de 9,92 ms (101 FPS) con TensorRT bf16 en una RTX 4070 SUPER, sin incluir NMS. Se distribuye en formato PyTorch (.pt) compatible con la libreria ultralytics y con licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m (Ultralytics YOLO26, red de deteccion en una etapa) |
| Parametros totales | 21.830.622 (21,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el autor reporta inferencia con TensorRT bf16 |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt); el repo pesa 0,1 GB |

## Arquitectura y entrenamiento

Se trata de un detector de objetos en una etapa de la familia YOLO26 de Ultralytics, en su variante de tamano medio (m), con 21,9 M de parametros y 434,3 GFLOPs a 1536 px. La salida es una unica clase, `pothole`, con cajas de deteccion en perspectiva de carretera.

El afinado se realizo con la receta de DetectionBench: 150 epocas configuradas, con parada temprana en la epoca 82 y paciencia 30; batch automatico; resolucion de entrada de 1536 px; optimizador AdamW con learning rate 0,001; semilla 0. El dataset HRP4K, en su version publicada, contiene 2.286 imagenes de entrenamiento con 2.790 cajas (el train.json oficial referencia 4.203 imagenes, pero el archivo distribuido solo incluye 2.286); los splits de validacion y test estan completos con 900 imagenes cada uno. Todas las imagenes son de 3840x2160 (4K), con una mediana de bache de unos 61 px de ancho (0,05% del area de la imagen) y un 5% de los baches por debajo de 16 px. Aproximadamente un tercio de las imagenes de cada split no contiene ningun bache. La caja mediana es unas 2,9 veces mas ancha que alta, reflejando la perspectiva rasante de la carretera. No se reporta el uso de RLHF/DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Deteccion de objetos en una sola clase: `pothole` (bache) sobre imagenes de carretera de alta resolucion.
- Deteccion de objetos pequenos en fotogramas grandes (entrenado y evaluado a 1536 px sobre imagenes 4K).
- Localizacion con cajas de deteccion en perspectiva rasante, con orientacion predominantemente ancha.
- Inferencia en tiempo real: 9,92 ms por imagen (101 FPS) con TensorRT bf16 en RTX 4070 SUPER, sin NMS.
- Compatible con el pipeline de Ultralytics (`YOLO.predict`), lo que permite procesamiento por lotes, exportacion e integracion en flujos de vision.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, audio, tool calling ni capacidades de agente o multilingues: es exclusivamente un detector visual.

## Casos de uso

- Inspeccion automatizada de carreteras: procesar capturas 4K de vehiculos de medida y localizar baches con cajas; el modelo esta entrenado especificamente para objetivos pequenos en fotogramas grandes, por lo que conviene mantener la resolucion de entrada en 1536 px.
- Priorizacion de mantenimiento vial: ejecutar el detector sobre lotes de imagenes y generar un listado de baches con su posicion para planificar reparaciones por tramo.
- Monitorizacion continua desde vehiculo: con 101 FPS sobre TensorRT en GPU consumer, es viable procesar video en tiempo real a bordo de un vehiculo de inspeccion.
- Control de calidad de firmes en obra: comparar detecciones antes y despues de una intervencion para verificar la ausencia de baches en la zona tratada.
- Generacion de inventarios geoespaciales: combinar las detecciones con metadatos de GPS de las capturas para construir mapas de danos del firme.
- Benchmark y evaluacion reproducible: usar el modelo como referencia en DetectionBench para comparar nuevas variantes de detector con la misma receta y split de test.
- Filtrado de imagenes sin incidencias: aprovechar la deteccion para descartar fotogramas sin baches antes de revision humana, teniendo en cuenta que un tercio del test no contiene objetivos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de HRP4K a 1536 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1). El autor indica que no estan verificados de forma independiente (verified: false en el model-index).

| Metrica | Valor |
|---|---|
| mAP@50 | 51,62 |
| mAP@50-95 | 29,83 |
| Precision | 57,33 |
| Recall | 49,89 |
| LATENCIA (TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS) | 9,92 ms (101 FPS) |
| FLOPs | 434,3 GFLOPs a 1536 px |
| Parametros | 21,9 M |

Comparativa del zoo HRP4K reportada por el autor (misma receta DetectionBench, mismo test split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 56,04 | 31,54 | 62,01 | 55,48 | 4,76 |
| RF-DETR Medium | 55,66 | 31,81 | 64,25 | 51,9 | 6,64 |
| RF-DETR Nano | 52,06 | 28,62 | 62,03 | 47,88 | 3,29 |
| YOLO26m (este modelo) | 51,62 | 29,83 | 57,33 | 49,89 | 9,92 |
| YOLO26s | 48,65 | 27,16 | 60,04 | 46,91 | 4,55 |
| YOLOv8n | 48,58 | 26,24 | 58,0 | 46,58 | 1,68 |
| YOLOv8s | 47,59 | 26,71 | 59,81 | 44,3 | 3,72 |
| YOLOv8m | 47,26 | 26,77 | 59,56 | 44,52 | 9,13 |

Nota del autor: YOLO a 1536 px y RF-DETR Nano/Small/Medium a 768/896/1024 px; el NMS de YOLOv8 y YOLO26 no esta incluido en la latencia. Resultado por clase: `pothole` mAP@50 51,62, mAP@50-95 29,83.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 21,9 M de parametros y entrada a 1536 px el consumo es moderado (compatible con GPUs consumer de 8-12 GB en bf16/FP16).
- GPU de referencia del autor: RTX 4070 SUPER con TensorRT bf16 (9,92 ms, 101 FPS, red sin NMS).
- Cabe en GPU consumer: si; el autor valida RTX 4070 SUPER y el tamano de parametros permite modelos de gama media.
- Opciones de despliegue: libreria ultralytics (PyTorch), exportacion a TensorRT bf16 (formato usado en las mediciones); el autor no reporta pruebas con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector).
- Latencia/throughput: 9,92 ms por imagen y 101 FPS con TensorRT bf16, batch 1, sin NMS, en RTX 4070 SUPER.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| YOLO26m (este modelo) | 21,9 M | 1536 px | 51,62 | 29,83 | 9,92 | AGPL-3.0 | Hugging Face |
| RF-DETR Small | no disponible | 896 px | 56,04 | 31,54 | 4,76 | no disponible | zoo HRP4K |
| RF-DETR Medium | no disponible | 1024 px | 55,66 | 31,81 | 6,64 | no disponible | zoo HRP4K |
| RF-DETR Nano | no disponible | 768 px | 52,06 | 28,62 | 3,29 | no disponible | zoo HRP4K |
| YOLO26s | no disponible | 1536 px | 48,65 | 27,16 | 4,55 | AGPL-3.0 (Ultralytics) | zoo HRP4K |
| YOLOv8m | no disponible | 1536 px | 47,26 | 26,77 | 9,13 | AGPL-3.0 (Ultralytics) | zoo HRP4K |

En el zoo medido por el autor, las variantes RF-DETR obtienen mAP superior con menor latencia, mientras que YOLO26m supera a YOLO26s y a toda la familia YOLOv8 evaluada en mAP. Las diferencias de alrededor de un punto de mAP estan dentro del ruido segun el propio autor (split de test de 900 imagenes).

## Limitaciones y advertencias

- Clase unica y objetivos dispersos: solo detecta `pothole`, con unos 1,2 baches por imagen; cerca de un tercio de las imagenes de cada split no contiene baches, y un falso positivo sobre asfalto limpio penaliza directamente la precision.
- Objetivos pequenos: la mediana de bache es de unos 61 px en un fotograma 4K; a 640 px de entrada muchos baches se reducen a pocos pixeles, por lo que el rendimiento depende criticamente de la resolucion de inferencia.
- Generalizacion no probada: las cajas son muy anchas (mediana 2,9:1) por la perspectiva rasante; no se ha evaluado la transferencia a otras posiciones de camara (aerea o montada en vehiculo en otro angulo).
- Split de entrenamiento incompleto: el archivo distribuido incluye 2.286 de las 4.203 imagenes referenciadas por el train.json oficial.
- Split de test pequeno (900 imagenes, 921 cajas): diferencias de aproximadamente un punto de mAP entre modelos deben interpretarse con cautela.
- Benchmarks no verificados: los resultados del model-index figuran con verified: false; la precision se midio en PyTorch y no sobre el motor bf16.
- Licencia AGPL-3.0: impone obligaciones de copyleft en redes y distribucion; para uso comercial propietario puede requerir licencia alternativa de Ultralytics.
- Idiomas y sesgos: no disponibles; al ser un modelo de vision no aplica soporte linguistico, y no se documentan sesgos especificos del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hrp4k-yolo26m
- Dataset HRP4K: https://huggingface.co/datasets/dronefreak/HRP4K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper YOLO26: https://arxiv.org/abs/2606.03748
- Paper del dataset HRP4K (Scientific Data, doi:10.1038/s41597-026-07317-w): no disponible como URL directa en la informacion proporcionada
