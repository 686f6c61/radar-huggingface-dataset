# dronefreak/uavdt-yolov8m

## Resumen

`dronefreak/uavdt-yolov8m` es un detector de objetos YOLOv8m afinado por el usuario `dronefreak` sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Detection and Tracking), orientado a la deteccion de vehiculos en imagenes aereas captadas por drones. El modelo parte de los pesos preentrenados de Ultralytics YOLOv8 y se ha reentrenado con el pipeline DetectionBench, un recetario comun empleado por el autor para comparar distintas familias de detectores sobre el mismo split de evaluacion.

El modelo cuenta con 25,9 millones de parametros y se distribuye en formato PyTorch (`best.pt`) compatible con la libreria Ultralytics, con pesos tambien en `safetensors` segun los metadatos del repositorio (0,2 GB). Su tarea es la deteccion de tres clases: `car`, `truck` y `bus`. El interes practico radica en que el autor publica resultados comparativos homogeneos frente a YOLO26, YOLOv9, YOLOv10, YOLOv11 y RF-DETR, lo que permite situar el rendimiento relativo del modelo dentro del regimen de objetos muy pequenos (mediana de caja de 0,14 % del area de la imagen).

Los resultados absolutos son modestos (mAP@50 de 31,42 % y mAP@50-95 de 18,8 % en el split de test a 1024 px). El propio autor advierte de que las cifras deben leerse como una comparacion relativa entre arquitecturas y no como un detector listo para produccion, debido al desequilibrio extremo de clases y a la correlacion temporal de los fotogramas del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (detector de una etapa, CNN con cuello PAN-FPN y cabeza de deteccion sin anclas) |
| Parametros totales | 25.891.177 (25,9 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; no maneja contexto textual) |
| Tipos de cuantizacion | No disponibles en la informacion proporcionada |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y `safetensors` |
| Libreria | Ultralytics |
| Tarea (pipeline) | object-detection |
| Clases | car, truck, bus |
| Dataset de entrenamiento | dronefreak/UAVDT |
| Modelo base | Ultralytics/YOLOv8 (fine-tuning) |
| FLOPs | 202,0 B a 1024 px |
| Latencia declarada | 4,16 ms (240 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |
| Descargas en el Hub | 319 |
| Fecha de creacion | 2026-09-18 |
| Ultima actualizacion | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv8 en su variante media (m), un detector de una etapa que combina un backbone convolucional con un cuello de tipo PAN-FPN y una cabeza de deteccion sin anclas. Los pesos se inicializan a partir de Ultralytics/YOLOv8 y se reentrenan sobre el dataset UAVDT usando DetectionBench, el pipeline del autor que aplica una misma receta a toda la familia de modelos comparados.

El entrenamiento declarado se ejecuto durante 30 epocas (con parada temprana en la epoca 11, paciencia 8), batch automatico, resolucion de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. La configuracion es deliberadamente simple y homogenea para permitir comparaciones justas entre familias.

El autor documenta varias caracteristicas del regimen de datos que afectan directamente al entrenamiento. El split de validacion se separa de las secuencias de entrenamiento por secuencia completa, no por fotograma, para evitar fuga de datos. La densidad de instancias por imagen varia entre splits (15,7 en train, 28,0 en valid y 22,7 en test), lo que hace que las metricas de validacion no sean directamente predictivas de las de test. No se mencionan tecnicas de aumento de datos especificas ni uso de decodificacion especulativa ni atencion lineal.

## Capacidades

- Deteccion de objetos en imagenes aereas de vehiculos de tres clases: `car`, `truck` y `bus`.
- Deteccion de objetos de tamano muy pequeno: la mediana de caja ocupa solo el 0,14 % del area de la imagen (media 0,26 %).
- Inferencia de alta velocidad declarada: 240 FPS en TensorRT bf16 sobre RTX 4070 SUPER (solo red, sin postprocesado NMS).
- Integracion nativa con la libreria Ultralytics: carga por `YOLO(...)` y prediccion con `model.predict(...)`.
- Compatibilidad con exportacion a formatos de despliegue de Ultralytics (ONNX, TensorRT, etc.), aunque el autor solo documenta explicitamente TensorRT bf16 para la medicion de latencia.
- No dispone de capacidades linguisticas, de tool calling, de agentes ni de razonamiento multi-paso, al ser un modelo de vision puro.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo detecta vehiculos en fotogramas de video captados por un UAV. Es adecuado para analisis de flujos vehiculares en escenarios de carretera donde el operador necesita un detector ligero y rapido (240 FPS declarados en GPU de consumo media).
- Analisis de congestion y conteo de vehiculos: al operar sobre fotogramas individuales o secuencias de video, permite estimar densidad de trafico por carril o zona. Su deteccion de objetos pequenos encaja con imagenes aerea a 1024 px.
- Investigacion academica en deteccion de objetos aerea: el modelo sirve como linea base reproducible gracias al pipeline DetectionBench y a los resultados comparativos publicados frente a YOLO26, YOLOv9, YOLOv10, YOLOv11 y RF-DETR.
- Prototipado rapido con Ultralytics: la carga mediante `hf_hub_download` + `YOLO(...)` permite integrarlo en scripts de investigacion en pocas lineas.
- Monitorizacion de infraestructura viaria en tiempo casi real: con una latencia de red de 4,16 ms en RTX 4070 SUPER, el modelo puede procesar flujos de video a alta cadencia para aplicaciones de observacion de carreteras.
- Integracion en pipelines de vision por computador con cuantizacion y exportacion: el modelo se puede exportar a TensorRT para despliegue embebido en estaciones terrestres o plataformas de borde, aunque la cuantizacion no esta documentada en la informacion disponible.
- Benchmarking interno de modelos de deteccion: el autor proporciona una tabla de 28 modelos comparados sobre el mismo split y la misma receta, util para validar integraciones de deteccion antes de adoptar una arquitectura en produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT, a 1024 px y evaluados con `val` de Ultralytics (conf 0.001, IoU 0.7). La precision y el recall se miden en la confianza de mejor F1.

| Metrica | Valor |
|---|---|
| mAP@50 | 31,42 % |
| mAP@50-95 | 18,8 % |
| Precision | 40,27 % |
| Recall | 37,79 % |
| Latencia | 4,16 ms (240 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red sin NMS |

Resultados por clase en el mismo split:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 71,24 | 39,93 |
| truck | 7,22 | 4,88 |
| bus | 15,8 | 11,6 |

Comparativa del zoo UAVDT publicado por el autor con la misma receta de DetectionBench (seleccion de modelos relevantes):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| **YOLOv8m (este modelo)** | **31,42** | **18,8** | **40,27** | **37,79** | **4,16** |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | no medido |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |

Las latencias de RF-DETR se midieron a 640 px; las de los modelos YOLO, a 1024 px. En YOLOv8, YOLOv9, YOLO11 y YOLO26 la latencia no incluye NMS. La precision y el recall siguen la convencion de mejor F1 de cada framework, por lo que las cifras de RF-DETR no son directamente comparables con las de YOLO.

La exactitud se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Para un modelo de 25,9 M de parametros en PyTorch fp32 se rondaria el orden de 0,1 GB solo en pesos, mas buffers de activacion que dependen de la resolucion (1024 px) y del batch; estas cifras no estan documentadas por el autor.
- GPU recomendadas: el autor reporta latencia sobre RTX 4070 SUPER (TensorRT bf16, batch 1, 4,16 ms). Para el resto de GPU (A100, H100, RTX 4090) no se aportan mediciones.
- Cabe en GPU de consumo: si, el modelo de 25,9 M de parametros es de tamano medio dentro de la familia YOLOv8 y cabe en GPU de consumo; la unica medicion publicada es sobre RTX 4070 SUPER.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT (documentada para la medicion de latencia en bf16), y por compatibilidad con Ultralytics, exportaciones a ONNX y otros formatos soportados por la libreria, aunque no estan verificadas en la informacion disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector.
- Latencia y throughput: 4,16 ms y 240 FPS declarados en red pura sin NMS, TensorRT bf16, batch 1, RTX 4070 SUPER, a 1024 px.

## Comparativa con modelos similares

Comparacion con alternativas del mismo zoo UAVDT, mismo split y misma receta DetectionBench:

| Modelo | Parametros | Contexto | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| YOLOv8m (este modelo) | 25,9 M | No aplica | 31,42 | 18,8 | 4,16 | AGPL-3.0 | Hugging Face / Ultralytics |
| YOLO26m | No disponible | No aplica | 33,43 | 19,56 | 4,03 | No disponible | Referencia del zoo UAVDT |
| RF-DETR Medium | No disponible | No aplica | 33,28 | 20,54 | 2,43 (a 640 px) | No disponible | Referencia del zoo UAVDT |
| YOLOv9s | No disponible | No aplica | 31,82 | 18,71 | 2,35 | No disponible | Referencia del zoo UAVDT |
| YOLO11m | No disponible | No aplica | 30,47 | 17,71 | 3,95 | No disponible | Referencia del zoo UAVDT |

YOLO26m y RF-DETR Medium superan a YOLOv8m en mAP@50 (33,43 y 33,28 frente a 31,42) con latencias comparables o inferiores. RF-DETR Medium tambien supera el rendimiento de YOLOv8m en precision (73,03 frente a 40,27) y recall (70,03 frente a 37,79), aunque las convenciones de medicion de F1 pueden diferir entre frameworks. YOLOv9s obtiene un mAP@50 ligeramente superior (31,82) con una latencia menor (2,35 ms frente a 4,16 ms). No hay datos de parametros ni licencias para las alternativas del zoo en la informacion disponible.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` concentra el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son raros. El mAP@50 de `truck` es solo 7,22 y el de `bus` 15,8, frente a 71,24 de `car`.
- Objetos muy pequenos: la mediana de caja ocupa el 0,14 % del area de imagen (media 0,26 %), un regimen dificil donde todos los modelos evaluados obtienen mAP absolutos bajos. El autor recomienda leer los resultados como comparacion relativa y no como detector de calidad de produccion.
- Correlacion temporal de fotogramas: las aproximadamente 40,7 k imagenes etiquetadas provienen de 50 secuencias de video, con fotogramas consecutivos casi duplicados. La diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes.
- Densidad distinta por split: 15,7 instancias/imagen en entrenamiento, 28,0 en validacion y 22,7 en test, por lo que la validacion no predice directamente el comportamiento en test.
- Dato con restriccion de uso: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion, por lo que el dataset no esta replicado en el Hub y debe obtenerse de la fuente oficial.
- Licencia AGPL-3.0: implica obligaciones copyleft que afectan al uso comercial y a la distribucion de software derivado, incluso a traves de red.
- Ausencia de datos de cuantizacion: no se documentan esquemas ni impactos de cuantizacion en la informacion disponible.
- Riesgo de sobreajuste al dominio: el modelo esta afinado para imagenes aereas de UAVDT; su comportamiento en otros dominios (camaras fijas, angulos terrestres, otras resoluciones) no esta documentado.
- Metricas no verificadas: los resultados declarados en el model-index llevan `verified: false`.
- Precision y recall de RF-DETR no comparables directamente con las de YOLO por diferencias en la convencion de mejor F1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov8m
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset UAVDT en el Hub: https://huggingface.co/datasets/dronefreak/UAVDT
- Modelo base Ultralytics/YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Demo (poster y video) en el repositorio del modelo: https://huggingface.co/dronefreak/uavdt-yolov8m/resolve/main/assets/demo_banner.mp4
