# BlurCue/rfdetr-large-1280-face-plate-onnx

## Resumen

RF-DETR Large 1280 es un modelo de deteccion de objetos en formato ONNX desarrollado por BlurCue, orientado a la localizacion simultanea de cinco clases: bicicleta, cara, persona, matricula y vehiculo. El modelo parte de la arquitectura RF-DETR (una variante de DETR con backbone Real-Time) y se ha entrenado durante 100 epocas sobre el conjunto interno `v5-resolution-1920-box`, alcanzando un mAP@50 de 0,792 y un mAP@50-95 de 0,570 en el mejor checkpoint EMA.

El artefacto publicado es una exportacion ONNX dinamica en batch (opset 17) con paridad verificada frente a la exportacion estatica de batch 1 (diferencia menor o igual a 1e-5). Acepta un tensor float32 RGB de dimensiones `[batch, 3, 1280, 1280]`, lo que lo hace adecuado para despliegue en pipelines de vision por computador en produccion, especialmente en escenarios de privacidad (desenfoque de caras y matriculas) que sugiere el nombre del proyecto.

Su relevancia radica en combinar deteccion de alta resolucion (1280x1280) con un formato ONNX portable y licencia Apache 2.0, lo que facilita la integracion en entornos con ONNX Runtime, TensorRT o similar sin depender de frameworks de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (DETR con backbone Real-Time), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (el artefacto publicado es float32) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), batch dinamico |
| Resolucion de entrada | 1280 x 1280, float32 RGB, `[batch, 3, 1280, 1280]` |
| Clases detectadas | bicycle, face, person, plate, vehicle |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura RF-DETR, una variante de DETR (Detection Transformer) que incorpora un backbone de tipo Real-Time y un mecanismo de deteccion end-to-end sin necesidad de anchors ni NMS. La entrada es una imagen RGB de 1280x1280, lo que permite detectar objetos pequenos como caras y matriculas con mayor fidelidad que resoluciones menores.

El entrenamiento se realizo durante 100 epocas sobre el dataset interno `v5-resolution-1920-box`, con un mejor checkpoint EMA que alcanzo mAP@50 = 0,792 y mAP@50-95 = 0,570. La exportacion a ONNX se hizo con opset 17 y batch dinamico, verificando paridad numerica frente a la exportacion estatica de batch 1 con una diferencia menor o igual a 1e-5. El modelo detecta cinco clases en el siguiente orden de entrenamiento: bicycle, face, person, plate y vehicle. No se dispone de informacion sobre el numero total de tokens, composicion del dataset ni tecnicas de RLHF/DPO (no aplicables a un modelo de deteccion).

## Capacidades

- Deteccion de objetos en cinco clases: bicicleta, cara, persona, matricula y vehiculo.
- Entrada de imagen RGB de 1280x1280 en float32.
- Inferencia con batch dinamico (soporta batch mayor que 1).
- Exportacion ONNX opset 17 con paridad numerica verificada frente a batch estatico.
- Deteccion end-to-end sin NMS (propia de la familia DETR).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision puro).
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Desenfoque de caras y matriculas en imagenes y video: el modelo detecta las clases `face` y `plate` a 1280x1280, lo que permite aplicar blur o pixelado sobre regiones sensibles antes de publicar contenido, cumpliendo requisitos de privacidad (por ejemplo, RGPD).
- Anonimizacion en pipelines de videovigilancia: al aceptar batch dinamico, se pueden procesar multiples frames por inferencia en ONNX Runtime, reduciendo el coste por frame en flujos de video.
- Analisis de trafico urbano: las clases `person`, `vehicle`, `bicycle` y `plate` permiten contar y clasificar usuarios de la via, asi como identificar matriculas en escenarios de control de acceso.
- Control de acceso vehicular: la deteccion conjunta de `vehicle` y `plate` facilita localizar la matricula dentro del vehiculo para su posterior OCR.
- Moderacion de contenido en plataformas: la deteccion de `person` y `face` permite localizar sujetos en imagenes subidas por usuarios para aplicar politicas de moderacion o censura.
- Despliegue en edge con ONNX Runtime o TensorRT: al ser un artefacto ONNX portable, puede ejecutarse en GPUs consumer o en dispositivos con aceleracion ONNX, integrándose en aplicaciones de vision en tiempo real.
- Generacion de datasets etiquetados: el modelo puede usarse como pre-etiquetador en pipelines de anotacion, aprovechando su mAP@50 de 0,792 para reducir el trabajo manual.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP@50 | 0,792 |
| mAP@50-95 | 0,570 |
| Epocas de entrenamiento | 100 |
| Paridad ONNX vs. batch estatico | <= 1e-5 |

No se han publicado resultados de benchmarks adicionales (COCO, etc.) en la informacion disponible. Los valores anteriores corresponden al conjunto interno `v5-resolution-1920-box` y no son directamente comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0,3 GB, por lo que el peso del modelo en float32 es del orden de cientos de MB, pero la activacion a 1280x1280 con batch dinamico incrementa el consumo.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del artefacto y la resolucion de entrada, se espera que quepa en GPUs consumer con al menos 8-12 GB de VRAM, aunque no hay datos confirmados.
- Cabe en GPU consumer: no confirmado; el modelo es de tipo "large" y procesa 1280x1280, por lo que se recomienda al menos una GPU de gama media-alta.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), TensorRT, cualquier runtime compatible con ONNX opset 17.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Clases | Licencia | Formato |
|---|---|---|---|---|---|
| RF-DETR Large 1280 (este) | no disponible | 1280x1280 | 5 (bicycle, face, person, plate, vehicle) | Apache 2.0 | ONNX |
| YOLOv8 Large | no disponible en la informacion | configurable | 80 (COCO) | AGPL-3.0 / comercial | PyTorch, ONNX |
| DETR (original) | no disponible en la informacion | 800x1333 | 80 (COCO) | Apache 2.0 | PyTorch |

No se dispone de datos de benchmarks publicos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable. Las alternativas citadas se incluyen como referencia de categoria (deteccion de objetos end-to-end o en tiempo real), pero sus cifras no se han verificado en esta ficha.

## Limitaciones y advertencias

- El modelo esta entrenado para cinco clases concretas; no detecta otras categorias fuera de bicycle, face, person, plate y vehicle.
- Los benchmarks reportados (mAP@50 = 0,792, mAP@50-95 = 0,570) son sobre un dataset interno (`v5-resolution-1920-box`) y no son comparables con resultados publicos de COCO u otros conjuntos estandar.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni distribucion demografica de las imagenes, por lo que el rendimiento puede degradarse en dominios distintos al de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos/negativos en deteccion, especialmente en objetos pequenos u ocluidos.
- La resolucion fija de 1280x1280 implica un coste computacional elevado frente a modelos a 640x640; no se ha documentado el impacto en latencia.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se publica con 0 descargas y 0 likes, lo que sugiere ausencia de validacion comunitaria.
- No se han publicado pesos en otros formatos (PyTorch, GGUF) ni cuantizaciones; solo existe el artefacto ONNX float32.
- La fecha de creacion (2026-12-18) y el contexto del repositorio indican que es un artefacto reciente y poco contrastado.

## Enlaces

- Hugging Face: https://huggingface.co/BlurCue/rfdetr-large-1280-face-plate-onnx
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
