# krau/anime-body-part-yolo26m

## Resumen

`krau/anime-body-part-yolo26m` es un detector de objetos basado en YOLO26m, desarrollado por el usuario krau, especializado en la deteccion de 16 clases de partes del cuerpo en ilustraciones anime y 2D. Forma parte del pipeline de la galeria ManyACG y esta pensado para indexacion de ilustraciones, recuperacion y clasificacion de contenido. El modelo se distribuye en formato ONNX (estatico a 640x640, opset 18) y como checkpoint PyTorch, con una version v2.1 que mejora la deteccion de pies en primer plano.

La arquitectura subyacente es YOLO26m de Ultralytics, una red de deteccion de objetos de tipo single-stage. El modelo detecta 16 clases que incluyen desde categorias generales como `person`, `head` o `face` hasta categorias anatomicas especificas como `armpit`, `bust`, `genitalia` o `anus`. Su relevancia actual radica en que cubre una necesidad concreta de las galerias de ilustracion: el etiquetado automatico de partes del cuerpo para filtrado, busqueda y moderacion de contenido, un nicho que los detectores genericos no cubren con la granularidad necesaria.

El modelo tiene un tamano de repositorio de 0,3 GB, 121 descargas y 2 likes en Hugging Face. La licencia es AGPL-3.0, lo que impone obligaciones copyleft para uso en red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m (Ultralytics), red de deteccion single-stage |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en float32 para ONNX) |
| Idiomas soportados | no disponible (modelo de vision; la model card declara en y zh para la documentacion) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (v2.1.onnx, v2.onnx) y PyTorch checkpoint (v2.1.pt, v2.pt) |

Especificaciones adicionales del contrato ONNX:

| Item | Valor |
|---|---|
| Entrada | `images`, float32, `[1, 3, 640, 640]`, NCHW, RGB, rango 0..1 |
| Preprocesamiento | Letterbox de Ultralytics a 640, pad 114, division por 255 |
| Salida | `output0`, `[1, 20, 8400]` |
| Layout de salida | 4 valores de caja + 16 scores de clase; sin objectness |
| Formato de caja | `xywh` en el marco de 640x640 |
| NMS | No incluido en el grafo; usar NMS por clase a IoU 0.70 |
| Maximo de detecciones | 300 |

## Arquitectura y entrenamiento

El modelo se basa en YOLO26m de Ultralytics, una arquitectura de deteccion de objetos single-stage que produce predicciones directas de cajas y clases en una sola pasada. La salida del grafo ONNX tiene 20 canales por ancla (4 de caja + 16 de clase) sobre 8400 anclas, lo que corresponde a la rejilla multi-escala estandar de YOLO a 640x640. No se incluye objectness en la salida, lo que simplifica el decodificado: cada ancla emite directamente 16 scores de clase.

El entrenamiento se realizo sobre un conjunto de datos de ilustraciones anime/2D con 16 clases. No se dispone de informacion sobre el numero total de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un detector de objetos). La version v2.1 se obtuvo mediante fine-tuning desde `v2.pt` tras reparar aproximadamente 3.300 muestras de pies/suelas en primer plano que se habian perdido (mas de 5.500 cajas), anotadas con asistencia de un VLM. En muestras de validacion de pies en primer plano no vistas, la tasa de acierto paso del 10% (v2) al 85% (v2.1), con un ligero compromiso en clases dispersas como `armpit` y `shoulder` (-2% a -4% mAP50).

## Capacidades

- Deteccion de objetos en ilustraciones anime y 2D con 16 clases: `person`, `halfbody`, `head`, `face`, `eye`, `shoulder`, `armpit`, `bust`, `nipple`, `belly`, `hand`, `hip`, `buttocks`, `genitalia`, `anus`, `foot`.
- Deteccion de partes del cuerpo con granularidad anatomica, orientada a indexacion y moderacion de contenido.
- Inferencia via ONNX Runtime o Ultralytics (Python), con contrato ONNX documentado para integracion en otros lenguajes.
- Umbrales por clase recomendados: 0.25 para la mayoria, 0.30 para `anus`, `armpit`, `buttocks` y `foot`.
- NMS por clase a IoU 0.70 con maximo de 300 detecciones.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision, no de lenguaje).
- No es un clasificador de seguridad ni un filtro de contenido; la model card lo indica explicitamente.

## Casos de uso

- Indexacion de galerias de ilustracion: el modelo etiqueta automaticamente las partes del cuerpo presentes en cada imagen, permitiendo busqueda y filtrado por regiones anatomicas en pipelines como ManyACG.
- Moderacion de contenido en plataformas de arte 2D: las clases `genitalia`, `anus`, `nipple` y `buttocks` permiten marcar imagenes para revision humana o aplicar politicas de visibilidad, aunque el modelo no sustituye a un clasificador de seguridad.
- Recuperacion visual (retrieval) por region: al disponer de cajas por clase, se pueden recortar regiones concretas (por ejemplo, `face` o `hand`) para alimentar indices de similitud o embeddings.
- Etiquetado asistido para entrenamiento de otros modelos: las detecciones sirven como pre-anotaciones para acelerar la creacion de datasets de partes del cuerpo en ilustraciones.
- Clasificacion de contenido por composicion: contar y localizar clases como `halfbody`, `head` o `foot` permite inferir el encuadre de la ilustracion (plano completo, medio cuerpo, primer plano) para organizar colecciones.
- Integracion en pipelines de CI/CD de procesamiento de imagenes: el formato ONNX estatico a 640x640 con contrato documentado facilita el despliegue en servicios de inferencia sin dependencia de PyTorch.
- Analisis de datasets de arte: medir la distribucion de partes del cuerpo en un corpus de ilustraciones para estudios de composicion o para detectar sesgos en colecciones.

## Benchmarks y rendimiento

Metricas de validacion interna del autor, sobre el split de validacion final:

| Metrica | v2.1 (val de `foot` actualizada) | v2 |
|---|---:|---:|
| Precision | 0.91265 | 0.90838 |
| Recall | 0.89606 | 0.91182 |
| mAP50 | 0.93034 | 0.94222 |
| mAP50-95 | 0.76763 | 0.78445 |

Mejora especifica de v2.1: en muestras de validacion de pies/suelas en primer plano no vistas, la tasa de acierto paso del 10% (v2) al 85% (v2.1). Compromiso: `armpit` y `shoulder` pierden entre 2% y 4% de mAP50. Las metricas por clase estan disponibles en `assets/metrics/validation-per-class-v2.1.csv` y `assets/metrics/validation-per-class.csv`.

No se han publicado resultados de benchmarks estandar (COCO, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 0,3 GB e incluye los pesos ONNX y PyTorch; el modelo YOLO26m es de tamano medio y cabe holgadamente en GPUs consumer.
- GPU recomendadas: no disponible. Por el tamano del modelo y la entrada estatica de 640x640, es adecuado para GPUs consumer como RTX 3060, RTX 4090 o superiores, y para GPUs de datacenter (A100, H100) en despliegues de alto throughput.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque no se proporcionan cifras exactas.
- Opciones de despliegue: Ultralytics (`pip install "ultralytics>=8.4.236"`), ONNX Runtime, o cualquier runtime compatible con ONNX (opset 18). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia generica de la familia, YOLO26m de Ultralytics es el backbone sobre el que se construye este modelo, pero no se dispone de cifras de parametros, contexto ni rendimiento de alternativas para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente para ilustraciones anime y 2D; no es adecuado para fotografias, personas reales ni renders 3D.
- Las clases `armpit`, `anus` y `buttocks` son las mas debiles segun el propio autor.
- Las etiquetas pueden contener ruido en las cajas y desplazamiento de dominio (domain shift).
- Puede fallar en la deteccion de contenido explicito o producir falsos positivos; no sustituye a un clasificador de seguridad.
- La model card advierte explicitamente que el modelo no debe usarse para crear o distribuir contenido ilegal.
- Licencia AGPL-3.0: impone obligaciones copyleft, incluida la obligacion de ofrecer el codigo fuente a los usuarios de servicios en red que lo utilicen. Revisar implicaciones antes de uso comercial.
- La salida ONNX no incluye NMS; es necesario aplicar decodificado `xywh`, filtrado por umbral y NMS por clase (IoU 0.70) para obtener detecciones finales.
- No se dispone de informacion sobre sesgos demograficos ni sobre el idioma de las anotaciones (la documentacion esta en ingles y chino).

## Enlaces

- Hugging Face: https://huggingface.co/krau/anime-body-part-yolo26m
- Repositorio ManyACG: https://github.com/krau/ManyACG
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
- Archivos del modelo en el repositorio: `v2.1.onnx`, `v2.1.pt`, `v2.onnx`, `v2.pt`, `label.json`, `class_names.json`, `onnx_metadata.json`
- Metricas: `assets/metrics/validation-per-class-v2.1.csv`, `assets/metrics/validation-per-class.csv`, `assets/metrics/plots-v2.1/`, `assets/metrics/plots/`
- Licencia: `LICENSE` (AGPL-3.0) y `NOTICE.md` en el repositorio
