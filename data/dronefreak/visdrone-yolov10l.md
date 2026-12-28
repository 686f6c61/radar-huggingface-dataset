# dronefreak/visdrone-yolov10l

## Resumen
visdrone-yolov10l es un detector de objetos YOLOv10l afinado por el autor dronefreak sobre el conjunto de datos VisDrone2019-DET, orientado a imagen aérea captada desde dron. Parte del modelo base Ultralytics/YOLOv10 y resuelve la deteccion de peatones, vehiculos y ciclistas en escenas aereas densas, un dominio donde los detectores genericos rinden peor por el tamano reducido de los objetos.

El modelo tiene 25,88 millones de parametros y 127,9 GFLOPs, con pesos en formato safetensors y compatibilidad con la libreria ultralytics. Se publica bajo licencia AGPL-3.0, pero el conjunto de datos de entrenamiento VisDrone se distribuye bajo CC BY-NC-SA 3.0, lo que restringe el uso a investigacion no comercial. Es relevante ahora porque ofrece una linea base afinada y reproducible con metricas declaradas sobre el split de test, y porque el autor publica un zoo comparativo con otros detectores del mismo dominio.

No es un modelo de lenguaje ni multimodal generativo: es exclusivamente un detector de objetos de una sola etapa, sin capacidades de texto, razonamiento simbólico ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10l (detector de objetos de una etapa, sin NMS) |
| Parametros totales | 25.880.210 (25,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos safetensors en pytorch; sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | agpl-3.0 (con restriccion adicional por el dataset CC BY-NC-SA 3.0) |
| Formato de pesos | safetensors (repo de 0,1 GB, incluye best.pt para ultralytics) |

## Arquitectura y entrenamiento
YOLOv10l es un detector de objetos de una sola etapa basado en una backbone y neck convolucionales con cabeza de prediccion dual y asignacion consistente, lo que elimina la necesidad de supresion de maximos no maximos (NMS) en la inferencia. El modelo base es Ultralytics/YOLOv10 y esta version concreta es un ajuste fino para el dominio aereo de VisDrone.

El entrenamiento se realizo durante 300 epocas sobre Voxel51/VisDrone2019-DET, con 10 clases (pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor). El autor indica que se uso su propia herramienta VisDrone Dataset Python Toolkit y no la receta DetectionBench, por lo que advierte que las metricas no son directamente comparables con las del zoo que publica. No se detallan en la informacion disponible el numero de tokens (no aplica), la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF/DPO (no aplica a un detector).

## Capacidades
- Deteccion de objetos en imagenes aereas de dron en 10 clases: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor.
- Inferencia sin NMS, lo que simplifica el postprocesado y reduce latencia en pipelines de vision.
- Integracion directa con la libreria ultralytics mediante `YOLO(hf_hub_download(...))` y `model.predict()`.
- Salida estandar de deteccion: cajas delimitadoras, clases y puntuaciones de confianza, con umbral configurable (`conf=0.25` en el ejemplo).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking ni capacidades de audio o vision generativa.

## Casos de uso
- Vigilancia aerea en tiempo real: integrado en el flujo de video de un dron para detectar peatones y vehiculos cuadro a cuadro con la libreria ultralytics, aprovechando la inferencia sin NMS para mantener el rendimiento.
- Analisis de trafico urbano: conteo de vehiculos (car, bus, truck, van) en imagenes aereas para estudios de movilidad, usando las clases con mejor mAP@50 como car (75,61) y bus (57,67).
- Seguridad y busqueda en operaciones de rescate: localizacion de personas en escenas aereas, aunque con cautela por el bajo mAP@50 de la clase people (18,71).
- Monitorizacion de espacios publicos: deteccion de aglomeraciones de peatones en plazas o eventos, con la advertencia de que el rendimiento cae en multitudes muy densas.
- Automatizacion de inventario en infraestructuras: deteccion de vehiculos y motocicletas en aparcamientos o recintos industriales vistos desde dron.
- Analisis de movilidad ciclista: deteccion de bicycle, tricycle y awning-tricycle para estudios de uso de la bicicleta en entornos urbanos.
- Fine-tuning posterior como base: al estar entrenado en el dominio VisDrone, sirve como punto de partida para ajustes especificos en otros conjuntos de imagen aerea.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de VisDrone-DET, evaluados con el VisDrone Dataset Python Toolkit (no verificados):

| Metrica | Valor |
|---|---:|
| mAP@50 | 35,95 |
| mAP@50-95 | 21,09 |
| Precision | 52,13 |
| Recall | 38,48 |

Metricas por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 33,35 | 13,69 |
| people | 18,71 | 6,41 |
| bicycle | 13,21 | 5,68 |
| car | 75,61 | 48,83 |
| van | 38,34 | 26,04 |
| truck | 46,40 | 31,11 |
| tricycle | 22,48 | 12,37 |
| awning-tricycle | 17,73 | 10,57 |
| bus | 57,67 | 41,45 |
| motor | 35,97 | 14,72 |

El autor advierte que estas cifras se obtuvieron con su propio toolkit y no son comparables con las del zoo que publica, que usa la receta DetectionBench.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 25,9 M de parametros y 127,9 GFLOPs cabe con holgura en GPUs consumer.
- GPU recomendadas: no se especifican; el zoo del autor mide latencias en TensorRT bf16 con batch 1 sobre RTX 4070 SUPER.
- Cabe en GPU consumer: si, por tamano de parametros, aunque no se dan cifras explicitas de VRAM.
- Opciones de despliegue: libreria ultralytics (ejemplo oficial), exportacion a TensorRT mencionada en las mediciones del zoo; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: no disponibles para este modelo concreto; el zoo reporta latencias de otros modelos del mismo dominio entre 1,18 y 7,75 ms en RTX 4070 SUPER, batch 1, red unicamente.

## Comparativa con modelos similares

El autor publica un zoo de detectores en VisDrone (receta DetectionBench, no directamente comparable con este modelo). Se muestran valores del zoo para contexto:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | no medido |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |

Este modelo (YOLOv10l afinado, receta propia) obtiene 35,95 mAP@50 y 21,09 mAP@50-95, por debajo de los modelos del zoo, pero el autor indica que las recetas de evaluacion y entrenamiento son distintas, por lo que la comparacion no es valida directamente. No se dispone de datos de modelos equivalentes evaluados con la misma receta.

## Limitaciones y advertencias
- Sesgos: no disponibles de forma explicita; el rendimiento por clase muestra sesgo hacia vehiculos (car 75,61 mAP@50) frente a peatones y ciclistas (bicycle 13,21, people 18,71).
- Riesgo de alucinacion: no aplica en el sentido generativo; si existe riesgo de falsos positivos y negativos, reflejado en precision 52,13 y recall 38,48.
- Degradacion documentada por el autor: multitudes extremadamente densas, oclusiones severas, desenfoque de movimiento fuerte, objetos muy pequenos (pocos pixeles) y escenas nocturnas o de baja luminosidad.
- Restriccion de licencia: el codigo del modelo es AGPL-3.0, pero VisDrone se distribuye bajo CC BY-NC-SA 3.0, lo que restringe a investigacion no comercial cualquier uso derivado del entrenamiento.
- Caveat de comparacion: las metricas se obtuvieron con el VisDrone Dataset Python Toolkit y no son comparables con la receta DetectionBench del zoo.
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento ni interaccion conversacional.

## Enlaces
- Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov10l
- Repositorio del toolkit: https://github.com/dronefreak/VisDrone-dataset-python-toolkit
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Modelo base: https://huggingface.co/Ultralytics/YOLOv10
- Paper VisDrone (Vision Meets Drones: A Challenge, IJCV 2021): no se proporciona URL en la informacion disponible.
