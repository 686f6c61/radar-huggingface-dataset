# dronefreak/hituav-yolov8s

## Resumen

`dronefreak/hituav-yolov8s` es un modelo de deteccion de objetos YOLOv8s (11,2 M de parametros) afinado sobre el conjunto de datos HIT-UAV, un corpus de imagenes termicas infrarrojas capturadas desde drones a altitudes de entre 60 y 130 metros. Lo publica el usuario `dronefreak` dentro de su zoo de modelos HIT-UAV del proyecto DetectionBench, y deriva del checkpoint preentrenado `Ultralytics/YOLOv8`.

El problema que resuelve es la deteccion de personas y vehiculos en imagen termica aerea de alta altitud, donde los objetos ocupan apenas unos 20 px de ancho de mediana. En el split de test alcanza 87,19 % de mAP@50 y 57,7 % de mAP@50-95, con 0,79 ms de latencia por imagen en TensorRT bf16 sobre una RTX 4070 SUPER (≈1258 FPS sin NMS).

Su relevancia radica en que forma parte de una comparativa reproducible (DetectionBench) con la misma receta de entrenamiento y evaluacion para toda la familia YOLO y RF-DETR, lo que permite elegir modelo por precision frente a latencia con cifras directamente comparables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (detector one-stage tipo CNN con cabeza anchor-free de Ultralytics) |
| Parametros totales | 11.157.180 (~11,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible en la model card; exportable a TensorRT bf16 y, mediante Ultralytics, a otros formatos de exportacion |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), etiquetado como `safetensors` en los metadatos del Hub |
| Entrada / resolucion | 640 px (evaluacion) |
| FLOPs | 28,6 B @ 640 px |
| Latencia | 0,79 ms (TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; sin NMS) |
| Clases | Person, Car, Bicycle, OtherVehicle |

## Arquitectura y entrenamiento

Se trata de la arquitectura YOLOv8 "small" de Ultralytics, un detector one-stage con backbone y cuello convolucionales y cabeza anchor-free de deteccion, afinado por transferencia desde `Ultralytics/YOLOv8`. El resultado es un checkpoint de 11,2 M de parametros que consume 28,6 GFLOPs por imagen a 640 px.

El ajuste fino se realizo con DetectionBench sobre el dataset HIT-UAV: 150 epocas configuradas con early stopping en la epoca 108, paciencia de 30 epocas, batch 16, entrada de 640 px, optimizador SGD con learning rate 0,01 y semilla 0. El dataset contiene 17.518 cajas de entrenamiento y 4.780 de test, repartidas en cuatro clases (Person, Car, Bicycle y OtherVehicle). No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, por no ser aplicables a un detector de vision.

## Capacidades

- Deteccion de objetos en imagenes termicas infrarrojas (espectro infrarrojo, sin informacion de color RGB) capturadas desde UAV a 60-130 m de altitud.
- Deteccion de cuatro clases: Person, Car, Bicycle y OtherVehicle.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase, con umbral ajustable (`conf`).
- Deteccion de objetos pequenos: la mediana de tamano objecto en el dataset es de unos 20 px de ancho.
- Integracion directa con la libreria `ultralytics` (`YOLO.predict`) y carga mediante `huggingface_hub`.
- Exportacion a motores TensorRT bf16 para despliegue de baja latencia.
- No soporta tool calling, agentes, capacidades multilingues, audio ni modo thinking: es un modelo estrictamente de vision.
- No hay evaluacion declarada sobre imagenes RGB ni sobre otras camaras termicas distintas de las de HIT-UAV.

## Casos de uso

- Vigilancia aerea con drones termicos: el modelo detecta personas y vehiculos sobre imagen infrarroja a 60-130 m, con una carga computacional de solo 28,6 GFLOPs por fotograma que permite procesar video en tiempo real a bordo.
- Busqueda y rescate nocturno: al operar sobre termica infrarroja y detectar personas con 92,73 % de mAP@50, resulta adecuado para localizar individuos en condiciones de baja visibilidad donde el RGB falla.
- Monitorizacion de trafico o perimetro con UAV: la clase Car alcanza 96,51 % de mAP@50, lo que permite contar y localizar vehiculos en vuelos de patrulla.
- Seguridad perimetral en infraestructuras criticas: combinado con inferencia en TensorRT bf16 a 0,79 ms por imagen, se puede desplegar en la propia aeronave para alertas en tiempo real sin enviar video a la nube.
- Analisis forense y post-vuelo de grabaciones termicas: procesamiento por lotes de fotogramas almacenados para reconstruir trayectorias y conteos de ocupacion.
- Investigacion en deteccion aerea de objetos pequenos: sirve como linea base reproducible dentro del zoo DetectionBench, con la misma receta que YOLO26, YOLO11 y RF-DETR, para comparar familias de modelos en un unico protocolo.
- Validacion de pipelines de vision en produccion: un detector rapido y ligero que cabe en GPU de consumo, util para prototipar sistemas de deteccion termica antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de HIT-UAV a 640 px, con `val` de Ultralytics (conf 0,001, IoU 0,7). Precision y recall se miden en la confianza de mejor F1. La exactitud se midio en PyTorch, no sobre el motor bf16. No estan verificados de forma independiente.

| Metrica | Valor |
|---|---:|
| mAP@50 | 87,19 % |
| mAP@50-95 | 57,70 % |
| Precision | 88,23 % |
| Recall | 85,42 % |
| Parametros | 11,2 M |
| FLOPs | 28,6 B @ 640 px |
| Latencia | 0,79 ms (TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS) |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Person | 92,73 | 50,64 |
| Car | 96,51 | 72,19 |
| Bicycle | 91,13 | 57,64 |
| OtherVehicle | 68,39 | 50,32 |

Comparativa del zoo HIT-UAV del autor (misma receta DetectionBench, test split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 89,34 | 60,45 | 90,93 | 86,11 | 1,74 |
| RF-DETR Large | 88,77 | 59,45 | 93,15 | 90,79 | 3,04 |
| RF-DETR Medium | 87,99 | 58,48 | 91,39 | 91,92 | 2,45 |
| YOLO26s | 87,76 | 58,63 | 87,77 | 83,47 | 0,87 |
| RF-DETR Small | 87,22 | 57,54 | 91,93 | 91,11 | 2,38 |
| **YOLOv8s** | **87,19** | **57,7** | **88,23** | **85,42** | **0,79** |
| YOLO26n | 87,13 | 56,5 | 89,07 | 84,73 | 0,53 |
| YOLOv8n | 86,86 | 57,94 | 88,64 | 84,35 | 0,44 |
| YOLO11x | 86,85 | 58,34 | 90,76 | 84,32 | 4,36 |
| YOLOv8m | 86,55 | 57,38 | 90,2 | 86,22 | 1,94 |
| YOLO11n | 86,4 | 56,95 | 87,92 | 81,66 | 0,46 |
| RF-DETR Nano | 85,83 | 56,74 | 91,52 | 90,73 | 2,33 |

Notas del autor sobre la comparativa: la latencia corresponde a TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO y RF-DETR Nano/Small/Medium a 640 px y RF-DETR Large a 704 px; no incluye NMS para los YOLO (RF-DETR no requiere NMS).

## Requisitos de hardware

- Al tratarse de un detector de 11,2 M de parametros y 28,6 GFLOPs por imagen, la VRAM requerida para inferencia es minima: aproximadamente 0,5-1 GB en PyTorch en precision completa, y menos en TensorRT bf16 o FP16.
- GPU recomendadas: cualquier GPU NVIDIA moderna es suficiente; el autor mide sobre una RTX 4070 SUPER. Para despliegue en servidor, una A100 o H100 no aportarian beneficio relevante por el cuello de botella de latencia, salvo por volumen de concurrencia.
- Cabe sobradamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4090 e incluso GPUs integradas modestas con inferencia por lotes pequenos.
- Opciones de despliegue: `ultralytics` (PyTorch nativo), exportacion a TensorRT, integracion con `huggingface_hub` para descarga del `.pt`, y despliegue en Jetson o equipos embebidos para UAVs.
- Rendimiento declarado: 0,79 ms por imagen (≈1258 FPS) en TensorRT bf16, batch 1, sobre RTX 4070 SUPER, sin contar NMS. El throughput real sera menor al anadir NMS, preprocesado y postprocesado.
- La latencia y throughput en CPU, Jetson u otras GPU no estan disponibles en la informacion suministrada.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLOv8s (este) | 11,2 M | 87,19 | 57,7 | 0,79 | AGPL-3.0 | Hugging Face (`dronefreak/hituav-yolov8s`) |
| YOLO26s | no disponible | 87,76 | 58,63 | 0,87 | no disponible | Zoo HIT-UAV del autor |
| YOLOv8n | no disponible | 86,86 | 57,94 | 0,44 | no disponible | Zoo HIT-UAV del autor |
| RF-DETR Small | no disponible | 87,22 | 57,54 | 2,38 | no disponible | Zoo HIT-UAV del autor |
| RF-DETR Medium | no disponible | 87,99 | 58,48 | 2,45 | no disponible | Zoo HIT-UAV del autor |

Observaciones: frente a YOLO26s y RF-DETR Small, YOLOv8s ofrece mAP similar con la menor latencia de la tabla (0,79 ms). Los RF-DETR logran recall notablemente mayor (≈91 %) a costa de una latencia 3 veces superior y sin necesidad de NMS. Los modelos de la familia YOLO "n" son mas rapidos pero ligeramente por debajo en mAP@50.

## Limitaciones y advertencias

- Solo entrenado con imagenes termicas infrarrojas de HIT-UAV capturadas por UAV a 60-130 m. No esta probado en imagenes RGB ni en otras camaras termicas, por lo que el rendimiento fuera de dominio puede degradarse significativamente.
- La clase `OtherVehicle` es muy escasa (102 de 17.518 cajas de entrenamiento y 34 de 4.780 de test) pero representa una cuarta parte del mAP; pequenas diferencias de mAP entre modelos pueden deberse solo a esa clase, por lo que conviene revisar los resultados por clase.
- El split oficial de HIT-UAV mezcla fotogramas del mismo vuelo entre entrenamiento y test, por lo que las puntuaciones obtenidas sobre vuelos nuevos probablemente sean mas bajas de lo reportado.
- Precision y recall dependen del umbral de confianza; los valores declarados corresponden al mejor F1. Ajustar a otro umbral cambia ambas cifras.
- La exactitud se midio en PyTorch y no sobre el motor TensorRT bf16 usado para medir latencia, por lo que puede existir una diferencia pequeña de precision en el motor desplegado.
- Latencia medida sin NMS; en produccion habra que anadir el coste de NMS y del preprocesado de imagen.
- Licencia AGPL-3.0: implica obligaciones de copyleft para uso en red y puede no ser adecuada para productos propietarios cerrados; revisar la implicacion legal antes de uso comercial.
- El dataset HIT-UAV tiene licencia CC BY 4.0, por lo que se debe dar credito a sus autores al utilizar el modelo.
- El video de demostracion usa clips publicados por los autores de HIT-UAV y algunos de sus fotogramas estan en el conjunto de entrenamiento, por lo que no constituye una prueba independiente.
- Modelo de vision sin capacidades de texto; no ofrece interpretabilidad, ni explicaciones en lenguaje natural, ni control por prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hituav-yolov8s
- Dataset HIT-UAV en Hugging Face: https://huggingface.co/datasets/dronefreak/HIT-UAV
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Paper HIT-UAV (Suo et al., Scientific Data, 2023): https://doi.org/10.1038/s41597-023-02066-6
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
