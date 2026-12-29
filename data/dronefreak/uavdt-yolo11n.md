# dronefreak/uavdt-yolo11n

## Resumen

`dronefreak/uavdt-yolo11n` es un modelo de deteccion de objetos derivado de Ultralytics YOLO11n (la variante nano de la familia YOLO11) y ajustado mediante fine-tuning sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Detection and Tracking), un benchmark de vision aerea con imagenes captadas desde drones. Lo publica el usuario `dronefreak` como parte de un zoo de modelos comparados bajo una receta unica denominada DetectionBench, con el objetivo de ofrecer una referencia reproducible para deteccion de vehiculos (coche, camion, autobus) en imagenes aereas de vigilancia de trafico.

El modelo cuenta con 2.605.801 parametros y consume 16,9 GFLOPs a una resolucion de entrada de 1024 px. Su interes practico radica en el regimen de objetos extremadamente pequenos: la caja mediana ocupa solo un 0,14 % del area de la imagen, lo que convierte a UAVDT en un escenario dificil donde los valores absolutos de mAP son bajos y la utilidad principal es la comparacion relativa entre arquitecturas. Con 0,89 ms de latencia por imagen en TensorRT bf16 sobre una RTX 4070 SUPER, es el modelo mas rapido del zoo publicado, lo que lo hace candidato a pipelines de inferencia en tiempo real sobre video aereo.

La relevancia actual del modelo es doble: por un lado, sirve como linea base ligera dentro de una comparativa amplia de detectores (YOLO26, RF-DETR, YOLOv9, YOLOv10, YOLOv8) evaluados con la misma receta; por otro, ilustra las limitaciones reales de los detectores de objetos pequenos en imagenes de drone, con metricas desglosadas por clase y advertencias explicitas del autor sobre desequilibrio de clases y correlacion entre fotogramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (detector de objetos de una etapa, familia Ultralytics YOLO11) |
| Parametros totales | 2.605.801 (2,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (evaluado en PyTorch fp y TensorRT bf16 segun el autor) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (repo Hub) y `best.pt` para Ultralytics; metadatos de libreria: ultralytics / pytorch |
| Resolucion de evaluacion | 1024 px |
| Carga computacional | 16,9 GFLOPs a 1024 px |
| Modelo base | Ultralytics/YOLO11 |
| Dataset de entrenamiento | dronefreak/UAVDT (UAVDT) |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de YOLO11n, la variante nano de la familia YOLO11 de Ultralytics, un detector de objetos de una etapa basado en una red troncal CNN con modulos de agregacion de caracteristicas y cabezas de deteccion sin post-procesado NMS en las variantes mas recientes. La informacion proporcionada no detalla la composicion interna de capas ni los bloques especificos de YOLO11n, por lo que esos detalles quedan como no disponibles.

El entrenamiento se realizo con la receta DetectionBench sobre el conjunto UAVDT: 30 epocas planificadas con parada temprana en la epoca 21 (paciencia 8), batch automatico, resolucion de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. La evaluacion se hizo con la funcion `val` de Ultralytics a 1024 px con confianza 0,001 e IoU 0,7; las cifras de precision y recall corresponden al mejor F1. No se documenta en la informacion disponible el uso de tecnicas de aumento de datos, destilacion, RLHF/DPO (no aplica a vision) ni decodificacion especulativa.

## Capacidades

- Deteccion de objetos en imagenes aereas captadas desde drones (UAV), con las clases `car`, `truck` y `bus`.
- Deteccion de objetos muy pequenos: la caja mediana del dataset ocupa el 0,14 % del area de la imagen.
- Inferencia de alta velocidad: 0,89 ms por imagen (1120 FPS) en TensorRT bf16, batch 1, red neuronal sin NMS.
- Integracion directa con Ultralytics YOLO y el Hub de Hugging Face mediante `hf_hub_download` y `YOLO(...).predict(...)`.
- Exportacion a TensorRT bf16 documentada por el autor.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling ni agentes; es exclusivamente un detector de objetos.
- Capacidades multilingues: no aplica.

## Casos de uso

- Vigilancia de trafico aereo en tiempo real: el modelo puede procesar flujos de video de drones a 1120 FPS en red sobre una RTX 4070 SUPER, lo que permite analizar varios flujos simultaneamente con margen para el post-procesado y el NMS.
- Deteccion de vehiculos en imagenes de satelite o dron de baja altitud: util como primera etapa en pipelines de conteo de coches en carreteras o parkings, aprovechando que la clase `car` alcanza 72,03 de mAP@50.
- Linea base para investigacion en deteccion de objetos pequenos: su bajo coste computacional (16,9 GFLOPs a 1024 px) y su receta publica permiten reproducir y comparar nuevos metodos contra un punto de referencia bien documentado.
- Sistemas embebidos y Edge AI: con 2,6 M de parametros y 0,89 ms de latencia, el modelo puede desplegarse en dispositivos con recursos limitados (Jetson, GPUs de consumo) para procesamiento a bordo de drones.
- Filtrado previo en pipelines de analitica de video: usar el detector nano para descartar fotogramas sin vehiculos antes de pasar a modelos mas grandes o a etapas de reconocimiento (OCR de matricula, re-identificacion).
- Estudio comparativo de arquitecturas: el zoo publicado por el autor incluye 26 modelos evaluados con la misma receta, por lo que este modelo sirve para analizar el compromiso velocidad/precision dentro de la familia YOLO11 frente a YOLO26 y RF-DETR.
- Prototipado rapido en entornos de investigacion con UAVDT: la carga directa desde Hughes Face y la compatibilidad con Ultralytics permiten tener un detector funcional en pocas lineas de codigo.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card, sin verificacion externa) sobre el split de test de UAVDT a 1024 px:

| Metrica | Valor |
|---|---:|
| mAP@50 | 28,56 |
| mAP@50-95 | 16,3 |
| Precision | 38,04 |
| Recall | 32,26 |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 72,03 | 39,23 |
| truck | 5,89 | 3,86 |
| bus | 7,78 | 5,81 |

Comparativa dentro del zoo UAVDT del autor (misma receta DetectionBench, latencia en TensorRT bf16 sobre RTX 4070 SUPER, red sin NMS):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO11n (este modelo) | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |

Nota del autor: la latencia del zoo se mide para YOLO a 1024 px y para RF-DETR a 640 px; el NMS de YOLOv8, YOLOv9, YOLO11 y YOLO26 no esta incluido. La precision se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 2,6 M de parametros y 16,9 GFLOPs a 1024 px, el modelo es muy ligero y cabe en cualquier GPU de consumo actual.
- GPU recomendadas: la medicion oficial usa una RTX 4070 SUPER (TensorRT bf16, batch 1). Por su tamano, funciona en cualquier GPU NVIDIA moderna (RTX 3060 en adelante); GPUs de datacenter (A100, H100) solo tendrian sentido para procesar muchos flujos en paralelo.
- Cabe en consumer GPU: si; tambien en dispositivos embebidos tipo Jetson, aunque la informacion no aporta mediciones especificas.
- Opciones de despliegue: Ultralytics (PyTorch) y TensorRT bf16 (documentado por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: 0,89 ms por imagen (1120 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, red neuronal sin incluir NMS.

## Comparativa con modelos similares

Modelos del mismo zoo UAVDT (misma receta, mismo split de test):

| Modelo | mAP@50 | mAP@50-95 | Latencia (ms) | Parametros | Licencia |
|---|---:|---:|---:|---:|---|
| YOLO11n (este modelo) | 28,56 | 16,3 | 0,89 | 2,6 M | AGPL-3.0 |
| YOLO11s | 29,1 | 17,16 | 1,69 | no disponible | AGPL-3.0 |
| YOLO26n | 28,88 | 16,79 | 0,98 | no disponible | no disponible |
| YOLOv8n | 27,8 | 15,34 | 0,83 | no disponible | no disponible |
| RF-DETR Nano | 32,78 | 20,31 | 2,31 | no disponible | no disponible |

La informacion proporcionada no incluye parametros, licencias ni contextos de los modelos comparados fuera de los del zoo, por lo que la comparativa se limita a las metricas y latencias declaradas por el autor.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` concentra el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son minoritarias. El rendimiento en estas dos clases es muy bajo (5,89 y 7,78 de mAP@50) y se mide sobre muy pocos ejemplos.
- Objetos extremadamente pequenos: la caja mediana ocupa solo el 0,14 % del area de la imagen (media 0,26 %). Los valores absolutos de mAP son bajos para todas las arquitecturas y deben leerse como comparacion relativa, no como calidad de produccion.
- Correlacion entre fotogramas: las ~40,7k imagenes etiquetadas provienen de 50 secuencias de video, por lo que hay fotogramas casi duplicados. Las 50 secuencias solo de tracking de UAVDT no tienen etiquetas de deteccion y quedan excluidas. El split de validacion se separa por secuencia para evitar fuga de datos, pero la diversidad efectiva es muy inferior al numero de imagenes.
- Densidad distinta por split: 15,7 instancias/imagen en train, 28,0 en validacion y 22,7 en test, porque los splits contienen secuencias diferentes. Las metricas de validacion no predicen directamente las de test.
- Uso de los datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion, por lo que el dataset no se replica en el Hub y debe obtenerse de la fuente oficial.
- Riesgo de alucinacion: no aplica como tal en un detector, pero si existe riesgo de falsos positivos y falsos negativos, reflejado en la precision (38,04 %) y el recall (32,26 %) en test.
- Licencia AGPL-3.0: impone obligaciones de copyleft en red para usos de produccion; hay que revisar el cumplimiento antes de integrarlo en productos comerciales.
- Restricciones de datos: el uso del modelo esta ligado a las condiciones del dataset UAVDT, que prohiben la redistribucion y limitan el uso a investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11n
- Dataset UAVDT: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Paper referenciado (arXiv 2410.17725): https://arxiv.org/abs/2410.17725
- Demo (video): https://huggingface.co/dronefreak/uavdt-yolo11n/resolve/main/assets/demo_banner.mp4
