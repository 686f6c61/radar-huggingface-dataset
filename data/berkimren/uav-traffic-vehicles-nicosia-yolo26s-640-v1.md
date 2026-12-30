# berkimren/uav-traffic-vehicles-nicosia-yolo26s-640-v1

## Resumen

uav-traffic-vehicles-nicosia-yolo26s-640-v1 es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, desarrollado por el usuario berkimren, especializado en la deteccion de vehiculos (coche, autobus y camion) en videos de trafico aereo captados desde drones (UAV). Se trata de un baseline entrenado a partir de pesos preentrenados en COCO, con resolucion de entrada de 640 px y un maximo de 100 epocas de entrenamiento sobre una sola GPU.

El modelo aborda el problema de la monitorizacion de trafico mediante UAV, donde la perspectiva aerea, el movimiento de camara y la escala reducida de los vehiculos complican la deteccion. Se entrena sobre el dataset STVD (Spatio-Temporal Vehicle Detection Dataset) de Nicosia, del que se seleccionan 2.200 fotogramas con 56.220 cajas anotadas y una division por video (1.600 de entrenamiento, 300 de validacion y 300 de prueba).

Es relevante como referencia reproducible y ligera para tareas de vigilancia y analisis de trafico, y como punto de partida para mejoras en un dominio con clases fuertemente desbalanceadas. Sus resultados actuales son moderados: mAP@50 de 0,4598 y mAP@50-95 de 0,30066, con la clase truck sin detecciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, deteccion de objetos en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento bajo CC BY 4.0 |
| Formato de pesos | PyTorch (.pt, best.pt) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26 en su variante S, una red de deteccion de objetos de una sola etapa propietaria del framework Ultralytics. Se parte de pesos preentrenados en COCO y se ajusta al dominio aereo con entradas de 640 px durante un maximo de 100 epocas en una unica GPU sobre la plataforma EVREN (evren.ssyz.org.tr). No se documentan innovaciones tecnicas adicionales ni tecnicas de aumento de datos en la informacion disponible.

Los datos de entrenamiento provienen del dataset STVD (Nicosia), con 2.200 fotogramas de 1920x1080 px (uno de cada tres de los 6.600 fotogramas originales) y 56.220 cajas: 54.108 de coche, 1.028 de camion y 1.084 de autobus. Se realizo una nueva division por video (cuatro de entrenamiento, uno de validacion y uno de prueba: 1.600/300/300) para evitar la fuga entre fotogramas vecinos. El desbalance de clases es severo y las particiones de validacion y prueba contienen cada una una escena distinta. No se indica el uso de RLHF, DPO ni tecnicas de alineacion, por tratarse de un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes y fotogramas de video aereo (UAV) con tres clases: car, bus y truck.
- Inferencia a resolucion de 640 px mediante el pipeline de Ultralytics.
- Deteccion en tiempo real orientada a secuencias de video de trafico, con integracion sencilla en Python.
- Exportacion a formatos compatibles con Ultralytics (no se detallan formatos concretos).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues por tratarse de un modelo de vision.
- No dispone de modo de vision-lenguaje ni generacion de texto.

## Casos de uso

- Monitorizacion de trafico con drones: el modelo detecta coches, autobuses y camiones en fotogramas de 640 px, adecuado para conteo y seguimiento aproximado de flujo vehicular en escenas aereas.
- Analisis de ocupacion en vias urbanas: permite estimar densidad y presencia de vehiculos en imagenes de vigilancia aerea como primer filtro en pipelines de analisis.
- Prototipado rapido de sistemas de vigilancia: al ser un baseline ligero en formato .pt, sirve como punto de partida para experimentos de deteccion en dominios UAV sin gran coste de infraestructura.
- Investigacion academica sobre STVD: facilita la reproduccion de resultados y comparaciones en el dataset de Nicosia con una division por video documentada.
- Integracion en pipelines de video con Ultralytics: su API `YOLO.predict` permite procesar secuencias de video en scripts Python para extraer detecciones por fotograma.
- Deteccion de vehiculos pesados en contextos especificos: aunque la clase truck no obtiene detecciones, el modelo sirve para diagnosticar desbalance de clases y orientar reentrenamientos.
- Filtrado previo en sistemas de alerta: puede usarse como detector rapido para activar revisiones manuales o modelos mas costosos sobre fotogramas con presencia de vehiculos.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,4598 (46,0 %) |
| box mAP@50-95 | 0,30066 (30,1 %) |
| Precision | 41,8 % |
| Recall | 42,2 % |

Rendimiento por clase (validacion):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| car | 78,9 % | 89,4 % | 62,2 % |
| bus | 57,5 % | 36,8 % | 55,9 % |
| truck | 0,0 % | 0,0 % | 0,0 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tratarse de una variante S de YOLO a 640 px, es esperable que quepa en GPU de consumo, aunque el dato no se confirma en la informacion.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una unica GPU sin especificar modelo.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: Ultralytics (libreria oficial) con pesos .pt; otros formatos de exportacion no detallados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se proporcionan modelos comparables en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uav-traffic-vehicles-nicosia-yolo26s-640-v1 | no disponible | no aplica | mAP@50 0,4598 | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La clase truck obtiene 0,0 % de AP@50, precision y recall; el modelo no detecta camiones de forma fiable.
- Fuerte desbalance de clases en el dataset (54.108 coches frente a 1.028 camiones y 1.084 autobuses), lo que sesga el rendimiento hacia la clase car.
- Las particiones de validacion y prueba contienen una sola escena cada una, por lo que la generalizacion a otras ubicaciones o condiciones no esta garantizada.
- Precision y recall globales bajos (41,8 % y 42,2 %), con riesgo de falsos positivos y falsos negativos en produccion.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento estan bajo CC BY 4.0 y exigen citar a los autores del dataset (Telegraph y Kyrkou, 2024).
- Modelo de vision sin capacidades de texto, razonamiento o multilingues; no apto para tareas fuera de la deteccion de objetos.
- No se dispone de informacion sobre calibracion, sesgos geograficos ni rendimiento fuera del dominio aereo de Nicosia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/uav-traffic-vehicles-nicosia-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/uav-traffic-vehicles-nicosia-yolo
- DOI del dataset STVD: https://doi.org/10.5281/zenodo.11468690
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/iha-ile-trafik-gozetiminde-arac-tespiti-stvd-yolo26s
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
