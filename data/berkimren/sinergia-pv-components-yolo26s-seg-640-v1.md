# berkimren/sinergia-pv-components-yolo26s-seg-640-v1

## Resumen

sinergia-pv-components-yolo26s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren, especializado en la detección y segmentación de componentes de sistemas fotovoltaicos. El modelo parte de pesos preentrenados en COCO y se ha ajustado (fine-tuning) sobre el dataset SINERG-IA PV, que contiene 11 clases de componentes solares como módulos, cables, cajas de conexión, abrazaderas y tornillos.

El modelo resuelve el problema de la inspección automatizada de instalaciones solares mediante visión por computador, permitiendo identificar y segmentar cada componente individual en imágenes de paneles fotovoltaicos a una resolución de 640 píxeles. Es relevante en el contexto del mantenimiento predictivo y la auditoría de plantas solares, donde la inspección manual de componentes es costosa y lenta.

El entrenamiento se realizó durante hasta 100 épocas en una única GPU sobre un conjunto de datos pequeño pero densamente etiquetado (100 imágenes, 3.210 polígonos). El modelo se distribuye bajo licencia AGPL-3.0 con pesos en formato PyTorch (.pt), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), red de segmentación de instancias de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos .pt; cuantización no documentada) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (.pt, best.pt) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una red de segmentación de instancias de una etapa que combina detección de cajas delimitadoras con predicción de máscaras por instancia. Se inicializó a partir de pesos preentrenados en COCO y se ajustó durante hasta 100 épocas en una única GPU, con imágenes redimensionadas a 640 píxeles.

El conjunto de entrenamiento es el dataset SINERG-IA PV (berkimren/sinergia-pv-components-yoloseg, CC BY 4.0, DOI 10.5281/zenodo.25087376), compuesto por 100 fotografías y 3.210 polígonos distribuidos en 11 clases tras eliminar tres de las 14 clases originales sin instancias. La partición se realizó de forma aleatoria con 80 imágenes para entrenamiento y 20 para validación (semilla 42). No se documenta el uso de RLHF, DPO ni técnicas de aumento de datos específicas más allá del ajuste estándar de Ultralytics.

## Capacidades

- Segmentación de instancias de componentes fotovoltaicos en imágenes RGB.
- Detección de cajas delimitadoras y máscaras por instancia para 11 clases: module_rear_b, module_rear_b_truncated, jb, module_front, module_front_truncated, cable, qc, clamp, fence, screw y combiner_box.
- Inferencia a resolución de 640 píxeles mediante la API de Ultralytics (`model.predict`).
- Capacidad de procesamiento por lotes de imágenes mediante el pipeline de Ultralytics.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües al no ser un modelo de lenguaje.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Inspección automatizada de plantas solares: el modelo segmenta cada componente (módulos, cables, cajas de conexión) en fotografías aéreas o terrestres, permitiendo inventariar y verificar la presencia de elementos en instalaciones existentes.
- Mantenimiento predictivo de paneles: la detección de clases como `cable`, `clamp` o `jb` permite identificar componentes ausentes o dañados en revisiones periódicas, reduciendo el tiempo de inspección manual.
- Auditoría de calidad en instalación: durante la puesta en marcha de una planta, el modelo puede verificar que todos los componentes esperados (tornillos, abrazaderas, cajas combinadoras) están presentes en cada módulo.
- Control de stock y trazabilidad en obra: el conteo de instancias segmentadas por clase facilita la verificación de materiales instalados frente a los planificados.
- Generación de datasets etiquetados: las máscaras predichas pueden servir como preetiquetado para acelerar la anotación de nuevas imágenes en proyectos de visión por computador solar.
- Integración en pipelines de inspección con dron: el modelo puede ejecutarse sobre secuencias de imágenes capturadas por drones para generar mapas de componentes y detectar anomalías a escala de planta.
- Monitorización de vallas y estructuras perimetrales: aunque la clase `fence` no obtuvo rendimiento en validación, el modelo está diseñado para segmentar elementos perimetrales en el mismo pipeline.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 48,6 % | 44,6 % |
| mAP@50-95 | 32,4 % | 27,9 % |
| Precision | 78,2 % | 77,2 % |
| Recall | 42,0 % | 40,4 % |

Rendimiento por clase (AP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| module_rear_b | 99,5 % | 70,3 % | 100,0 % |
| module_rear_b_truncated | 85,7 % | 77,4 % | 85,7 % |
| jb | 68,4 % | 78,0 % | 54,7 % |
| module_front | 59,7 % | 77,1 % | 54,4 % |
| module_front_truncated | 58,8 % | 65,0 % | 48,6 % |
| cable | 50,8 % | 75,8 % | 41,7 % |
| qc | 15,5 % | 100,0 % | 0,0 % |
| clamp | 2,8 % | 62,5 % | 1,0 % |
| fence | 0,0 % | 0,0 % | 0,0 % |
| screw | 0,0 % | 100,0 % | 0,0 % |
| combiner_box | 0,0 % | 0,0 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo (variante S de YOLO26-SEG) y la resolución de 640 píxeles, es esperable que quepa en GPUs consumer de gama media, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una única GPU sin especificar el modelo.
- Cabe en GPU consumer: no confirmado en la documentación; por la variante S y la resolución 640, es plausible en GPUs consumer, pero no hay dato verificado.
- Opciones de despliegue: librería Ultralytics (`YOLO` con `model.predict`), descarga de pesos vía `huggingface_hub`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de categoría, este modelo pertenece a la familia Ultralytics YOLO-SEG (segmentación de instancias de una etapa), pero no se dispone de métricas de alternativas en el mismo dataset para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sinergia-pv-components-yolo26s-seg-640-v1 | no disponible | no aplica (visión) | mAP@50 box 48,6 % / mask 44,6 % | AGPL-3.0 | Hugging Face |
| Alternativas YOLO-SEG genéricas | no disponible | no aplica | no disponible en este dataset | AGPL-3.0 (Ultralytics) | Ultralytics Hub |
| Otros modelos de segmentación solar | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El conjunto de entrenamiento es muy pequeño (100 imágenes, 3.210 polígonos), lo que limita la generalización a dominios visuales distintos.
- Rendimiento muy bajo o nulo en varias clases: `fence` (0 %), `screw` (0 %), `combiner_box` (0 %), `clamp` (2,8 %) y `qc` (15,5 %). El modelo no es fiable para estas categorías.
- Recall global bajo (42,0 % en box, 40,4 % en mask), lo que implica una alta tasa de falsos negativos.
- Riesgo de sobreajuste al dominio de las imágenes de entrenamiento (fotografías de proyectos Roboflow específicos).
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0; es obligatorio citar a los autores del dataset (Haider, Zandonella Callegher & Koester, 2026) si se usa el modelo.
- No se documentan cuantizaciones ni formatos de exportación alternativos, lo que puede complicar el despliegue en entornos embebidos.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`).
- No hay información sobre sesgos, robustez ante condiciones de iluminación adversas ni evaluación en dominios externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/sinergia-pv-components-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/sinergia-pv-components-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.25087376
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/gunes-paneli-sistemi-bilesenleri-bolutleme-si-yolo26s-seg
