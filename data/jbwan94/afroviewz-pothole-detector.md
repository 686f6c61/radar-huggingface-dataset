# JBWan94/afroviewz-pothole-detector

## Resumen

AfroViewz pothole detector es un modelo de deteccion de objetos especializado en la identificacion de baches en imagenes de carretera, fotogramas de dashcam y camara de movil en directo. Lo desarrolla JBWan94 como parte de la aplicacion AfroViewz y se distribuye como modelo ONNX listo para ejecucion en el navegador mediante onnxruntime-web, con backend WebGPU y alternativa WebAssembly. Parte de la arquitectura RF-DETR Nano, un detector transformer en tiempo real, ajustado a 384 px de resolucion de entrada.

El modelo resuelve un problema acotado pero practico: detectar danos en la calzada en el dispositivo, sin enviar imagenes a un servidor. Con un tamano de repositorio de 0,1 GB y pesos almacenados en float16, esta pensado para inferencia en movil y navegador. Su relevancia actual radica en la combinacion de un detector DETR sin NMS con un pipeline de cuantizacion INT8 que permite ejecucion en CPU cuando no hay GPU disponible.

La informacion publicada es limitada: no hay datos sobre el numero de parametros, la composicion exacta del dataset ni resultados de benchmarks genericos. La model card si aporta metricas de evaluacion especificas del dominio (mAP50 y mAP50:95 sobre un test split propio) y datos de latencia medidos en una GPU NVIDIA L4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (detector transformer tipo DETR, sin NMS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 384x384) |
| Tipos de cuantizacion | float16 en pesos con cast a float32 en el grafo; INT8 estatico (QDQ) en variante `afroviewz-nano-roi-int8.onnx` |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR Nano, un detector de objetos de la familia DETR (Detection Transformer) que predice directamente un conjunto fijo de detecciones sin necesidad de supresion de no maximos (NMS). La entrada es un tensor float32 de forma `[1, 3, 384, 384]` en RGB, redimensionado con interpolacion bilineal simple (sin antialiasing), escalado a 0..1 y normalizado con media y desviacion tipica de ImageNet. La salida consta de dos tensores: `dets` de forma `[1, 300, 4]` con cajas en formato cx, cy, w, h como fracciones de la imagen, y `labels` de forma `[1, 300, 2]` con logits; la puntuacion se obtiene aplicando sigmoid al mejor logit de cada query.

El ajuste fino se realizo sobre un recorte de la banda de carretera (entre el 35 % y el 75 % de la altura de la imagen) para los fotogramas de dashcam, procedimiento que debe replicarse en inferencia y deshacer el desplazamiento de cajas despues. Los datos de entrenamiento provienen de Stellenbosch Road Pothole Images (CC0) y de dos datasets publicos de baches de Roboflow Universe, con splits agrupados y sin fuga de datos. La variante INT8 se calibro sobre 128 imagenes de entrenamiento. No se especifica el numero de tokens ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de vision.

## Capacidades

- Deteccion de baches en imagenes de carretera, fotogramas de dashcam y camara de movil en vivo.
- Deteccion de objetos con salida directa de cajas y puntuaciones, sin paso de NMS.
- Ejecucion en el navegador del dispositivo mediante onnxruntime-web, con WebGPU y fallback a WebAssembly.
- Ejecucion en CPU con la variante INT8 estatica para dispositivos sin GPU utilizable.
- Procesamiento de fotogramas de dashcam mediante recorte previo de la banda de carretera.
- Inferencia en float16 con resultados equivalentes al modelo float32 (diferencia de puntuacion superior inferior a 0,002).
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni otros idiomas; es exclusivamente un detector de imagenes.

## Casos de uso

- Aplicacion movil de reporte ciudadano de baches: el modelo corre en el navegador del telefono y detecta baches en la foto que el usuario toma, sin subir la imagen a un servidor, lo que reduce latencia y preserva la privacidad.
- Analisis de grabaciones de dashcam: se procesan fotogramas recortando la banda entre el 35 % y el 75 % de la altura y se reconstruyen las cajas para generar un inventario de baches por tramo de carretera.
- Planificacion de mantenimiento vial: a partir de detecciones georreferenciadas se pueden priorizar reparaciones por densidad de baches en una zona.
- Navegacion asistida en vehiculo: alertas en tiempo real cuando la camara del movil detecta un bache proximo, con la variante INT8 para dispositivos sin WebGPU.
- Evaluacion de calidad del firme en flotas: procesamiento por lotes de imagenes recogidas por vehiculos de reparto para mapear el estado de las vias.
- Aplicaciones web sin instalacion: al ser un ONNX ejecutable con onnxruntime-web, se puede integrar en una pagina web que analice una imagen subida por el usuario sin backend de inferencia.
- Investigacion sobre deteccion de danos viales: servir como modelo base RF-DETR Nano afinado para comparar con otros detectores en el mismo dominio.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test split propio (592 imagenes, 846 baches):

| Modelo | mAP50 (IC 95 %) | mAP50:95 | ms por imagen (L4) |
|---|---|---|---|
| Este modelo (E5 Nano, recorte de banda de carretera) | 0,643 (0,599 a 0,694) | 0,344 | 4,6 |
| RF-DETR Small, recorte de banda, 704 px (mejor modelo AfroViewz) | 0,730 | no disponible | no disponible |
| Variante INT8 (`afroviewz-nano-roi-int8.onnx`) | 0,623 | no disponible | 193 ms en una CPU core (frente a 414 ms del modelo completo) |

No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K, COCO) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para ejecucion en navegador y dispositivo, no para despliegue en servidor con GPU dedicada.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador; los tiempos de referencia se midieron en una NVIDIA L4 (4,6 ms por imagen).
- Cabe en GPU de consumo: si, siempre que el navegador exponga WebGPU; en su defecto se usa la variante INT8 en CPU.
- Variante INT8: 36 MB de peso, 193 ms por imagen en un nucleo de CPU, pensada para telefonos y tablets sin GPU utilizable.
- Opciones de despliegue: onnxruntime-web (WebGPU o WebAssembly), onnxruntime nativo en servidor o dispositivo, y cualquier runtime compatible con ONNX.
- Latencia y throughput: 4,6 ms por imagen en NVIDIA L4 con el modelo float16; 193 ms por imagen en CPU con la variante INT8 (2,1 veces mas rapida que la version completa, 414 ms).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mAP50 (dominio baches) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfroViewz pothole detector (RF-DETR Nano) | no disponible | imagen 384x384 | 0,643 | Apache 2.0 | Hugging Face, ONNX |
| RF-DETR Small (mejor variante AfroViewz) | no disponible | imagen 704x704 | 0,730 | no disponible | citado en la model card |
| Detectores YOLO genericos | no disponible | variable | no disponible | variable | amplia |

No se dispone de datos suficientes para comparar con alternativas publicas de deteccion de baches en terminos de parametros, contexto o rendimiento fuera del dominio evaluado.

## Limitaciones y advertencias

- Entrenado principalmente con fotogramas de dashcam sudafricanos y fotos de movil de cerca; la precision en carreteras de Uganda se esta midiendo sobre un conjunto de test de Mapillary verificado manualmente, por lo que la generalizacion geografica no esta confirmada.
- No es un sistema de seguridad: no debe usarse para decisiones criticas de conduccion o alertas de seguridad vial sin validacion adicional.
- Riesgo de falsos positivos y negativos en condiciones de iluminacion, climatologia o tipo de firme no representadas en el entrenamiento.
- Requiere replicar el recorte de la banda de carretera (35 %-75 % de la altura) en fotogramas de dashcam para obtener resultados comparables a los de evaluacion.
- La variante INT8 pierde 0,020 puntos de mAP50 respecto al modelo completo (0,623 frente a 0,643).
- No procesa texto ni soporta otros idiomas; no es un modelo de lenguaje.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de origen (Stellenbosch CC0 y Roboflow Universe) antes de redistribuir derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JBWan94/afroviewz-pothole-detector
- Codigo, pipeline de datos y notebooks de evaluacion: https://github.com/JBWandera/Capstone
- Dataset Stellenbosch Road Pothole Images (CC0): no disponible enlace directo
- Datasets de baches de Roboflow Universe: no disponible enlace directo
- Conjunto de test Mapillary para carreteras de Uganda: no disponible enlace directo
