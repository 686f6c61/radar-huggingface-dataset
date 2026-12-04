# dumbtintin/yolov8n-deepfashion2

## Resumen

YOLOv8n DeepFashion2 es un detector de objetos basado en la arquitectura YOLOv8n de Ultralytics, entrenado sobre el conjunto de datos DeepFashion2 para identificar 13 categorias de prendas de vestir. El modelo lo publica el usuario dumbtintin en Hugging Face y se distribuye exclusivamente en formato ONNX con formas estaticas, lo que permite ejecutarlo en cualquier runtime compatible con ONNX (CPU, GPU, edge o navegador) sin depender del framework original de entrenamiento.

El modelo resuelve la deteccion de prendas en imagenes de personas: distingue entre camisetas de manga corta y larga, prendas de abrigo, chalecos, tirantes, pantalones cortos y largos, faldas y cinco variantes de vestido. Con aproximadamente 12 MB de pesos, es un modelo de proposito general orientado a velocidad mas que a precision, pensado para tareas de vision por computador en moda, comercio electronico o analisis de imagenes de moda.

Es relevante por su ligereza y su formato de despliegue: al ser un ONNX de forma estatica (entrada `float32[1, 3, 640, 640]`), se puede integrar en pipelines ligeros sin necesidad de GPU dedicada. La contrapartida es que el grafo no incluye NMS, por lo que el postprocesado corre a cargo del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (Ultralytics 8.4.24) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (solo se distribuye ONNX en float32) |
| Idiomas soportados | no disponible (no aplica, modelo de vision) |
| Licencia | AGPL-3.0 (heredada de Ultralytics) |
| Formato de pesos | ONNX (forma estatica, NMS no incluido) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv8n de Ultralytics, una red de deteccion de objetos de una sola etapa con backbone CNN y cabecera de prediccion anclada. La entrada es un tensor `float32[1, 3, 640, 640]` en RGB, normalizado a 0-1 y con letterbox (padding de valor 114). La salida es `output0` con forma `float32[1, 17, 8400]`: cuatro valores de caja (cx, cy, w, h) mas 13 puntuaciones de clase, una por cada categoria de prenda.

El entrenamiento se realizo sobre el conjunto de datos DeepFashion2, un benchmark de imagenes de moda con anotaciones de prendas y puntos clave. La model card no detalla el numero de tokens ni de imagenes de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos o ajuste fino adicional. Tampoco se documenta si hubo fases de destilacion o calibracion de cuantizacion. La innovacion tecnica destacable es la exportacion a ONNX con forma estatica, que elimina la dependencia de PyTorch en inferencia y permite desplegar el modelo en entornos con recursos limitados.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica 13 categorias de prendas de vestir.
- Clasificacion de prendas: distingue manga corta y larga, abrigos, chalecos, tirantes, pantalones cortos y largos, faldas y cinco tipos de vestido.
- Inferencia en CPU, GPU, edge y navegador mediante ONNX Runtime.
- Integracion con Ultralytics: se puede cargar directamente con `YOLO("hf://...")` o con una ruta local.
- Integracion con ONNX Runtime puro: requiere preprocesado manual (letterbox, normalizacion) y postprocesado (NMS) por parte del usuario.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de vision.
- No tiene capacidades multilingues ni de generacion de texto.

## Casos de uso

- Catalogacion automatica de inventario en comercio electronico: el modelo detecta y clasifica prendas en las fotos de producto, permitiendo etiquetar automaticamente el catalogo segun las 13 categorias definidas y reducir el trabajo manual de clasificacion.
- Analisis de imagenes de moda en redes sociales: procesar lotes de imagenes para extraer que tipos de prenda aparecen y en que proporcion, util para estudios de tendencias o para moderacion de contenido.
- Recomendacion de outfits: a partir de la deteccion de prendas en una foto de usuario, un sistema de recomendacion puede sugerir combinaciones o productos complementarios segun las categorias detectadas.
- Etiquetado asistido para anotacion de datasets: el modelo puede pre-anotar cajas y clases en nuevas imagenes de moda, que luego un humano revisa, acelerando la creacion de datasets propios.
- Busqueda visual por prenda: indexar imagenes por las categorias detectadas y permitir busquedas del tipo "encuentra imagenes con vestido largo" sin necesidad de metadatos manuales.
- Control de calidad en produccion textil: detectar si una prenda en una imagen de inspeccion corresponde a la categoria esperada, como filtro preliminar en lineas de verificacion.
- Demos interactivas en navegador: al ser un ONNX ligero, se puede ejecutar en el cliente con ONNX Runtime Web para prototipos de prueba de concepto sin backend.
- Preprocesado para pipelines de vision mas complejos: usar las cajas detectadas como regiones de interes para modelos posteriores de segmentacion, estimacion de pose o reconocimiento de atributos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como mAP, precision, recall ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos de ~12 MB en float32, el consumo de memoria es muy bajo y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA o DirectML); no requiere GPU dedicada, funciona en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en GPUs integradas.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), Ultralytics, ONNX Runtime Web para navegador, integracion en aplicaciones Python con `onnxruntime` y `opencv`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo nano de ~12 MB, se espera baja latencia en CPU y muy baja en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8n DeepFashion2 (este) | no disponible (~12 MB) | no aplica | Deteccion de 13 prendas | AGPL-3.0 | Hugging Face, ONNX |
| YOLOv8n original (Ultralytics) | no disponible | no aplica | Deteccion COCO (80 clases) | AGPL-3.0 | Ultralytics, multiples formatos |
| YOLOv8s / YOLOv8m | no disponible | no aplica | Deteccion COCO | AGPL-3.0 | Ultralytics, multiples formatos |
| Otros detectores de moda sobre DeepFashion2 | no disponible | no aplica | Deteccion de prendas | variable | variable |

No se dispone de datos cuantitativos de rendimiento para establecer una comparacion numerica con alternativas. La comparacion se limita a aspectos cualitativos: este modelo es una especializacion de YOLOv8n en moda, con menos clases que el YOLOv8n original (13 frente a 80) y formato ONNX estatico, mientras que las variantes s/m ofrecen mayor capacidad a costa de mas peso y latencia.

## Limitaciones y advertencias

- Entrenado sobre DeepFashion2: funciona mejor con fotos claras de personas vistiendo ropa; puede fallar con accesorios, calzado y prendas poco habituales.
- El modelo nano prioriza velocidad sobre precision: los objetos pequenos o muy ocluidos pueden no detectarse.
- NMS no esta incluido en el grafo: el integrador debe implementar el postprocesado (por ejemplo, con `cv2.dnn.NMSBoxesBatched`), lo que anade complejidad y riesgo de errores.
- Entrada de forma estatica (640x640): no admite resoluciones dinamicas sin reexportar el modelo.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el codigo fuente del servicio; revisar implicaciones legales antes de produccion.
- No se documentan sesgos del dataset ni la distribucion de clases; DeepFashion2 puede estar sesgado hacia ciertos estilos, generos o contextos culturales.
- Riesgo de falsos positivos y negativos en imagenes con iluminacion pobre, fondos complejos o prendas superpuestas.
- No es un modelo de texto: no soporta generacion, razonamiento ni tool calling.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dumbtintin/yolov8n-deepfashion2
- Demo Space: https://huggingface.co/spaces/dumbtintin/yolov8n-deepfashion2-demo
- Codigo de la demo (app.py): https://huggingface.co/spaces/dumbtintin/yolov8n-deepfashion2-demo/blob/main/app.py
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Dataset DeepFashion2: https://github.com/switchablenorms/DeepFashion2
