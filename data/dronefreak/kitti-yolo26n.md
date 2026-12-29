# dronefreak/kitti-yolo26n

## Resumen

kitti-yolo26n es un modelo de deteccion de objetos basado en YOLO26n de Ultralytics y ajustado con la receta DetectionBench sobre el conjunto de datos KITTI de escenas de trafico urbano. Lo publica el usuario dronefreak en Hugging Face y su proposito es la deteccion de ocho clases de objetos relevantes para conduccion autonoma y sistemas avanzados de asistencia al conductor (ADAS): coche, ciclista, miscelaneo, peaton, persona sentada, tranvia, camion y furgoneta.

El modelo tiene 2.525.912 parametros (2,6 M) y opera sobre imagenes de hasta 1280 px, con un coste de 24,4 GFLOPs y una latencia declarada de 1,35 ms (743 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER, sin incluir NMS. Su relevancia actual radica en que ofrece un punto de partida ligero y reproducible para experimentos de deteccion en escenas de calle, con una receta de entrenamiento y evaluacion compartida con el resto del zoo de modelos KITTI del autor.

La licencia declarada en el Hub es AGPL-3.0, pero la model card advierte de que KITTI se distribuye bajo CC BY-NC-SA 3.0, restriccion que se hereda a cualquier modelo entrenado con ese conjunto de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), red de deteccion de objetos de una etapa |
| Parametros totales | 2.525.912 (2,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se reporta ejecucion en bf16 con TensorRT |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | agpl-3.0 en el Hub; el dataset KITTI es CC BY-NC-SA 3.0 (no comercial) |
| Formato de pesos | safetensors y best.pt (Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos YOLO26n de Ultralytics, afinado mediante la receta DetectionBench. El entrenamiento se realizo durante 100 epocas con parada temprana en la epoca 40, paciencia de 20, batch automatico, resolucion de entrada de 1280 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0.

El ajuste emplea el split estandar de la literatura de KITTI (Chen et al. 2015, 3DOP): 3.712 imagenes de entrenamiento y 3.769 de validacion. KITTI no dispone de etiquetas publicas para su conjunto de test real, por lo que todas las metricas se calculan sobre el split de validacion. Los fotogramas tienen una relacion de aspecto nativa inusual (aproximadamente 1242x375, cerca de 3,3:1), lo que provoca relleno vertical si se aplica un letterbox cuadrado.

## Capacidades

- Deteccion de objetos en escenas de calle sobre ocho clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia de alta velocidad: 1,35 ms por imagen (743 FPS) en TensorRT bf16, batch 1, a 1280 px, sin NMS.
- Integracion directa con la libreria Ultralytics mediante `YOLO(hf_hub_download(...))`.
- Salida con cajas delimitadoras y puntuaciones de confianza; incluye matriz de confusion normalizada en el repositorio.
- No dispone de capacidades de lenguaje, tool calling, agentes, vision multimodal ni audio.

## Casos de uso

- Prototipado de ADAS: el modelo detecta coches, peatones, ciclistas y camiones en fotogramas de camara frontal con latencia inferior a 2 ms, adecuado para validar pipelines de percepcion antes de pasar a modelos mayores.
- Investigacion academica en deteccion de trafico: sirve como linea base reproducible con receta y evaluacion publicadas, comparable con el resto de modelos del zoo KITTI del autor.
- Deteccion de peatones y ciclistas en entornos urbanos: las clases Pedestrian (mAP@50 de 64,65) y Cyclist (49,32) permiten experimentar con alertas de colision a baja velocidad.
- Analisis offline de grabaciones de trafico: el rendimiento de 743 FPS hace viable procesar grandes volumenes de video a 1280 px en una GPU de gama media-alta.
- Educacion y docencia en vision por computador: el flujo de carga via `huggingface_hub` y Ultralytics es minimo y el modelo cabe en cualquier GPU moderna.
- Benchmarking de frameworks: la model card ofrece latencias comparadas entre YOLO26, YOLO11, YOLOv9 y YOLOv8 bajo la misma receta, util para seleccionar familias de detectores.
- Sistemas de vigilancia de trafico en tranvias: la clase Tram (mAP@50 de 32,7) permite experimentar con deteccion especifica de este tipo de vehiculo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de KITTI a 1280 px, con la funcion `val` de Ultralytics (conf 0,001, IoU 0,7); precision y recall medidos en el mejor F1. No verificados por un tercero.

| Metrica | Valor |
|---|---|
| mAP@50 | 42,54 % |
| mAP@50-95 | 25,43 % |
| Precision | 48,62 % |
| Recall | 42,84 % |
| Parametros | 2,6 M |
| FLOPs | 24,4 B @ 1280 px |
| Latencia | 1,35 ms (743 FPS), TensorRT bf16, RTX 4070 SUPER, sin NMS |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| Car | 90,64 | 67,39 |
| Cyclist | 49,32 | 27,60 |
| Misc | 10,31 | 5,39 |
| Pedestrian | 64,65 | 29,31 |
| Person_sitting | 14,98 | 6,12 |
| Tram | 32,70 | 18,21 |
| Truck | 36,90 | 24,05 |
| Van | 40,84 | 25,35 |

Comparativa dentro del zoo KITTI del autor (misma receta, latencia TensorRT bf16 sin NMS):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---|---|---|---|---|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 |
| YOLO26n (este modelo) | 42,54 | 25,43 | 48,62 | 42,84 | 1,35 |
| YOLO11s | 42,00 | 25,10 | 47,27 | 43,71 | 2,49 |
| YOLOv8s | 41,99 | 25,20 | 49,02 | 43,66 | 2,54 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 | 6,33 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 | 2,65 |
| YOLOv9t | 41,60 | 25,73 | 48,30 | 44,20 | 1,96 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 | 3,32 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 | 6,51 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x | 39,18 | 23,60 | 46,28 | 41,69 | 16,23 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 2,6 M de parametros el peso en fp32 ocupa aproximadamente 10 MB, en bf16 unos 5 MB, y el pico real depende de la resolucion de entrada (1280 px) y del framework.
- GPU medidas: RTX 4070 SUPER, con 1,35 ms por imagen en TensorRT bf16, batch 1.
- Cabe en cualquier GPU de consumo actual; incluso GPUs integradas o Jetson pueden ejecutarlo, si bien la latencia no se ha publicado en esas plataformas.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT (medida por el autor), y en principio ONNX u otros formatos soportados por Ultralytics, aunque no se documentan en la model card.
- Latencia y throughput: 1,35 ms y 743 FPS por imagen en TensorRT bf16 sin NMS; el coste de NMS no se especifica.
- Precision medida en PyTorch, no sobre el motor bf16, segun advierte el autor.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (KITTI) | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n KITTI (este modelo) | 2,6 M | 42,54 | 1,35 | agpl-3.0 (Hub) / CC BY-NC-SA 3.0 (datos) | Hugging Face |
| YOLO26x KITTI | no disponible | 43,73 | 16,35 | agpl-3.0 | zoo DetectionBench |
| YOLO11s KITTI | no disponible | 42,00 | 2,49 | agpl-3.0 | zoo DetectionBench |
| YOLOv8s KITTI | no disponible | 41,99 | 2,54 | agpl-3.0 | zoo DetectionBench |
| YOLOv8n KITTI | no disponible | 40,11 | 1,18 | agpl-3.0 | zoo DetectionBench |

## Limitaciones y advertencias

- Restriccion de licencia: aunque el Hub indica AGPL-3.0, KITTI es CC BY-NC-SA 3.0 (no comercial y share-alike), por lo que el modelo entrenado con el hereda esa restriccion.
- Sin conjunto de test oficial etiquetado: todas las metricas se calculan sobre el split de validacion, que tambien se usa como senal de parada temprana, lo que puede inflar ligeramente los resultados.
- Desequilibrio severo de clases: Car representa el 70,8 % de las cajas, mientras que Person_sitting solo tiene 222 instancias (0,5 %) en las 7.481 imagenes; sus puntuaciones por clase deben leerse con cautela.
- Relacion de aspecto nativa inusual (~3,3:1): el letterbox cuadrado desperdicia resolucion en relleno vertical.
- Conjunto de entrenamiento pequeno (3.712 imagenes) para la dificultad de la tarea, lo que explica puntuaciones absolutas bajas (mAP@50-95 de 25,43).
- Riesgo de falsos positivos y negativos en clases raras (Misc, mAP@50 de 10,31; Person_sitting, 14,98).
- El video de demostracion usa secuencias de tracking de KITTI sin etiquetas y muestra predicciones sin verificar contra ground truth.
- No se han publicado datos de sesgo ni evaluaciones en dominios distintos de KITTI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolo26n
- Dataset KITTI en el Hub: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de KITTI (Geiger et al., 2012): doi 10.1109/CVPR.2012.6248074
- Paper de referencia arXiv: 2606.03748 (etiqueta de la informacion del Hub)
- Modelo base: Ultralytics/YOLO26
