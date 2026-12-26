# dronefreak/uavdt-yolov10m

## Resumen
`dronefreak/uavdt-yolov10m` es un detector de objetos YOLOv10m afinado por el usuario `dronefreak` sobre el conjunto de datos UAVDT (imágenes aéreas captadas desde drones) mediante el framework DetectionBench. El modelo parte de los pesos base de Ultralytics/YOLOv10 y resuelve la detección de vehículos (turismos, camiones y autobuses) en escenarios de vigilancia de tráfico aéreo con objetos muy pequeños.

Con 16,55 millones de parámetros y un coste de 165,1 GFLOP a 1024 píxeles, se posiciona en la gama media de la familia YOLOv10. Su relevancia actual radica en que forma parte de un zoo comparativo homogéneo (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) evaluado con la misma receta y partición de test, lo que permite comparar arquitecturas en un régimen de objetos pequeños especialmente difícil.

La licencia AGPL-3.0 y la condición de uso exclusivamente investigador del conjunto UAVDT lo orientan a proyectos de investigación y prototipado, no a despliegues comerciales cerrados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10 (detector de una etapa, sin NMS) |
| Parametros totales | 16.555.090 (16,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `.pt`; exportable a TensorRT bf16 según la model card) |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`, safetensors en el Hub) |

## Arquitectura y entrenamiento
Se trata de un detector de objetos de una etapa de la familia YOLOv10, en variante media (m). YOLOv10 introduce una cabecera de asignación consistente en doble sentido que elimina la necesidad de supresión de no máximos (NMS) en inferencia, y un diseño de búsqueda estructural de eficiencia en la relación parámetros/precisión. El modelo base procede de Ultralytics.

El ajuste fino se realizó con DetectionBench sobre UAVDT: 30 épocas configuradas con parada temprana en la época 13 (paciencia 8), batch automático, resolución 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. El conjunto contiene unas 40,7k imágenes etiquetadas provenientes de 50 secuencias de vídeo, con tres clases (car, truck, bus) y marcado desequilibrio: `car` representa el 94,6 % de las cajas anotadas, `truck` el 3,1 % y `bus` el 2,3 %. La validación se separa por secuencia, no por fotograma, para evitar fuga de información.

## Capacidades
- Detección de objetos en imágenes aéreas de dron con objetos muy pequeños (caja mediana de 0,14 % del área de la imagen).
- Detección de vehículos en tres clases: turismo, camión y autobús.
- Inferencia sin NMS gracias a la cabecera de YOLOv10, lo que reduce la latencia de postprocesado.
- Integración directa con la librería Ultralytics (`YOLO(...).predict(...)`).
- Exportación a TensorRT bf16 para despliegue de baja latencia (según la tabla de latencias de la model card).
- No es un modelo de lenguaje: no tiene tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso
- Vigilancia de tráfico aéreo con drones: el modelo detecta turismos, camiones y autobuses en fotogramas de vídeo aéreo a 1024 px, adecuado para análisis de congestión o conteo aproximado de vehículos en secuencias de investigación.
- Análisis de vídeo de vigilancia en carreteras: al admitir inferencia sin NMS y exportación a TensorRT, puede desplegarse en pipelines de procesamiento de vídeo con requisitos de latencia moderados.
- Investigación comparativa de arquitecturas: forma parte de un zoo homogéneo que permite comparar YOLOv10 con YOLOv8, YOLOv9, YOLO11, YOLO26 y RF-DETR bajo la misma receta y partición de test.
- Detección de objetos pequeños en imágenes aéreas: caso de estudio para técnicas de aumento de resolución y evaluación en régimen de objetos de baja densidad de píxeles.
- Prototipado académico de sistemas UAV: base para experimentos de detección a bordo de dron con reentrenamiento en conjuntos propios de imágenes aéreas.
- Evaluación de desequilibrio de clases: útil como referencia para estudiar el rendimiento en clases minoritarias (truck y bus), donde todos los modelos del zoo obtienen valores bajos.
- Generación de líneas base de benchmarks: sirve como referencia numérica para nuevos detectores evaluados en UAVDT con la misma metodología.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados por el Hub) en la partición de test a 1024 px con `val` de Ultralytics (conf 0,001, IoU 0,7):

| Métrica | Valor (%) |
|---|---|
| mAP@50 | 30,12 |
| mAP@50-95 | 17,33 |
| Precisión | 40,13 |
| Recall | 35,68 |

Por clase:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---|---|
| car | 71,18 | 38,45 |
| truck | 6,82 | 4,33 |
| bus | 12,37 | 9,21 |

Comparativa dentro del zoo UAVDT del autor (mAP@50 / mAP@50-95):

| Modelo | mAP@50 | mAP@50-95 | Params | Latencia (ms) |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | no disponible | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | no disponible | 2,43 |
| YOLO11m | 30,47 | 17,71 | no disponible | 3,95 |
| **YOLOv10m** | **30,12** | **17,33** | **16,6 M** | **no medido** |
| YOLOv9m | 29,43 | 16,97 | no disponible | 4,98 |
| YOLOv10x | 29,38 | 17,15 | no disponible | no medido |
| YOLOv8m | 31,42 | 18,80 | no disponible | 4,16 |
| YOLO11n | 28,56 | 16,30 | no disponible | 0,89 |

PRESENTAR ESTA FILA?????????? Latencia medida con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 1024 px, RF-DETR a 640 px; sin NMS para YOLOv8, YOLOv9 y YOLO11.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 16,6 M de parámetros, los pesos en precisión completa ocupan aproximadamente 66 MB, por lo que cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: el autor midió latencias en una RTX 4070 SUPER con TensorRT bf16 (batch 1, solo red), sin dar valor para YOLOv10m.
- Cabe en GPU consumer: sí, en cualquier GPU con suficiente memoria para inferencia a 1024 px (no se especifica el pico de memoria).
- Opciones de despliegue: Ultralytics (PyTorch), exportación a TensorRT bf16; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput estimados: latencia de YOLOv10m no medida en la model card; modelos comparables del mismo zoo con arquitectura similar (YOLO11m, 3,95 ms; YOLOv8m, 4,16 ms) sugieren un orden de magnitud de pocos milisegundos en RTX 4070 SUPER con TensorRT bf16.

## Comparativa con modelos similares

| Modelo | mAP@50 (UAVDT) | Contexto / Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| YOLOv10m (este) | 30,12 | 1024 px | AGPL-3.0 | Hugging Face (dronefreak/uavdt-yolov10m) |
| YOLO11m (mismo zoo) | 30,47 | 1024 px | no disponible en la ficha | mismo zoo del autor |
| YOLOv8m (mismo zoo) | 31,42 | 1024 px | no disponible en la ficha | mismo zoo del autor |
| YOLOv9m (mismo zoo) | 29,43 | 1024 px | no disponible en la ficha | mismo zoo del autor |
| RF-DETR Medium | 33,28 | 640 px | no disponible en la ficha | mismo zoo del autor |

En el zoo del autor, YOLOv10m queda por debajo de YOLOv8m (31,42), YOLO11m (30,47), YOLO26m (33,43) y RF-DETR Medium (33,28) en mAP@50, aunque supera a YOLOv9m, YOLOv10x, YOLOv10l y YOLOv10s en la misma partición.

## Limitaciones y advertencias
- Desequilibrio severo de clases: `car` concentra el 94,6 % de las anotaciones; `truck` (mAP@50 6,82 %) y `bus` (12,37 %) tienen rendimiento muy bajo y evaluados sobre pocos ejemplos.
- Objetos muy pequeños: la caja mediana cubre el 0,14 % del área de la imagen, lo que produce valores absolutos bajos de mAP en todas las arquitecturas; los autores advierten que las cifras deben leerse como comparativa relativa, no como detector de calidad de producción.
- Fotogramas altamente correlacionados: las ~40,7k imágenes provienen de 50 secuencias de vídeo con fotogramas casi duplicados; la diversidad efectiva es mucho menor de lo que sugiere el recuento.
- Densidad desigual entre particiones (15,7 instancias/imagen en train, 28,0 en valid, 22,7 en test), por lo que las métricas de validación no predicen directamente las de test.
- Licencia AGPL-3.0: impone obligaciones de copyleft en caso de distribución o servicio en red; revisar antes de uso comercial.
- Datos solo para investigación: UAVDT se distribuye "for research purpose only" sin permiso de redistribución, por lo que no se replica en el Hub; hay que obtenerlo de la fuente oficial y comprobar sus términos.
- Métricas no verificadas por el Hub (`verified: false` en el model-index); proceden de una única semilla (seed 0) y de una receta concreta.
- No es un modelo de lenguaje: no dispone de capacidad multilingüe, razonamiento textual ni tool calling.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov10m
- Conjunto de datos: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: Ultralytics/YOLOv10
- Paper de referencia (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Demo de vídeo y matriz de confusión: incluidos como assets del repositorio del modelo en Hugging Face.
