# berkimren/maize-kernel-quality-yolo11s-640-v1

## Resumen

`maize-kernel-quality-yolo11s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO11S, desarrollado por el usuario `berkimren`, entrenado para detectar y contar granos de maiz sanos y defectuosos en siete clases de calidad. El modelo parte de pesos preentrenados en COCO y se ajusta a resolucion de 640 px durante hasta 100 epocas en una unica GPU.

El caso de uso principal es el control de calidad en la industria agroalimentaria y la investigacion agronomica: clasifica cada grano individualmente (sano, con hongos, arrugado, roto, danado, atacado por gorgojo o inmaduro) y permite contar y agregar las categorias. El entrenamiento se realizo sobre el dataset `berkimren/maize-kernel-quality-yolo` (513 imagenes, 18.712 cajas etiquetadas), derivado de un dataset publico de granos de maiz en Roboflow bajo licencia CC BY 4.0.

Es relevante como linea base reproducible y ligera para pipelines de vision artificial agricultural: reporta un mAP@50 de 0,7191 y un mAP@50-95 de 0,5498 segun el autor, con un modelo de la familia `s` (small) que cabe en GPU de consumo. La distribucion se publica bajo AGPL-3.0 por proceder de Ultralytics YOLO, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de deteccion de objetos Ultralytics YOLO11S (family `s`, small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, resolucion de entrenamiento 640 px) |
| Tipos de cuantizacion | no disponible (repositorio con pesos `best.pt` de Ultralytics) |
| Idiomas soportados | no aplica (modelo de vision; etiquetas en ingles) |
| Licencia | AGPL-3.0 (pesos); dataset de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics PyTorch) |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Numero de clases | 7 (Fungus, Healthy, Shriveled, Broken, Damage, Weeveled, Immature) |
| Tamano del repositorio | 0.0 GB (segun el registro de Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11S de la familia Ultralytics, inicializado desde pesos COCO-pretrained y ajustado (fine-tuning) a 640 px de resolucion de entrada durante un maximo de 100 epocas en una unica GPU, segun indica el autor. YOLO11 es un detector one-stage de tipo CNN con un cabezal de regresion de cajas y clasificacion de clases; no se dispone de mas detalle sobre cambios arquitectonicos especificos, funcion de perdida o hiperparametros concretos en la informacion proporcionada.

Los datos de entrenamiento provienen del dataset `berkimren/maize-kernel-quality-yolo`, con 513 imagenes y 18.712 cajas etiquetadas. Las etiquetas usadas corresponden a las 7 subcategorias de grano del dataset original (en lugar de la etiqueta binaria Healthy/Defect), con coordenadas de caja identicas. Las imagenes ya venian preprocesadas por la fuente (lado largo 1280 px, balance de blancos Gray World y padding) y la particion por sesion de captura se mantuvo: 344 imagenes de entrenamiento, 115 de validacion y 54 de test. El dataset es CC BY 4.0 y tiene DOI `10.5281/zenodo.23851669`, derivado a su vez de un dataset de maiz en Roboflow Universe. El entrenamiento se realizo en la plataforma EVREN. No se declara el numero total de tokens, composicion exacta de la particion por clase ni si hubo tecnicas de aumento adicionales mas alla de las estandar de Ultralytics.

## Capacidades

- Deteccion de objetos de tipo "kernel" de maiz en imagenes, con 7 clases de calidad: Fungus, Healthy, Shriveled, Broken, Damage, Weeveled e Immature.
- Localizacion por caja delimitadora de cada grano, lo que permite conteo automatico por clase agregando las detecciones.
- Clasificacion por clase de defecto, util para calcular tasas de defecto y score de calidad por lote.
- Inferencia de una etapa (one-stage), pensada para uso en tiempo casi real sobre imagenes estaticas o flujo de camaras.
- No dispone de tool calling, agentes, generacion de texto, vision generativa, audio ni modo de razonamiento: es un detector discriminativo de vision.
- Soporte multi-idioma no aplica; las etiquetas de salida son las clases en ingles indicadas arriba.

## Casos de uso

- Control de calidad en planta agroalimentaria: el modelo analiza imagenes de granos capturadas por camara fija y devuelve detecciones por clase; agregando los resultados se obtiene un porcentaje de granos defectuosos por lote y se apoya el rechazo o la repeticion de la inspeccion.
- Clasificacion de semillas para siembra: permite distinguir granos sanos (clase `Healthy`) de los que presentan `Fungus`, `Damage` o `Immature`, lo que resulta util como filtro previo antes de un analisis de viabilidad mas costoso.
- Deteccion de plagas por imagen: la clase `Weeveled` localiza granos atacados por gorgojo, adecuada para inspeccion visual de almacenes y muestreo en granero.
- Investigacion agronomica y fenotipado: al disponer de cajas y conteo, el modelo sirve para cuantificar defectos en ensayos de variedades o condiciones de almacenamiento; es especialmente util porque el dataset original usa particion por sesion de captura, lo que reduce fugas entre train y validacion.
- Automatizacion de inventario y conteo: la sumatoria de cajas por imagen permite estimar granos sueltos en bandejas o cintas transportadoras, reduciendo trabajo manual repetitivo.
- Base para entrenamiento por transferencia en dominios cercanos: YOLO11S a 640 px es una base pequena y rapida que se puede reentrenar con datasets propios de otras semillas o variantes de maiz, manteniendo la estructura de 7 clases o reducindola a binaria (sano/defectuoso).
- Integracion en pipelines de inspeccion continua: por la ligereza de la arquitectura `s` y la entrada de 640 px, es viable su despliegue en GPU de consumo para procesar imagenes en lotes o en streaming a baja tasa de fotogramas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 0,7191 (71,9 %) |
| mAP@50-95 (box) | 0,5498 (55,0 %) |
| Precision | 74,8 % |
| Recall | 62,5 % |

Desglose por clase (AP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Fungus | 93,9 % | 97,8 % | 62,3 % |
| Healthy | 88,5 % | 73,9 % | 78,3 % |
| Shriveled | 81,2 % | 84,9 % | 84,0 % |
| Broken | 74,6 % | 99,2 % | 67,6 % |
| Damage | 69,6 % | 87,8 % | 57,0 % |
| Weeveled | 59,2 % | 39,7 % | 63,4 % |
| Immature | 36,6 % | 41,2 % | 24,9 % |

No se han publicado comparaciones frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al tratarse de un YOLO11S a 640 px, cabe previsiblemente en GPU de consumo, pero la informacion proporcionada no recoge consumo de memoria ni latencia.
- GPU recomendadas: no especificadas por el autor. Segun la familia de modelo y resolucion, es viable en GPU de consumo (por ejemplo, gama RTX) y tambien en GPU de servidor (A100, H100) sin requisitos especiales; este dato es orientativo y no procede de la informacion disponible.
- Cabida en GPU de consumo: no confirmada en la documentacion; por tamano de la variante `s`, se asume viable en GPU de gama media/alta con al menos varios GB de VRAM.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT, TFLite/OpenVINO segun flujos habituales de Ultralytics (no listadas explicitamente en la model card). No se declara soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector YOLO).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporcionan datos de modelos comparables en la informacion disponible. Como referencia de la propia familia, el dataset de origen y la model card citan tambien un YOLOv11n entrenado sobre el mismo conjunto, pero no se aportan sus metricas en la informacion recibida.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maize-kernel-quality-yolo11s-640-v1 | no disponible (familia YOLO11S) | no aplica (imagen 640 px) | mAP@50 0,7191 / mAP@50-95 0,5498 | AGPL-3.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia AGPL-3.0 condiciona el uso comercial: al derivar de Ultralytics YOLO, se requiere licencia Enterprise de Ultralytics para uso comercial segun indica el autor.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en model-index); deben tratarse con cautela.
- Desempeno irregular por clase: `Immature` (AP@50 36,6 %, recall 24,9 %) y `Weeveled` (AP@50 59,2 %, precision 39,7 %) son las clases mas debiles, lo que anticipa falsos negativos y falsos positivos en esas categorias.
- Dataset pequeno (513 imagenes, 115 de validacion, 54 de test): la generalizacion a nuevas camaras, iluminaciones, fondos o variedades de maiz no esta garantizada.
- Posible sesgo por la composicion de captura del dataset original (particion por sesion de captura, preprocesado con Gray World y padding): el modelo puede rendir peor fuera de ese dominio de imagen.
- No es un modelo generativo ni soporta lenguaje natural: las etiquetas y la salida son numericas y en ingles; no hay prompt de texto ni razonamiento.
- No se especifica resolucion de inferencia recomendada mas alla de los 640 px de entrenamiento ni umbrales de confianza/NMS recomendados, lo que exige calibracion adicional en produccion.
- No hay informacion sobre cuantizacion, latencia ni recursos de despliegue, por lo que las estimaciones de hardware deben validarse en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/maize-kernel-quality-yolo11s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/maize-kernel-quality-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.23851669
- Dataset de origen (Roboflow Universe): https://universe.roboflow.com/benetec-jxngb/maize-with-prev-dataset
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/saglam-ve-kusurlu-misir-tanesi-tespiti-ve-say-yolo11s
