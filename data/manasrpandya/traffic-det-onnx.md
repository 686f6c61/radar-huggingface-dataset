# manasrpandya/traffic-det-onnx

## Resumen

traffic-det-onnx es un modelo de deteccion de objetos derivado de RT-DETR R18 (`PekingU/rtdetr_r18vd`) y ajustado por el usuario manasrpandya para detectar vehiculos en imagenes de trafico. Se distribuye en formato ONNX y esta pensado para tareas de conteo y seguimiento de vehiculos en secuencias de video, concretamente para el proyecto de conteo de vehiculos del laboratorio NLP & CV. El modelo resuelve el problema de localizar y clasificar cuatro tipos de vehiculo (coche, autobus, camion y furgoneta) sobre imagenes de 320 × 320 pixeles.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigacion de un autor individual, con cero descargas y cero likes en el momento de la consulta, y sin resultados de benchmarks publicados. Su interes principal es practico: ofrece una alternativa ligera (repo de 0,1 GB) y con licencia permisiva (Apache 2.0) para pipelines de vision por computador en tiempo real sobre hardware modesto.

La arquitectura subyacente es RT-DETR (Real-Time Detection Transformer), un detector end-to-end que elimina la necesidad de NMS y de anclas. El modelo trabaja con entradas RGB float32 normalizadas a [0, 1], en layout NCHW, y devuelve logits (requieren sigmoid) junto con cajas normalizadas en formato centro-x, centro-y, ancho y alto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR (Real-Time Detection Transformer) con backbone ResNet-18 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada | RGB float32 en [0, 1], NCHW, redimensionado directo a 320 × 320 |
| Salida | Logits por clase (aplicar sigmoid) y cajas normalizadas cx, cy, w, h |
| Clases | car, bus, truck, van |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `PekingU/rtdetr_r18vd`, un RT-DETR con backbone ResNet-18 de 18 capas. RT-DETR es un detector transformer end-to-end que sustituye el clasico esquema de anclas y supresion de no maximos por un decodificador con consultas de objeto, lo que simplifica el postprocesado y reduce la latencia del pipeline. El backbone ResNet-18 es la variante mas ligera de la familia RT-DETR, orientada a inferencia en tiempo real.

El ajuste fino se realizo sobre un subconjunto de secuencias de UA-DETRAC, referenciado en la model card como `kalyan1729/trafficmanagementdataset`. La model card indica que la columna de camion utiliza la categoria mas amplia `others` del dataset como aproximacion, lo que implica una definicion de clase mas laxa de lo habitual. No se documentan el numero de imagenes de entrenamiento, la composicion exacta del dataset, la estrategia de aumento de datos ni si hubo una fase de destilacion o ajuste adicional. Tampoco se especifican hiperparametros de entrenamiento ni procesos de calibracion de la cuantizacion. El seguimiento de objetos y el conteo de cruces de linea no forman parte del modelo: se gestionan en la demo asociada.

## Capacidades

- Deteccion de objetos en imagenes de trafico con cuatro clases: coche, autobus, camion y furgoneta.
- Salida de cajas delimitadoras normalizadas (centro-x, centro-y, ancho, alto) listas para postprocesado.
- Salida de logits por clase sobre los que debe aplicarse sigmoid para obtener probabilidades.
- Inferencia end-to-end sin NMS, gracias a la arquitectura RT-DETR.
- Entrada de imagen de resolucion fija 320 × 320, lo que permite procesamiento rapido por fotograma.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la deteccion sobre imagen.

## Casos de uso

- Conteo de vehiculos en directo: el modelo detecta coches, autobuses, camiones y furgonetas por fotograma; combinado con un tracker externo (como el de la demo) se pueden contar cruces de linea en camaras de trafico urbano.
- Analisis de aforo en carreteras: procesar secuencias de video pregrabadas para estimar el volumen de trafico por carril y franja horaria, aprovechando la salida de cajas normalizadas.
- Monitorizacion de aparcamientos: detectar la presencia de vehiculos en plazas delimitadas por regiones de interes sobre la imagen de 320 × 320.
- Clasificacion de tipo de vehiculo en peajes: usar las cuatro clases para enrutar coches, autobuses, camiones y furgonetas a carriles o tarifas distintas.
- Sistemas embebidos de bajo coste: al ser un modelo ONNX de 0,1 GB basado en ResNet-18, puede ejecutarse en dispositivos con recursos limitados mediante ONNX Runtime, sin necesidad de GPU de datacenter.
- Prototipado rapido en investigacion de vision por computador: servir de linea base para experimentos de deteccion en trafico dentro de un laboratorio, con licencia Apache 2.0 que facilita la reutilizacion.
- Integracion en pipelines de analitica de video: encadenar la deteccion con reglas de negocio (alertas de congestion, conteo por intervalos) en servidores CPU mediante ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repo (0,1 GB) y el backbone ResNet-18, la huella en memoria es reducida y cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM deberia ser suficiente; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, previsiblemente en practicamente cualquier GPU consumer reciente (GTX 1650, RTX 3050, RTX 4060, etc.), aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), TensorRT previa conversion, OpenCV DNN; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| traffic-det-onnx | no disponible (backbone ResNet-18) | Imagen 320 × 320 | Sin benchmarks publicados | Apache 2.0 | Hugging Face, ONNX |
| PekingU/rtdetr_r18vd (modelo base) | no disponible (backbone ResNet-18) | Imagen (resolucion configurable) | Benchmarks COCO publicados por el autor original | Apache 2.0 | Hugging Face |
| Otros detectores ligeros tipo YOLO | no disponible en esta ficha | Imagen (resolucion configurable) | No comparable sin datos | Varía segun variante | Multiples repositorios |

La comparacion cuantitativa con alternativas no es posible con la informacion disponible: no hay metricas de mAP, latencia ni throughput para el modelo ajustado.

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste se hizo sobre un subconjunto de secuencias de UA-DETRAC, por lo que el modelo puede generalizar mal a camaras, paises, condiciones meteorologicas o iluminacion distintas a las del dataset original.
- La clase camion usa la categoria `others` del dataset como aproximacion, lo que puede producir confusiones entre camiones, furgonetas y vehiculos no representados.
- Riesgo de falsos positivos y negativos en escenas con oclusiones, vehiculos pequenos o trafico denso; no se han publicado curvas precision-recall.
- Limitacion de resolucion: la entrada fija de 320 × 320 reduce la deteccion de objetos pequenos o lejanos.
- No incluye seguimiento ni conteo de cruces: esas funciones dependen de codigo externo de la demo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del dataset de entrenamiento (`kalyan1729/trafficmanagementdataset`) y de UA-DETRAC, que pueden imponer restricciones adicionales.
- Proyecto con cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad ni de mantenimiento continuado.
- No se documentan procesos de calibracion de cuantizacion ni pruebas de robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manasrpandya/traffic-det-onnx
- Demo de conteo de vehiculos: https://nlp-cv-lab.vercel.app/p/vehicle-counting
- Codigo de entrenamiento y evaluacion: https://github.com/manasrpandya/NLP_CV_Lab/tree/main/projects/10-vehicle-counting
- Modelo base: https://huggingface.co/PekingU/rtdetr_r18vd
- Dataset de entrenamiento: https://huggingface.co/datasets/kalyan1729/trafficmanagementdataset
