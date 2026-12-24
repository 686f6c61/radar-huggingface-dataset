# berkimren/pinus-veneer-defects-yolo26s-seg-640-v1

## Resumen

`pinus-veneer-defects-yolo26s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, entrenado por el usuario de Hugging Face `berkimren` para detectar y segmentar cuatro tipos de defectos superficiales en chapas de pino: agujero (hole), corteza (bark), nudo (knot) y grieta (crack). El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px durante hasta 100 epocas en una unica GPU.

El problema que resuelve es la inspeccion automatica de calidad en la industria maderera: identificar y delimitar defectos en imagenes de chapas de pino para clasificar piezas, reducir el descarte manual y automatizar lineas de control de calidad. La segmentacion por instancias permite medir el area y la forma de cada defecto, algo que la deteccion por cajas no captura.

Es relevante ahora como baseline reproducible y ligero (variante S de YOLO26) sobre el conjunto de datos publico DS_PVS, que contiene 300 imagenes y 13.194 poligonos etiquetados. Al ser un modelo de vision pequeno y entrenado con una unica GPU, es facil de desplegar en entornos industriales con hardware modesto, aunque sus metricas actuales son moderadas y lo sitúan como punto de partida mas que como solucion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics, deteccion y segmentacion de instancias en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada de 640 px) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt` de PyTorch; no se documentan variantes GGUF, ONNX ni TensorRT) |
| Idiomas soportados | no aplica (modelo de vision; nombres de clase en ingles, traducidos del portugues) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con la libreria `ultralytics` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26 en su variante S de segmentacion (`yolo26s-seg`), un detector de una etapa que predice simultaneamente cajas delimitadoras y mascaras de instancia por objeto. Se inicializa desde pesos preentrenados en COCO y se ajusta con imagenes de 640 px durante un maximo de 100 epocas en una unica GPU, sobre la plataforma EVREN. No se documenta el numero de parametros ni detalles de aumentos de datos o funcion de perdida mas alla de los valores por defecto de Ultralytics.

El conjunto de entrenamiento es DS_PVS (`berkimren/pinus-veneer-defects-yoloseg`, CC BY 4.0, DOI 10.5281/zenodo.23536287): 300 imagenes con 13.194 poligonos, repartidos en nudo (10.178), corteza (1.196), agujero (995) y grieta (825); 21 imagenes no contienen defectos. Se mantiene la particion original del conjunto: 210 imagenes de entrenamiento, 60 de validacion y 30 de prueba. No se indica si hubo tecnicas de regularizacion especificas, destilacion o post-procesado adicional.

## Capacidades

- Segmentacion de instancias de cuatro clases de defectos en chapas de pino: nudo, agujero, corteza y grieta.
- Prediccion de cajas delimitadoras y mascaras por objeto en una sola pasada.
- Entrada de imagen a 640 px, apta para imagenes de superficies de madera en contexto industrial.
- Inferencia con la API de Ultralytics (`YOLO.predict`), incluida visualizacion de resultados.
- No soporta tool calling, agentes, texto, audio ni razonamiento multi-paso: es exclusivamente un modelo de vision.
- Capacidad multilingue no aplica; las etiquetas de clase estan en ingles.

## Casos de uso

- Inspeccion automatica en linea de produccion de chapa de pino: el modelo procesa imagenes de cada pieza a 640 px y devuelve mascaras de nudo, agujero, corteza y grieta, lo que permite clasificar la pieza por area defectuosa y decidir si se acepta o se descarta.
- Control de calidad en planta con hardware modesto: al ser una variante S y entrenarse en una sola GPU, puede ejecutarse en un PC industrial con GPU consumer o en un dispositivo edge junto a la camara.
- Clasificacion y trazabilidad de lotes: las mascaras permiten calcular porcentaje de superficie defectuosa por pieza y registrar metricas por lote para auditoria.
- Priorizacion de revision manual: el modelo actua como filtro previo y solo las piezas con defectos detectados pasan a inspeccion humana, reduciendo el volumen de revision.
- Investigacion y benchmarking en vision industrial: sirve como baseline reproducible sobre DS_PVS para comparar variantes de YOLO, resoluciones o tecnicas de aumento.
- Prototipado de sistemas de vision para otras maderas o defectos: al estar disponible el dataset y el codigo de entrenamiento de Ultralytics, se puede reentrenar con nuevas clases manteniendo el mismo pipeline.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Caja (box) | Mascara (mask) |
|---|---|---|
| mAP@50 | 53,4 % | 40,1 % |
| mAP@50-95 | 29,9 % | 14,8 % |
| Precision | 59,9 % | 49,5 % |
| Recall | 51,8 % | 41,6 % |

Resultados por clase (AP@50, precision, recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| knot | 68,3 % | 76,5 % | 59,6 % |
| hole | 55,5 % | 64,8 % | 57,0 % |
| bark | 46,9 % | 53,3 % | 43,1 % |
| crack | 44,5 % | 49,8 % | 47,9 % |

Los valores del `model-index` (box mAP@50 = 0,53399 y box mAP@50-95 = 0,29863) coinciden con los de la tabla de caja. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de la variante S de YOLO y la entrada de 640 px, es previsible que quepa en GPUs consumer de 4-8 GB, pero no se documenta una cifra oficial.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una unica GPU sin detallar el modelo.
- Cabe en GPU consumer: previsiblemente si (variante S a 640 px), aunque no hay dato confirmado en la model card.
- Opciones de despliegue: libreria `ultralytics` con pesos PyTorch (`best.pt`); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni formatos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoria, el propio autor lo presenta como baseline YOLO26S-SEG sobre DS_PVS, y el repositorio de Ultralytics ofrece otras variantes (n, s, m, l, x) de YOLO26-SEG con las que podria compararse, pero no hay datos de rendimiento de esas variantes en este conjunto.

| Modelo | Parametros | Contexto/entrada | Rendimiento en DS_PVS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pinus-veneer-defects-yolo26s-seg-640-v1 | no disponible | 640 px | box mAP@50 53,4 %; mask mAP@50 40,1 % | AGPL-3.0 | Hugging Face |
| Otras variantes YOLO26-SEG | no disponible | no disponible | no disponible | AGPL-3.0 (Ultralytics) | Ultralytics |
| Otros detectores/segmentadores de defectos en madera | no disponible | no disponible | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Metricas moderadas: mask mAP@50-95 de 14,8 % y recall de mascara de 41,6 %, insuficientes para inspeccion critica sin revision humana.
- Desequilibrio de clases en el entrenamiento: nudo concentra 10.178 de los 13.194 poligonos, mientras que grieta (825) y agujero (995) tienen muchas menos anotaciones; las clases minoritarias rinden peor (grieta AP@50 44,5 %).
- Conjunto de datos pequeno (300 imagenes, 210 de entrenamiento) y con solo 30 imagenes de prueba, lo que limita la generalizacion a nuevas condiciones de iluminacion, camaras o tipos de chapa.
- Riesgo de falsos negativos y positivos en defectos sutiles o poco representados; no se documenta calibracion de umbrales de confianza.
- Restriccion de licencia: los pesos son AGPL-3.0 por haberse generado con Ultralytics YOLO; el uso comercial requiere licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Gotardo, Marini y Ortoncelli, 2026).
- No se documentan sesgos especificos, pero al entrenarse solo con chapas de pino, no se garantiza su comportamiento en otras especies madereras.
- El modelo no procesa texto ni otros dominios; su uso esta limitado a segmentacion de imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/pinus-veneer-defects-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/pinus-veneer-defects-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.23536287
- Pagina de entrenamiento en EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/cam-kaplama-yuzey-kusurlari-bolutleme-ds-pvs-yolo26s-seg
- Ultralytics (libreria y variantes YOLO): https://github.com/ultralytics/ultralytics
