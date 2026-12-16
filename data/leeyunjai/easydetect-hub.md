# leeyunjai/easydetect-hub

## Resumen

easydetect hub es una colección de 548 modelos de visión por computador listos para ejecutar, entrenados sobre 218 conjuntos de datos públicos y publicada por el usuario leeyunjai en Hugging Face. La colección cubre cuatro tareas: detección de objetos (210 modelos), segmentación con máscaras (11), estimación de keypoints o pose (3) y clasificación de imágenes (77). Cada modelo se distribuye como un único archivo ONNX autocontenido, con los nombres de las clases y el umbral de confianza incluidos dentro del propio fichero, de modo que no requiere PyTorch ni GPU para la inferencia.

El problema que resuelve es la fricción habitual del despliegue de visión en dispositivos de borde: en lugar de configurar dependencias, exportar pesos y ajustar preprocesado, el usuario instala la librería `easydetect` (que incorpora ONNX Runtime y OpenVINO) y ejecuta el modelo con una línea de código. La familia base, ed-s, es un DETR en tiempo real de unos 10 millones de parámetros sin NMS, con variantes a 320 y 640 píxeles y una variante mayor (ed-l 640) orientada a GPU. La relevancia de la colección reside en su cobertura temática (agricultura, seguridad, medicina, documentos, industria, juegos, etc.), su rendimiento medido en CPU, NPU y Raspberry Pi, y su enfoque en modelos pequeños y cuantizados a 8 bits para hardware de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR en tiempo real (familia ed-s / ed-l), sin NMS |
| Parametros totales | ed-s: ~10 M; ed-l: no disponible |
| Parametros activos | no disponible (no es MoE; no aplica) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP32 y INT8 (8 bits); OpenVINO para NPU Intel |
| Idiomas soportados | no disponible (modelos de visión; las clases van en ingles) |
| Licencia | Base ed-s: Apache-2.0; cada modelo hereda los terminos de su dataset (license_name: dataset-terms) |
| Formato de pesos | ONNX (un unico fichero .onnx por modelo); checkpoint PyTorch para fine-tuning |

Datos adicionales de la coleccion:

| Parametro | Valor |
|---|---|
| Numero de modelos | 548 (536 de deteccion/segmentacion/pose + 77 clasificadores; hay solapamiento en el recuento) |
| Datasets cubiertos | 218 |
| Resoluciones | ed-s 320 (224 modelos), ed-s 640 (224), ed-l 640 (23), ed-s 224 clasificadores (77) |
| Tamano del repositorio | 73,9 GB |
| Libreria | easydetect (PyPI), version 0.8.3 o posterior |

## Arquitectura y entrenamiento

Los modelos de deteccion y segmentacion se basan en ed-s, un DETR en tiempo real de aproximadamente 10 millones de parametros. Al tratarse de una arquitectura tipo DETR (transformer para deteccion con conjuntos de predicciones), elimina la necesidad de supresion de no-maximos (NMS), lo que simplifica el pipeline de inferencia y evita el ajuste del umbral de IoU. Existen tres variantes de tamano/resolucion: ed-s a 320 px (orientada a dispositivos pequenos, con ficheros de 8 bits), ed-s a 640 px (mayor precision) y ed-l a 640 px (variante mayor pensada para GPU, con mejores puntuaciones que ed-s). Los clasificadores usan ed-s a 224 px.

Cada modelo de la coleccion se entrena sobre un dataset publico concreto (COCO 2017, AP-10K, Oxford-IIIT Pet, Quick Draw!, Roboflow 100, Global Wheat Head 2021, D-Fire, SwinePose, entre otros) y se evalua sobre las imagenes de validacion del propio dataset siguiendo el protocolo de COCO, incluyendo la version cuantizada a 8 bits. La coleccion incluye el checkpoint necesario para hacer fine-tuning desde cada modelo, y la herramienta easydetect lab permite entrenar con imagenes propias desde el navegador, incluso sin conexion. No se detallan en la model card los tokens de entrenamiento ni el uso de RLHF/DPO (no aplicable a modelos de vision discriminativos).

## Capacidades

- Deteccion de objetos (cajas delimitadoras) con 210 modelos entrenados sobre 218 datasets publicos, resueltos con una sola llamada: `Detector("taco-ed-l-640.onnx")("photo.jpg")`.
- Segmentacion de instancias con mascaras en 11 modelos (por ejemplo, COCO 2017 y Oxford-IIIT Pet).
- Estimacion de pose/keypoints en 3 modelos (AP-10K, SwinePose).
- Clasificacion de imagenes con 77 modelos a 224 px, incluido Quick, Draw! 100 (100 clases orientadas al aula, con version de 345 clases via `quickdraw`).
- Deteccion multi-objeto sobre dibujos: variante detectora de Quick, Draw! que localiza y nombra cada dibujo en un mismo lienzo.
- Inferencia en CPU de portatil, NPU de Intel (via OpenVINO) y Raspberry Pi, sin PyTorch ni GPU.
- Cuantizacion INT8 integrada para dispositivos con recursos limitados.
- Fine-tuning sobre datos propios mediante checkpoints incluidos y easydetect lab.
- Metadatos autocontenidos: nombres de clases y umbral de confianza embebidos en el fichero ONNX.
- No incluye capacidades de lenguaje, tool calling ni agentes: son modelos de vision puros.

## Casos de uso

- Deteccion de residuos para reciclaje: el modelo Recode waste (RF100VL) puede identificar y clasificar tipos de residuo en camaras de clasificacion de bajo coste, ejecutandose en CPU o NPU sin GPU dedicada.
- Vigilancia de incendios forestales: D-Fire detecta humo y fuego en imagenes de camaras fijas, adecuado para despliegues en dispositivos de borde con alimentacion limitada gracias a la variante INT8 de 320 px.
- Control de calidad agricola: Global Wheat Head 2021 cuenta espigas de trigo en imagenes de campo, y la inferencia en 318 ms por imagen a 320 px en Raspberry Pi 4B permite estaciones de monitorizacion autonomas.
- Ganaderia de precision: SwinePose estima la pose de cerdos para monitorizar comportamiento y bienestar animal en granjas, combinando deteccion y keypoints en un solo modelo.
- Reconocimiento de cartas de poker o naipes: poker-cards y uno-deck (Roboflow 100) sirven para sistemas de vision en mesas de juego automatizadas o aplicaciones de conteo de cartas.
- Educacion e interfaces creativas: Quick, Draw! 100 clasifica dibujos a mano en tiempo real desde el navegador, util para talleres escolares y demos interactivas.
- Inspeccion industrial: datasets de la categoria "industry and electronics" permiten detectar defectos o componentes en lineas de produccion con hardware convencional.
- Analisis de documentos y pantallas: la categoria "documents and screens" cubre deteccion de elementos en capturas y documentos digitalizados para flujos de OCR previo o automatizacion de escritorio.
- Prototipado rapido de vision: un desarrollador puede probar 548 modelos desde el navegador o con `pip install easydetect` antes de comprometerse con un dataset, acelerando la fase de evaluacion.

## Benchmarks y rendimiento

La model card indica que cada modelo se evalua sobre las imagenes de validacion de su dataset, con el protocolo de COCO y incluyendo la version INT8, pero no incluye las tablas de metricas concretas en el texto disponible (señala que "los numeros estan en las tablas y en la pagina de cada modelo"). Por tanto:

No se han publicado resultados de benchmarks agregados en la informacion disponible.

Tiempos de inferencia publicados para ed-s:

| Plataforma | Resolucion | Precision | Latencia |
|---|---|---|---|
| CPU Intel | 640 px | FP32 | 26 ms por imagen |
| NPU Intel (OpenVINO) | 640 px | FP32 | 38 ms por imagen |
| Raspberry Pi 4B | 320 px | INT8 | 318 ms por imagen |

## Requisitos de hardware

- ed-s (~10 M parametros) es lo bastante ligero para ejecutarse en CPU de portatil: 26 ms por imagen a 640 px, sin GPU.
- Raspberry Pi 4B ejecuta la variante de 320 px en INT8 a 318 ms por imagen, lo que la hace viable para aplicaciones no criticas en latencia.
- NPU de Intel soportadas via OpenVINO (38 ms a 640 px); se recomiendan procesadores Intel con NPU integrada (por ejemplo, Core Ultra) para este camino.
- ed-l 640, la variante mayor, esta orientada a GPU; no se especifica la VRAM necesaria (no disponible).
- No se requieren GPUs de gama alta (A100, H100) para inferencia; el consumo estimado de VRAM para ed-s es muy bajo y la inferencia puede ser completamente sin GPU.
- Despliegue: libreria `easydetect` (PyPI, 0.8.3 o posterior), que instala ONNX Runtime y OpenVINO; compatible con cualquier runtime ONNX estandar. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI (no aplicable a modelos de vision).
- Fine-tuning requiere PyTorch, ya sea local o mediante easydetect lab en el navegador.

## Comparativa con modelos similares

| Caracteristica | easydetect hub (ed-s) | YOLOv8n (Ultralytics) | RT-DETR (Baidu) |
|---|---|---|---|
| Parametros | ~10 M | ~3,2 M | ~20 M (R50) |
| Arquitectura | DETR en tiempo real, sin NMS | YOLO CNN, con NMS | DETR en tiempo real |
| Formato | ONNX autocontenido (clases y umbral incluidos) | PyTorch + export ONNX | PyTorch + export |
| Tareas | Deteccion, segmentacion, pose, clasificacion | Deteccion, segmentacion, pose, clasificacion, OBB | Deteccion |
| Cobertura de datasets | 218 datasets publicos, 548 modelos listos | Modelos genericos preentrenados (COCO) | COCO y entrenamiento a medida |
| Cuantizacion INT8 | Incluida y evaluada | Disponible via export | Disponible |
| Licencia | Base Apache-2.0; modelos ligados a terminos del dataset | AGPL-3.0 (uso comercial requiere licencia) | Apache-2.0 |
| Entrenamiento propio | easydetect lab en navegador, offline | Ultralytics CLI | PaddleDetection |

La ventaja diferencial de easydetect hub frente a alternativas como YOLOv8 es la variedad: en lugar de un modelo generico de COCO, ofrece 548 modelos afinados por dataset con licencias y metricas documentadas, y evita la licencia AGPL de Ultralytics en su base. Frente a RT-DETR original, ofrece variantes mucho mas pequenas (10 M frente a 20 M) y un pipeline de despliegue mas simple.

## Limitaciones y advertencias

- Licencias heterogeneas: la base ed-s es Apache-2.0, pero cada modelo hereda los terminos de su dataset de entrenamiento (license_name: dataset-terms). Es obligatorio revisar los terminos de cada dataset antes de cualquier uso comercial; algunos datasets pueden prohibirlo.
- La model card exige mantener el credito correspondiente en los usos permitidos.
- Cobertura limitada por dominio: cada modelo solo reconoce las clases de su dataset; no hay generalizacion zero-shot entre dominios ni soporte de texto libre.
- Rendimiento en Raspberry Pi (318 ms por imagen a 320 px) limita la aplicabilidad a video en tiempo real con multiples fps en ese hardware.
- Solo hay 3 modelos de pose y 11 de segmentacion, frente a los 210 detectores: la cobertura de tareas distintas a la deteccion es reducida.
- Las metricas por modelo no estan agregadas en la model card; hay que consultar la pagina de cada modelo para conocer su mAP antes de elegir.
- Los nombres de las clases aparecen en ingles; no se documenta localizacion de etiquetas a otros idiomas.
- El repositorio pesa 73,9 GB, por lo que clonarlo completo es poco practico; se recomienda descarga selectiva por modelo.
- Al ser modelos de vision discriminativos, no aplican los riesgos tipicos de alucinacion de LLMs, pero si existen falsos positivos y falsos negativos de deteccion que deben validarse por caso de uso.
- La coleccion es relativamente reciente (creada en noviembre de 2026) y con pocas descargas (285), de modo que el soporte comunitario y la madurez en produccion son limitados.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/leeyunjai/easydetect-hub
- Demo en navegador: https://themakerrobot.github.io/easydetect/
- Space en Hugging Face: https://huggingface.co/spaces/leeyunjai/easydetect
- Paquete en PyPI: https://pypi.org/project/easydetect/
- Repositorio GitHub: https://github.com/themakerrobot/easydetect
- easydetect lab (entrenamiento propio): https://themakerrobot.github.io/easydetect-lab/ y https://github.com/themakerrobot/easydetect-lab
- Ejemplo interactivo de Quick, Draw! 100: https://themakerrobot.github.io/easydetect/try.html#quickdraw-100/ed-s-224-cls
- Terminos de licencia: https://huggingface.co/leeyunjai/easydetect-hub#licence
