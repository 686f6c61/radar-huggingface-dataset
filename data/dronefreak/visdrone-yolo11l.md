# dronefreak/visdrone-yolo11l

## Resumen

`dronefreak/visdrone-yolo11l` es un ajuste fino del detector de objetos YOLO11 en su variante grande (25,38 millones de parametros), desarrollado por el usuario `dronefreak` a partir del modelo base `Ultralytics/YOLO11`. Esta entrenado sobre el conjunto VisDrone2019-DET, un corpus de imagenes aereas captadas con drones, y resuelve la deteccion de peatones, vehiculos y otros objetos en escenas vistas desde el aire, un dominio donde los detectores genericos rinden peor por el tamano reducido de los objetos y la densidad de instancias.

El modelo se distribuye como checkpoints de Ultralytics en formato PyTorch y safetensors, con un tamano de repositorio de 0,1 GB, y se carga directamente con la libreria `ultralytics` mediante `YOLO(...)`. En la particion de test declara 37,14 de mAP@50, 21,85 de mAP@50-95, 51,87 de precision y 40,33 de recall.

Su relevancia actual es practica: es una alternativa lista para usar en tareas de vigilancia aerea, inspeccion con drones y analisis de trafico aereo, aunque la licencia AGPL-3.0 del modelo y las condiciones no comerciales del conjunto VisDrone limitan su uso en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (detector de objetos de una etapa basado en CNN, familia Ultralytics) |
| Parametros totales | 25.381.297 (25,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; es un modelo de vision) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (no aplica; modelo de vision, sin procesamiento de lenguaje) |
| Licencia | agpl-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y safetensors |

## Arquitectura y entrenamiento

Se trata de un detector de objetos YOLO11 de escala "l" (large) ajustado desde `Ultralytics/YOLO11`. La arquitectura es un detector de una etapa con backbone, cuello de agregacion de caracteristicas y cabeza de deteccion, orientado a predicciones densas de cajas y clases sobre imagenes de entrada. El modelo base reporta 25,4 millones de parametros y, segun la informacion de la model card, 87,6 GFLOPs.

El ajuste fino se realizo sobre `Voxel51/VisDrone2019-DET` durante 300 epocas usando el VisDrone Dataset Python Toolkit (version 2.0.0), no la receta DetectionBench. Esta distincion es importante: el autor advierte explicitamente de que sus resultados no son directamente comparables con los del zoo de modelos que el mismo publica, entrenados todos con la receta DetectionBench. No se documenta el numero de tokens ni la composicion detallada del dataset mas alla de las diez clases de VisDrone (pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor), ni si se aplicaron tecnicas de aumento de datos concretas o reentrenamiento adicional.

## Capacidades

- Deteccion de objetos en imagenes aereas y vistas desde dron, en 10 clases de VisDrone: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor.
- Prediccion de cajas delimitadoras con puntuacion de confianza, configurable mediante umbral (`conf=0.25` en el ejemplo de la model card).
- Inferencia por imagen mediante la API `ultralytics`, con `model.predict()` y visualizacion de resultados.
- Especializacion en objetos pequenos y escenas densas propias de imagenes captadas desde aeronaves no tripuladas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, generacion de texto ni procesamiento de lenguaje natural.
- No se documentan capacidades multimodales adicionales (audio, video nativo o texto) en la informacion disponible.

## Casos de uso

- Vigilancia y conteo de trafico aereo: el modelo detecta y clasifica vehiculos (car, van, truck, bus) con mAP@50 de 75,96 en coches, util para estimar flujos de trafico o densidad en imagenes de dron.
- Seguridad y supervision de espacios publicos con drones: permite identificar peatones y grupos de personas en imagenes aereas, con la salvedad de que las clases "people" y "pedestrian" obtienen mAP@50 relativamente bajos (17,67 y 34,61).
- Inspeccion de infraestructuras con UAV: la deteccion de vehiculos y elementos de mobiliario rodado en imagenes aereas puede integrarse en pipelines de inspeccion de carreteras o zonas industriales.
- Analisis de imagenes de dron en investigacion academica: al estar entrenado sobre VisDrone2019-DET, es un punto de partida natural para comparativas academicas y experimentos de deteccion aerea.
- Integracion en pipelines de vision artificial con Ultralytics: el formato de checkpoint PyTorch y la API `ultralytics` permiten desplegarlo rapidamente en entornos Python existentes, con umbral de confianza ajustable.
- Monitorizacion de aforo y movilidad en entornos con vision aerea: el modelo puede combinarse con logica de conteo para estimar ocupacion de calles o zonas peatonales, siempre que las condiciones de iluminacion y oclusion sean favorables.
- Generacion de conjuntos de datos anotados preliminares: sus predicciones pueden servir como pseudoetiquetas para preprocesos de datos aereos, sujeto a revision manual por las limitaciones de recall.

## Benchmarks y rendimiento

Resultados declarados por el autor en la particion de test de VisDrone-DET (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| mAP@50 | 37,14 | test split |
| mAP@50-95 | 21,85 | test split |
| Precision | 51,87 | test split |
| Recall | 40,33 | test split |
| Parametros | 25,4 M | - |
| FLOPs | 87,6 B | - |

Resultados por clase declarados en la model card (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 34,61 | 14,10 |
| people | 17,67 | 6,19 |
| bicycle | 14,24 | 6,22 |
| car | 75,96 | 49,02 |
| van | 41,02 | 27,83 |
| truck | 48,34 | 32,22 |
| tricycle | 23,48 | 12,93 |
| awning-tricycle | 19,24 | 11,52 |
| bus | 59,48 | 43,13 |
| motor | 37,39 | 15,37 |

El autor incluye ademas un zoo de modelos YOLO y RF-DETR entrenados con la receta DetectionBench, pero advierte que este modelo no es directamente comparable con ellos por haberse entrenado con otra receta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada para este checkpoint concreto; con 25,4 M de parametros, el peso en precision completa (FP32) ronda los 100 MB, y la inferencia se ve dominada por las activaciones de la imagen de entrada.
- GPU recomendadas: la model card reporta latencias del zoo (no de este checkpoint) medidas en una RTX 4070 SUPER con TensorRT bf16, batch 1, red solo, a 1280 px, lo que sugiere que una GPU de gama consumer como la RTX 4070 SUPER es suficiente para este tamano de modelo.
- Cabe en GPU consumer: si, por el tamano de parametros (25,4 M) y la evidencia de mediciones en RTX 4070 SUPER del zoo del autor.
- Opciones de despliegue: libreria `ultralytics` (ejecucion con PyTorch), exportacion a TensorRT bf16 documentada en las mediciones del zoo; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible para este modelo concreto; el zoo del autor mide latencias de 6,14 ms para YOLO11m y 1,30 ms para YOLO11n en RTX 4070 SUPER con TensorRT bf16 a 1280 px, pero no incluye una fila para YOLO11l.

## Comparativa con modelos similares

El zoo publicado por el autor con la receta DetectionBench (no directamente comparable, segun aviso del propio autor) y los resultados declarados de este checkpoint:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| visdrone-yolo11l (este modelo) | 37,14 | 21,85 | 51,87 | 40,33 | no disponible | agpl-3.0 |
| YOLO26m (zoo) | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 | no disponible |
| YOLO11m (zoo) | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 | no disponible |
| YOLOv8m (zoo) | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 | no disponible |
| RF-DETR Medium (zoo) | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 | no disponible |

Nota: las filas del zoo usan la receta DetectionBench y las latencias se midieron en RTX 4070 SUPER con TensorRT bf16, batch 1, YOLO a 1280 px y RF-DETR a 640 px, sin incluir NMS en los YOLO. Los valores de precision y recall del zoo siguen convenciones best-F1 de cada framework, no son estrictamente comparables con los de este checkpoint.

## Limitaciones y advertencias

- Licencia del modelo AGPL-3.0: impone obligaciones de copyleft sobre el software que lo integra, lo que puede ser incompatible con productos propietarios sin evaluacion legal previa.
- El conjunto VisDrone esta licenciado por sus autores originales bajo CC BY-NC-SA 3.0 (uso no comercial solo). El autor advierte de que esta restriccion se extiende a cualquier modelo entrenado con el, no solo a las imagenes originales. Esto limita el uso comercial del checkpoint.
- Rendimiento degradado documentado en: aglomeraciones extremadamente densas, oclusiones severas, desenfoque de movimiento intenso, objetos muy pequenos de solo unos pocos pixeles e imagenes nocturnas o con poca luz.
- mAP@50-95 de 21,85 y recall de 40,33: nivel moderado, con falsos negativos frecuentes, especialmente en clases minoritarias como bicycle (14,24 mAP@50), people (17,67) y awning-tricycle (19,24).
- Los resultados no estan verificados por un tercero (`verified: false` en el model-index).
- No es directamente comparable con el zoo DetectionBench del autor por diferencias de receta de entrenamiento.
- El modelo no procesa lenguaje ni texto; no debe utilizarse como modelo conversacional ni de generacion.
- No se documentan sesgos especificos ni datos demograficos del dataset; la evaluacion por clase muestra un sesgo claro hacia vehiculos frente a personas y bicicletas.
- No se documentan versiones cuantizadas especificas ni int8/fp16 del checkpoint; cualquier cuantizacion requerira exportacion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolo11l
- Repositorio del toolkit de entrenamiento: https://github.com/dronefreak/VisDrone-dataset-python-toolkit
- Dataset VisDrone2019-DET en Hugging Face: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Modelo base Ultralytics/YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Paper del dataset VisDrone: Zhu et al., "Vision Meets Drones: A Challenge", International Journal of Computer Vision, 2021
