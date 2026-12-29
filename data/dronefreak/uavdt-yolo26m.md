# dronefreak/uavdt-yolo26m

## Resumen

`dronefreak/uavdt-yolo26m` es un detector de objetos derivado de Ultralytics YOLO26m y ajustado (finetune) sobre el conjunto de datos UAVDT, un benchmark de imagenes aereas capturadas desde drones para la deteccion de vehiculos en escenarios de trafico y vigilancia. Lo publica el usuario `dronefreak` como parte de un zoo de modelos comparados bajo una misma receta de entrenamiento y evaluacion denominada DetectionBench.

El modelo cuenta con 21,83 millones de parametros (pesos en safetensors y best.pt, repositorio de 0,1 GB) y resuelve la deteccion de tres clases: coche, camion y autobus, en un regimen de objetos muy pequenos, donde la caja mediana ocupa solo el 0,14 % del area de la imagen. Se evalua a 1024 px y reporta 33,43 % de mAP@50 y 19,56 % de mAP@50-95 en el split de test.

Su relevancia actual radica en que encabeza el zoo UAVDT publicado por el autor en mAP@50 frente a variantes de YOLO26, YOLO11, YOLOv10, YOLOv9, YOLOv8 y RF-DETR, con una latencia de 4,03 ms (248 FPS) en TensorRT bf16 sobre RTX 4070 SUPER. La licencia es AGPL-3.0 y el conjunto de datos original es de uso exclusivamente investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26m (Ultralytics, red de una etapa), no disponible el detalle interno de capas en la informacion |
| Parametros totales | 21.833.706 (21,9 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 1024 px en evaluacion) |
| Tipos de cuantizacion | no disponible explicitamente; el autor reporta latencia con TensorRT bf16 |
| Idiomas soportados | no disponible (modelo de vision sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y best.pt (Ultralytics), repo de 0,1 GB |

## Arquitectura y entrenamiento

YOLO26m es un detector de objetos de una sola etapa de la familia Ultralytics YOLO26, del que este repositorio es un finetune. No se detalla en la informacion disponible la composicion interna de bloques ni si incorpora mecanismos especificos como attention lineal o decodificacion sin NMS. El modelo consume imagenes a 1024 px y produce detecciones de tres clases (car, truck, bus).

El ajuste se realizo con la receta DetectionBench: 30 epocas configuradas con parada anticipada en la 11 (paciencia 8), batch automatico, resolucion de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. El conjunto UAVDT contiene unas 40,7k imagenes etiquetadas procedentes de 50 secuencias de video, con fuerte desequilibrio de clases: coche supone el 94,6 % de las cajas, camion el 3,1 % y autobus el 2,3 %. Las 50 secuencias solo de seguimiento sin etiquetas de deteccion se excluyeron, y la validacion se separa por secuencia (no por fotograma) para evitar fuga de datos. No se menciona uso de RLHF/DPO ni de tecnicas de alineacion, algo ajeno a un detector.

## Capacidades

- Deteccion de objetos en imagenes aereas (UAV) de tres clases: car, truck y bus.
- Deteccion de objetos muy pequenos: la caja mediana ocupa el 0,14 % del area (media 0,26 %).
- Prediccion sobre imagenes de alta resolucion (1024 px) y, en el codigo de ejemplo, sobre imagenes individuales.
- Inferencia acelerada con TensorRT bf16 (latencia medida de 4,03 ms, 248 FPS, red sin NMS, en RTX 4070 SUPER).
- Integracion con la libreria Ultralytics (`YOLO` + `predict`) y descarga desde Hugging Face Hub.
- No soporta texto, razonamiento, codigo, matematica, audio ni tool calling/function calling: es un modelo puramente de vision.
- No se declaran capacidades multilingues ni de agentes.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo detecta coches, camiones y autobuses en imagenes a 1024 px, util para contar vehiculos o estimar densidad en carreteras monitorizadas desde plataformas aereas.
- Analisis posterior de vuelos (post-proceso de video): aplicando el detector fotograma a fotograma sobre grabaciones de UAV, con 248 FPS de red en GPU de gama media, se puede rastrear la evolucion del trafico en una zona.
- Investigacion comparativa de detectores: sirve como referencia reproducible en el zoo UAVDT para comparar familias YOLO y RF-DETR bajo la misma receta.
- Prototipado de sistemas de vision embebidos: con 21,9 M de parametros y 0,1 GB en disco, se puede desplegar en un equipo con GPU y verificar el pipeline Ultralytics antes de optimizar.
- Deteccion de infracciones o incidencias viales en imagenes aereas (vehiculos detenidos, congestion): la salida por clases permite filtros simples por tipo de vehiculo.
- Generacion de anotaciones asistidas para nuevos datasets aereos: usar sus detecciones como pre-etiquetado y revisar manualmente las clases minoritarias (camion, bus).
- Casos de monitoreo y analitica en tiempo casi real: con latencias de red de ~4 ms y frames independientes, es posible construir un pipeline de conteo en directo si la fuente de video lo soporta.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card, split de test a 1024 px, Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall a la confianza de mejor F1; no verificados):

| Metrica | Valor |
|---|---:|
| mAP@50 | 33.43 % |
| mAP@50-95 | 19.56 % |
| Precision | 38.14 % |
| Recall | 39.84 % |
| Parametros | 21.9 M |
| FLOPs | 193.0 B @ 1024 px |
| Latencia | 4.03 ms (248 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 73.75 | 40.42 |
| truck | 12.67 | 8.12 |
| bus | 13.88 | 10.14 |

Comparativa del zoo UAVDT publicado por el autor (mAP@50 / mAP@50-95 / Precision / Recall / latencia en ms):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia |
|---|---:|---:|---:|---:|---:|
| YOLO26m (este) | 33.43 | 19.56 | 38.14 | 39.84 | 4.03 |
| RF-DETR Medium | 33.28 | 20.54 | 73.03 | 70.03 | 2.43 |
| YOLO26s | 32.98 | 19.61 | 43.86 | 40.38 | 1.79 |
| RF-DETR Nano | 32.78 | 20.31 | 73.6 | 66.98 | 2.31 |
| YOLO26x | 32.65 | 19.22 | 41.85 | 38.19 | 10.0 |
| YOLO26l | 32.64 | 18.75 | 40.17 | 36.45 | 5.13 |
| RF-DETR Small | 32.62 | 20.21 | 73.83 | 71.63 | 2.37 |
| YOLOv9s | 31.82 | 18.71 | 39.83 | 38.12 | 2.35 |
| YOLOv8m | 31.42 | 18.8 | 40.27 | 37.79 | 4.16 |
| YOLO11m | 30.47 | 17.71 | 37.7 | 37.01 | 3.95 |
| YOLO26n | 28.88 | 16.79 | 33.14 | 35.66 | 0.98 |
| YOLOv8n | 27.8 | 15.34 | 35.42 | 33.61 | 0.83 |

Nota del autor: la latencia de RF-DETR se mide a 640 px, la de los modelos YOLO a 1024 px; la NMS de las familias YOLOv8/9/11/26 no esta incluida.

## Requisitos de hardware

- VRAM estimada: no publicada en la informacion disponible. Con 21,9 M de parametros (0,1 GB en disco en bf16/fp32), el modelo cabe con holgura en cualquier GPU con 4 GB o mas, incluso junto a buffers de inferencia a 1024 px.
- GPU recomendadas: el autor ha medido latencia en RTX 4070 SUPER con TensorRT bf16 (4,03 ms). Por tamano, tambien es adecuado para RTX 3060/4060/4090, T4, L4, A10G, A100 y H100, aunque no hay cifras de latencia para esas tarjetas.
- Cabe en GPU de consumo: si, con toda probabilidad en cualquier GPU consumer moderna (incluso integradas con soporte CUDA), dado el tamano de 21,9 M de parametros.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT (forma en que se mide la latencia), y en general los formatos de exportacion de Ultralytics (ONNX, etc., no detallados en la ficha). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: 4,03 ms y 248 FPS en RTX 4070 SUPER, batch 1, TensorRT bf16, red sin NMS. La precision se midio en PyTorch, no sobre el motor bf16.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| YOLO26m (este) | 33.43 | 19.56 | 38.14 | 39.84 | 4.03 | AGPL-3.0 | Hugging Face (este repo) |
| RF-DETR Medium | 33.28 | 20.54 | 73.03 | 70.03 | 2.43 | no disponible en la informacion | zoo del autor (no enlazado) |
| YOLO26s | 32.98 | 19.61 | 43.86 | 40.38 | 1.79 | AGPL-3.0 (heredada de Ultralytics) | zoo del autor |
| YOLO26x | 32.65 | 19.22 | 41.85 | 38.19 | 10.0 | AGPL-3.0 | zoo del autor |
| YOLOv8m | 31.42 | 18.8 | 40.27 | 37.79 | 4.16 | no disponible en la informacion | zoo del autor |
| YOLO11m | 30.47 | 17.71 | 37.7 | 37.01 | 3.95 | no disponible en la informacion | zoo del autor |

Observaciones del propio zoo: en mAP@50 este modelo lidera el ranking, pero RF-DETR Medium supera en mAP@50-95 (20,54 frente a 19,56) y en precision y recall (convenciones distintas por framework), y RF-DETR Nano (32,78 / 20,31) supera en mAP@50-95 a menor latencia. YOLO26s queda por detras en ambas metricas pero con latencia de 1,79 ms y menos de la mitad de parametros.

## Limitaciones y advertencias

- Desequilibrio severo de clases: car representa el 94,6 % de las cajas y las clases truck (3,1 %) y bus (2,3 %) se mediran sobre muy pocos ejemplos; los resultados por clase lo confirman (truck 12,67 % mAP@50, bus 13,88 % frente a car 73,75 %).
- Objetos muy pequenos: la caja mediana ocupa 0,14 % de la imagen; los valores absolutos de mAP son bajos para todas las arquitecturas y las cifras deben leerse como comparacion relativa, no como un detector listo para produccion.
- Fotogramas correlacionados: las ~40,7k imagenes provienen de 50 secuencias de video, con fotogramas casi duplicados; la diversidad efectiva es mucho menor que el conteo de imagenes indica.
- Diferencias de densidad entre splits: 15,7 instancias/imagen en train, 28,0 en val y 22,7 en test, por lo que las metricas de validacion no predicen directamente las de test.
- Licencia AGPL-3.0: impone obligaciones copyleft si se distribuye o se ofrece el modelo como servicio; revisar compatibilidad para uso comercial.
- Datos de solo investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion; no se replica en el Hub y hay que obtenerlo de la fuente oficial. Conviene revisar esto antes de aplicaciones comerciales.
- Riesgo de falsos positivos y negativos: precision y recall declaran ~38-40 %, bajos para un detector de vehiculos; la salida no debe tratarse como complejo no automatizado en entornos de seguridad.
- No hay verificación externa de los resultados: las metricas del model-index figuran como no verificadas y proceden del propio autor.
- Modelo de vision: no procesa lenguaje, por lo que no hay riesgo de alucinacion textual, pero tampoco capacidad de descripcion ni de razonamiento sobre las detecciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo26m
- Dataset UAVDT (autor): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Paper referenciado: https://arxiv.org/abs/2606.03748
- Demo (video): https://huggingface.co/dronefreak/uavdt-yolo26m/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/uavdt-yolo26m/resolve/main/assets/demo_banner_poster.jpg
