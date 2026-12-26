# berkimren/pinus-veneer-defects-yolo11s-seg-640-v1

## Resumen

pinus-veneer-defects-yolo11s-seg-640-v1 es un modelo de segmentación de instancias basado en YOLO11S-SEG, desarrollado por el usuario berkimren y publicado en Hugging Face. Su objetivo es detectar y segmentar cuatro tipos de defectos superficiales en chapas de pino: agujero (hole), corteza (bark), nudo (knot) y grieta (crack), una tarea relevante para la inspección automática de calidad en la industria maderera.

El modelo parte de pesos preentrenados en COCO y se ha ajustado fino a 640 píxeles durante hasta 100 épocas en una única GPU sobre el conjunto de datos DS_PVS, que contiene 300 imágenes y 13.194 polígonos anotados. Se publica como un checkpoint `best.pt` de Ultralytics, con una licencia AGPL-3.0 derivada de la herramienta de entrenamiento empleada.

Su relevancia actual reside en ofrecer una línea base reproducible y ligera para la inspección visual industrial en el sector de la madera, con métricas de validación documentadas por el autor tanto a nivel de caja como de máscara, y con el conjunto de datos original disponible bajo CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (segmentacion de instancias, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en precision nativa) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`), libreria Ultralytics |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11S-SEG de Ultralytics, una red de segmentación de instancias de tipo cómputo único con una rama de máscaras, diseñada para producir simultáneamente cajas delimitadoras y máscaras de segmentación por instancia. La variante "S" (small) corresponde al tamaño reducido de la familia YOLO11.

El ajuste fino se realizó desde pesos preentrenados en COCO, con resolución de entrada de 640 píxeles, durante hasta 100 épocas y en una sola GPU, según indica la model card. El conjunto de entrenamiento es DS_PVS (berkimren/pinus-veneer-defects-yoloseg, CC BY 4.0), con 300 imágenes y 13.194 polígonos: hole (995), bark (1.196), knot (10.178) y crack (825); 21 imágenes no contienen defectos y se mantuvo la partición original 210/60/30. El entrenamiento se ejecutó en la plataforma EVREN. No se documentan en la información disponible detalles sobre técnicas de aumento de datos, funciones de pérdida, esquemas de regularización ni procesos de RLHF/DPO (no aplicables a un modelo de visión).

## Capacidades

- Segmentación de instancias de superficie de chapa de pino en cuatro clases: nudo, agujero, grieta y corteza.
- Producción simultánea de cajas delimitadoras y máscaras de segmentación por instancia.
- Detección de imágenes sin defectos (las 21 imágenes vacías del conjunto así lo indican).
- Inferencia a resolución de 640 píxeles mediante la API de Ultralytics (`model.predict(..., imgsz=640)`).
- No soporta tool calling, agentes, multi-step reasoning, capacidades multilingües, modo de razonamiento ni visión/audio adicional.

## Casos de uso

- Inspección de calidad en línea de producción de chapa de pino: el modelo segmenta nudos, agujeros, grietas y restos de corteza en imágenes de 640 píxeles, permitiendo clasificar y rechazar automáticamente piezas con defectos por encima de un umbral configurable.
- Control de calidad en entrada de materia prima: antes del proceso de fabricación, se puede pasar cada chapa por una cámara y usar las máscaras segmentadas para medir superficie de defectos y priorizar manualmente solo las piezas ambiguas.
- Etiquetado asistido para nuevos datasets: las predicciones del modelo pueden servir como preanotaciones para revisión humana, acelerando la creación de conjuntos de datos ampliados.
- Clasificación de severidad de defectos en nudos (defecto más frecuente del dataset): la detección de máscaras permite estimar área afectada y orientar el destino de la chapa (premium, estándar o descarte).
- Integración en pipelines de automatización con Ultralytics: carga directa del `.pt` mediante `hf_hub_download` y `YOLO`, lo que facilita su inclusión en scripts de procesamiento por lotes o servicios de inferencia.
- Monitorización de desgaste de herramientas o cambios en el proceso: el seguimiento de la aparición de grietas y agujeros a lo largo del tiempo en la línea de producción puede señalar problemas de corte, secado o manipulación.
- Benchmarking interno y comparación de modelos de segmentación en el dominio maderero, aprovechando que el dataset y el checkpoint están disponibles públicamente.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto DS_PVS (dataset: berkimren/pinus-veneer-defects-yoloseg):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 56,1 % | 42,4 % |
| mAP@50-95 | 31,8 % | 15,5 % |
| Precision | 63,1 % | 53,8 % |
| Recall | 51,7 % | 40,2 % |

Resultados por clase (AP@50):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| knot | 70,3 % | 75,1 % | 62,6 % |
| hole | 57,7 % | 64,1 % | 59,8 % |
| crack | 51,8 % | 53,6 % | 57,5 % |
| bark | 51,1 % | 58,4 % | 43,6 % |

Datos adicionales del model-index oficial: box mAP@50 = 0,56095 y box mAP@50-95 = 0,31785 (no verificados por la plataforma).

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; para un modelo YOLO11S-SEG a 640 píxeles se espera que sea bajo, pero no hay cifra oficial.
- GPU recomendadas: no disponible; el registro de entrenamiento menciona una sola GPU, sin especificar el modelo.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: librería Ultralytics (pipeline oficial documentado en la model card); exportación a otros formatos del ecosistema Ultralytics no documentada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de otros modelos comparables en esta tarea o en este conjunto de datos.

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos, porque se produjeron con Ultralytics YOLO: el uso comercial puede requerir una licencia empresarial de Ultralytics.
- El conjunto de datos de entrenamiento es pequeño (300 imágenes, 60 de validación), lo que limita la robustez ante condiciones de iluminación, cámara o tipo de chapa distintas a las del dataset.
- Las métricas caja-máscara son moderadas (box mAP@50 del 56,1 %; mask mAP@50 del 42,4 %); el modelo debe validarse adicionalmente antes de desplegarlo en producción.
- La clase bark presenta el recall más bajo (43,6 %), lo que indica riesgo de falsos negativos en restos de corteza.
- Riesgo de alucinación o falsos positivos: no cuantificado en la información disponible; en inspección visual conviene fijar umbrales de confianza validados.
- El dataset procede de defectos en chapa de pino y los nombres de clase se tradujeron del portugués; no hay garantía de generalización a otras especies, tipos de chapa o dominios industriales.
- Si se redistribuye el modelo, el autor de la model card pide citar el dataset original (Gotardo, Marini y Ortoncelli, 2026, CC BY 4.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/pinus-veneer-defects-yolo11s-seg-640-v1
- Conjunto de datos: https://huggingface.co/datasets/berkimren/pinus-veneer-defects-yoloseg
- DOI del dataset original: https://doi.org/10.5281/zenodo.23536287
- Plataforma EVREN (registro de entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/cam-kaplama-yuzey-kusurlari-bolutleme-ds-pvs-yolo11s-seg
