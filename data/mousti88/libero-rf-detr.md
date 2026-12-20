# mousti88/libero-rf-detr

## Resumen

`mousti88/libero-rf-detr` es un repositorio de conversiones a ONNX de dos detectores de objetos en tiempo real de Roboflow: RF-DETR Nano y RF-DETR Small, ambos entrenados sobre COCO. El autor, mousti88, publica los pesos oficiales de Roboflow sin reentrenamiento ni cuantizacion, unicamente transformados de PyTorch a ONNX (opset 17, batch 1, tamano de entrada fijo). El objetivo declarado es alimentar Libero, una aplicacion local que convierte video de futbol amateur en estadisticas de partido.

La relevancia practica reside en que RF-DETR es un detector basado en DETR con backbone DINOv2 que combina precision de transformers con latencias de tiempo real, y esta version ONNX elimina la dependencia de PyTorch en inferencia, lo que facilita el despliegue en entornos con ONNX Runtime. El repositorio ocupa 0,2 GB e incluye dos ficheros: `rf-detr-nano.onnx` (entrada 1x3x384x384) y `rf-detr-small.onnx` (entrada 1x3x512x512). No es un modelo de lenguaje: no tiene parametros de texto, contexto ni capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (DETR con backbone DINOv2); variantes Nano y Small |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float32 sin cuantizar |
| Idiomas soportados | no disponible (modelo de deteccion de objetos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, batch size 1, entrada fija) |

Especificaciones adicionales de entrada y salida:

| Elemento | Valor |
|---|---|
| Entrada `input` | float32, 1x3xSxS (S=384 Nano, S=512 Small), RGB, resize sin letterboxing, escala 0-1, normalizacion ImageNet (mean 0.485/0.456/0.406, std 0.229/0.224/0.225) |
| Salida `dets` | 1x300x4, cajas normalizadas (cx, cy, w, h) |
| Salida `labels` | 1x300x91 logits indexados por categoria COCO (1 = persona, 37 = balon); aplicar sigmoide por clase |
| Libreria | onnx |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos de la familia DETR (Detection Transformer) desarrollado por Roboflow, que sustituye el backbone CNN clasico por un backbone DINOv2 y emplea un decoder transformer para predecir conjuntos de cajas y clases. El modelo se entrena sobre COCO, el conjunto estandar de deteccion con 80 categorias de objetos. Las variantes Nano y Small se diferencian en el tamano de entrada y la capacidad del modelo, con entradas fijas de 384x384 y 512x512 respectivamente.

Las conversiones de este repositorio se generaron con `rfdetr` 1.13.2 mediante `model.export(format="onnx")`, fijando opset 17, batch size 1 y tamano de entrada fijo. Segun la model card, no hubo reentrenamiento ni cuantizacion: los pesos son los checkpoints oficiales de COCO de Roboflow (`checkpoint_best_regular.pth`), modificados unicamente en formato. Los ficheros incluyen hashes sha256 publicados para verificacion de integridad. No se dispone de informacion sobre el numero de tokens, composicion del dataset ni tecnicas de ajuste adicionales, al no tratarse de un modelo de lenguaje.

## Capacidades

- Deteccion de objetos en imagenes RGB con 80 categorias COCO (persona, balon, vehiculos, animales, mobiliario, etc.).
- Salida de hasta 300 detecciones por imagen con cajas normalizadas y logits por clase; el umbral se aplica con sigmoide por clase.
- Inferencia en tiempo real: RF-DETR esta disenado para deteccion en vivo, adecuado para video.
- Ejecucion via ONNX Runtime sin dependencia de PyTorch en el entorno de inferencia.
- Dos variantes con compromiso precision/latencia: Nano (384x384) y Small (512x512).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo generativo.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Analisis de video de futbol amateur: el modelo detecta personas y balones (categoria 37) en cada fotograma, base para generar estadisticas de partido en la aplicacion Libero. La variante Nano permite procesar video en tiempo real en hardware modesto.
- Seguimiento de jugadores y balon en grabaciones deportivas: las cajas normalizadas de hasta 300 detecciones por fotograma alimentan un tracker posterior (por ejemplo, ByteTrack) para obtener trayectorias y posesion.
- Deteccion de personas en aplicaciones de aforo o seguridad: la categoria 1 (persona) con entrada 512x512 de la variante Small ofrece mayor precision en escenas con objetos pequenos.
- Procesamiento por lotes de imagenes en pipelines ONNX: al ser batch 1 y entrada fija, encaja en servicios de inferencia con ONNX Runtime o en aplicaciones de escritorio sin GPU dedicada.
- Prototipado de sistemas de vision en entornos sin PyTorch: la conversion ONNX simplifica el despliegue en C++, movil o navegador (via ONNX Runtime Web) para demos de deteccion.
- Filtrado previo en pipelines de analisis de video: usar el detector para recortar regiones de interes (jugadores, balon) antes de modelos mas costosos de reidentificacion o accion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de mAP, latencia ni comparativas numericas para estas conversiones ONNX.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,2 GB, por lo que ambos ficheros ONNX en float32 caben holgadamente en cualquier GPU consumer (menos de 1 GB de pesos).
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA o TensorRT); para tiempo real en video, una RTX 3060 o superior es suficiente para la variante Nano, y una RTX 4070 o superior para la Small a 512x512.
- Cabe en GPU consumer: si, incluidas GPUs de gama media y baja; tambien es viable en CPU con ONNX Runtime para procesamiento no critico en latencia.
- Opciones de despliegue: ONNX Runtime (CPU/CUDA/TensorRT/DirectML), ejecucion en Python con `onnxruntime`, o integracion en aplicaciones nativas. No se distribuyen pesos GGUF ni soporte directo de vLLM, llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Nano (este repo) | Detector DETR/DINOv2 | 384x384 | Apache 2.0 | ONNX | Hugging Face (mousti88/libero-rf-detr) |
| RF-DETR Small (este repo) | Detector DETR/DINOv2 | 512x512 | Apache 2.0 | ONNX | Hugging Face (mousti88/libero-rf-detr) |
| RF-DETR oficial (Roboflow) | Detector DETR/DINOv2 | variable | Apache 2.0 | PyTorch (.pth) | repo.roboflow.com / GitHub roboflow/rf-detr |
| YOLO (familia Ultralytics) | Detector CNN | variable | AGPL-3.0 / comercial | PyTorch, ONNX, TensorRT | Ultralytics |

La comparativa numerica de precision y latencia no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision exclusivamente: no genera texto ni responde preguntas; cualquier uso como "modelo" de lenguaje es incorrecto.
- Entrada fija y batch 1: no admite resoluciones distintas de 384x384 (Nano) o 512x512 (Small) ni lotes mayores sin reexportar.
- Preprocesado estricto: resize sin letterboxing y normalizacion ImageNet; omitir estos pasos degrada la deteccion.
- Salida con 300 consultas fijas: requiere aplicar sigmoide por clase y umbral de confianza, mas postprocesado NMS o filtrado, segun la aplicacion.
- Entrenado solo en COCO: el rendimiento en dominios muy distintos (imagenes medicas, satelitales, objetos no COCO) no esta garantizado.
- Riesgo de alucinacion en el sentido de falsos positivos en escenas con oclusiones o baja resolucion; no hay metricas publicadas para cuantificarlo.
- Licencia Apache 2.0 permite uso comercial, pero los creditos de Roboflow deben mantenerse; el autor declara que los pesos originales son Copyright 2025 Roboflow, Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni mantenimiento demostrado.
- Sin informacion sobre sesgos del dataset COCO ni sobre el rendimiento especifico en video de futbol declarado como caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/mousti88/libero-rf-detr
- Repositorio oficial de RF-DETR (Roboflow): https://github.com/roboflow/rf-detr
- Pesos originales Nano: https://repo.roboflow.com/rfdetr/nano_coco/checkpoint_best_regular.pth
- Pesos originales Small: https://repo.roboflow.com/rfdetr/small_coco/checkpoint_best_regular.pth
