# berkimren/onion-foliage-uav-crop-plots-yolo26s-seg-640-v1

## Resumen

`onion-foliage-uav-crop-plots-yolo26s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, entrenado por el usuario berkimren sobre imagenes aereas de dron (UAV) de parcelas agricolas en Colombia. Su objetivo es delimitar a nivel de poligono tres clases: `green_onion`, `foliage_flower` y `no_crop` (parcelas desnudas preparadas para siembra).

El modelo parte de pesos preentrenados en COCO, se entrena a 640 px durante hasta 100 epocas en una sola GPU y se distribuye en formato Ultralytics (`best.pt`) con licencia AGPL-3.0. Resuelve el problema del mapeo de cultivos en vuelos de dron, donde la segmentacion fina de parcelas permite estimar superficies cultivadas y detectar huecos de siembra mas alla de la simple deteccion por caja.

Es relevante ahora porque aplica la generacion YOLO26 a un caso real de agricultura de precision con un dataset publico documentado (CC BY 4.0), y porque sus pesos se publican junto con metricas de validacion por clase, lo que facilita tanto la reproducibilidad como la evaluacion rapida por parte de investigadores y desarrolladores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (detector y segmentador de instancias en una sola etapa, familia YOLO26) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrenamiento 640 px) |
| Tipos de cuantizacion | no disponible (pesos entregados en `best.pt`, formato nativo de Ultralytics) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 (los pesos se produjeron con Ultralytics YOLO; el uso comercial requiere licencia Enterprise de Ultralytics) |
| Formato de pesos | `best.pt` (checkpoint Ultralytics, libreria `ultralytics`) |

## Arquitectura y entrenamiento

Se trata de un modelo de segmentacion de instancias de una sola etapa de la familia YOLO26, en la variante S (small) y modo SEG, que predice simultaneamente cajas delimitadoras y mascaras de poligono por instancia. El tamano del repositorio es de 0,0 GB segun la ficha de Hugging Face, por lo que no consta el numero exacto de parametros. El modelo se entreno desde pesos preentrenados en COCO, a una resolucion de 640 px y durante hasta 100 epocas en una sola GPU, segun indica la model card.

El dataset de entrenamiento es `berkimren/onion-foliage-uav-crop-plots-yoloseg` (CC BY 4.0), derivado de OnionFoliageSET (DOI 10.5281/zenodo.10995125). Contiene 245 imagenes y 3.952 poligonos: 1.434 de `green_onion`, 1.072 de `foliage_flower` y 1.446 de `no_crop`. Las anotaciones originales COCO se convirtieron a formato YOLO y las imagenes se reescalaron de 4000x3000 a 2048x1536 px. La model card senala dos caveats relevantes: 14 imagenes anotadas faltan en el archivo fuente, y el split original mezclaba fotos consecutivas solapadas entre conjuntos, por lo que se genero un nuevo split por bloques de fotos consecutivas con 173 / 42 / 30 imagenes. Ademas, algunas parcelas no estan etiquetadas en la fuente. No se documentan fases de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Segmentacion de instancias por poligono con prediccion simultanea de caja y mascara.
- Deteccion y clasificacion de tres clases especificas: `green_onion`, `foliage_flower` y `no_crop`.
- Procesamiento de imagenes aereas de dron a 640 px de resolucion de inferencia (entrenamiento sobre imagenes de 2048x1536 px reescaladas).
- Inferencia en Python mediante la libreria `ultralytics` con `model.predict(..., imgsz=640)` y visualizacion con `results[0].show()`.
- Soporte de tool calling: no aplica (modelo de vision).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no aplica (no procesa texto).

## Casos de uso

- Mapeo de superficies cultivadas a partir de vuelos de dron: el modelo segmenta cada parcela de `green_onion` y `foliage_flower` como poligono, permitiendo calcular areas por clase con mayor fidelidad que una deteccion por caja, util para informes de superficie sembrada.
- Deteccion de huecos de siembra y parcelas sin plantar: la clase `no_crop` identifica parcelas preparadas pero sin cultivo, lo que permite cuantificar rondas de resiembra en una explotacion.
- Seguimiento temporal de campanas: al ejecutar el modelo sobre imagenes capturadas en fechas distintas se pueden comparar las mascaras por clase y medir avance o perdida de cobertura vegetal.
- Priorizacion de inspeccion en campo: las parcelas con baja cobertura de `green_onion` o `foliage_flower` pueden enviarse como lista de puntos a revisar por tecnicos, reduciendo desplazamientos.
- Estimacion de rendimiento por parcela en sistemas de agricultura de precision: la geometria de las mascaras permite calcular densidad de vegetacion por lotes como variable de entrada de modelos agronomicos.
- Investigacion reproducible en vision aplicada a agricultura: el modelo sirve como baseline YOLO26S-SEG con metricas por clase publicadas sobre el dataset del articulo OnionFoliageSET, facilitando comparaciones y ajustes finos.
- Automatizacion de pipelines de teledeteccion agricola: al ser un checkpoint `best.pt` de Ultralytics, se integra en scripts de procesamiento por lotes de ortofotos y vuelos sucesivos.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y tabla de validacion de la model card; el campo `verified` del model-index es `false`, es decir, no verificados por Hugging Face):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 76,5 % | 78,1 % |
| mAP@50-95 | 60,5 % | 55,8 % |
| Precision | 68,8 % | 69,6 % |
| Recall | 73,5 % | 74,2 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| no_crop | 77,3 % | 82,0 % | 69,3 % |
| green_onion | 75,4 % | 73,4 % | 72,5 % |
| foliage_flower | 74,7 % | 74,9 % | 67,9 % |

El model-index declara ademas `box mAP@50 = 0.76511` y `box mAP@50-95 = 0.60506`. No se proporcionan otros benchmarks (por ejemplo, comparativas con otros detectores o configuraciones) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al entrenarse en una sola GPU y al tratarse de la variante small en 640 px, la huella es propia de un modelo de segmentacion de una etapa, pero la ficha no publica cifras.
- GPU recomendadas: no disponibles; la model card registra el entrenamiento en una sola GPU sin especificar modelo.
- Ejecucion en GPU de consumo: no consta prueba; el entrenamiento se realizo en una unica GPU, pero no se indica si fue de gama consumer o profesional.
- Opciones de despliegue: inferencia en Python con `ultralytics` y `huggingface_hub` (`hf_hub_download` del archivo `best.pt`). El modelo se entreno en la plataforma EVREN. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni despliegue en servidores de inferencia como TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onion-foliage-uav-crop-plots-yolo26s-seg-640-v1 | no disponible | 640 px (vision) | box mAP@50 0,765 / mAP@50-95 0,605 | AGPL-3.0 | Hugging Face (0 descargas, 0 likes) |
| Otros modelos de segmentacion de cultivos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables con los que contrastar parametros, contexto o metricas.

## Limitaciones y advertencias

- Licencia AGPL-3.0: los pesos se generaron con Ultralytics YOLO y su uso comercial exige adquirir licencia Enterprise de Ultralytics; esto restringe su empleo en productos cerrados.
- El dataset de entrenamiento tiene solo 245 imagenes, capturadas en Colombia y reescaladas de 4000x3000 a 2048x1536 px, por lo que la generalizacion a otras regiones, camaras, altitudes o cultivos no esta acreditada.
- La clase `no_crop` es mayoritaria en poligonos (1.446), pero la model card advierte de que algunas parcelas no estan etiquetadas en la fuente, lo que puede degradar la precision en escenas con parcelas sin anotar.
- Se han anotado 14 imagenes ausentes del archivo fuente y se rehizo el split para evitar fuga de informacion por fotos consecutivas solapadas; los resultados de validacion pueden no ser directamente comparables con trabajos que usen el split original.
- El modelo solo reconoce tres clases (`green_onion`, `foliage_flower`, `no_crop`); no es un segmentador general de vegetacion ni de cultivos distintos a los entrenados.
- Riesgo de alucinacion: propio de modelos de segmentacion, se manifiesta como mascaras falsas en regiones que no correspondan a cultivo; no hay datos publicados sobre tasas de falsos positivos en escenas ajenas al dominio.
- Los resultados de los benchmarks estan marcados como no verificados en el model-index y provienen del propio autor.
- No hay informacion sobre sesgos, robustez ante condiciones adversas (nubes, sombras, diferentes angulos de vuelo) ni sobre estabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/onion-foliage-uav-crop-plots-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/onion-foliage-uav-crop-plots-yoloseg
- DOI del dataset original: https://doi.org/10.5281/zenodo.10995125
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/iha-goruntulerinde-yesil-sogan-ve-sus-yapragi-yolo26s-seg
