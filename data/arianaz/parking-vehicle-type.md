# arianaz/parking-vehicle-type

## Resumen

El modelo `arianaz/parking-vehicle-type` es un detector de objetos basado en YOLO26n de Ultralytics, entrenado específicamente para clasificar vehiculos en imagenes de vigilancia de aparcamientos en tres clases: `car` (turismos, SUV, crossover), `truck` (camiones ligeros, furgonetas de reparto, pickups) y `van` (microbuses, MPV, vehiculos comerciales). Lo desarrolla el usuario arianaz y se publica en Hugging Face bajo licencia AGPL-3.0.

Con tan solo 2,38 M de parametros (fusionados) y 5,3 GFLOPs a 640 px (12,3 GFLOPs a 960 px), el modelo esta disenado para inferencia de baja latencia en hardware modesto: en una RTX 3090 a `imgsz=960` alcanza unos 6,9 ms por imagen (aproximadamente 145 FPS). Reporta mAP@50 de 0,865 y mAP@50-95 de 0,799 sobre un conjunto de validacion de 28 imagenes y 147 instancias.

Su relevancia es limitada pero practica: es un ejemplo de ajuste fino de un detector ultraligero para una tarea vertical concreta (clasificacion de tipo de vehiculo en aparcamientos) con documentacion transparente sobre el dataset, las metricas y las limitaciones. El propio autor advierte que la clase `truck` tiene solo 27 cajas anotadas en total (19 en entrenamiento) y que el modelo no debe usarse en produccion sin ampliar datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (Ultralytics), detector de objetos de una etapa |
| Parametros totales | ~2,38 M (fusionados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`, formato PyTorch/Ultralytics) |
| Idiomas soportados | zh, en (etiquetas de documentacion; el modelo no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (Ultralytics, 5,4 MB) |
| Entrada de imagen | 1920x1080 nativo; inferencia recomendada a `imgsz=960` |
| Computo | 5,3 GFLOPs (@640) / 12,3 GFLOPs (@960) |
| Clases | 0 = car, 1 = truck, 2 = van |

## Arquitectura y entrenamiento

El modelo parte de `yolo26n.pt`, la variante nano de la familia YOLO26 de Ultralytics. Se trata de un detector de una etapa con backbone y cabeza de deteccion ligeros; la model card indica que YOLO26 emplea `l1_loss` en lugar de la perdida DFL utilizada en versiones anteriores. El modelo devuelve cajas delimitadoras de vehiculo completo acompanadas de la clase predicha.

El ajuste fino se realizo durante 100 epocas con `imgsz=960`, batch 16, `patience=30`, optimizador `auto`, learning rate inicial 0,01, `close_mosaic=10`, semilla 0 y precision AMP, sobre Ultralytics 8.4.161 y una NVIDIA RTX 3090. El dataset de entrenamiento consta de 140 imagenes de 1920x1080 procedentes de un unico aparcamiento, con 825 cajas anotadas en total (727 `car`, 27 `truck`, 71 `van`). La division es temporal: 112 imagenes / 678 cajas para entrenamiento y 28 imagenes / 147 cajas para validacion. No se especifica el numero de tokens ni datos de RLHF/DPO porque no aplica a un detector de vision. La model card senala que `best.pt` corresponde a la epoca 82 (mejor fitness, es decir, mAP50-95), y que las metricas oscilaron en las ultimas epocas (epoca 100: mAP50 0,777 / mAP50-95 0,712).

## Capacidades

- Deteccion de objetos en imagenes de vigilancia de aparcamientos con tres clases: `car`, `truck` y `van`.
- Salida de caja delimitadora de vehiculo completo (coordenadas `xyxy`), clase e indice de confianza.
- Inferencia en tiempo real: ~6,9 ms por imagen a `imgsz=960` en RTX 3090 (preprocesado 2,3 ms, inferencia 3,7 ms, postprocesado 0,9 ms), aproximadamente 145 FPS.
- Funciona en CPU y GPU mediante la libreria `ultralytics` (API Python y CLI `yolo predict`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision multimodal ni audio: es exclusivamente un detector de objetos.
- No procesa lenguaje natural; los campos `zh` y `en` de la model card se refieren a la documentacion bilingue.

## Casos de uso

- Conteo de vehiculos por tipo en aparcamientos: el modelo detecta y clasifica cada vehiculo en la imagen, permitiendo agregar ocupacion por categoria (`car`, `truck`, `van`) a partir de los resultados de `model.predict`. Apto para paneles de ocupacion con reservas por la baja fiabilidad de `truck`.
- Analitica de ocupacion y rotacion de plazas: con inferencia a ~145 FPS en RTX 3090, se puede procesar video de camaras de vigilancia a 25-30 FPS con margen amplio, extrayendo series temporales de ocupacion y tipo de vehiculo.
- Prototipado de sistemas de gestion de flotas en aparcamientos: combinado con los modelos hermanos de orientacion y color del mismo autor (`arianaz/parking-vehicle-orientation` y `arianaz/parking-vehicle-color`), se pueden obtener atributos multiples por vehiculo emparejando cajas por IoU >= 0,5.
- Base para reentrenamiento en un dominio especifico: al ser un YOLO26n de 2,38 M de parametros con pesos en `best.pt`, sirve como punto de partida para ajuste fino con datos propios de un aparcamiento concreto, ampliando especialmente la clase `truck`.
- Investigacion academica sobre deteccion de vehiculos en escenarios de vigilancia: el repositorio incluye `results.csv` y curvas de entrenamiento agregadas, utiles como referencia reproducible de un ajuste fino de YOLO26n.
- Filtrado previo en pipelines de vision: como detector ultraligero (5,3 GFLOPs a 640), puede actuar como etapa rapida que localiza vehiculos antes de modelos mas pesados de reconocimiento de matricula o atributos, descartando regiones sin vehiculos.

## Benchmarks y rendimiento

Metricas de validacion reportadas por el autor sobre `best.pt` (RTX 3090, `imgsz=960`, Ultralytics 8.4.161, 28 imagenes / 147 instancias):

| Clase | Instancias | Precision | Recall | mAP@50 | mAP@50-95 |
|---|---|---|---|---|---|
| all | 147 | 0,797 | 0,852 | 0,865 | 0,799 |
| car | 128 | 0,821 | 0,961 | 0,920 | 0,873 |
| truck | 8 | 0,814 | 0,750 | 0,764 | 0,638 |
| van | 11 | 0,755 | 0,844 | 0,911 | 0,887 |

Rendimiento de inferencia (RTX 3090, `imgsz=960`): preprocesado 2,3 ms, inferencia 3,7 ms, postprocesado 0,9 ms; total ~6,9 ms (~145 FPS). No se han publicado resultados comparativos con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 2,38 M de parametros y pesos de 5,4 MB, el modelo cabe holgadamente en cualquier GPU consumer; la VRAM real dependera del tamano de lote y de `imgsz`.
- GPU recomendadas: el autor valido en una NVIDIA RTX 3090; por el tamano del modelo, es viable en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o incluso integradas con soporte CUDA.
- Cabe en GPU consumer: si, con amplio margen; tambien es ejecutable en CPU mediante `ultralytics` (latencia no reportada).
- Opciones de despliegue: libreria `ultralytics` (API Python y CLI `yolo predict`), exportacion a formatos soportados por Ultralytics (ONNX, TensorRT, etc., no detallados en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: ~6,9 ms por imagen (~145 FPS) en RTX 3090 a `imgsz=960`.
- Parametros de inferencia recomendados: `imgsz=960` y `conf=0,25`; el autor advierte que bajar a 640 reduce notablemente la precision porque los vehiculos lejanos ocupan pocos pixeles.

## Comparativa con modelos similares

No se han publicado comparativas con otros detectores en la informacion disponible. Como referencia estructural, el modelo se basa en YOLO26n de Ultralytics (2,38 M de parametros, AGPL-3.0), pero no hay datos de rendimiento de YOLO26n generico ni de alternativas como YOLOv8n o YOLO11n en la informacion proporcionada para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arianaz/parking-vehicle-type | ~2,38 M | no aplica | mAP@50 0,865 / mAP@50-95 0,799 (validacion propia) | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La clase `truck` tiene solo 27 cajas anotadas en total (19 en entrenamiento y 8 en validacion). El autor indica explicitamente que su deteccion no es fiable y que no debe usarse en produccion; recomienda ampliar a 150-300 cajas antes de desplegar.
- Dataset muy pequeno (140 imagenes) y de una unica escena de aparcamiento, con division temporal (112/28). La generalizacion a otras camaras, angulos o aparcamientos no esta validada.
- Las metricas de validacion presentan fluctuaciones: en la epoca 100 el mAP50 cae a 0,777 y el mAP50-95 a 0,712, frente a 0,865 y 0,799 en la epoca 82 seleccionada.
- Confusion entre clases: la frontera entre `van` y `car`/`truck` es subjetiva y el autor reconoce confusion mutua en la matriz de confusion.
- Riesgo de falsos positivos y negativos en vehiculos lejanos o parcialmente ocluidos; se recomienda `imgsz=960` en lugar de 640.
- Licencia AGPL-3.0: cualquier uso en producto comercial cerrado exige cumplir las obligaciones de la AGPL o adquirir una licencia enterprise de Ultralytics.
- El repositorio no incluye imagenes, videos ni anotaciones por privacidad; solo pesos, `results.csv` y metricas agregadas.
- Uso previsto: investigacion y asistencia; no apto para escenarios criticos de seguridad.
- Los tres modelos hermanos (tipo, orientacion y color) son detectores independientes con conjuntos de cajas distintos; para combinar atributos hay que emparejar por IoU (umbral sugerido >= 0,5).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianaz/parking-vehicle-type
- Modelo de orientacion de vehiculo: https://huggingface.co/arianaz/parking-vehicle-orientation
- Modelo de color de vehiculo: https://huggingface.co/arianaz/parking-vehicle-color
- Ultralytics (framework): no se proporciona URL en la informacion disponible
- Paper, blog o demo: no disponible en la informacion proporcionada
