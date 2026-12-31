# JoshPola96/gloved-hand-detector

## Resumen

Gloved Hand Detector es un detector de objetos basado en YOLOv8m, desarrollado por JoshPola96 y publicado en Hugging Face el 31 de diciembre de 2026. Su tarea es localizar manos en imágenes y clasificar cada una como `gloved` (con guante) o `not-gloved` (sin guante), lo que lo orienta a aplicaciones de seguridad laboral y vigilancia del uso de equipos de proteccion individual (EPI/PPE).

El modelo parte de los pesos de YOLOv8m preentrenados por Ultralytics sobre Open Images y se ha ajustado finamente con 25 epocas a 640 pixeles sobre un conjunto propio de 5.625 imagenes de entrenamiento, con 536 de validacion y 536 de test. Tiene 25,8 millones de parametros y procesa imagenes RGB de cualquier tamano reescaladas a 640.

Su relevancia es limitada pero util como linea base: el autor lo presenta explicitamente como punto de partida para reentrenar con imagenes de la camara propia de cada planta, laboratorio o cocina, y advierte de que no es un sistema de seguridad certificado. El modelo se distribuye bajo licencia AGPL-3.0 por herencia de Ultralytics YOLOv8, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector de objetos convolucional de una etapa) |
| Parametros totales | 25,8 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen RGB reescalada a 640 pixeles) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `.pt`; no se documentan variantes GGUF/ONNX/INT8) |
| Idiomas soportados | no disponible (modelo de vision, no de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (checkpoint PyTorch de Ultralytics) |

## Arquitectura y entrenamiento

YOLOv8m es un detector de objetos de una sola etapa con backbone y neck convolucionales y cabecera de prediccion densa anclaje-libre. El modelo trabaja sobre imagenes RGB de cualquier resolucion que se reescalan a 640 pixeles y devuelve cajas delimitadoras con dos clases: `0` (`gloved`) y `1` (`not-gloved`), cada una con su confianza.

El entrenamiento consistio en 25 epocas a 640 pixeles con batch de 16 y ajustes por defecto de Ultralytics, partiendo de los pesos de YOLOv8 sobre Open Images; la mejor epoca fue la 22. El conjunto de datos propio (Gloved vs Bare Hands) tiene 5.625 imagenes de entrenamiento, 536 de validacion y 536 de test, y el autor indica que las copias de una misma foto, los fotogramas de un mismo video y las imagenes parecidas se agruparon siempre en el mismo split para que el test refleje escenas no vistas. La documentacion no menciona tecnicas de aumento, RLHF, DPO ni innovaciones de decodificacion destacables.

## Capacidades

- Deteccion de manos en imagenes RGB con cajas delimitadoras.
- Clasificacion binaria por caja: `gloved` frente a `not-gloved`.
- Salida con puntuacion de confianza por deteccion, configurable mediante el umbral `conf` (el autor recomienda 0,35 para su evaluacion).
- Entrada de imagenes de cualquier tamano, reescaladas internamente a 640 pixeles.
- Inferencia programatica en Python mediante la libreria `ultralytics` y descarga de pesos con `huggingface_hub`.
- Reentrenamiento adicional documentado con `model.train(data="data.yaml", epochs=20, imgsz=640)`.
- No soporta tool calling, razonamiento multietapa, agentes, texto ni audio: es exclusivamente un modelo de vision por ordenador.

## Casos de uso

- Monitorizacion de cumplimiento de EPI en planta de produccion: el modelo detecta manos y devuelve `gloved`/`not-gloved` con confianza, de modo que un sistema de control puede alertar cuando aparece una mano sin guante en la zona laboral; se recomienda reentrenar con imagenes de la camara real antes de desplegar.
- Control de acceso a zonas restringidas (laboratorios quimicos, salas blancas, cocinas industriales): verificacion automatica previa al paso a traves de tornos o puertas, combinada con una compuerta de rechazo si se detecta `not-gloved` por encima del umbral.
- Registro y auditoria de seguridad: procesar lotes de fotogramas para generar estadisticas de cumplimiento por turno o linea, usando la confianza y las cajas para filtrar detecciones dudosas.
- Linea base para proyectos propios: el propio autor lo posiciona como checkpoint inicial para ajuste fino con las imagenes y condiciones de camara especificas de cada instalacion.
- Investigacion academica y comparativa de detectores: util como referencia YOLOv8m en tareas de deteccion de manos y EPI, con metricas publicadas y dataset asociado para replicar experimentos.
- Automatizacion de inspeccion en procesos alimentarios: deteccion de manos enguantadas como requisito de higiene en imagenes de camaras fijas, con revision humana posterior para limitar los falsos positivos.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false`) sobre el split de test del dataset JoshPola96/gloved-vs-bare-hands:

| Metrica | Precision | Recall | mAP@50 | mAP@50-95 |
|---|---|---|---|---|
| gloved | 0,535 | 0,409 | 0,387 | 0,214 |
| not-gloved | 0,621 | 0,329 | 0,373 | 0,226 |
| media | 0,578 | 0,369 | 0,380 | 0,220 |

Segun la model card, con umbral de confianza del 35% el modelo encuentra 358 de las 950 manos del conjunto de test con la etiqueta correcta, etiqueta mal 54, omite 538 y genera 253 cajas donde no hay mano anotada. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; por tamano (YOLOv8m, 25,8 millones de parametros) cabe previsiblemente en GPUs de consumo de gamas medias y altas, aunque el autor no publica cifras.
- GPU recomendadas: no disponible (no se indican modelos concretos como A100, H100 o RTX 4090).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el checkpoint es Python/PyTorch y la inferencia con `ultralytics` puede ejecutarse tambien en CPU, sin latencias publicadas.
- Opciones de despliegue: libreria `ultralytics` (entrada documentada con `YOLO(...).predict`); no se documenta exportacion a ONNX, TensorRT, OpenVINO, TFLite ni GGUF, aunque la libreria subyacente suele soportarla.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Tamano del repositorio: 0,1 GB, coherente con un unico checkpoint `.pt`.

## Comparativa con modelos similares

No se han proporcionado datos comparables de modelos alternativos en la informacion disponible. Como referencia interna, el propio modelo se compara con su version por defecto de Ultralytics: ambos usan la arquitectura YOLOv8m, pero este ultimo esta entrenado sobre Open Images y no detecta la clase `gloved`/`not-gloved`; la comparativa frente a otros detectores de manos o de EPI no esta disponible.

| Modelo | Arquitectura | Parametros | Contexto/entrada | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| Gloved Hand Detector (JoshPola96) | YOLOv8m | 25,8 M | imagen RGB a 640 px | mAP@50 = 0,380; mAP@50-95 = 0,220 | AGPL-3.0 |
| Ultralytics YOLOv8m (base) | YOLOv8m | 25,8 M | imagen RGB a 640 px | no disponible en esta ficha | AGPL-3.0 |
| Otros detectores de manos/EPI | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sobreajuste al dominio de origen: cerca del 85% de las imagenes de entrenamiento provienen de tres escenas grabadas; el modelo rinde peor en habitaciones, guantes y angulos de camara nuevos.
- Metricas bajas: recall medio de 0,369 y mAP@50-95 de 0,220; en el test omite 538 de 950 manos y genera 253 cajas sin mano anotada.
- No es un sistema de seguridad certificado: el propio autor desaconseja usarlo como unica comprobacion de proteccion individual.
- Riesgo de alucinacion/falsos positivos: el modelo puede generar cajas sobre regiones sin manos etiquetadas, por lo que cualquier decision automatizada debe filtrarse por confianza y validarse.
- Licencia AGPL-3.0: obliga a liberar el codigo fuente de las aplicaciones que lo integren si se distribuyen o se ofrecen como servicio por red; es una restriccion relevante para uso comercial propietario.
- Sin informacion sobre sesgos de genero, tono de piel, tipo de guante o condiciones de iluminacion; no se han documentado evaluaciones en esos ejes.
- Modelo solo de vision: no procesa texto ni idiomas, con cero descargas y cero likes en Hugging Face en el momento de la ficha, lo que indica un proyecto incipiente sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/JoshPola96/gloved-hand-detector
- Dataset: https://huggingface.co/datasets/JoshPola96/gloved-vs-bare-hands
- Notebook de entrenamiento y evaluacion (Kaggle): https://www.kaggle.com/code/joshpeter96/gloved-or-bare-hands-training-yolov8
- Codigo del proyecto (GitHub): https://github.com/JoshPola96/gloved-ungloved-yolov8
- Copia del modelo en Kaggle: https://www.kaggle.com/models/joshpeter96/gloved-hand-detector
- Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
