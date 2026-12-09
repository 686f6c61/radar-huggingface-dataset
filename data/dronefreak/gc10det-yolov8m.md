# dronefreak/gc10det-yolov8m

## Resumen

`dronefreak/gc10det-yolov8m` es un detector de objetos YOLOv8m afinado sobre el conjunto de datos GC10-DET (deteccion de defectos superficiales en superficies metalicas) por el autor `dronefreak` en el marco del proyecto DetectionBench, un framework para comparar detectores modernos con recetas de entrenamiento y metricas de evaluacion identicas. El modelo parte de los pesos preentrenados de Ultralytics YOLOv8 y se especializa en diez clases de defectos industriales como `crease`, `inclusion`, `oil_spot`, `rolled_pit` o `welding_line`.

Se trata de un detector de una sola etapa con arquitectura CNN (backbone CSPDarknet con cuello PAN-FPN y cabeza desacoplada), 25,9 millones de parametros y 78,9 GFLOPs a 640 px. No es un modelo de lenguaje: no tiene contexto textual ni capacidades generativas, sino que produce cajas delimitadoras y etiquetas de clase sobre imagenes. Su relevancia actual radica en que ofrece una linea base reproducible y publica para control de calidad visual en fabricacion, con metricas declaradas y comparacion directa contra otros detectores del mismo zoo.

El modelo alcanza 71,88 % de mAP@50 y 38,8 % de mAP@50-95 en el split de test de GC10-DET, con precision de 69,77 % y recall de 70,84 %. Es un modelo pequeno (0,1 GB en el repositorio) que puede ejecutarse en GPU de consumo, lo que lo hace util para prototipos de inspeccion industrial y como referencia para evaluar variantes mas modernas como YOLO26 o RF-DETR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (CNN de una etapa, backbone CSPDarknet, cuello PAN-FPN, cabeza desacoplada) |
| Parametros totales | 25.895.230 (25,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt` de PyTorch; exportacion a ONNX/TensorRT/OpenVINO posible via Ultralytics, no documentada en la model card) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`); safetensors listado en los tags del repositorio |
| Resolucion de entrada | 640 px (FLOPs reportados a 640 px) |
| FLOPs | 78,9 GFLOPs a 640 px |
| Tarea | Deteccion de objetos (object-detection) |
| Dataset de entrenamiento | GC10-DET (10 clases de defectos metalicos) |
| Framework | Ultralytics YOLO |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 35 / 0 |

## Arquitectura y entrenamiento

YOLOv8m es un detector de objetos de una sola etapa con arquitectura CNN. El backbone es una variante de CSPDarknet con bloques C2f, seguido de un cuello PAN-FPN que fusiona caracteristicas multi-escala y una cabeza desacoplada que predice por separado clasificacion y regresion de cajas. El modelo se entrena con la funcion de perdida de Ultralytics, que combina perdida de clasificacion (BCE), perdida de caja (CIoU/Distribution Focal Loss segun version) y perdida de objeto (DFL). El modelo parte de pesos preentrenados de `Ultralytics/YOLOv8` y se afina sobre GC10-DET.

El conjunto GC10-DET contiene imagenes de superficies metalicas con diez tipos de defectos: `crease`, `crescent_gap`, `inclusion`, `oil_spot`, `punching_hole`, `rolled_pit`, `silk_spot`, `waist_folding`, `water_spot` y `welding_line`. La model card no detalla el numero exacto de imagenes de entrenamiento, la composicion del split ni los hiperparametros completos (la tabla de configuracion de entrenamiento aparece truncada en la informacion disponible). La evaluacion se realizo con el pipeline estandar de DetectionBench (`detectionbench-evaluate`) sobre el split de test. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica diez tipos de defectos superficiales en superficies metalicas.
- Produccion de cajas delimitadoras con puntuacion de confianza por clase, apta para pipelines de inspeccion automatizada.
- Inferencia sobre imagenes individuales o lotes mediante la API de Ultralytics (`model.predict(source=..., conf=...)`).
- Exportacion a otros formatos (ONNX, TensorRT, OpenVINO) a traves de Ultralytics, aunque no documentada explicitamente en la model card.
- No soporta tool calling ni function calling: no es un modelo de lenguaje.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla de la vision para deteccion.

## Casos de uso

- Control de calidad en lineas de fabricacion metalica: el modelo detecta defectos como `rolled_pit`, `crease` o `welding_line` en imagenes de inspeccion, permitiendo descartar piezas defectuosas de forma automatizada. Su mAP@50 de 71,88 % y recall de 70,84 % lo hacen adecuado para una primera etapa de filtrado.
- Inspeccion de superficies de acero y aluminio: con clases especificas como `oil_spot`, `water_spot` y `silk_spot`, el modelo puede integrarse en cabinas de vision industrial para monitorizar la calidad superficial en tiempo real.
- Prototipado rapido de sistemas de vision: al ser un modelo de 25,9 M de parametros y 0,1 GB, se puede desplegar en GPU de consumo para validar casos de uso antes de invertir en modelos mayores o en anotacion adicional.
- Benchmarking de detectores: sirve como linea base reproducible dentro de DetectionBench para comparar variantes de YOLO, RF-DETR y otros detectores con la misma receta de entrenamiento y las mismas metricas.
- Deteccion de defectos en soldadura: la clase `welding_line` alcanza 83,0 % de mAP@50, lo que permite su uso en inspeccion de cordones de soldadura en entornos de fabricacion.
- Analisis post-mortem de lotes: procesamiento por lotes de imagenes historicas para identificar patrones de defectos y correlacionarlos con condiciones de produccion.
- Integracion en pipelines de MLOps industriales: el modelo se carga con `hf_hub_download` y `ultralytics.YOLO`, lo que facilita su versionado y despliegue en entornos de inferencia existentes.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de GC10-DET (no verificados de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 71,88 |
| mAP@50-95 | 38,8 |
| Precision | 69,77 |
| Recall | 70,84 |
| F1 Score | 70,3 |

Comparativa dentro del zoo de modelos de DetectionBench sobre GC10-DET (datos del autor):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 |
| **YOLOv8m (este modelo)** | **71,88** | **38,8** | **69,77** | **70,84** |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| crease | 30,27 | 14,18 |
| crescent_gap | 91,7 | 55,7 |
| inclusion | 28,56 | 9,52 |
| oil_spot | 47,6 | 20,49 |
| punching_hole | 89,52 | 50,32 |
| rolled_pit | 99,5 | 79,6 |
| silk_spot | 58,12 | 21,88 |
| waist_folding | 94,5 | 50,04 |
| water_spot | 96,01 | 56,75 |
| welding_line | 83,0 | 29,49 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 25,9 M de parametros en FP32 el modelo ocupa aproximadamente 100 MB de pesos, y la inferencia a 640 px requiere tipicamente entre 1 y 2 GB de VRAM incluyendo activaciones y buffers.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; para produccion se recomienda NVIDIA T4, L4, A10, A100 o H100 segun throughput requerido.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 6 GB o mas.
- Opciones de despliegue: Ultralytics (PyTorch nativo), exportacion a ONNX Runtime, TensorRT, OpenVINO y TFLite mediante la API de Ultralytics; no se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (GC10-DET) | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8m (este modelo) | 25,9 M | 71,88 | 38,8 | AGPL-3.0 | Hugging Face |
| YOLO26m | no disponible | 73,97 | 36,94 | no disponible | DetectionBench |
| YOLOv8s | no disponible | 72,54 | 37,79 | AGPL-3.0 (Ultralytics) | Ultralytics / DetectionBench |
| RF-DETR Small | no disponible | 76,07 | 42,51 | no disponible | DetectionBench |

YOLO26m supera a este modelo en mAP@50 (73,97 frente a 71,88) pero queda por debajo en mAP@50-95 (36,94 frente a 38,8). RF-DETR Small obtiene el mejor mAP@50 y mAP@50-95 del zoo, aunque con menor recall. YOLOv8s, mas pequeno, alcanza un mAP@50 ligeramente superior (72,54) pero un mAP@50-95 inferior (37,79). La comparacion de parametros y licencias de los modelos alternativos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en las diez clases de GC10-DET; no detecta objetos genericos ni clases fuera de ese dominio.
- Rendimiento muy desigual por clase: `inclusion` (28,56 % mAP@50) y `crease` (30,27 %) son especialmente debiles, mientras que `rolled_pit` (99,5 %) y `water_spot` (96,01 %) son muy robustas. Esto limita su uso en escenarios donde los defectos sutiles sean criticos.
- Riesgo de falsos positivos y negativos: con precision de 69,77 % y recall de 70,84 %, aproximadamente un 30 % de las detecciones positivas pueden ser erroneas y un 29 % de los defectos reales pueden no detectarse. En produccion debe combinarse con umbrales de confianza ajustados y revision humana.
- Posible sesgo hacia las condiciones de captura, iluminacion y materiales presentes en GC10-DET; no se documenta evaluacion de robustez ante dominios distintos.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el codigo fuente derivado; es una restriccion relevante para integraciones propietarias.
- No hay validacion independiente de las metricas: los resultados son declarados por el autor y no estan verificados.
- No se documentan sesgos etnicos, de genero ni de otro tipo porque el modelo no procesa personas ni texto, pero si puede heredar sesgos del dataset de imagenes industriales.
- La model card aparece truncada en la seccion de configuracion de entrenamiento, por lo que no se dispone de hiperparametros completos ni del numero de epochs.
- No apto para tareas de generacion de texto, razonamiento, codigo ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolov8m
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
