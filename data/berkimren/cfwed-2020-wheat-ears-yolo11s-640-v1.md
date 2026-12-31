# berkimren/cfwed-2020-wheat-ears-yolo11s-640-v1

## Resumen

`cfwed-2020-wheat-ears-yolo11s-640-v1` es un detector de objetos basado en YOLO11S de Ultralytics, entrenado por el usuario berkimren para detectar y contar espigas de trigo en imagenes nadir (vista cenital) de parcelas experimentales. El modelo deriva de pesos preentrenados en COCO y se ha ajustado sobre el dataset CFWED 2020 (Bélgica), que recoge cultivos con fertilizacion nitrogenada contrastada, con una unica clase de salida: `wheat ear`.

El modelo trabaja a una resolucion de 640 px y se ha entrenado hasta 100 epocas en una unica GPU. Sobre el conjunto de validacion declarado por el autor alcanza un mAP@50 del 95,3 % y un mAP@50-95 del 59,3 %, con 92,9 % de precision y 89,3 % de recall. Su interes practico esta en tareas de fenotipado vegetal: cuantificacion automatica de espigas por micro-parcela, seguimiento de la maduracion y analisis del efecto de la fertilizacion nitrogenada, tareas donde el conteo manual sobre imagenes de alta resolucion es costoso.

Se distribuye como un unico peso `best.pt` compatible con la libreria `ultralytics` y se detalla la metodologia de particion por micro-parcela para evitar fugas entre entrenamiento y validacion. La licencia de los pesos es AGPL-3.0 y el dataset de partida es CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (detector de objetos de una etapa, familia Ultralytics YOLO11) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision; etiqueta de clase en ingles) |
| Licencia | AGPL-3.0 (pesos); dataset de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (checkpoint PyTorch compatible con Ultralytics) |

## Arquitectura y entrenamiento

YOLO11S es un detector de objetos de una etapa basado en una red convolutional (familia Ultralytics) con cuello de agregacion de caracteristicas y cabezas de prediccion de cajas y clases. El modelo se inicializo con pesos preentrenados en COCO y se reajusto a una unica clase (`wheat ear`) sobre imagenes de 640 px durante un maximo de 100 epocas, en 1 GPU. El autor indica que empleo la plataforma EVREN para el entrenamiento.

El dataset CFWED 2020 contiene 701 imagenes nadir de 1024x1024 px con 77 656 cajas etiquetadas, procedentes de dos ensayos y capturadas desde la fase de espigado hasta la madurez. Se excluyo una caja de ancho no superior a un pixel. Al no existir particion original, el autor construyo una division agrupada por micro-parcela dentro de cada ensayo (523 imagenes de entrenamiento, 83 de validacion y 95 de prueba), de modo que todas las fotos y teselas de una misma parcela permanecen en el mismo split y no se producen fugas. La fuente del dataset es el repositorio Zenodo con DOI 10.5281/zenodo.5709821.

## Capacidades

- Deteccion y localizacion de espigas de trigo en imagenes nadir, con una unica clase de salida (`wheat ear`).
- Conteo indirecto: el numero de cajas predichas por imagen permite estimar el numero de espigas por micro-parcela.
- Inferencia sobre imagenes redimensionadas a 640 px mediante `model.predict(..., imgsz=640)`.
- Integracion directa con el ecosistema Ultralytics (Python API, pipelines de entrenamiento y validacion).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.
- No se declaran capacidades multilingues ni modalidades adicionales (audio, video, profundidad).
- No se documenta entrenamiento con RLHF/DPO: es un ajuste supervisado de deteccion.

## Casos de uso

- Conteo de espigas en parcelas experimentales: a partir de imagenes nadir de 1024x1024 px se ejecuta el modelo a 640 px y se agrega el numero de detecciones por micro-parcela para estimar la densidad de espigas, sustituyendo el conteo manual.
- Evaluacion de tratamientos de fertilizacion nitrogenada: comparar el conteo de espigas entre micro-parcelas con distinto nivel de nitrogeno dentro de un mismo ensayo, aprovechando que el dataset original se diseno con fertilizacion contrastada.
- Seguimiento fenologico del cultivo: procesar series temporales de imagenes desde el espigado hasta la madurez para analizar la evolucion del numero de espigas detectadas.
- Construccion de un pipeline de fenotipado automatico: extraer cajas y contar espigas sobre lotes de imagenes y volcar los resultados a CSV o bases de datos para analisis estadistico posterior.
- Prototipado agronomico en campo con imagenes de dron o camara cenital: el modelo sirve como base (baseline) para validar la viabilidad de un sistema de conteo antes de invertir en anotacion propia.
- Reentrenamiento o fine-tuning sobre nuevos lotes: al ser un checkpoint Ultralytics YOLO11S, se puede continuar el entrenamiento con imagenes propias (por ejemplo, otros cultivos o resoluciones) partiendo de `best.pt`.
- Investigacion reproducible: la particion agrupada por micro-parcela documentada permite reproducir y comparar resultados en tareas de deteccion agricola.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), evaluados sobre el dataset `berkimren/cfwed-2020-wheat-ears-yolo`:

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,95291 |
| box mAP@50-95 | 0,59328 |

Desglose por clase declarado en la model card:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| wheat ear | 95,3 % | 92,9 % | 89,3 % |

No se han publicado resultados de comparacion con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. YOLO11S a 640 px es un modelo pequeno; cabe holgadamente en GPUs de consumo (por ejemplo, RTX 3060, RTX 4060 o superiores), aunque el autor no publica cifras de memoria.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizo en 1 GPU; por el tamano del modelo y del dataset (701 imagenes, hasta 100 epocas), una GPU de gama media es suficiente para reentrenar.
- Cabe en GPU de consumo: si, por la familia y escala del modelo (YOLO11S a 640 px), aunque no se publica el detalle de VRAM.
- Opciones de despliegue: libreria `ultralytics` en Python (inferencia con `model.predict`), exportacion a formatos soportados por Ultralytics (ONNX, TensorRT) no documentada en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia |
|---|---|---|---|---|
| cfwed-2020-wheat-ears-yolo11s-640-v1 | no disponible | 640 px | mAP@50 95,3 % | AGPL-3.0 |
| Alternativas no disponibles | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, aunque el entrenamiento se limita a dos ensayos en Bélgica y a una unica clase (`wheat ear`), por lo que la generalizacion a otras variedades, regiones, condiciones de iluminacion o resoluciones no esta garantizada.
- Riesgo de alucinacion: en deteccion implica falsos positivos y falsos negativos (precision 92,9 %, recall 89,3 %); el modelo podria confundir espigas con otras estructuras vegetales en imagenes fuera de dominio.
- Limitaciones de contexto o idioma: entrada de imagen a 640 px; las imagenes originales son de 1024x1024 px y se procesan reescaladas, lo que puede reducir la deteccion de espigas pequenas.
- Licencia: los pesos se publican bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; cualquier uso comercial requiere una licencia Enterprise de Ultralytics.
- Uso de datos: el dataset subyacente es CC BY 4.0 y exige citar a los autores (Dandrifosse et al., 2022, DOI 10.5281/zenodo.5709821).
- Caveat en produccion: los resultados son declarados por el autor y no han sido verificados; la particion original no existia y se definio manualmente, por lo que conviene validar en un conjunto propio.
- Estado del repositorio: 0 descargas y 1 like en el momento de la ficha; proyecto sin evidencia de mantenimiento continuo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/cfwed-2020-wheat-ears-yolo11s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/cfwed-2020-wheat-ears-yolo
- Dataset original (Zenodo): https://doi.org/10.5281/zenodo.5709821
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/farkli-azot-gubrelemesinde-bugday-basagi-tesp-yolo11s
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
