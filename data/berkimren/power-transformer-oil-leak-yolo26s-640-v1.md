# berkimren/power-transformer-oil-leak-yolo26s-640-v1

## Resumen

`power-transformer-oil-leak-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, desarrollado por el usuario de Hugging Face `berkimren`, especializado en la deteccion de fugas de aceite en transformadores electricos en campo. Se trata de un modelo de una sola clase (`rec_tt`) entrenado sobre el conjunto de datos PowerTransformer-Clean-2988, con 2.988 imagenes y 3.115 cajas anotadas.

El modelo parte de pesos preentrenados en COCO y se ha afinado a una resolucion de 640 px durante hasta 100 epocas en una unica GPU, lo que lo convierte en una solucion ligera y desplegable para inspeccion industrial automatizada. Su relevancia radica en que aborda una tarea de mantenimiento predictivo concreta (deteccion de fugas en infraestructura energetica) con metricas de validacion solidas: mAP@50 del 95,5 % y mAP@50-95 del 65,9 %.

Al estar construido con Ultralytics YOLO, los pesos se distribuyen bajo licencia AGPL-3.0, lo que condiciona su uso comercial y exige una licencia Enterprise de Ultralytics para integraciones propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, deteccion de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (PyTorch / Ultralytics) |
| Resolucion de entrada | 640 px |
| Numero de clases | 1 (`rec_tt`) |
| Libreria | ultralytics |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una sola etapa (single-stage) disenado para inferencia en tiempo real. Se inicializo a partir de pesos preentrenados en COCO y se ajusto fino con imagenes de 640 px durante un maximo de 100 epocas en una sola GPU. No se especifican en la informacion disponible detalles sobre el backbone concreto, el numero de parametros ni la composicion exacta del dataset de preentrenamiento.

El conjunto de entrenamiento, PowerTransformer-Clean-2988 (DOI 10.5281/zenodo.24457461, CC BY 4.0), contiene 2.988 imagenes y 3.115 cajas con una unica clase denominada `rec_tt`, manteniendo la particion original (1.795 / 593 / 600 imagenes para entrenamiento, validacion y prueba). El autor indica que el modelo se entreno en la plataforma EVREN. No se documentan tecnicas de aumento de datos, funciones de perdida especificas ni procesos de RLHF/DPO, que no aplican a un detector de objetos.

## Capacidades

- Deteccion de objetos en imagenes: localizacion y clasificacion de fugas de aceite en transformadores electricos mediante cajas delimitadoras.
- Deteccion de una unica clase (`rec_tt`), orientada a la tarea especifica de inspeccion de fugas.
- Inferencia a resolucion de 640 px, adecuada para imagenes de campo de camaras industriales.
- Integracion con la libreria Ultralytics (`YOLO`), lo que permite carga directa desde Hugging Face y ejecucion con `model.predict`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision multimodal ni tool calling, al ser un modelo puramente de vision para deteccion.
- No se documenta soporte multilingue ni modos especiales como thinking.

## Casos de uso

- Inspeccion automatizada de subestaciones electricas: el modelo puede procesar imagenes capturadas por camaras fijas o drones y marcar automaticamente la presencia de fugas de aceite en transformadores, reduciendo la necesidad de revision manual.
- Mantenimiento predictivo en infraestructura energetica: integrado en un pipeline de analisis periodico de imagenes, permite priorizar intervenciones sobre los transformadores con fugas detectadas.
- Analisis de imagenes de drones en campo: con inferencia a 640 px y arquitectura YOLO26S, es adecuado para procesar lotes de imagenes aereas de instalaciones electricas.
- Sistemas de alerta temprana: combinado con un backend de notificaciones, puede disparar avisos cuando la confianza de deteccion supera un umbral configurable.
- Auditoria y trazabilidad de activos: el modelo puede etiquetar automaticamente imagenes historicas de inspeccion para construir un registro anotado de fugas a lo largo del tiempo.
- Prototipado rapido de soluciones de vision industrial: al cargarse con `hf_hub_download` y la API de Ultralytics, permite validar la viabilidad de un sistema de deteccion de fugas en pocas lineas de codigo.
- Investigacion aplicada en deteccion de defectos industriales: sirve como linea base reproducible (con particion de datos y metricas publicadas) para comparar con otros detectores.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 0,95488 (95,5 %) |
| mAP@50-95 (box) | 0,65913 (65,9 %) |
| Precision | 95,8 % |
| Recall | 92,7 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| rec_tt | 95,5 % | 95,8 % | 92,7 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros detectores) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un modelo YOLO26S de tamano pequeno (variante "s"), es previsible que requiera poca memoria, pero no se proporciona una cifra concreta.
- GPU recomendadas: no disponible. El autor indica que el entrenamiento se realizo en 1 GPU, sin especificar el modelo.
- Compatibilidad con GPU de consumo: no se documenta explicitamente, pero el tamano del repositorio (0,0 GB segun Hugging Face) y la variante "s" sugieren que puede ejecutarse en GPU de consumo; no obstante, no hay confirmacion en la informacion disponible.
- Opciones de despliegue: la libreria Ultralytics (`YOLO`), con carga de pesos `.pt` mediante `hf_hub_download`. No se documentan exportaciones a otros formatos (ONNX, TensorRT, etc.) ni soporte de servidores como vLLM, TGI o llama.cpp (no aplicables a un detector de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia de categoria, el modelo pertenece a la familia Ultralytics YOLO (variante S), pero no se aportan datos de otros detectores para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un unico conjunto de imagenes de campo, el rendimiento puede degradarse ante condiciones de iluminacion, angulos o tipos de transformador distintos a los del dataset.
- Riesgo de falsos positivos y negativos: la precision (95,8 %) y el recall (92,7 %) sobre validacion indican un margen de error no despreciable en produccion, especialmente con el recall.
- Limitacion de clases: el modelo solo detecta una clase (`rec_tt`); no cubre otros defectos o tipos de fuga.
- Restriccion de licencia: los pesos estan bajo AGPL-3.0, lo que obliga a liberar el codigo derivado en determinados escenarios; el uso comercial requiere una licencia Enterprise de Ultralytics.
- Atribucion de datos: el dataset de entrenamiento es CC BY 4.0 y exige citar a los autores (Wang, P., & Qian, K., 2026) al usar el modelo.
- Caveat de produccion: las metricas son declaradas por el autor y no estan verificadas (`verified: false`); conviene validar el modelo sobre datos propios antes de desplegarlo.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/power-transformer-oil-leak-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/power-transformer-oil-leak-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.24457461
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/guc-trafosu-saha-denetiminde-yag-kacagi-tespi-yolo26s
