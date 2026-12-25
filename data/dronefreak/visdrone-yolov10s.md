# dronefreak/visdrone-yolov10s

## Resumen

visdrone-yolov10s es un detector de objetos YOLOv10s afinado por el usuario dronefreak sobre el conjunto de datos VisDrone-DET (Voxel51/VisDrone2019-DET), orientado a la detección de objetos pequeños en imágenes aéreas capturadas desde drones. Se distribuye a través de Hugging Face con la librería Ultralytics y el pipeline object-detection, con 8.117.170 parámetros (8,1 M) y un repositorio de 0,1 GB.

El modelo parte del checkpoint oficial Ultralytics/YOLOv10 y se ha reentrenado mediante el flujo DetectionBench, cuyo objetivo es facilitar la comparación homogénea entre familias de detectores sobre VisDrone. Es relevante porque ofrece un punto de partida listo para usar en tareas de vigilancia aérea, conteo de vehículos y peatones, y análisis de tráfico desde dron, con una huella de parámetros muy reducida y un coste computacional de 100,4 GFLOPs a 1280 px.

La licencia declarada en el repositorio es AGPL-3.0, pero la model card advierte de que el conjunto de datos original VisDrone se distribuye bajo CC BY-NC-SA 3.0, de uso exclusivamente no comercial en investigación, restricción que el autor extiende a cualquier modelo entrenado con él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10s (detector de una etapa, familia Ultralytics/YOLOv10) |
| Parametros totales | 8.117.170 (8,1 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje; entrada de imagen a 1280 px en evaluación) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 (con advertencia de uso no comercial derivada del dataset VisDrone, CC BY-NC-SA 3.0) |
| Formato de pesos | safetensors y best.pt (PyTorch/Ultralytics) |
| Tarea / pipeline | object-detection |
| Resolucion de evaluacion | 1280 px |
| Coste computacional | 100,4 GFLOPs a 1280 px |
| Modelo base | Ultralytics/YOLOv10 |
| Dataset de entrenamiento | Voxel51/VisDrone2019-DET |
| Descargas / likes en Hub | 180 descargas, 0 likes |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa de la familia YOLOv10, en su variante small (s), con 8,1 M de parámetros y 100,4 GFLOPs por inferencia a 1280 px. La arquitectura YOLOv10 introduce detección extremo a extremo sin NMS, según el artículo arXiv:2405.14458 citado en la model card. No se dispone en la información proporcionada de detalles adicionales sobre capas, mecanismos de atención o diseño interno concretos de esta variante.

El ajuste fino se realizó con la receta DetectionBench sobre VisDrone-DET: 100 épocas con parada temprana en la época 84, paciencia 25, tamaño de imagen 1280 px, batch automático, optimizador SGD con learning rate 0,01 y semilla 0. No se menciona el uso de RLHF, DPO ni técnicas de alineación, por tratarse de un modelo de visión. El conjunto de datos presenta un desequilibrio severo de clases: car (42,21 %) y pedestrian (23,12 %) concentran dos tercios de las cajas anotadas, mientras que awning-tricycle (0,95 %) y tricycle (1,40 %) son clases raras. Además, la densidad media es de unas 53 cajas por imagen y aproximadamente el 69 % de las cajas cubren menos del 0,1 % del área de la imagen, lo que refleja el reto de detección de objetos pequeños a gran altitud.

## Capacidades

- Detección de objetos en imágenes aéreas y de dron en 10 clases de VisDrone-DET: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor.
- Detección de objetos muy pequeños con alta densidad (media de ~53 cajas por imagen).
- Inferencia de una etapa sin NMS (característica de la arquitectura YOLOv10).
- Integración directa con la librería Ultralytics para entrenamiento, validación y predicción.
- Ejecución en tiempo real con latencias de red del orden de milisegundos en GPU de consumo (medidas del zoo en RTX 4070 SUPER para modelos comparables).
- No dispone de capacidades de lenguaje, generación de texto, tool calling, agentes ni procesamiento de audio; es exclusivamente un modelo de visión por computador.
- La clase "others" está presente en el esquema de etiquetas pero no tiene instancias anotadas en el conjunto de entrenamiento, por lo que su precisión es efectivamente nula (0,0 AP).

## Casos de uso

- Vigilancia aérea con drones: el modelo detecta peatones, vehículos y ciclistas en imágenes de altitud elevada a 1280 px, adecuado por su bajo coste de 8,1 M de parámetros y 100,4 GFLOPs para ejecución embarcada o en estaciones locales.
- Conteo de tráfico y ocupación viaria: la clase car alcanza 82,15 de mAP@50, lo que permite estimar densidad vehicular en carreteras y aparcamientos a partir de vuelos de dron.
- Gestión de multitudes y seguridad en eventos: las clases pedestrian y people permiten estimar concentraciones de personas en espacios abiertos; conviene tener en cuenta su mAP@50 moderado (45,08 y 28,09 respectivamente).
- Inspección de infraestructuras y zonas rurales: detección de camiones, furgonetas y autobuses (mAP@50 de 53,03, 47,92 y 64,83) para monitorizar accesos y flotas en entornos con poca cobertura de cámaras fijas.
- Investigación en detección de objetos pequeños: sirve como línea base reproducible del zoo DetectionBench para comparar familias YOLO y RF-DETR bajo una misma receta de evaluación.
- Prototipado rápido en aplicaciones de visión aérea: con la API de Ultralytics y hf_hub_download se puede cargar best.pt y ejecutar predicciones en pocas líneas, lo que acelera pruebas de concepto en cursos, tesis y proyectos de investigación no comercial.
- Análisis post-vuelo de grabaciones: el modelo puede procesar fotogramas extraídos de vídeo de dron para etiquetar objetos y generar estadísticas por clase.

## Benchmarks y rendimiento

Resultados declarados por el autor en el test split de VisDrone-DET a 1280 px con la función val de Ultralytics (conf 0,001, IoU 0,7; precisión y recall al mejor F1):

| Metrica | Valor |
|---|---|
| mAP@50 | 44,51 |
| mAP@50-95 | 26,28 |
| Precision | 55,97 |
| Recall | 45,61 |

Los valores están marcados como no verificados (verified: false) en el model-index. Resultados por clase del propio modelo (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| pedestrian | 45,08 | 19,12 |
| people | 28,09 | 10,43 |
| bicycle | 21,19 | 10,01 |
| car | 82,15 | 53,55 |
| van | 47,92 | 33,41 |
| truck | 53,03 | 35,53 |
| tricycle | 30,22 | 17,05 |
| awning-tricycle | 26,75 | 16,39 |
| bus | 64,83 | 47,10 |
| motor | 45,88 | 20,26 |
| others | 0,0 | 0,0 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 8,1 M de parámetros y pesos en fp32 el modelo ronda las decenas de MB, por lo que cabe holgadamente en cualquier GPU de consumo actual.
- GPU recomendadas: el autor mide latencias del zoo en una RTX 4070 SUPER con TensorRT bf16 y batch 1; para este modelo la latencia es "no medida" (–) en la tabla del zoo, pero los modelos comparables de tamaño similar (YOLO11s, YOLOv8s) rondan 2,5 ms de red a 1280 px.
- Cabe en consumer GPU: sí, en cualquier tarjeta con unos pocos GB de VRAM; también es viable en GPUs de borde y placas embebidas con soporte CUDA, TensorRT o similar.
- Opciones de despliegue: librería Ultralytics (PyTorch), exportación a TensorRT (formato en el que el autor midió el zoo), y potencialmente ONNX por los formatos estándar de Ultralytics; no se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de este tipo.
- Latencia y throughput: no disponibles para este modelo concreto; las latencias del zoo (por ejemplo, 2,49 ms para YOLO11s y 2,53 ms para YOLOv8s en RTX 4070 SUPER, TensorRT bf16, batch 1, red únicamente, a 1280 px) sirven de referencia orientativa.

## Comparativa con modelos similares

Comparación con modelos del mismo zoo DetectionBench (mismos datos, test split a 1280 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Parametros | Licencia |
|---|---|---|---|---|---|---|---|
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 | No disponible | No disponible |
| YOLOv10s (este modelo) | 44,51 | 26,28 | 55,97 | 45,61 | No medido | 8,1 M | AGPL-3.0 |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 | No disponible | No disponible |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 | No disponible | No disponible |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 | 3,31 | No disponible | No disponible |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | No medido | No disponible | No disponible |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 | No disponible | No disponible |

A igualdad de escala (s), este YOLOv10s supera en mAP@50 a YOLO11s (+0,87) y YOLOv8s (+1,04), y queda por debajo de YOLOv9s (−0,87) y YOLO26s (−0,36). Las latencias del zoo proceden de TensorRT bf16 en RTX 4070 SUPER; la de YOLOv10s no está medida. La licencia de los modelos comparables no está indicada en la información disponible.

## Limitaciones y advertencias

- Licencia y uso comercial: aunque el repositorio declara AGPL-3.0, el dataset VisDrone original usa CC BY-NC-SA 3.0 (solo investigación no comercial), y el autor advierte de que esta restricción se extiende a cualquier modelo entrenado con él. Antes de usar en producción hay que aclarar el marco legal.
- Clase "others" inservible: tiene cero instancias anotadas en el entrenamiento y 0,0 AP en test.
- Desequilibrio de clases: car y pedestrian dominan el entrenamiento; clases raras como awning-tricycle y tricycle tienen mAP@50 bajo (26,75 y 30,22).
- Objetos muy pequeños: con el 69 % de las cajas por debajo del 0,1 % del área de imagen, el rendimiento depende mucho de la resolución de entrada (la evaluación se hace a 1280 px).
- Sobreajuste plausible: el entrenamiento se detuvo en la época 84 de 100 previstas, lo que sugiere una parada temprana por paciencia agotada.
- Métricas no verificadas: los resultados del model-index figuran con verified: false, declarados por el autor.
- Dominio restringido: está afinado para imágenes aéreas de dron con las etiquetas de VisDrone; su generalización a otras perspectivas, altitudes o dominios no está documentada.
- Riesgo de falsos positivos y negativos en escenas densas con solapamientos y oclusiones propias de la vista aérea; la precisión (55,97) y el recall (45,61) globales son moderados.
- Sin información sobre cuantización, precisiones reducidas o despliegue en tiempo real en hardware específico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov10s
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Artículo VisDrone (Vision meets drones): https://arxiv.org/abs/1804.07437
- Artículo YOLOv10: https://arxiv.org/abs/2405.14458
- Vídeo de demostración: https://huggingface.co/dronefreak/visdrone-yolov10s/resolve/main/assets/demo_banner.mp4
- Imagen de portada de la demo: https://huggingface.co/dronefreak/visdrone-yolov10s/resolve/main/assets/demo_banner_poster.jpg
