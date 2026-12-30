# dronefreak/rareplanes-yolov8s

## Resumen

rareplanes-yolov8s es un modelo de deteccion de objetos YOLOv8s afinado por el usuario dronefreak sobre el conjunto de datos RarePlanes, orientado a la deteccion de aeronaves en imagenes satelitales de muy alta resolucion (WorldView-3, RGB, 0,31-0,40 m por pixel). El modelo parte de los pesos preentrenados de Ultralytics YOLOv8 y se entrena con la receta del proyecto DetectionBench, un marco de evaluacion comun para comparar familias de detectores sobre el mismo split de test.

Con 11,2 millones de parametros y 28,6 GFLOPs a 640 px, es un detector pequeno pensado para inferencia de baja latencia (0,79 ms por imagen en TensorRT bf16 sobre una RTX 4070 SUPER, sin NMS). Sobre el split de test de RarePlanes alcanza un mAP@50 de 68,08 % y un mAP@50-95 de 55,7 %, con 68,87 % de precision y 67,88 % de recall.

Su relevancia actual es doble: por un lado, ofrece una linea base ligera y reproducible para deteccion de aeronaves en imagenes aereas; por otro, forma parte de un zoo de modelos (RF-DETR, YOLO26, YOLO11, YOLOv8) evaluados con la misma receta, lo que permite comparar arquitecturas con criterios homogeneos. La licencia AGPL-3.0 del codigo de Ultralytics y la CC BY-SA 4.0 del dataset condicionan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (detector de una etapa, familia Ultralytics YOLOv8) |
| Parametros totales | 11.158.341 (11,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; la latencia publicada se midio con TensorRT bf16 |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | AGPL-3.0 (pesos y codigo Ultralytics); dataset RarePlanes CC BY-SA 4.0 |
| Formato de pesos | safetensors y best.pt (PyTorch/Ultralytics); el repo ocupa 0,0 GB |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Dataset de entrenamiento | dronefreak/RarePlanes |
| Modelo base | Ultralytics/YOLOv8 |
| Coste computacional | 28,6 GFLOPs a 640 px |
| Latencia publicada | 0,79 ms (1260 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |

## Arquitectura y entrenamiento

El modelo es un YOLOv8s estandar de Ultralytics, un detector de una etapa con backbone y cabeza de deteccion acoplados, sin mecanismos de atencion especificos declarados en la informacion disponible. Se parte de los pesos preentrenados de Ultralytics/YOLOv8 y se realiza un ajuste fino supervisado sobre RarePlanes, un conjunto de imagenes satelitales WorldView-3 en RGB con resolucion de 0,31-0,40 m por pixel, dividido en teselas de 512x512.

La receta de entrenamiento declarada es de 150 epocas, batch 16, imagenes a 640 px, optimizador SGD con learning rate 0,01 y semilla 0. El autor indica que `best.pt` contiene los pesos de la ultima epoca, porque el split de validacion tiene solo 5 cajas para tres clases militares combinadas, insuficiente para seleccionar una mejor epoca. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el entrenamiento es puramente de deteccion supervisada con la receta de DetectionBench.

## Capacidades

- Deteccion de objetos en imagenes aereas y satelitales: localiza y clasifica aeronaves en siete clases (transporte/utilidad civil pequeno, mediano y grande; transporte/utilidad/AWAC militar; bombardero militar; caza/interceptor/ataque militar; entrenador militar).
- Salida de cajas delimitadoras con clase y confianza, compatible con la API `predict` de Ultralytics.
- Inferencia de baja latencia en GPU: 0,79 ms por imagen a 640 px en TensorRT bf16 sobre RTX 4070 SUPER.
- Modelo ligero (11,2 M parametros, 28,6 GFLOPs) apto para despliegue en entornos con recursos limitados.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues: es exclusivamente un detector de objetos.

## Casos de uso

- Monitorizacion de trafico aereo en bases militares: el modelo detecta y clasifica aeronaves militares (transporte, caza, entrenador) en teselas WorldView-3, permitiendo inventariar presencia de aeronaves en instalaciones a lo largo del tiempo.
- Auditoria de flotas comerciales en aeropuertos: las clases civiles de transporte/utilidad obtienen mAP@50 superior al 94 %, por lo que el modelo sirve para contar y localizar aeronaves comerciales en imagenes satelitales de alta resolucion.
- Analisis de imagenes de satelite para defensa y OSINT: integrado en un pipeline que descarga teselas y ejecuta inferencia por lotes, el modelo permite generar alertas sobre cambios en la ocupacion de pistas y plataformas.
- Procesamiento en el borde o en GPUs de consumo: con 11,2 M de parametros y 0,79 ms por imagen, es viable en GPUs consumer (por ejemplo RTX 4070 SUPER) para procesar grandes volumenes de teselas en tiempo casi real.
- Linea base para experimentos de investigacion: al compartir receta y evaluacion con el zoo de RarePlanes (RF-DETR, YOLO26, YOLO11), sirve como referencia reproducible para medir mejoras de arquitectura o datos.
- Prototipado rapido con Ultralytics: la API `YOLO(...).predict()` permite integrar el detector en notebooks o scripts en pocas lineas para validar hipotesis sobre deteccion de aeronaves antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de RarePlanes a 640 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1). No verificados por el Hub.

| Metrica | Valor |
|---|---:|
| mAP@50 | 68,08 % |
| mAP@50-95 | 55,7 % |
| Precision | 68,87 % |
| Recall | 67,88 % |
| mAP@50-95 en las 5 clases comunes | 71,4 % |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Small Civil Transport/Utility | 95,61 | 77,77 |
| Medium Civil Transport/Utility | 95,45 | 84,28 |
| Large Civil Transport/Utility | 94,14 | 83,42 |
| Military Transport/Utility/AWAC | 85,14 | 71,69 |
| Military Bomber | 8,75 | 4,61 |
| Military Fighter/Interceptor/Attack | 63,98 | 39,91 |
| Military Trainer | 33,52 | 28,22 |

Comparativa del zoo RarePlanes con la misma receta (latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Comunes | Latencia (ms) |
|---|---:|---:|---:|---:|---:|---:|
| RF-DETR Medium | 85,12 | 64,05 | 92,77 | 91,78 | 74,8 | 2,42 |
| RF-DETR Nano | 84,96 | 63,04 | 92,53 | 91,37 | 73,8 | 2,32 |
| RF-DETR Small | 84,48 | 61,02 | 91,12 | 92,57 | 73,9 | 2,38 |
| YOLO26s | 81,8 | 63,08 | 79,95 | 78,06 | 74,2 | 0,85 |
| RF-DETR Large | 80,2 | 62,81 | 92,22 | 92,54 | 75,3 | 3,04 |
| YOLO26m | 75,02 | 62,47 | 76,4 | 73,39 | 75,2 | 1,74 |
| YOLOv8m | 74,53 | 62,21 | 69,03 | 75,81 | 74,6 | 1,94 |
| YOLO26n | 70,84 | 56,47 | 84,88 | 64,33 | 69,9 | 0,53 |
| YOLOv8s (este modelo) | 68,08 | 55,7 | 68,87 | 67,88 | 71,4 | 0,79 |
| YOLOv8n | 65,56 | 52,92 | 81,76 | 59,17 | 69,0 | 0,44 |
| YOLO11n | 62,76 | 50,11 | 79,58 | 60,81 | 68,5 | 0,46 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 11,2 M de parametros y 28,6 GFLOPs a 640 px, el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU de referencia para las cifras publicadas: NVIDIA RTX 4070 SUPER con TensorRT bf16, batch 1, 0,79 ms por imagen (solo red, sin NMS).
- Cabe en GPU de consumo: si, por el tamano del modelo y la latencia reportada en una RTX 4070 SUPER; no se detallan cifras para otras consumer GPU.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT (la latencia publicada usa TensorRT bf16) y otros formatos soportados por Ultralytics; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision de este tipo.
- Latencia y throughput: 0,79 ms por imagen y 1260 FPS en red (sin NMS) sobre RTX 4070 SUPER, TensorRT bf16, batch 1. La exactitud se midio en PyTorch, no sobre el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 RarePlanes | mAP@50-95 RarePlanes | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---:|---|---|
| YOLOv8s (este modelo) | 11,2 M | 640 px | 68,08 | 55,7 | 0,79 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLOv8m | no disponible en la informacion | 640 px | 74,53 | 62,21 | 1,94 | AGPL-3.0 (familia Ultralytics) | zoo RarePlanes |
| YOLO26s | no disponible en la informacion | 640 px | 81,8 | 63,08 | 0,85 | no disponible | zoo RarePlanes |
| RF-DETR Medium | no disponible en la informacion | 640 px | 85,12 | 64,05 | 2,42 | no disponible | zoo RarePlanes |
| YOLOv8n | no disponible en la informacion | 640 px | 65,56 | 52,92 | 0,44 | AGPL-3.0 (familia Ultralytics) | zoo RarePlanes |

## Limitaciones y advertencias

- Riesgo de alucinacion / falsos positivos: precision y recall rondan el 68 %, por lo que en produccion conviene ajustar el umbral de confianza y validar con datos propios.
- Clases militares poco representadas: Bomber (4 cajas de test) y Trainer (10 cajas) tienen resultados muy bajos (mAP@50 de 8,75 % y 33,52 %), aunque cada una pesa un septimo del mAP global. En las cinco clases comunes el mAP@50-95 sube a 71,4.
- Seleccion de epoca: `best.pt` corresponde a la ultima epoca porque el split de validacion tiene solo 5 cajas para tres clases militares combinadas; no hay garantia de que sea la mejor epoca.
- Dominio limitado: entrenado con teselas satelitales WorldView-3 de 512x512 a 0,31-0,40 m por pixel; no se ha probado con fotos de dron ni con otras resoluciones.
- Objetos en bordes: las aeronaves cortadas en el borde de la tesela no se detectan correctamente.
- Diferencia entre escenas: las teselas de entrenamiento y test provienen de escenas distintas; las teselas de demo son del split de test y se eligieron por sus etiquetas, no por el rendimiento del modelo.
- Licencia AGPL-3.0 de Ultralytics: impone obligaciones de copyleft en el codigo que use el modelo; revisar implicaciones para uso comercial cerrado.
- Licencia del dataset RarePlanes CC BY-SA 4.0: obliga a atribuir a los autores y a compartir datos adaptados bajo la misma licencia.
- No hay datos publicados de sesgos demograficos ni de robustez frente a condiciones de iluminacion, nubes o angulos de vision distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rareplanes-yolov8s
- Dataset RarePlanes: https://huggingface.co/datasets/dronefreak/RarePlanes
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Demo (banner): https://huggingface.co/dronefreak/rareplanes-yolov8s/resolve/main/assets/demo_banner.mp4
- Articulo RarePlanes (WACV 2021): doi 10.1109/WACV48630.2021.00025
