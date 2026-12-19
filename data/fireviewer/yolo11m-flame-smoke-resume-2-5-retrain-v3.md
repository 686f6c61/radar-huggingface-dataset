# fireviewer/yolo11m-flame-smoke-resume-2.5-retrain-v3

## Resumen
YOLO11M Flame & Smoke Retrain V3 es un detector de objetos basado en YOLO11M, desarrollado por el usuario fireviewer, especializado en la localizacion de llamas y humo visibles en imagenes RGB. El modelo se ha entrenado sobre el dataset fireviewer_fire_smoke_flame_v3_native y se distribuye como un checkpoint de Ultralytics (`best.pt`) con dos clases: `0 = flame` y `1 = smoke`.

La relevancia del modelo radica en su aplicacion a la deteccion temprana de incendios forestales (wildfire), un caso de uso donde la deteccion automatica de humo y llama a partir de camaras o fotografias puede complementar la vigilancia humana. El modelo opera con un tamano de entrada de 928 px, superior al estandar de 640 px de YOLO, lo que permite detectar objetos pequenos como columnas de humo lejanas.

Se trata de un modelo de vision por computador, no de un modelo de lenguaje: no procesa texto ni mantiene conversaciones, y su unica salida son cajas delimitadoras con clase y confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11M (Ultralytics, deteccion de objetos en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `best.pt`, pesos PyTorch) |
| Idiomas soportados | no aplica (modelo de vision; las etiquetas de clase son `flame` y `smoke`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics); no se distribuye GGUF ni safetensors |
| Tamano del repositorio | 3,2 GB |
| Resolucion de entrada | 928 px (`imgsz=928`) |
| Clases | 0 = flame, 1 = smoke |
| Libreria | ultralytics |
| Pipeline | object-detection |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura YOLO11M de Ultralytics, un detector de objetos en una etapa basado en una red troncal convolucional con modulos de agregacion de caracteristicas y cabezas de deteccion ancorless. La variante "M" (medium) corresponde al tamano intermedio de la familia YOLO11, disenada para equilibrar precision y coste computacional frente a las variantes nano, small, large y extra-large.

El entrenamiento se realizo sobre el dataset `fireviewer/fire_smoke_flame_v3_native`, segun la model card. No se especifican en la informacion disponible el numero de imagenes de entrenamiento, el numero de epocas, la funcion de perdida exacta, ni si se aplicaron tecnicas de aumento de datos durante el entrenamiento. El nombre del repositorio indica un reentrenamiento ("resume 2.5 retrain v3") sobre una ejecucion previa, pero no se detallan los hiperparametros ni la configuracion de entrenamiento. La evaluacion publicada se realizo con Ultralytics 8.4.210, en una NVIDIA L4 y en precision FP32, con NMS class-aware (IoU 0,70) y sin aumento de datos en inferencia.

## Capacidades
- Deteccion de objetos en imagenes RGB con dos clases: llama (`flame`) y humo (`smoke`).
- Localizacion mediante cajas delimitadoras con puntuacion de confianza por deteccion.
- Operacion a resolucion de entrada de 928 px, adecuada para objetos pequenos o lejanos.
- Inferencia en una sola etapa con el pipeline estandar de Ultralytics (`YOLO.predict`).
- Soporte de parametros de inferencia: `conf`, `iou`, `max_det` (hasta 300 detecciones por imagen), `augment`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de procesamiento de lenguaje natural.
- No dispone de modo de vision multimodal ni de audio: es un detector de objetos puro.

## Casos de uso
- Vigilancia forestal con camaras fijas: el modelo puede procesar fotogramas de torres de vigilancia o camaras de trafico para generar alertas tempranas cuando detecta humo o llama, aprovechando la entrada de 928 px para detectar columnas de humo a distancia.
- Analisis de imagenes satelitales o aereas de baja altitud: aplicable a vuelos de dron o imagenes de avioneta para localizar focos activos en zonas de dificil acceso, con la salvedad de que la evaluacion publicada se hizo sobre fotografias terrestres de FASDD_CV.
- Revision posterior de imagenes de incendios: clasificacion y localizacion de llama y humo en archivos fotograficos historicos para estudios de propagacion o para construir conjuntos de datos etiquetados.
- Sistemas de alerta en infraestructuras criticas: deteccion de humo en subestaciones electricas, plantas industriales o almacenes mediante camaras fijas, integrando la salida del modelo en un sistema de notificacion.
- Investigacion en vision por computador: punto de partida para experimentos de deteccion de incendios, comparacion de arquitecturas YOLO o fine-tuning con datasets propios, dado que el checkpoint se distribuye con pesos completos.
- Prototipado de aplicaciones de proteccion civil: integracion en paneles de monitorizacion donde un operador revisa las detecciones con confianza superior a un umbral configurable, usando la salida de cajas y puntuaciones.
- Generacion de datos etiquetados asistida: uso del modelo para preetiquetar imagenes de incendios y acelerar la anotacion manual en nuevos datasets, siempre con revision humana.

## Benchmarks y rendimiento
Los resultados publicados en la model card corresponden al subconjunto de test de FASDD_CV V9, filtrado para eliminar 2.095 IDs con solapamiento conocido, quedando 13.789 imagenes. La evaluacion se realizo el 9 de diciembre de 2026 con Ultralytics 8.4.210, NVIDIA L4, FP32, NMS class-aware con IoU 0,70 y sin aumento de datos. El piso de confianza para AP nativo es 0,001 y se permiten hasta 300 detecciones por imagen.

| Metrica | Valor |
|---|---|
| mAP50-95 | 47,03 % |
| Recall de cajas (conf. 0,25 / IoU 0,50) | 70,82 % |
| Imagenes negativas con al menos una deteccion (conf. 0,25) | 359 / 4.863 (7,38 %) |

La model card advierte de que la tasa de activacion en imagenes negativas no equivale a una tasa de falsas alertas de emergencia, y que pueden persistir solapamientos no filtrados en el conjunto de test. No se han publicado resultados de benchmarks adicionales (por ejemplo, sobre otros datasets) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Para un YOLO11M a 928 px en FP32 se requiere aproximadamente 1-2 GB de VRAM en GPU, aunque el dato no esta confirmado por el autor.
- GPU recomendadas: la evaluacion se realizo en una NVIDIA L4; el modelo es lo suficientemente ligero para GPUs de gama media como RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, aunque no se especifica en la model card.
- Opciones de despliegue: Ultralytics (`ultralytics==8.4.210`) con `YOLO.predict`; exportacion a otros formatos (ONNX, TensorRT, OpenVINO) mediante las utilidades de Ultralytics, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La evaluacion se hizo en una NVIDIA L4 en FP32, pero no se publican tiempos por imagen.
- Tamano del repositorio: 3,2 GB, lo que incluye el checkpoint `best.pt` y los activos de la model card.

## Comparativa con modelos similares
No se dispone de datos comparativos publicados en la informacion proporcionada para modelos equivalentes de deteccion de llama y humo. La model card enlaza a una pagina de comparacion de modelos del propio autor (`https://huggingface.co/spaces/fireviewer/README/blob/main/README.md#model-comparison`), pero los resultados de esa comparacion no estan incluidos en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11M Flame & Smoke Retrain V3 | no disponible (variante M de YOLO11) | no aplica | mAP50-95 47,03 % en FASDD_CV V9 filtrado | AGPL-3.0 | Hugging Face (`fireviewer/yolo11m-flame-smoke-resume-2.5-retrain-v3`) |
| Alternativas de deteccion de incendios | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El propio autor indica que el modelo es para investigacion offline y no para decisiones de emergencia: no debe usarse como unico sistema de alerta en produccion critica.
- Tasa de activacion en imagenes negativas del 7,38 % (359 de 4.863 imagenes) a confianza 0,25, lo que implica un volumen no despreciable de falsos positivos en escenas sin fuego; el autor advierte que esta metrica no equivale a una tasa de falsas alertas de emergencia.
- El conjunto de test puede contener solapamientos no filtrados con el entrenamiento, lo que podria inflar ligeramente las metricas.
- No se documentan sesgos conocidos, pero al estar entrenado sobre un dataset especifico (FASDD_CV y el dataset nativo del autor) su generalizacion a otras condiciones de iluminacion, camaras, vegetacion o regiones geograficas no esta verificada.
- Licencia AGPL-3.0: cualquier uso en red o distribucion de software derivado obliga a liberar el codigo fuente bajo la misma licencia; esto puede ser restrictivo para uso comercial propietario. Ademas, las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen.
- No se especifican los parametros totales del modelo ni los requisitos exactos de VRAM, lo que dificulta planificar el despliegue sin medirlo directamente.
- El umbral de confianza 0,25 usado en los ejemplos es ilustrativo y no una recomendacion de despliegue, segun la model card.
- No dispone de capacidades de texto, razonamiento, agentes ni multilingues; su uso esta limitado a deteccion de objetos en imagenes.
- La fecha de creacion del repositorio (2026-11-14) y los resultados de evaluacion (9 de diciembre de 2026) son posteriores a la fecha actual de referencia; se reproducen tal como aparecen en la informacion proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/fireviewer/yolo11m-flame-smoke-resume-2.5-retrain-v3
- Checkpoint evaluado `best.pt`: https://huggingface.co/fireviewer/yolo11m-flame-smoke-resume-2.5-retrain-v3/blob/62a7114bd6db0438801c222821abe723cf1d434f/best.pt
- Catalogo FireViewer: https://huggingface.co/spaces/fireviewer/README/blob/main/docs/RESOURCE_INDEX.md
- Comparacion de modelos: https://huggingface.co/spaces/fireviewer/README/blob/main/README.md#model-comparison
- Dataset FASDD_CV (DOI): https://doi.org/10.57760/sciencedb.j00104.00103
- Dataset de entrenamiento: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Imagen de ejemplo Wedge Fire (NPS): https://npgallery.nps.gov/AssetDetail/5b0434ca-0d09-42d9-b9a7-0b2a1371bfc2
- Imagen de ejemplo KNP Complex (NPS): https://npgallery.nps.gov/AssetDetail/704a5870-6772-4288-82f1-f39628facab4
