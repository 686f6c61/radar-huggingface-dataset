# berkimren/aero-runway-markings-yolo26s-seg-640-v1

## Resumen

`aero-runway-markings-yolo26s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario de Hugging Face `berkimren`, para detectar y segmentar pistas de aterrizaje y sus marcas pintadas en imagenes aereas cenitales de aeropuertos. Se entrena desde pesos preentrenados en COCO a una resolucion de 640 px durante hasta 100 epocas sobre una unica GPU, y cubre nueve clases: pista, punto de mira, umbral, zona de toma de contacto, chevron, barra de umbral, umbral desplazado, designador y flecha.

El modelo se publica como linea base (baseline) y no como detector terminado: sus metricas son bajas (mAP@50 de caja del 36,6 % y mAP@50 de mascara del 27,1 %), con clases bien resueltas como la pista (86,2 % AP@50) y clases practicamente no aprendidas como la flecha (1,8 % AP@50, con precision y recall nulos). Su interes actual reside en que documenta de forma transparente el rendimiento por clase sobre un dataset aereo geoespacial abierto, y en que sirve como punto de partida reproducible para quien quiera mejorar la segmentacion de marcas de pista con mayor resolucion o mas datos.

El modelo esta orientado a aplicaciones de teledeteccion en aviacion y defensa, y su licencia AGPL-3.0 (heredada de Ultralytics) condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (detector-segmentador de instancias de una etapa, familia YOLO26) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrada de entrenamiento 640 px |
| Tipos de cuantizacion | no disponible (pesos en `.pt` de PyTorch/Ultralytics; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics/PyTorch); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un YOLO26S-SEG de Ultralytics, es decir, una red convolucional de una etapa que produce simultaneamente cajas delimitadoras y mascaras de instancia por objeto. Se parte de pesos preentrenados en COCO y se ajusta con la libreria `ultralytics` a 640 px de resolucion durante hasta 100 epocas en una sola GPU. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) ni detalles del optimizador, aumentos de datos o funcion de perdida mas alla de los valores por defecto de Ultralytics.

El conjunto de entrenamiento es `berkimren/aero-runway-markings-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.21094439), compuesto por 433 imagenes aereas cenitales de aeropuertos de 1024x1024 px con 13.854 poligonos anotados. Se fusionaron los dos conjuntos de etiquetas originales (contornos de pista y marcas) sobre las mismas imagenes y se expandieron los nombres abreviados de clase. El split se hizo agrupando imagenes cuyas posiciones de pista se solapan (304 / 65 / 64 para entrenamiento, validacion y test), aunque el autor advierte que una vista recortada de forma distinta de un mismo aeropuerto puede aparecer en dos splits. Las marcas ocupan solo unos pocos pixeles, por lo que se recomienda entrenar a mayor resolucion. El entrenamiento se ejecuto en la plataforma EVREN.

## Capacidades

- Segmentacion de instancias en imagenes aereas cenitales para nueve clases de pista y marcas de pista.
- Deteccion de contornos de pista (`runway`) con buen rendimiento relativo (86,2 % AP@50).
- Deteccion de marcas auxiliares: punto de mira (`aiming_point`), umbral (`threshold`), zona de toma de contacto (`touchdown_zone`), chevron, barra de umbral, umbral desplazado, designador y flecha, con rendimiento decreciente segun la clase.
- Salida en formato Ultralytics: cajas, mascaras por instancia, clases y puntuaciones de confianza, consumible con `model.predict(...)`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No se documentan modos especiales (thinking, vision adicional, audio) ni capacidades fuera de la segmentacion de imagenes.

## Casos de uso

- Inventario y cartografia de infraestructura aeroportuaria: el modelo segmenta pistas y marcas sobre ortoimagenes para generar capas vectoriales de inventario; es util como primera pasada automatica sobre grandes volumenes de imagenes cenitales, aunque requiere revision humana por sus metricas bajas.
- Monitorizacion de estado del pavimento y de la pintura: la segmentacion por instancia de marcas como umbral o zona de toma de contacto permite comparar detecciones entre vuelos o campanas para detectar desgaste o repintado, siempre que la clase tenga recall suficiente (umbral 62,3 %, zona de toma de contacto 32,9 %).
- Analisis de seguridad y defensa en teledeteccion: la deteccion de pistas en imagenes aereas es una tarea tipica de reconocimiento de infraestructura; el modelo sirve como baseline para pipelines de analisis de imagenes de satelite o dron, con la advertencia de que la licencia AGPL-3.0 restringe el uso comercial.
- Generacion de datos etiquetados asistida: las detecciones de alta confianza de la clase `runway` (89,2 % de recall) pueden usarse para preanotar imagenes nuevas y acelerar el etiquetado manual de conjuntos propios.
- Control de calidad de datasets: ejecutando el modelo sobre el propio conjunto de validacion se obtienen mapas de error por clase que ayudan a identificar anotaciones problematicas o clases infrarepresentadas, como `arrow` o `designation`.
- Investigacion en segmentacion de objetos pequenos: las marcas de pista ocupan pocos pixeles, por lo que el modelo y sus metricas por clase sirven como referencia experimental para estudiar el efecto de la resolucion de entrada (640 px frente a resoluciones mayores) en la segmentacion de objetos diminutos.
- Prototipado rapido de aplicaciones de vision con Ultralytics: al cargarse con `YOLO(hf_hub_download(...))` y `model.predict("image.jpg", imgsz=640)`, se integra en pocas lineas en scripts de analisis de imagenes aereas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 36,6 % (0,36554) | 27,1 % |
| mAP@50-95 | 21,4 % (0,21352) | 10,2 % |
| Precision | 47,4 % | 38,6 % |
| Recall | 36,1 % | 29,4 % |

Rendimiento por clase (AP@50, precision, recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| runway | 86,2 % | 62,0 % | 89,2 % |
| aiming_point | 73,6 % | 71,5 % | 71,1 % |
| threshold | 61,3 % | 59,1 % | 62,3 % |
| touchdown_zone | 43,3 % | 76,9 % | 32,9 % |
| chevron | 26,4 % | 37,7 % | 37,4 % |
| threshold_bar | 19,0 % | 32,1 % | 16,8 % |
| displaced_threshold | 10,6 % | 19,8 % | 8,7 % |
| designation | 9,9 % | 61,9 % | 7,1 % |
| arrow | 1,8 % | 0,0 % | 0,0 % |

El propio autor advierte que las puntuaciones son bajas y que el modelo debe tratarse como baseline. No se han publicado resultados de benchmarks frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de la variante S de YOLO26-SEG y la resolucion de 640 px, es un modelo pequeno que cabe holgadamente en GPU de consumo, pero no se documentan cifras concretas.
- GPU recomendadas: no disponibles; el entrenamiento se realizo en una unica GPU en la plataforma EVREN sin especificar el modelo.
- GPU de consumo: por el tamano de la variante S, es previsible que quepa en tarjetas como RTX 3060, RTX 4090 o similares, aunque el dato no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: libreria `ultralytics` (PyTorch) mediante `YOLO(...)` y `model.predict(..., imgsz=640)`; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni despliegue con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como alternativas de la misma categoria (segmentacion de instancias en imagenes aereas), cabria considerar otros modelos YOLO-SEG de Ultralytics o detectores-segmentadores como AERO-DETR (citado en la model card como origen del dataset), pero no se han aportado metricas de esos modelos que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aero-runway-markings-yolo26s-seg-640-v1 | no disponible | 640 px | mAP@50 caja 36,6 %; mascara 27,1 % | AGPL-3.0 | Hugging Face |
| Alternativas YOLO-SEG de Ultralytics | no disponible | configurable | no disponible | AGPL-3.0 / Enterprise | Ultralytics |
| AERO-DETR (referencia del dataset) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Metricas globales bajas: mAP@50 de mascara del 27,1 % y mAP@50-95 de mascara del 10,2 %; el autor lo declara explicitamente como baseline y no como detector terminado.
- Clases practicamente no aprendidas: `arrow` (AP@50 1,8 %, precision y recall 0,0 %), `designation` (9,9 % AP@50, recall 7,1 %) y `displaced_threshold` (10,6 % AP@50, recall 8,7 %) no son fiables para uso automatico.
- Objetos muy pequenos: las marcas de pista ocupan solo unos pocos pixeles a 640 px; se recomienda entrenar a mayor resolucion, y la inferencia a 640 px puede perder marcas finas.
- Fuga potencial entre splits: el agrupamiento por solapamiento de pistas no impide que una vista recortada de forma distinta de un mismo aeropuerto aparezca en dos splits, lo que puede inflar ligeramente las metricas de validacion.
- Sesgos de dominio: el dataset contiene 433 imagenes de aeropuertos con condiciones de iluminacion, geografia y resolucion limitadas; el rendimiento fuera de esa distribucion (drones, satelites de distinta resolucion, otras regiones) no esta evaluado.
- Riesgo de falsos positivos y negativos en produccion: con precision de caja del 47,4 % y recall del 36,1 %, cualquier uso operativo requiere umbrales de confianza conservadores y revision humana.
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Dhulipudi y Kirshnan, 2026, DOI 10.5281/zenodo.21094439).
- Sin datos de cuantizacion, latencia ni requisitos de hardware documentados, lo que dificulta planificar despliegues en produccion.
- El repositorio figura con 0 descargas y 0 likes y un tamano de 0,0 GB, lo que sugiere una publicacion muy reciente o sin adopcion; conviene verificar la integridad de los pesos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/aero-runway-markings-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/aero-runway-markings-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.21094439
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/hava-fotograflarinda-pist-ve-pist-isareti-bol-yolo26s-seg
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
