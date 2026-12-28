# berkimren/pcb-ind-surface-defects-yolo26s-640-v1

## Resumen

`pcb-ind-surface-defects-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, ajustado por el usuario berkimren para identificar defectos superficiales en placas de circuito impreso (PCB). El modelo se entrena sobre el conjunto PCB-IND v5, compuesto por 5.000 recortes AOI de 300x300 y 312x312 px con 4.256 cajas anotadas en 8 clases de defecto, y se entrena a partir de pesos preentrenados en COCO a una resolucion de entrada de 640 px durante hasta 100 epocas en una sola GPU.

El modelo resuelve una tarea de control de calidad industrial: localizar automaticamente defectos como cobre faltante, cortocircuitos, mordiscos de raton, cobre espurio, aperturas, rebabas de cobre, rayones y manchas. Es relevante porque proporciona una linea base reproducible de deteccion de objetos con un rendimiento declarado de 0,81632 mAP@50 y 0,54448 mAP@50-95, lo que permite a equipos de fabricacion electronica evaluar rapidamente un detector de defectos para inspeccion optica automatizada.

La arquitectura, el numero de parametros, la longitud de contexto y el resto de especificaciones no aparecen detallados en la informacion disponible; el modelo se distribuye como pesos de Ultralytics en formato `.pt` bajo licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (resolucion de entrada de 640 px; no aplica contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (pesos de Ultralytics) |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura YOLO26S de Ultralytics, un detector de objetos de una etapa. Segun la model card, se entrena a partir de pesos preentrenados en COCO, con resolucion de entrada de 640 px, durante un maximo de 100 epocas y en una unica GPU. No se detallan en la informacion disponible el numero de capas, el backbone, la composicion exacta de los datos de preentrenamiento ni tecnicas como RLHF o DPO, que no aplican a un detector de vision.

El conjunto de entrenamiento es PCB-IND v5, publicado bajo licencia CC BY 4.0 y con DOI 10.5281/zenodo.25123471. Contiene 5.000 parches AOI de 300x300 o 312x312 px con 4.256 cajas, distribuidas en 8 clases: mouse_bite (685), missing_copper (667), scratch (317), spurious_copper (385), copper_burr (1.438), stain (367), short (268) y open (129). Un total de 1.113 imagenes no tienen defecto anotado. La particion se realizo por lote de produccion, de modo que cada uno de los 1.140 lotes aparece en una sola particion (4.000 / 500 / 500). El autor advierte que las etiquetas describen caracteristicas visibles y que las clases `short` y `open` no se verificaron mediante pruebas electricas. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en imagenes de PCB: localiza y clasifica 8 tipos de defecto superficial (mouse_bite, missing_copper, scratch, spurious_copper, copper_burr, stain, short, open).
- Inspeccion optica automatizada (AOI) de parches de 300x300 o 312x312 px redimensionados a una entrada de 640 px.
- Prediccion con `ultralytics.YOLO` mediante `model.predict("image.jpg", imgsz=640)`.
- Soporte de cajas delimitadoras (bounding boxes) con puntuaciones de confianza y clase por deteccion.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni audio segun la informacion disponible.
- No se declaran capacidades multilingues (tarea de vision sin salida textual).

## Casos de uso

- Control de calidad en linea de produccion de PCB: el modelo se integra en un pipeline de inspeccion optica automatizada que captura parches AOI y llama a `predict` con `imgsz=640` para marcar automaticamente parches con defectos y clasificarlos por tipo, reduciendo la revision manual.
- Triaje de lotes por clase de defecto: las 8 clases permiten enrutar cada tarjeta marcada hacia estaciones de reparacion especializadas (por ejemplo, `missing_copper` o `short` frente a `scratch` o `stain`), basandose en las AP@50 por clase declaradas.
- Deteccion de cobre espurio y rebabas: las clases `spurious_copper` (83,7 % AP@50) y `copper_burr` (81,9 % AP@50) del modelo permiten detectar excesos de cobre que pueden provocar cortocircuitos en etapas posteriores.
- Analisis de mordiscos y aperturas: con AP@50 de 87,4 % en `mouse_bite` y 82,8 % en `open`, el modelo sirve para localizar discontinuidades en pistas, siempre teniendo en cuenta que estas etiquetas no se validaron electricamente.
- Punto de partida para fine-tuning: al estar entrenado desde pesos COCO y sobre un dataset dividido por lote de produccion, el modelo sirve como linea base reproducible para equipos que quieran reentrenar con su propio conjunto de parches PCB y comparar mAP@50 y mAP@50-95.
- Monitorizacion de la calidad en placas de bajo defecto: el conjunto incluye 1.113 imagenes sin defecto, por lo que el modelo puede usarse para evaluar el numero de falsos positivos en parches correctos, aunque en la informacion disponible no se reportan tasas de falsos positivos.
- Evaluacion rapida de un detector YOLO26S en un entorno de investigacion: las metricas por clase y globales publicadas permiten validar la viabilidad de la deteccion de defectos a 640 px antes de desplegar sistemas de mayor coste.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados):

| Metrica | Valor |
|---|---|
| mAP@50 | 0,81632 |
| mAP@50-95 | 0,54448 |
| Precision | 85,9 % |
| Recall | 72,4 % |

Rendimiento por clase declarado en la model card:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| missing_copper | 96,8 % | 90,9 % | 96,0 % |
| short | 93,2 % | 95,4 % | 91,3 % |
| mouse_bite | 87,4 % | 87,9 % | 79,5 % |
| spurious_copper | 83,7 % | 84,8 % | 79,4 % |
| open | 82,8 % | 90,2 % | 76,9 % |
| copper_burr | 81,9 % | 82,3 % | 76,5 % |
| scratch | 78,0 % | 93,1 % | 40,7 % |
| stain | 49,0 % | 60,9 % | 38,2 % |

Los resultados corresponden al dataset `berkimren/pcb-ind-surface-defects-yolo` (PCB-IND v5, 8 clases).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo se entrena en una unica GPU, pero no se especifica el modelo de GPU ni el consumo.
- GPU recomendadas: no disponible.
- Si cabe en GPU de consumo: no disponible.
- Opciones de despliegue: Ultralytics (`ultralytics.YOLO`), con pesos en `.pt` descargados mediante `huggingface_hub.hf_hub_download`. No se confirma soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos comparables en la informacion disponible. Como referencia, este modelo se puede comparar con cualquier otro detector YOLO26S reentrenado sobre el mismo dataset bajo los mismos parametros de entrada (640 px), pero no se dispone de metricas de esos modelos en la informacion.

| Modelo | Parametros | Contexto | mAP@50 | mAP@50-95 | Licencia |
|---|---|---|---|---|---|
| pcb-ind-surface-defects-yolo26s-640-v1 | no disponible | no aplica | 0,81632 | 0,54448 | AGPL-3.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos: al haberse producido con Ultralytics YOLO, el uso comercial requiere una licencia Enterprise de Ultralytics.
- Las metricas declaradas estan marcadas como no verificadas (`verified: false`) en el `model-index`.
- El conjunto de entrenamiento tiene un desbalance notable entre clases: `open` con 129 cajas y `copper_burr` con 1.438. Ademas, las etiquetas `short` y `open` no se verificaron mediante pruebas electricas, lo que puede introducir ruido en esas clases.
- Rendimiento bajo en dos clases: `stain` (49,0 % AP@50, 38,2 % recall) y `scratch` (78,0 % AP@50, pero solo 40,7 % recall) son significativamente peores que el resto y limitan su uso directo en produccion.
- La evaluacion se limita a parches AOI de 300x300 o 312x312 px redimensionados a 640 px; no hay evidencia en la informacion disponible de generalizacion a otras resoluciones, a placas completas ni a dominios de fabricacion distintos.
- El conjunto esta dividido por lote de produccion, lo que reduce la fuga de datos entre particiones, pero no se publica una evaluacion externa independiente.
- No se informan sesgos conocidos ni riesgos de alucinacion, ya que la tarea es deteccion de objetos y no generacion de texto.
- La informacion disponible no cubre latencia, requisitos de hardware ni cuantizaciones, por lo que la planificacion de despliegue en produccion es incierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/pcb-ind-surface-defects-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/pcb-ind-surface-defects-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.25123471
- Entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/baskili-devre-kartinda-yuzey-kusuru-tespiti-p-yolo26s
