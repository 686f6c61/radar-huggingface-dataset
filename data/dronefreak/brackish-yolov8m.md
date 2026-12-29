# dronefreak/brackish-yolov8m

## Resumen

Brackish YOLOv8m es un modelo de deteccion de objetos en imagenes subacuaticas, especializado en fauna marina de aguas salobres, desarrollado por el usuario dronefreak. Se trata de un ajuste fino del detector YOLOv8m de Ultralytics sobre el dataset Brackish Underwater, un conjunto de imagenes capturado con una camara fija a 9 metros de profundidad en el puente de Limfjords (Dinamarca).

El modelo detecta seis clases concretas: cangrejo, pez, medusa, gamba, pez pequeno y estrella de mar. Con 25,9 millones de parametros y una latencia de red de 1,93 ms en TensorRT bf16 sobre una RTX 4070 SUPER, esta disenado para escenarios de vision por computador en tiempo real aplicados a biologia marina y monitorizacion ambiental.

Es relevante ahora porque demuestra un rendimiento muy alto en una tarea de nicho (mAP@50 de 99,19 % y mAP@50-95 de 86,04 % en el split de test) dentro de un zoo comparativo de varios detectores (YOLOv8, YOLO11 y YOLO26) evaluados con la misma receta de entrenamiento. Su licencia AGPL-3.0 y el origen del dataset (CC BY-SA 4.0) condicionan su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector de objetos de una etapa, red convolucional, base Ultralytics/YOLOv8) |
| Parametros totales | 25.892.914 (25,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de inferencia 640 px, imagenes de entrada redimensionadas a 1920x1080 en el dataset) |
| Tipos de cuantizacion | no disponible oficialmente; se reporta latencia con TensorRT bf16 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (dataset Brackish: CC BY-SA 4.0) |
| Formato de pesos | safetensors (repo en formato Hugging Face) y `best.pt` (PyTorch/Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de YOLOv8m, un detector de objetos de una sola etapa basado en redes convolucionales con un backbone CSPDarknet y cabezas de deteccion anclaje-libres. Consta de 25,9 millones de parametros y un coste computacional de 78,9 GFLOPs a 640 px. La arquitectura no incorpora mecanismos de atencion de secuencia ni estado recurrente; es un modelo puramente de vision para localizacion y clasificacion de objetos en imagenes.

El entrenamiento se realizo con la receta de DetectionBench: 500 epocas, paciencia de 100, batch de 32, resolucion de 640 px con escala automatica, tasa de aprendizaje de 0,001 y semilla 0. El dataset Brackish Underwater fue convertido a formato YOLO mediante una exportacion de terceros en Roboflow (no directamente desde la publicacion original de video anotado), e incluye imagenes preescaladas a 1920x1080. Aproximadamente el 15 % de las imagenes no contienen objetos anotados por diseno (fondos sin fauna dentro del esquema de visibilidad variable del dataset).

## Capacidades

- Deteccion de objetos en imagenes subacuaticas en seis clases: `crab`, `fish`, `jellyfish`, `shrimp`, `small_fish` y `starfish`.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase.
- Inferencia en tiempo real: latencia de red de 1,93 ms (518 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER.
- Compatible con la libreria Ultralytics (`YOLO`) para carga, prediccion y evaluacion.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (modelo de vision, no de lenguaje).
- Sin modo de pensamiento ni capacidades de audio o video nativas; el tratamiento de video se realiza cuadro a cuadro.

## Casos de uso

- Monitorizacion de fauna marina en tiempo real: el modelo procesa fotogramas de una camara subacuatica fija y detecta las seis clases de fauna a 518 FPS, adecuado para sistemas de conteo continuo en instalaciones de acuicultura o seguimiento ecologico.
- Investigacion en biologia marina: permite anotar automaticamente grandes volumenes de imagenes subacuaticas y acelerar estudios de abundancia y diversidad de especies en aguas salobres.
- Acuicultura y pesca sostenible: deteccion de medusas, gambas y peces pequenos en zonas de cultivo para alertas de proliferacion o control de biomasa.
- Vigilancia ambiental de infraestructuras: inspeccion de pilares de puentes, tuberias sumergidas o cascos que requieran deteccion de organismos incrustantes o fauna circundante.
- Sistemas embarcados con edge computing: su bajo coste (25,9 M de parametros y menos de 0,1 GB de pesos) permite desplegarlo en equipos de campo para procesar imagenes sin conexion a la nube.
- Generation de datasets etiquetados: el modelo puede usarse como preetiquetador automatico para reducir el esfuerzo manual en nuevos conjuntos de datos de fauna subacuatica, con validacion posterior humana.
- Comparativa de detectores en investigacion: al pertenecer a un zoo con evaluacion homogenea (YOLOv8, YOLO11, YOLO26), sirve como linea base para estudios comparativos de arquitecturas de deteccion en escenarios subacuaticos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test del dataset Brackish Underwater, a 640 px con la evaluacion `val` de Ultralytics (conf 0,001, IoU 0,7). Precision y recall se reportan en la confianza de mejor F1. Los valores no estan verificados (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP@50 (test) | 99,19 % |
| mAP@50-95 (test) | 86,04 % |
| Precision (test) | 98,69 % |
| Recall (test) | 98,71 % |
| Parametros | 25,9 M |
| FLOPs | 78,9 B @ 640 px |
| Latencia | 1,93 ms (518 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER |

Comparativa del zoo Brackish Underwater (todas las filas con la misma receta de DetectionBench):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLOv8s | 99,3 | 85,65 | 99,36 | 98,53 | 0,79 |
| **YOLOv8m** | **99,19** | **86,04** | **98,69** | **98,71** | **1,93** |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 | 0,86 |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 | 0,53 |
| YOLO11x | 98,89 | 86,3 | 98,84 | 98,25 | 4,32 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 | 0,47 |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 | 1,73 |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 | 0,44 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,5 | 95,2 |
| fish | 97,86 | 73,83 |
| jellyfish | 97,86 | 73,83 |
| shrimp | 99,5 | 79,27 |
| small_fish | 99,27 | 78,37 |
| starfish | 99,5 | 99,4 |

Nota: la fila de `fish` y `jellyfish` proviene del listado oficial; el autor reporta `fish` con 99,49 / 90,19 y `jellyfish` con 97,86 / 73,83, por lo que conviene contrastar con la tabla original de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,1 GB para pesos (25,9 M de parametros) mas overhead de activaciones; en bf16/FP16 el peso se reduce a la mitad.
- GPU recomendadas: RTX 4070 SUPER (la medida reportada por el autor para la latencia de 1,93 ms en TensorRT bf16), A100/H100 para cargas de mayor throughput, o cualquier GPU con soporte TensorRT para minimizar latencia.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM; el modelo es pequeno y no requiere GPU de centro de datos.
- Opciones de despliegue: Ultralytics (`YOLO.predict`), exportacion a TensorRT (formato medido), ONNX y, aunque no se documenta en la model card, el ecosistema Ultralytics permite otros formatos de exportacion.
- Latencia y throughput conocidos: 1,93 ms por imagen (518 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red neuronal (sin NMS). La precision se midio en PyTorch, no sobre el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv8m (este) | 25,9 M | 99,19 | 86,04 | 1,93 | AGPL-3.0 | Hugging Face, repo 0,1 GB |
| YOLOv8s (zoo Brackish) | no disponible en la info | 99,3 | 85,65 | 0,79 | AGPL-3.0 (Ultralytics) | mismo zoo |
| YOLO11x (zoo Brackish) | no disponible en la info | 98,89 | 86,3 | 4,32 | AGPL-3.0 (Ultralytics) | mismo zoo |
| YOLO26m (zoo Brackish) | no disponible en la info | 98,74 | 85,93 | 1,73 | no disponible | mismo zoo |

El YOLOv8m ofrece el segundo mejor mAP@50-95 del zoo (86,04 %) con una latencia intermedia; YOLO11x tiene mejor mAP@50-95 (86,3 %) pero cuesta mas del doble en latencia (4,32 ms). YOLOv8s es mas rapido (0,79 ms) con mAP@50 ligeramente superior pero mAP@50-95 inferior.

## Limitaciones y advertencias

- Sesgos y desequilibrio de clases: `crab` (34,6 %) y `small_fish` (30,4 %) concentran cerca de dos tercios de las cajas anotadas del entrenamiento, mientras que `shrimp` (1,46 %) y `jellyfish` (1,82 %) son clases raras; la precision en clases minoritarias se mide sobre muy pocos ejemplos.
- Generalizacion no probada: todo el material proviene de una unica camara fija a 9 metros de profundidad en el puente de Limfjords (Dinamarca). No se ha validado en otras camaras, ubicaciones ni tipos de agua (salobre frente a marina o dulce).
- Procedencia en dos saltos: el dataset se convirtio a formato YOLO mediante una exportacion de terceros en Roboflow y las imagenes se preescalaron a 1920x1080, lo que anade incertidumbre sobre la fidelidad respecto a la publicacion original.
- Riesgo de alucinacion o falsos positivos: como cualquier detector, puede generar detecciones espurias en imagenes con baja visibilidad o fondos sin fauna; aproximadamente el 15 % de las imagenes del dataset son fondos sin objetos anotados.
- Restricciones de licencia: el modelo se distribuye bajo AGPL-3.0, lo que impone obligaciones de copyleft para uso en red y puede limitar su integracion en productos propietarios. El dataset Brackish es CC BY-SA 4.0 (atribucion y share-alike).
- Caveat de medicion: la latencia se midio solo de la red (sin NMS) en TensorRT bf16; la precision se midio en PyTorch, no sobre el motor bf16.
- Sin capacidades linguisticas ni multimodales: no es un modelo de lenguaje; no admite tool calling, agentes ni razonamiento textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolov8m
- Dataset Brackish Underwater: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper original del dataset (Pedersen et al., CVPR Workshops 2019): no disponible como URL en la informacion proporcionada; citado como "Detection of Marine Animals in a New Underwater Dataset with Varying Visibility".
