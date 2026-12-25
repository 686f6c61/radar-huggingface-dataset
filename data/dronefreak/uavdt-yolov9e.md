# dronefreak/uavdt-yolov9e

## Resumen

uavdt-yolov9e es un detector de objetos basado en YOLOv9e, ajustado (fine-tuning) por el usuario dronefreak sobre el conjunto de datos UAVDT de imágenes aéreas captadas desde drones. El modelo detecta tres clases de vehículos (coche, camión y autobús) en escenas de tráfico grabadas desde aeronaves no tripuladas, un régimen caracterizado por objetos extremadamente pequeños (la caja mediana cubre solo el 0,14 % del área de la imagen) y una fuerte correlación entre fotogramas consecutivos. Se entrenó con la receta y el arnés de evaluación del proyecto DetectionBench, lo que permite compararlo de forma homogénea con otros 27 detectores del mismo zoo.

El modelo parte del checkpoint base Ultralytics/YOLOv9 y cuenta con 58,25 millones de parámetros y 494,1 GFLOPs de cómputo a 1024 píxeles. Su interés práctico no reside tanto en sus métricas absolutas —mAP@50 de 28,1 %, lejos de un detector listo para producción— como en servir de referencia reproducible dentro de una comparativa de arquitecturas (families YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) sobre un dominio difícil de detección de objetos pequeños desde UAV.

Se distribuye en formato PyTorch (best.pt) dentro del repositorio Hugging Face, con un tamaño de 0,2 GB y licencia AGPL-3.0, la misma que impone Ultralytics a sus derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9e (detector de una etapa basado en CNN, familia Ultralytics/YOLOv9) |
| Parametros totales | 58.248.601 (58,25 M) |
| Parametros activos | No es MoE |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen a 1024 px en evaluación) |
| Tipos de cuantizacion | No disponible en la model card (el benchmark de latencia usa TensorRT bf16) |
| Idiomas soportados | No aplica (modelo de visión sin componente de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (best.pt); repositorio etiquetado como safetensors |

## Arquitectura y entrenamiento

YOLOv9e es la variante más grande de la familia YOLOv9, un detector de objetos de una etapa que emplea el mecanismo GELAN (GELAN + PGI en el paper original, arXiv:2402.13616) para mejorar el flujo de gradientes y la retención de información en redes profundas. En este caso no se modifica la arquitectura: se realiza ajuste fino supervisado sobre las cabezas de detección para las tres clases del conjunto UAVDT (car, truck, bus). El modelo consume imágenes en resolución 1024 px, lo que eleva el cómputo a 494,1 GFLOPs por imagen.

El entrenamiento se realizó con la receta de DetectionBench: 30 épocas planificadas, detenición temprana en la época 10 con paciencia 8, batch de 8, resolución 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. No se documenta uso de RLHF/DPO ni de datos adicionales fuera de UAVDT. El conjunto de datos contiene aproximadamente 40,7k imágenes etiquetadas extraídas de 50 secuencias de vídeo (las 50 secuencias exclusivas de tracking se excluyen); la partición de validación se separa por secuencia, no por fotograma, para evitar fugas.

## Capacidades

- Detección de objetos en imágenes aéreas: tres clases (car, truck, bus).
- Detección de objetos pequeños: entrenado específicamente en el régimen de cajas de área mediana 0,14 % de la imagen.
- Procesamiento por lotes de imágenes de 1024 px mediante la librería Ultralytics (API `YOLO(...).predict()`).
- Integración con el ecosistema Ultralytics: exportación a TensorRT, ONNX y otros formatos según la documentación de la librería (el autor reporta latencia sobre motor TensorRT bf16).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No se documenta thinking mode, visión generativa, audio ni otras modalidades.

## Casos de uso

- Análisis de tráfico aéreo en vídeo: detectar vehículos en secuencias grabadas por drones para estimar conteos y flujos; el modelo está ajustado al dominio UAVDT, con objetos muy pequeños y alta correlación entre fotogramas.
- Prototipado de sistemas de vigilancia urbana: usar el detector como línea base reproducible en experimentos de detección de vehículos en imágenes aéreas antes de escalar a modelos más grandes.
- Evaluación comparativa de arquitecturas: el zoo de DetectionBench permite comparar este YOLOv9e con 27 modelos bajo la misma receta y evaluación, útil para seleccionar la arquitectura base en un proyecto de detección aérea.
- Investigación académica sobre objetos pequeños: el modelo y su receta sirven para reproducir experimentos en el conjunto UAVDT (uso exclusivamente de investigación según los términos del dataset).
- Integración en pipelines de visión con Ultralytics: cargar `best.pt` con `hf_hub_download` y ejecutar inferencia por lotes en Python; adecuado para scripts de experimentación, no para producción sin validar.
- Monitorización de infraestructuras viarias desde UAV: detectar vehículos en tramos concretos; no obstante, las métricas por clase son muy bajas en truck (mAP@50 5,5 %) y bus (9,77 %), por lo que solo es fiable en la clase car (69,03 %) y con margen.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT a 1024 px, con `val` de Ultralytics (conf 0.001, IoU 0.7); precisión y recall al mejor F1. Los valores no están verificados (`verified: false`).

| Métrica | Valor |
|---|---:|
| mAP@50 (%) | 28,1 |
| mAP@50-95 (%) | 16,6 |
| PrecIsion (%) | 35,51 |
| Recall (%) | 32,54 |
| Parámetros | 58,2 M |
| FLOPs | 494,1 B @ 1024 px |
| Latencia | 23,43 ms (43 FPS) |

Desglose por clase:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| car | 69,03 | 38,85 |
| truck | 5,5 | 3,63 |
| bus | 9,77 | 7,32 |

Comparativa parcial del zoo UAVDT del autor (todos bajo la misma receta, test split):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Latencia (ms) |
|---|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 1,79 |
| YOLOv9s | 31,82 | 18,71 | 2,35 |
| YOLOv8m | 31,42 | 18,80 | 4,16 |
| YOLOv9e (este modelo) | 28,1 | 16,6 | 23,43 |
| YOLOv8n | 27,80 | 15,34 | 0,83 |

Latencia medida con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (NMS no incluido).

## Requisitos de hardware

- VRAM estimada: el autor no la publica; con 58,25 M de parámetros, la inferencia en precisión FP16 supone del orden de cientos de MB de pesos más activaciones a 1024 px (no disponible dato exacto).
- GPU de referencia del benchmark: RTX 4070 SUPER con TensorRT bf16 (23,43 ms, 43 FPS en red pura).
- Cabe en GPU de consumo: sí, dado el tamaño (0,2 GB de repositorio, ~58 M de parámetros) y el resultado reportado en una RTX 4070 SUPER.
- Opciones de despliegue: librería Ultralytics (PyTorch), exportación a TensorRT (formato usado para medir latencia), ONNX u otros backends soportados por Ultralytics; no se documenta soporte específico de llama.cpp, vLLM ni Ollama (no aplican a un detector).
- Latencia y throughput: 23,43 ms por imagen / 43 FPS, medido con TensorRT bf16 en RTX 4070 SUPER, sin NMS y con batch 1. No se reporta throughput con NMS ni con cuantización INT8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto (entrada) | mAP@50 (%) | mAP@50-95 (%) | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| YOLOv9e (este) | 58,2 M | 1024 px | 28,1 | 16,6 | 23,43 | AGPL-3.0 | Hugging Face (dronefreak/uavdt-yolov9e) |
| YOLOv9s | No disponible | 1024 px | 31,82 | 18,71 | 2,35 | AGPL-3.0 (Ultralytics) | Zoo UAVDT de DetectionBench |
| YOLOv8m | No disponible | 1024 px | 31,42 | 18,80 | 4,16 | AGPL-3.0 (Ultralytics) | Zoo UAVDT de DetectionBench |
| YOLO26m | No disponible | 1024 px | 33,43 | 19,56 | 4,03 | No disponible | Zoo UAVDT de DetectionBench |
| RF-DETR Medium | No disponible | 640 px | 33,28 | 20,54 | 2,43 | No disponible | Zoo UAVDT de DetectionBench |

Dentro del propio zoo, YOLOv9e obtiene el peor equilibrio entre precisión y latencia: queda por debajo de YOLOv9s, YOLOv8m, YOLO26m y RF-DETR Medium en mAP y es aproximadamente 10 veces más lento que estos en la medición de TensorRT.

## Limitaciones y advertencias

- Sesgos del conjunto: fuerte desequilibrio de clases; `car` supone el 94,6 % de las cajas anotadas, mientras `truck` (3,1 %) y `bus` (2,3 %) son raras. El rendimiento en las clases minoritarias es muy bajo (mAP@50 de 5,5 % y 9,77 %) y se mide sobre pocos ejemplos.
- Riesgo de falso positivo/negativo en objetos pequeños: la caja mediana cubre 0,14 % del área de imagen; los valores absolutos de mAP son bajos para todas las arquitecturas del zoo y deben interpretarse como comparación relativa, no como calidad de producción.
- Correlación entre fotogramas: las ~40,7k imágenes provienen de 50 secuencias de vídeo con fotogramas casi duplicados; la diversidad efectiva es mucho menor que el número de imágenes sugiere.
- Densidad desigual entre particiones: instancias por imagen de 15,7 (train), 28,0 (valid) y 22,7 (test), ya que cada partición contiene secuencias distintas; las métricas de validación no son predictoras directas de las de test.
- Licencia AGPL-3.0: cualquier uso, distribución o servicio en red con este modelo obliga a liberar el código derivado bajo la misma licencia; pueden no ser aceptables en productos comerciales cerrados.
- Datos solo para investigación: UAVDT se distribuye "for research purpose only" sin permiso de redistribución; no está replicado en el Hub y debe obtenerse de la fuente oficial comprobando sus términos.
- Alucinación relevante en el sentido de detecciones espurias: el modelo no modela incertidumbre; con conf 0.001 e IoU 0.7 en evaluación los resultados incluyen muchas detecciones de baja confianza. No usar sin umbral de confianza calibrado.
- Restricción de dominio: no se documenta generalización fuera de imágenes aéreas de UAVDT (resoluciones, sensores o condiciones de otro tipo).

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov9e
- Dataset UAVDT (referenciado por el autor): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper YOLOv9: https://arxiv.org/abs/2402.13616
- Modelo base: https://huggingface.co/Ultralytics/YOLOv9
