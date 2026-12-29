# dronefreak/hituav-yolov8m

## Resumen

`dronefreak/hituav-yolov8m` es un modelo de deteccion de objetos basado en YOLOv8m (Ultralytics) y ajustado fino sobre el dataset HIT-UAV, una coleccion de imagenes termicas infrarrojas capturadas por drones a altitudes de entre 60 y 130 metros. Lo publica el usuario dronefreak el 28 de diciembre de 2026 y esta orientado a la deteccion de personas y vehiculos en imagen aerea termica.

El modelo cuenta con 25,9 millones de parametros y 78,9 GFLOPs a 640 px, y declara un mAP@50 del 86,55 % y un mAP@50-95 del 57,38 % en el split de test de HIT-UAV. Lo relevante ahora es que forma parte de un zoo de modelos comparados bajo una misma receta de entrenamiento (DetectionBench) junto a YOLO11, YOLO26 y RF-DETR, lo que permite evaluar de forma homogenea el rendimiento en deteccion termica con UAV.

Se distribuye bajo licencia AGPL-3.0, en formato PyTorch (`best.pt`) y compatible con la libreria `ultralytics`, con pesos en el repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (CNN de deteccion en una etapa, basada en Ultralytics YOLOv8) |
| Parametros totales | 25.891.756 (~25,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no textual) |
| Tipos de cuantizacion | No disponible (se menciona exportacion a TensorRT bf16 para las mediciones de latencia) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), safetensors en metadatos del Hub |

## Arquitectura y entrenamiento

YOLOv8m es un detector de objetos en una sola etapa con arquitectura backbone-neck-head propia de la familia YOLOv8 de Ultralytics, pensado para deteccion densa en tiempo real. El modelo se ha ajustado fino desde `Ultralytics/YOLOv8` sobre HIT-UAV, un dataset de imagen infrarroja termica de alta altitud captada desde UAV.

La receta de entrenamiento indicada por el autor es: 150 epocas planificadas con parada temprana en la epoca 104, paciencia 30, batch de 16, resolucion de 640 px, optimizador SGD con learning rate 0,01 y semilla 0. El ajuste se realiza con la herramienta DetectionBench del autor, que tambien sirve de marco comun para la evaluacion del zoo de modelos publicados. Los datos son exclusivamente imagenes termicas infrarrojas de UAV; el objeto mediano mide unos 20 px de ancho.

## Capacidades

- Deteccion de objetos en imagen termica infrarroja aerea, con cuatro clases: `Person`, `Car`, `Bicycle` y `OtherVehicle`.
- Localizacion por caja delimitadora con multiples detecciones por fotograma.
- Inferencia en tiempo real: 1,94 ms por imagen en TensorRT bf16 sobre RTX 4070 SUPER (515 FPS, solo red, sin NMS).
- Integracion directa con `ultralytics` (`YOLO(...)` y `model.predict`).
- Exportacion a formatos Ultralytics (no se detalla cuales en la informacion disponible).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Vigilancia aerea con dron en entornos nocturnos o de baja visibilidad: el modelo detecta personas y vehiculos en imagen termica captada a 60-130 m, por lo que es adecuado para patrullaje perimetral con camara IR.
- Busqueda y rescate en exterior: la deteccion de `Person` con un mAP@50 de 92,8 % permite localizar personas perdidas en imagenes termicas, donde el contraste termico las hace mas visibles que en RGB.
- Conteo de trafico desde UAV: la clase `Car` obtiene 96,72 % de mAP@50 y `Bicycle` un 90,57 %, lo que lo hace util para censos de vehiculos en corredores urbanos, aparcamientos o eventos.
- Integracion en pipelines de vision en borde: con 25,9 M de parametros y 1,94 ms por inferencia en TensorRT bf16, el modelo cabe en placas como Jetson para procesado a bordo del propio dron.
- Monitorizacion agricola o industrial: la clase `OtherVehicle` (mAP@50 de 66,11 %) permite identificar maquinaria o vehiculos atipicos en explotaciones, aunque con menor fiabilidad.
- Prototipado y benchmarking de detectores termicos: al compartir receta con el resto del zoo HIT-UAV de DetectionBench, sirve como linea base comparable frente a YOLO11, YOLO26 y RF-DETR.
- Alertas en seguridad de instalaciones: combinado con reglas de zona por caja delimitadora, puede disparar avisos cuando se detecta intrusion de personas o vehiculos en zonas restringidas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de HIT-UAV (640 px, `ultralytics val` con conf 0,001 e IoU 0,7; precision y recall al umbral de mejor F1). No verificados.

| Metrica | Valor |
|---|---:|
| mAP@50 | 86,55 % |
| mAP@50-95 | 57,38 % |
| Precision | 90,2 % |
| Recall | 86,22 % |
| Parametros | 25,9 M |
| FLOPs | 78,9 G @ 640 px |
| Latencia | 1,94 ms (515 FPS) |

Comparativa del zoo HIT-UAV publicada por el autor (misma receta DetectionBench):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 89,34 | 60,45 | 90,93 | 86,11 | 1,74 |
| RF-DETR Large | 88,77 | 59,45 | 93,15 | 90,79 | 3,04 |
| RF-DETR Medium | 87,99 | 58,48 | 91,39 | 91,92 | 2,45 |
| YOLO26s | 87,76 | 58,63 | 87,77 | 83,47 | 0,87 |
| RF-DETR Small | 87,22 | 57,54 | 91,93 | 91,11 | 2,38 |
| YOLOv8s | 87,19 | 57,7 | 88,23 | 85,42 | 0,79 |
| YOLO26n | 87,13 | 56,5 | 89,07 | 84,73 | 0,53 |
| YOLOv8n | 86,86 | 57,94 | 88,64 | 84,35 | 0,44 |
| YOLO11x | 86,85 | 58,34 | 90,76 | 84,32 | 4,36 |
| **YOLOv8m** | **86,55** | **57,38** | **90,2** | **86,22** | **1,94** |
| YOLO11n | 86,4 | 56,95 | 87,92 | 81,66 | 0,46 |
| RF-DETR Nano | 85,83 | 56,74 | 91,52 | 90,73 | 2,33 |

Resultados por clase de YOLOv8m en HIT-UAV:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Person | 92,8 | 49,96 |
| Car | 96,72 | 73,2 |
| Bicycle | 90,57 | 57,28 |
| OtherVehicle | 66,11 | 49,08 |

Las latencias corresponden a TensorRT bf16, batch 1, sobre RTX 4070 SUPER, solo red; no incluyen NMS en el caso de YOLO. La precision se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 25,9 M de parametros en bf16 el peso ocupa aproximadamente 52 MB, mas margen para activaciones a 640 px, lo que cabe holgadamente en cualquier GPU moderna (estimacion orientativa, no un dato publicado).
- GPU recomendadas: la medicion de latencia publicada se realizo en RTX 4070 SUPER con TensorRT bf16. Cualquier GPU deduccion con soporte TensorRT o PyTorch moderno podria ejecutarlo; no se declaran datos para A100, H100 ni otras.
- Cabe en GPU de consumo: si, con el tamano de red indicado (25,9 M de parametros) y latencias de milisegundos en RTX 4070 SUPER; no hay mediciones especificas para GPUs de gama baja.
- Opciones de despliegue: `ultralytics` en PyTorch, exportacion a TensorRT (utilizada para las mediciones). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: 1,94 ms por imagen y 515 FPS en TensorRT bf16, batch 1, RTX 4070 SUPER, excluyendo NMS.

## Comparativa con modelos similares

Alternativas del mismo zoo HIT-UAV, no son modelos publicos independientes sino comparados en la tabla del autor:

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia |
|---|---:|---:|---:|---:|---|
| **YOLOv8m (este)** | 25,9 M | 86,55 | 57,38 | 1,94 | AGPL-3.0 |
| YOLO11x | no disponible | 86,85 | 58,34 | 4,36 | no disponible en la informacion |
| YOLOv8n | no disponible | 86,86 | 57,94 | 0,44 | no disponible en la informacion |
| RF-DETR Medium | no disponible | 87,99 | 58,48 | 2,45 | no disponible en la informacion |
| YOLO26m | no disponible | 89,34 | 60,45 | 1,74 | no disponible en la informacion |

En la comparativa, YOLOv8m queda por debajo de YOLO26m, RF-DETR Large/Medium y YOLOv8n en mAP@50, pero mantiene un recall competitivo (86,22 %) y una latencia similar a RF-DETR Medium. Para el detalle de los modelos alternativos, consultar la tabla del zoo completo en la model card.

## Limitaciones y advertencias

- Entrenado exclusivamente con imagenes termicas infrarrojas de UAV; no se ha probado con imagenes RGB ni con otras camaras termicas.
- El split oficial de HIT-UAV reparte fotogramas del mismo vuelo entre train y test, por lo que en vuelos nuevos los resultados seran previsiblemente inferiores a los declarados.
- La clase `OtherVehicle` es muy escasa (102 de 17.518 cajas de train y 34 de 4.780 de test) y concentra un cuarto del mAP; las diferencias pequenas entre modelos pueden deberse solo a esta clase.
- El tamano mediano de objeto es de unos 20 px de ancho: objetos mas pequenos o a mayor altitud pueden quedar fuera del regimen de entrenamiento.
- Riesgo de alucinacion / falsos positivos: no se aporta AUC ni curvas de precision-recall independientes; la precision de 90,2 % y el recall de 86,22 % son al umbral de mejor F1 y en el mismo split que el entrenamiento.
- Licencia AGPL-3.0: cualquier uso, modificacion o distribucion del modelo o de obra derivada debe respetar las obligaciones copyleft de la AGPL, lo que puede afectar a integraciones propietarias o en servicios de red.
- El dataset HIT-UAV es CC BY 4.0: debe acreditarse a sus autores.
- Los numeros de benchmark no estan verificados (`verified: false` en el model-index) y la precision se midio en PyTorch, no en el motor bf16 usado para latencias.
- El video de demostracion incluye fotogramas presentes en el conjunto de entrenamiento, por lo que no es una evaluacion independiente.
- Cero descargas y cero likes en el momento de la consulta: no existe validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hituav-yolov8m
- Dataset HIT-UAV: https://huggingface.co/datasets/dronefreak/HIT-UAV
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Articulo del dataset HIT-UAV: https://doi.org/10.1038/s41597-023-02066-6
