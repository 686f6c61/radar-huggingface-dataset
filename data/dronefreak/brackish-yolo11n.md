# dronefreak/brackish-yolo11n

## Resumen

Brackish YOLO11n es un modelo de deteccion de objetos especializado en fauna marina de aguas salobres, desarrollado por el usuario dronefreak como un ajuste fino (fine-tuning) del modelo base Ultralytics YOLO11n. El modelo se ha entrenado sobre el dataset Brackish Underwater, que contiene imagenes submarinas capturadas en el puente de Limfjord (Dinamarca) a nueve metros de profundidad, con seis clases: crab, fish, jellyfish, shrimp, small_fish y starfish

El modelo resuelve el problema de la deteccion automatica de organismos marinos en entornos submarinos con visibilidad variable, un caso de uso relevante para biologia marina, monitorizacion ecologica y sistemas de camaras subacuaticas. Con 2,6 millones de parametros, es un modelo extremadamente ligero (variante nano de YOLO11) que alcanza 98,87 de mAP@50 y 83,27 de mAP@50-95 en el split de test, con una latencia de 0,47 ms en TensorRT bf16 sobre una RTX 4070 SUPER.

Su relevancia actual radica en la combinacion de precision competitiva con un coste computacional minimo, lo que permite despliegue en Edge (Raspberry Pi, Jetson, drones subacuaticos). No obstante, el modelo esta entrenado con una unica camara y localizacion, por lo que su generalizacion a otros entornos no esta validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante nano), red neuronal convolucional de deteccion en una etapa |
| Parametros totales | 2.606.386 (2,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | No disponible (pesos en safetensors/PT; se menciona TensorRT bf16 en benchmarks) |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (best.pt en el repositorio) |
| Resolucion de entrada | 640 px (entrenamiento y evaluacion) |
| FLOPs | 6,6 B @ 640 px |
| Tarea | Object detection (deteccion de objetos) |
| Dataset de entrenamiento | dronefreak/Brackish (Brackish Underwater) |
| Modelo base | Ultralytics/YOLO11 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en su variante nano, una red convolucional de deteccion en una etapa que predice cajas delimitadoras y clases directamente desde la imagen en una unica pasada. La arquitectura YOLO11 introduce mejoras sobre versiones anteriores como mecanismos de atencion en cabezales y bloques C3k2, segun el analisis independiente citado (arXiv:2410.17725). El modelo tiene 2,6 millones de parametros y requiere 6,6 GFLOPs para una inferencia a 640 px.

El entrenamiento se realizo con el recipe de DetectionBench: 500 epocas, paciencia de 100, batch de 32, resolucion de 640 px, learning rate de 0,001 y semilla 0. El dataset Brackish Underwater se convirtio a formato YOLO mediante una exportacion de terceros (Roboflow), con imagenes pre-redimensionadas a 1920x1080. El dataset presenta un desequilibrio de clases severo: crab (34,6%) y small_fish (30,4%) representan aproximadamente dos tercios de las anotaciones, mientras que shrimp (1,46%) y jellyfish (1,82%) son clases raras. Aproximadamente el 15% de las imagenes no contienen objetos anotados (frames solo de fondo, por diseno del dataset). No se menciona el uso de RLHF ni tecnicas de alineacion, al tratarse de un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes submarinas de aguas salobres en seis clases: crab, fish, jellyfish, shrimp, small_fish y starfish.
- Inferencia en tiempo real gracias a su baja latencia (0,47 ms en TensorRT bf16, 2147 FPS en red sin NMS).
- Evaluacion con el framework Ultralytics (`val`) y exportacion a TensorRT bf16.
- Integracion sencilla mediante la libreria `ultralytics` y `huggingface_hub`.
- Capacidad de procesar imagenes a 640 px con un coste de 6,6 GFLOPs.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos de thinking. Es exclusivamente un modelo de vision por computador para deteccion.

## Casos de uso

- Monitorizacion ecologica subacuatica: el modelo puede desplegarse en camaras fijas subacuaticas para contar y clasificar automaticamente organismos marinos a lo largo del tiempo, gracias a su alta precision (98,76%) y recall (96,69%) en el dominio de entrenamiento.
- Sistemas de alerta temprana en acuicultura: deteccion en tiempo real de peces, camarones y medusas en instalaciones de cultivo, aprovechando la latencia de 0,47 ms que permite procesar video a mas de 2000 FPS en red.
- Investigacion en biologia marina: automatizacion del analisis de grabaciones submarinas para estudios de biodiversidad y abundancia, reduciendo el trabajo manual de anotacion.
- Despliegue en Edge para drones o ROV subacuaticos: con solo 2,6 M de parametros, el modelo cabe en dispositivos con recursos limitados (Jetson, Raspberry Pi) para inspeccion en tiempo real.
- Clasificacion de frames en pipelines de video: integracion en flujos de procesamiento de video para filtrar y etiquetar automaticamente secuencias con presencia de fauna marina.
- Prototipado rapido en proyectos de vision submarina: como punto de partida (fine-tuning) para nuevos entornos o especies, dado que comparte el recipe de DetectionBench y esta disponible en el zoo de modelos Brackish.
- Analisis de visibilidad variable: el modelo se entreno con imagenes de visibilidad variable (incluyendo frames sin objetos), lo que lo hace adecuado para escenarios con condiciones de imagen cambiantes aunque limitado a un unico entorno.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test del dataset Brackish Underwater (640 px, Ultralytics `val`, conf 0.001, IoU 0.7; precision/recall al mejor F1; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS):

| Metrica | Valor |
|---|---|
| mAP@50 | 98,87% |
| mAP@50-95 | 83,27% |
| Precision | 98,76% |
| Recall | 96,69% |
| Parametros | 2,6 M |
| FLOPs | 6,6 B @ 640 px |
| Latencia | 0,47 ms (2147 FPS) |

Comparativa con otros modelos del zoo Brackish (mismo recipe y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLOv8s | 99,3 | 85,65 | 99,36 | 98,53 | 0,79 |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 | 1,93 |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 | 0,86 |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 | 0,53 |
| YOLO11x | 98,89 | 86,3 | 98,84 | 98,25 | 4,32 |
| **YOLO11n (este modelo)** | **98,87** | **83,27** | **98,76** | **96,69** | **0,47** |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 | 1,73 |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 | 0,44 |

Resultados por clase del modelo YOLO11n:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,5 | 91,03 |
| fish | 99,4 | 87,55 |
| jellyfish | 97,02 | 72,19 |
| shrimp | 99,48 | 77,1 |
| small_fish | 98,31 | 72,61 |
| starfish | 99,5 | 99,17 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita, pero con 2,6 M de parametros el modelo ocupa unos pocos MB en memoria (el repositorio indica tamano de 0,0 GB, inferior a 0,05 GB).
- GPU recomendadas: RTX 4070 SUPER (medicion oficial), cualquier GPU consumer moderna es suficiente; tambien funciona en CPU para inferencia no critica.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, e incluso en dispositivos Edge (Jetson, Raspberry Pi) y CPU.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT (bf16 medido), ONNX y otros formatos soportados por Ultralytics.
- Latencia y throughput estimados: 0,47 ms y 2147 FPS en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS). La precision se midio en PyTorch, no en el motor bf16.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Parametros | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLO11n (este modelo) | 98,87 | 83,27 | 2,6 M | 0,47 | AGPL-3.0 | Hugging Face |
| YOLOv8n | 98,41 | 83,01 | No disponible | 0,44 | AGPL-3.0 (Ultralytics) | Zoo Brackish |
| YOLO26n | 98,95 | 83,66 | No disponible | 0,53 | No disponible | Zoo Brackish |
| YOLO11x | 98,89 | 86,30 | No disponible | 4,32 | AGPL-3.0 | Zoo Brackish |
| YOLOv8s | 99,3 | 85,65 | No disponible | 0,79 | AGPL-3.0 (Ultralytics) | Zoo Brackish |

YOLO11n se posiciona como la opcion mas rapida del zoo (0,47 ms) con una precision intermedia: supera a YOLOv8n en mAP@50 y mAP@50-95, pero queda por debajo de variantes mas grandes como YOLOv8s, YOLOv8m, YOLO26s y YOLO11x en mAP, a cambio de una latencia muy inferior (hasta 9x menor que YOLO11x).

## Limitaciones y advertencias

- Sesgo de dominio: todas las imagenes provienen de una unica camara fija a 9 metros de profundidad en el puente de Limfjord (Dinamarca). La generalizacion a otras camaras, localizaciones o tipos de agua (salobre vs. marina/ dulce) no esta validada.
- Desequilibrio de clases severo: crab (34,6%) y small_fish (30,4%) dominan las anotaciones; shrimp (1,46%) y jellyfish (1,82%) son raras, por lo que la precision en clases minoritarias se mide sobre pocos ejemplos (jellyfish obtiene 72,19 de mAP@50-95 y small_fish 72,61).
- Aproximadamente el 15% de las imagenes no tienen objetos anotados (frames solo de fondo por diseno del dataset).
- Procedencia en dos saltos: el dataset se convirtio a formato YOLO mediante una exportacion de terceros (Roboflow), no directamente desde la publicacion original; las imagenes estan pre-redimensionadas a 1920x1080.
- Licencia AGPL-3.0: implica obligaciones de codigo abierto (share-alike) para uso comercial y distribucion; revisar implicaciones antes de uso en produccion. El dataset Brackish es CC BY-SA 4.0 (atribucion y share-alike).
- Riesgo de alucinacion/falsos positivos en entornos fuera de dominio, dado el entrenamiento limitado a una unica localizacion.
- Los resultados de precision se midieron en PyTorch, no en el motor TensorRT bf16; pueden variar en despliegue.
- No es un modelo linguistico: no soporta texto, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/brackish-yolo11n
- Dataset: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de analisis de YOLO11: https://arxiv.org/abs/2410.17725
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Paper del dataset Brackish (Pedersen et al., CVPR Workshops 2019): no disponible como enlace directo en la informacion proporcionada.
