# berkimren/cycar-uav-vehicles-yolo11s-640-v1

## Resumen

cycar-uav-vehicles-yolo11s-640-v1 es un modelo de deteccion de objetos basado en Ultralytics YOLO11S, ajustado para detectar vehiculos (una unica clase, "car") en imagenes aereas captadas por drones (UAV). Lo publica el usuario de Hugging Face berkimren como baseline entrenado a partir de pesos preentrenados en COCO, con resolucion de entrada de 640 px y hasta 100 epocas de entrenamiento en una sola GPU.

El modelo parte de YOLO11S, la variante "small" de la familia YOLO11 de Ultralytics, una arquitectura de deteccion en una sola etapa pensada para inferencia en tiempo real. El dataset asociado, CyCAR, contiene imagenes cenitales tomadas por tres UAV sobre Nicosia con altitudes de vuelo de entre 20 y 500 m, lo que provoca una gran variacion en el tamano aparente de los vehiculos.

Es relevante porque ofrece un baseline reproducible y ligero para tareas de vigilancia aerea y analisis de trafico con drones, con metricas de validacion declaradas por el autor (mAP@50 de 98,7 % y mAP@50-95 de 81,7 %). No obstante, el conjunto de datos es muy pequeno (176 imagenes y 925 cajas) y el repo tiene 0,0 GB, por lo que conviene verificar la disponibilidad real de los pesos antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, deteccion de objetos en una sola etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica, tarea de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (.pt), archivo best.pt de Ultralytics |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11 en su variante S, una red convolucional de deteccion en una sola etapa que predice cajas y clases directamente en una unica pasada. Se ha inicializado desde pesos preentrenados en COCO y se ha ajustado para una unica clase ("car") sobre imagenes aereas cenitales, con un tamano de entrada de 640 px durante hasta 100 epocas de entrenamiento en una sola GPU. El entrenamiento se realizo en la plataforma EVREN (ssyz.org.tr). No se documentan tecnicas adicionales como RLHF, decodificacion especulativa ni mecanismos de atencion lineal.

El dataset de entrenamiento es berkimren/cycar-uav-vehicles-yolo (CC BY 4.0), derivado del CyCAR Dataset original (DOI 10.5281/zenodo.8233484). Incluye 176 imagenes cenitales tomadas por tres UAV sobre Nicosia con 925 cajas etiquetadas, a altitudes de vuelo de entre 20 y 500 m. Las imagenes se redujeron a un maximo de 2.560 px y el split se realizo manteniendo juntos los fotogramas de un mismo video y escenas similares (121 / 27 / 28 para entrenamiento, validacion y test). El autor advierte de que el conjunto es pequeno y de que a gran altitud los vehiculos ocupan solo unos pocos pixeles, por lo que recomienda entrenamiento a alta resolucion.

## Capacidades

- Deteccion de objetos en imagenes aereas cenitales captadas por UAV, con una unica clase: "car" (vehiculo).
- Localizacion y clasificacion de vehiculos en un rango amplio de altitudes (20-500 m), con tamanos de objeto muy variables.
- Inferencia en tiempo real en GPU gracias a la arquitectura YOLO11S de una sola etapa.
- Integracion directa con la libreria Ultralytics (`YOLO(...).predict(...)`), con API Python estandar para carga y prediccion.
- No dispone de tool calling, capacidades de agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues: es exclusivamente un detector de vision.
- No se documentan capacidades de vision multimodal, audio ni modo de pensamiento.

## Casos de uso

- Vigilancia aerea con drones: el modelo detecta vehiculos en imagenes cenitales de UAV a altitudes de 20 a 500 m, idoneo para misiones de reconocimiento y seguimiento de flujo vehicular en tiempo real sobre la arquitectura ligera de YOLO11S.
- Analisis de trafico urbano: aplicacion sobre fotogramas de video de drones sobre ciudades para estimar ocupacion de vias y conteo de vehiculos, aprovechando el mAP@50 declarado del 98,7 % en el dominio de validacion.
- Sistemas de defensa y seguridad: despliegue en plataformas de vigilancia aerea para identificar vehiculos en zonas de interes; el modelo esta etiquetado con los tags "surveillance" y "defense".
- Procesamiento por lotes de imagenes historicas de drones: el uso con la API de Ultralytics permite recorrer grandes volumeres de imagenes con `imgsz=640` para extraer detecciones de forma automatizada.
- Baseline para investigacion: como modelo de referencia entrenado de forma reproducible (100 epocas, 1 GPU, 640 px) permite comparar nuevas tecnicas de deteccion aerea de vehiculos sobre el mismo split de CyCAR.
- Filtro de alta resolucion en pipelines de imagenes aereas: el autor recomienda entrenamiento o inferencia a alta resolucion para vehiculos pequenos a gran altitud, por lo que puede usarse como filtro inicial en pipelines con `imgsz` ajustado al sensor del drone.
- Integracion en prototipos de edge computing a bordo de UAV: el tamano S de YOLO11 (variante "small") apunta a despliegues con requisitos moderados, aunque el autor no publica latencias concretas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre el dataset de validacion de CyCAR (deteccion de vehiculos por UAV a 20-500 m, 1 clase):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,98735 (98,7 %) |
| box mAP@50-95 | 0,81703 (81,7 %) |
| Precision | 96,6 % |
| Recall | 96,1 % |
| AP@50 clase car | 98,0 % |
| Precision clase car | 97,9 % |
| Recall clase car | 92,9 % |

Nota: las metricas son las declaradas en el model-index y en la model card del autor. No se ha publicado en la informacion disponible una comparativa con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, la variante S de YOLO11 es un modelo de deteccion ligero, pero el autor no publica mediciones de memoria.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 1 GPU sobre la plataforma EVREN, sin especificar modelo.
- Si cabe en GPU de consumo: no disponible; no se documentan pruebas en GPU de consumo como RTX 4090.
- Opciones de despliegue: la libreria Ultralytics (PyTorch) es la unica ruta documentada, mediante `YOLO(hf_hub_download(...))`. No se mencionan exportaciones a otros formatos (ONNX, TensorRT, OpenVINO) ni soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos similares (otras variantes de YOLO11, YOLOv8 en deteccion aerea o modelos especificos de deteccion de vehiculos desde UAV).

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeno: 176 imagenes y 925 cajas, con split de 121/27/28. El riesgo de sobreajuste y de baja generalizacion a otras regiones, sensores o condiciones de iluminacion es alto.
- Vehiculos de pocos pixeles a gran altitud (hasta 500 m): el propio autor recomienda entrenamiento a alta resolucion; el modelo se entreno a 640 px, por lo que puede perder detecciones a gran altitud.
- Una unica clase ("car"): no distingue tipo de vehiculo, color ni orientacion; no esta entrenado para otras clases como camiones, autobuses o peatones.
- Metricas no verificadas: los resultados del model-index figuran con `verified: false`; deben tratarse como declarados por el autor.
- Licencia AGPL-3.0 para los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics. Esto es un caveat importante para produccion y para integrar el modelo en productos propietarios.
- Obligacion de atribucion de datos: el dataset CyCAR es CC BY 4.0 y exige citar a los autores (Kouris, Kyrkou y Bouganis, 2020).
- Repo de 0,0 GB y 0 descargas: conviene verificar que los pesos estan realmente disponibles antes de integrar el modelo.
- No se documentan sesgos ni evaluaciones de robustez frente a oclusiones, condiciones meteorologicas adversas o imagenes no cenitales.
- El pipeline es exclusivamente de vision; no admite entradas de texto ni tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/cycar-uav-vehicles-yolo11s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/cycar-uav-vehicles-yolo
- CyCAR Dataset original (DOI): https://doi.org/10.5281/zenodo.8233484
- Plataforma EVREN (donde se entreno): https://evren.ssyz.org.tr/models/u9f8927a84422/iha-dan-arac-tespiti-cycar-yolo11s
