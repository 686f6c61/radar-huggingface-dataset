# dronefreak/hrp4k-yolov8m

## Resumen

dronefreak/hrp4k-yolov8m es un modelo de deteccion de objetos basado en YOLOv8m (Ultralytics) y ajustado con el dataset HRP4K para detectar baches (potholes) en imagenes de carretera de muy alta resolucion (3840x2160, 4K) con perspectiva vial. Lo publica el usuario dronefreak del Hub de Hugging Face y esta pensado para tareas de inspeccion de carreteras y mantenimiento de infraestructuras.

El problema que aborda es la deteccion de objetos pequenos en fotogramas 4K: el bache mediano mide unos 61 px de ancho sobre el fotograma nativo (0,05 % del area de la imagen), y el 5 % mas pequeno queda por debajo de 16 px, por lo que la resolucion de entrada condiciona drasticamente el rendimiento. El modelo tiene 25.890.019 parametros, 454,5 GFLOPs a 1536 px y una latencia de red de 9,13 ms (110 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

Es relevante ahora porque el autor publica una receta reproducible (DetectionBench) y una comparativa homogenea frente a otras familias (RF-DETR, YOLO26, otros YOLOv8) sobre el mismo split de test, lo que permite evaluar rapidamente si el modelo encaja en un pipeline de inspeccion vial antes de desplegarlo. La licencia AGPL-3.0 condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector de una etapa, familia Ultralytics YOLOv8) |
| Parametros totales | 25.890.019 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada de imagen, evaluado a 1536 px) |
| Tipos de cuantizacion | No disponible (se menciona inferencia en TensorRT bf16 para medir latencia) |
| Idiomas soportados | No disponible (modelo de vision; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tag del Hub); el quick start descarga `best.pt` (PyTorch/Ultralytics) |

## Arquitectura y entrenamiento

Se trata de un YOLOv8m de Ultralytics, un detector de objetos de una etapa con backbone y cabeza de deteccion propios de la familia YOLOv8, reentrenado (fine-tuning) sobre el dataset HRP4K. La entrada de evaluacion y entrenamiento es de 1536 px, elegida para preservar los objetos pequenos de los fotogramas 4K.

El ajuste se hizo durante 150 epocas con parada temprana en la 87, paciencia 30, batch automatico, optimizador AdamW con learning rate 0,001 y semilla 0. El conjunto de entrenamiento efectivo es de 2.286 imagenes con 2.790 cajas, porque el `train.json` oficial referencia 4.203 imagenes pero el archivo liberado solo incluye 2.286; los splits de validacion y test estan completos con 900 imagenes cada uno (921 cajas en test). Hay una unica clase (`pothole`), con una media de unas 1,2 cajas por imagen y aproximadamente un tercio de imagenes sin bache en cada split (789 de 2.286 en train, 300 de 900 en validacion y 300 de 900 en test). Las cajas son anchas y en perspectiva: la mediana es unas 2,9 veces mas ancha que alta. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa; es un fine-tuning supervisado estandar de deteccion.

## Capacidades

- Deteccion de objetos en imagenes: salida de cajas delimitadoras con una unica clase, `pothole`.
- Procesamiento de imagenes de alta resolucion (4K, 3840x2160) con evaluacion a 1536 px para objetos pequenos.
- Deteccion de objetivos pequenos: el bache mediano ocupa ~0,05 % del area del fotograma nativo.
- Inferencia en tiempo real: 9,13 ms de red (110 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, sin incluir NMS.
- Integracion con el ecosistema Ultralytics (`YOLO(...)`, `model.predict`, `results[0].show()`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision multimodal, tool calling, agentes ni capacidades multilingues: es exclusivamente un detector de objetos.

## Casos de uso

- Inspeccion automatizada de carreteras con camaras vehiculares: el modelo detecta baches en fotogramas 4K en perspectiva vial, el mismo dominio del dataset HRP4K, y puede alimentar un inventario de deterioros por tramo.
- Priorizacion de mantenimiento municipal: procesar lotes de imagenes de campanas de captura y ordenar los tramos por densidad de detecciones para asignar reparaciones.
- Analisis de flotas de drones o vehiculos de reconocimiento: aunque el autor advierte que la generalizacion a otras posiciones de camara (aerea o montada en vehiculo) no esta probada, sirve como punto de partida para validar con datos propios.
- Filtrado previo en pipelines de vision: usar el detector como primera etapa para descartar imagenes sin baches (un tercio del dataset no tiene ninguno) y ahorrar computo en etapas posteriores.
- Prototipado rapido con Ultralytics: el quick start con `hf_hub_download` y `YOLO(...)` permite integrar el modelo en un cuaderno o script en minutos para pruebas de concepto.
- Benchmarking interno de detectores: la receta DetectionBench y las metricas publicadas (mAP@50 47,26, mAP@50-95 26,77) sirven como linea base para comparar modelos propios sobre el mismo split.
- Despliegue en borde con TensorRT: la latencia de 9,13 ms en una GPU consumer (RTX 4070 SUPER) hace viable la inferencia en tiempo real en estaciones de inspeccion.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados) sobre el split de test de HRP4K, a 1536 px, con `val` de Ultralytics (conf 0,001, IoU 0,7); precision y recall al mejor F1:

| Metrica | Valor |
|---|---|
| mAP@50 | 47,26 % |
| mAP@50-95 | 26,77 % |
| Precision | 59,56 % |
| Recall | 44,52 % |

Comparativa del zoo HRP4K publicado por el autor (misma receta DetectionBench, mismo split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 56,04 | 31,54 | 62,01 | 55,48 | 4,76 |
| RF-DETR Medium | 55,66 | 31,81 | 64,25 | 51,9 | 6,64 |
| RF-DETR Nano | 52,06 | 28,62 | 62,03 | 47,88 | 3,29 |
| YOLO26m | 51,62 | 29,83 | 57,33 | 49,89 | 9,92 |
| YOLO26s | 48,65 | 27,16 | 60,04 | 46,91 | 4,55 |
| YOLOv8n | 48,58 | 26,24 | 58,0 | 46,58 | 1,68 |
| YOLOv8s | 47,59 | 26,71 | 59,81 | 44,3 | 3,72 |
| **YOLOv8m** | **47,26** | **26,77** | **59,56** | **44,52** | **9,13** |

Latencia medida con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS); YOLO a 1536 px y RF-DETR Nano/Small/Medium a 768/896/1024 px respectivamente. Por clase, `pothole` obtiene 47,26 mAP@50 y 26,77 mAP@50-95. El autor advierte que el split de test tiene solo 900 imagenes y 921 cajas, por lo que diferencias de ~1 punto de mAP estan dentro del ruido.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 25,9 M de parametros en bf16 los pesos ocupan del orden de decenas de MB, pero la resolucion de entrada de 1536 px domina el consumo de memoria de activaciones.
- GPU de referencia medida por el autor: RTX 4070 SUPER con TensorRT bf16 (9,13 ms, 110 FPS, solo red, batch 1, sin NMS).
- Cabe en GPU consumer: si, la propia medicion se hizo en una RTX 4070 SUPER; tambien cabria en RTX 4090 y gamas equivalentes con mas margen.
- Opciones de despliegue: Ultralytics (`YOLO`), exportacion a TensorRT bf16 (formato usado en las mediciones) y, por la libreria declarada, el ecosistema PyTorch/Ultralytics. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: 9,13 ms y 110 FPS medidos en la configuracion anterior; no se publican datos de latencia en otras GPU ni en PyTorch (la precision se midio en PyTorch, no sobre el motor bf16).

## Comparativa con modelos similares

Segun el zoo del propio autor sobre HRP4K (todos con la misma receta):

| Modelo | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| RF-DETR Small | 56,04 | 31,54 | 4,76 | No disponible en la informacion | En el zoo del autor (no se indica URL) |
| RF-DETR Medium | 55,66 | 31,81 | 6,64 | No disponible en la informacion | En el zoo del autor |
| YOLO26m | 51,62 | 29,83 | 9,92 | No disponible en la informacion | En el zoo del autor |
| YOLOv8n | 48,58 | 26,24 | 1,68 | AGPL-3.0 (herencia de Ultralytics) | En el zoo del autor |
| **YOLOv8m (este)** | **47,26** | **26,77** | **9,13** | **AGPL-3.0** | **Hugging Face: dronefreak/hrp4k-yolov8m** |

Frente a YOLOv8n y YOLOv8s, el YOLOv8m es mas lento y de precision similar en mAP@50, aunque ligeramente mejor en mAP@50-95 frente a YOLOv8n. RF-DETR y YOLO26 superan en mAP a este modelo en la tabla del autor; YOLO26m es algo mas lento (9,92 ms) pero gana en mAP, y RF-DETR Nano/Small/Medium combinan mejor mAP con menor latencia en sus resoluciones de evaluacion. Las licencias de los modelos comparables no figuran en la informacion disponible.

## Limitaciones y advertencias

- Dataset de entrenamiento incompleto: el `train.json` oficial referencia 4.203 imagenes, pero el archivo liberado solo trae 2.286, por lo que el entrenamiento uso menos datos de los previstos.
- Clase unica y objetivos dispersos: solo detecta `pothole`, con ~1,2 cajas por imagen; un tercio de las imagenes de cada split no tienen bache, asi que cada falso positivo en carretera limpia baja directamente la precision.
- Dependencia critica de la resolucion: los baches son pequenos en fotogramas 4K (mediana ~61 px, 5 % mas pequenos bajo 16 px); a 640 px muchos se reducen a unos pocos pixeles y el rendimiento cae. El modelo se entreno y evaluo a 1536 px.
- Cajas muy anchas en perspectiva (mediana 2,9:1): la generalizacion a otras posiciones de camara (aerea o vehiculo) no esta probada.
- Split de test pequeno (900 imagenes, 921 cajas): diferencias de ~1 mAP entre modelos estan dentro del ruido.
- Metricas no verificadas: el model-index marca `verified: false`; la precision se midio en PyTorch, no sobre el motor TensorRT bf16 usado para latencia, y los tiempos no incluyen NMS.
- Sesgos: no se documentan sesgos especificos; el dataset procede de un unico tipo de punto de vista y condicion de captura, lo que puede sesgar el rendimiento en otros dominios.
- Riesgo de alucinacion: no aplica como tal (no es generativo), pero si hay riesgo de falsos positivos y negativos en carreteras limpias o con baches muy pequenos.
- Licencia AGPL-3.0: impone obligaciones de liberacion de codigo en servicios en red y puede restringir el uso comercial propietario; revisar antes de produccion.
- No se documentan idiomas ni capacidades de texto; cualquier pipeline multimodal tendria que combinar este detector con otro modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hrp4k-yolov8m
- Dataset HRP4K: https://huggingface.co/datasets/dronefreak/HRP4K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper del dataset HRP4K (Scientific Data, 2026, DOI 10.1038/s41597-026-07317-w): https://doi.org/10.1038/s41597-026-07317-w
- Imagen de demostracion (showcase): https://huggingface.co/dronefreak/hrp4k-yolov8m/blob/main/hrp4k_yolov8m_showcase.jpg
- Matriz de confusion: https://huggingface.co/dronefreak/hrp4k-yolov8m/blob/main/confusion_matrix_normalized.png
