# berkimren/cognitive-weeding-uav-yolo26s-seg-640-v1

## Resumen

El modelo `cognitive-weeding-uav-yolo26s-seg-640-v1`, publicado por el usuario `berkimren`, es un modelo de segmentacion de instancias basado en la arquitectura YOLO26S-SEG de Ultralytics. Se ha entrenado especificamente para segmentar y clasificar cultivos y malas hierbas en imagenes aereas capturadas con drones (UAV) sobre campos de maiz y remolacha. El problema que resuelve es la identificacion automatica de plantas en imagenes de teledeteccion agricola, uno de los pasos previos necesarios para implementar sistemas de escarda selectiva o de aplicacion variable de herbicidas.

El modelo parte de los pesos preentrenados de COCO y se ha ajustado (fine-tuning) durante hasta 100 epocas a una resolucion de 640 px sobre un unico conjunto de datos de 2.032 teselas de hasta 256 x 256 px con una resolucion espacial de 3,5 mm por pixel. La tarea es de segmentacion de instancias con 10 clases, identificadas mediante codigos EPPO, que agrupan cultivos como `beets` y `maize` y varias categorias de malas hierbas (`cirar`, `match`, `steme`, `capbp`, `cheal`, `monocot`, `other_weeds` y `vioar`).

Es relevante ahora porque sirve como linea base reproducible y ligera (variante S de YOLO26) para investigacion aplicada en agricultura de precision, con resultados publicados de mAP@50 de 69,7% en cajas y 66,4% en mascaras. Su utilidad practica es directa para prototipos de deteccion de malas hierbas a bordo de drones o en plataformas de analisis de vuelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics, segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrenado a 640 px) |
| Tipos de cuantizacion | no disponible (pesos `best.pt`; compatible con exportaciones Ultralytics, no especificadas) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (PyTorch / Ultralytics) |

## Arquitectura y entrenamiento

Se trata de un modelo de vision por computador de la familia YOLO26, variante S (small) y con cabeza de segmentacion de instancias (SEG). La arquitectura es una red neuronal convolucional de deteccion unica (single-stage detector) extendida con una rama de prediccion de mascaras para distinguir objetos individuales y su forma. El checkpoint inicial fueron los pesos preentrenados de COCO y se ajusto durante hasta 100 epocas en una unica GPU mediante la libreria Ultralytics.

Los datos de entrenamiento provienen del conjunto `berkimren/cognitive-weeding-uav-yoloseg` (licencia CC BY 4.0, DOI 10.5281/zenodo.24923248), compuesto por 2.032 teselas de hasta 256 x 256 px a 3,5 mm/pixel y 35.036 poligonos. Las etiquetas siguen codigos EPPO; la clase `monocot` surge de fusionar `poa` (parte de entrenamiento) y `grasses` (parte de validacion). Los GeoTIFF se convirtieron sin perdida a PNG eliminando el canal alfa y se descartaron 65 franjas de borde con un lado inferior a 64 px. Un total de 212 teselas no contienen plantas. Se mantiene la particion espacial original: 1.757 imagenes de entrenamiento y 275 de validacion. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Segmentacion de instancias en imagenes de dron sobre cultivos de maiz y remolacha.
- Clasificacion en 10 clases: `beets`, `maize`, `cirar`, `match`, `steme`, `capbp`, `cheal`, `monocot`, `other_weeds` y `vioar`.
- Prediccion simultanea de cajas delimitadoras y mascaras por instancia.
- Inferencia a 640 px, adecuada para teselas de imagenes aereas.
- Integracion directa con el ecosistema Ultralytics (`YOLO`, `predict`).
- Capacidad multilingue y de texto: no disponible (modelo exclusivamente visual).
- Tool calling, agentes y razonamiento multi-paso: no aplica.

## Casos de uso

- Prototipado de escarda selectiva en agricultura de precision: el modelo localiza y segmenta malas hierbas sobre imagenes de dron, permitiendo generar mapas de actuacion para maquinaria o pulverizadores de precision.
- Linea base de investigacion en segmentacion de malas hierbas: las metricas publicadas (mAP@50 de 69,7% en caja, 66,4% en mascara) constituyen una referencia reproducible para comparar nuevos modelos o tecnicas de aumento de datos.
- Analisis post-vuelo de parcelas de maiz y remolacha: procesando lotes de teselas para cuantificar la cobertura de cultivo frente a malas hierbas y estimar presion de infestacion.
- Integracion en plataformas de vision en el borde: su tamano (variante S) y formato `.pt` permiten despliegue en estaciones de calculo asociadas a misiones de UAV o en servidores ligeros mediante Ultralytics.
- Validacion de la cadena de datos CognitiveWeeding: reproduce el flujo completo desde GeoTIFF hasta PNG y segmentacion, util para auditar el conjunto `berkimren/cognitive-weeding-uav-yoloseg`.
- Deteccion de cultivo para monitorizacion de emergencia: las clases `beets` y `maize` alcanzan 94,6% y 92,2% de AP@50, por lo que el modelo es especialmente fiable para identificar cultivo establecido y estimar densidad de plantas.
- Investigacion en fusion de clases y taxonomia EPPO: la experiencia con `poa`/`grasses` fusionadas en `monocot` sirve para estudiar el impacto de agrupar categorias en el rendimiento de segmentacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de validacion de `berkimren/cognitive-weeding-uav-yoloseg`:

| Metrica | Cajas | Mascaras |
|---|---|---|
| mAP@50 | 69,7% | 66,4% |
| mAP@50-95 | 45,7% | 33,3% |
| Precision | 70,7% | 69,0% |
| Recall | 62,7% | 60,6% |

Por clase (AP@50 / precision / recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| beets | 94,6% | 87,7% | 89,2% |
| maize | 92,2% | 82,6% | 89,2% |
| cirar | 75,7% | 70,7% | 70,9% |
| match | 72,4% | 74,1% | 60,0% |
| steme | 69,0% | 77,8% | 60,1% |
| capbp | 64,7% | 63,5% | 64,2% |
| cheal | 62,5% | 57,8% | 63,8% |
| monocot | 52,3% | 58,9% | 49,1% |
| other_weeds | 49,3% | 58,9% | 43,7% |
| vioar | 41,1% | 45,6% | 51,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tratarse de una variante S de YOLO26, el consumo deberia ser reducido y compatible con GPU modestas, pero el autor no documenta mediciones.
- GPU recomendadas: no disponibles; el entrenamiento se realizo en "1 GPU" sin especificar modelo.
- Compatibilidad con GPU de consumo: previsiblemente si (RTX serie 30/40 y similares), aunque no esta confirmado en la informacion del modelo.
- Opciones de despliegue: Ultralytics (`YOLO`), con exportaciones posibles segun la propia libreria no detalladas en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/resolucion | Rendimiento en este dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cognitive-weeding-uav-yolo26s-seg-640-v1 | YOLO26S-SEG, segmentacion de instancias | no disponible | entrenado a 640 px | mAP@50 caja 69,7%, mascara 66,4% | AGPL-3.0 (pesos), CC BY 4.0 (datos) | Hugging Face |
| Otros modelos de segmentacion agricola | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion recogida de alternativas comparables evaluadas sobre el mismo conjunto; la comparativa queda por tanto limitada a este modelo.

## Limitaciones y advertencias

- Las metricas publicadas estan declaradas por el autor y figuran como no verificadas.
- El rendimiento por clase es desigual: `vioar` (41,1% AP@50), `other_weeds` (49,3%) y `monocot` (52,3%) presentan valores bajos frente a `beets` (94,6%) y `maize` (92,2%), lo que limita su uso en escenarios centrados en esas categorias.
- La segmentacion de mascaras obtiene peor mAP@50-95 (33,3%) que la deteccion por cajas (45,7%), lo que puede ser problemático en aplicaciones que necesiten area precisa de planta.
- El modelo esta entrenado sobre teselas de hasta 256 x 256 px a 3,5 mm/pixel de campos de maiz y remolacha; la generalizacion a otras resoluciones, cultivos o regiones geograficas no esta documentada.
- Licencia AGPL-3.0 en los pesos: cualquier uso comercial requiere licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y obligan a citar a sus autores.
- Es un modelo puramente visual; no maneja texto, agentes ni razonamiento simbolico.
- Riesgo de alucinacion: aplicable al dominio visual como falsos positivos/negativos en la deteccion de clases poco representadas; no cuantificado en la documentacion.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/cognitive-weeding-uav-yolo26s-seg-640-v1
- Datos de entrenamiento: https://huggingface.co/datasets/berkimren/cognitive-weeding-uav-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24923248
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/iha-yabanci-ot-cognitiveweeding-yolo26s-seg
