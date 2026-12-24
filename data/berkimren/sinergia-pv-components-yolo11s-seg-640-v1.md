# berkimren/sinergia-pv-components-yolo11s-seg-640-v1

## Resumen

sinergia-pv-components-yolo11s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO11S-SEG, entrenado para identificar 11 clases de componentes de sistemas fotovoltaicos (paneles, cajas de conexiones, cables, abrazaderas, etc.). Lo publica el usuario berkimren en Hugging Face y se apoya en el dataset SINERG-IA PV (100 imágenes, 3.210 polígonos), orientado a inspección y mantenimiento de plantas solares.

Se trata de un baseline entrenado desde pesos preentrenados en COCO, a resolución de 640 px y hasta 100 épocas en una única GPU. Con 11 clases redefinidas a partir de un conjunto original de 14 (tres sin instancias), el modelo prioriza clases mayoritarias como paneles vistos por detrás o cajas de conexiones, y muestra un rendimiento muy débil en clases minoritarias como tornillos, vallas o cajas combinadoras.

Su relevancia radica en que ofrece un punto de partida reproducible y ligero (repo de 0,0 GB, formato `best.pt`) para tareas de segmentación de componentes fotovoltaicos, aunque su entrenamiento sobre un dataset muy pequeño obliga a tratarlo como prototipo de investigación más que como solución lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics), segmentación de instancias |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 640 px) |
| Tipos de cuantizacion | no disponible (formato `.pt` de PyTorch/Ultralytics) |
| Idiomas soportados | no disponible (tarea de visión, sin entrada de texto) |
| Licencia | AGPL-3.0 (pesos); dataset CC BY 4.0 |
| Formato de pesos | `best.pt` (Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11S-SEG de Ultralytics, un detector-segmentador de una sola etapa con ramas de cajas y máscaras, inicializado a partir de pesos preentrenados en COCO. El entrenamiento se realizó a 640 px durante un máximo de 100 épocas en una sola GPU sobre la plataforma EVREN (evren.ssyz.org.tr).

Los datos provienen del dataset `berkimren/sinergia-pv-components-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.25087376), con 100 fotografías y 3.210 polígonos etiquetados. De las 14 clases originales se eliminaron tres sin instancias y se renumeraron las restantes como 0-10. El split es aleatorio 80 % entrenamiento / 20 % validación con semilla 42, un volumen muy reducido y densamente etiquetado, lo que limita la generalización. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Segmentación de instancias de componentes fotovoltaicos en 11 clases (`module_rear_b`, `module_rear_b_truncated`, `jb`, `module_front`, `qc`, `cable`, `module_front_truncated`, `clamp`, `fence`, `screw`, `combiner_box`).
- Predicción conjunta de cajas delimitadoras y máscaras.
- Inferencia sobre imágenes individuales mediante la API de Ultralytics (`model.predict("image.jpg", imgsz=640)`).
- Uso como base para fine-tuning posterior sobre datasets propios de planta solar.
- No incluye capacidades de texto, tool calling, agentes, audio ni visión generalista fuera del dominio fotovoltaico.

## Casos de uso

- Inspección de paneles en plantas solares: el modelo segmenta paneles frontales y traseros (`module_front`, `module_rear_b`) para inventariar activos a partir de fotografía aérea o terrestre.
- Documentación de cajas de conexiones: permite localizar `jb` (junction box) con 77,3 % de AP@50, útil para catálogos técnicos de instalaciones.
- Detección de cables y su trazado aproximado: la clase `cable` alcanza 62,5 % de AP@50, suficiente para pruebas de concepto de mantenimiento preventivo.
- Prototipado de integración con Ultralytics: el script de carga vía `hf_hub_download` y `YOLO(...)` facilita incorporar el modelo en pipelines de prototipado en Python.
- Baseline para fine-tuning: al ser un checkpoint entrenado desde COCO con 100 épocas, sirve como punto de partida para reentrenar con más imágenes y reequilibrar clases.
- Investigación en segmentación de componentes solares: el modelo y el dataset asociado (CC BY 4.0) permiten reproducir experimentos y comparar arquitecturas en este dominio.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados, campo `verified: false`) sobre el conjunto de validación SINERG-IA PV son:

| Métrica | Box | Mask |
|---|---|---|
| mAP@50 | 57,7 % | 52,1 % |
| mAP@50-95 | 40,6 % (0,40565) | 33,1 % |
| Precision | 72,7 % | 65,8 % |
| Recall | 53,9 % | 48,7 % |

Desglose por clase (AP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| module_rear_b | 96,2 % | 69,0 % | 100,0 % |
| module_rear_b_truncated | 89,9 % | 71,1 % | 100,0 % |
| jb | 77,3 % | 88,3 % | 76,9 % |
| module_front | 64,4 % | 74,9 % | 60,2 % |
| qc | 62,9 % | 100,0 % | 39,9 % |
| cable | 62,5 % | 90,8 % | 55,0 % |
| module_front_truncated | 58,8 % | 62,1 % | 50,9 % |
| clamp | 7,3 % | 100,0 % | 1,3 % |
| fence | 0,0 % | 0,0 % | 0,0 % |
| screw | 0,0 % | 0,0 % | 0,0 % |
| combiner_box | 0,0 % | 0,0 % | 0,0 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que la tarea es de visión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo (YOLO11S-SEG a 640 px) es habitual que en FP32/FP16 requiera menos de 2 GB, pero el dato no aparece en la documentación pública.
- GPU recomendadas: no disponibles en la información proporcionada; el autor indica entrenamiento en una sola GPU, sin especificar modelo (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado por el autor; el tamaño de pesos (`0.0 GB` en el repo, indicativo de un fichero pequeño) sugiere viabilidad en GPUs domésticas, aunque no se afirma explícitamente.
- Despliegue: Ultralytics `YOLO` cargando `best.pt`; exportación a otros formatos de la librería Ultralytics (ONNX, TensorRT, etc.) no documentada en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas oficiales con otros modelos en la información disponible. Como referencia contextual, este checkpoint es un YOLO11S-SEG específico de dominio que podría compararse con:

| Modelo | Tarea | Dominio | Licencia | Notas |
|---|---|---|---|---|
| sinergia-pv-components-yolo11s-seg-640-v1 | Segmentación de instancias | Fotovoltaico | AGPL-3.0 | mAP@50 box 57,7 % en su propio split |
| Modelos COCO pretrained YOLO11S-SEG | Segmentación de instancias | Generalista (COCO) | AGPL-3.0 | Dominio distinto; requiere fine-tuning para PV |
| Otros detectores/segmentadores PV de Roboflow Universe | Segmentación/detección | Fotovoltaico | CC BY 4.0 (imágenes) | No son checkpoints entrenados listos para uso directo |
| SAM (Segment Anything) | Segmentación promptable | Generalista | Apache 2.0 (licencia del modelo) | Sin clases específicas de PV; necesita prompts |

Los datos de rendimiento de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Dataset muy pequeño (100 imágenes) con split 80/20: riesgo alto de sobreajuste y baja generalización a otras plantas, ángulos o condiciones de iluminación.
- Clases con rendimiento nulo o casi nulo: `fence`, `screw` y `combiner_box` obtienen 0 % de AP@50; `clamp` obtiene 7,3 %. Cualquier uso operativo debe excluir o reentrenar estas clases.
- Diferencias notables de rendimiento por clase (por ejemplo, `module_rear_b` 96,2 % frente a `module_front` 64,4 %), señal de desequilibrio en el dataset.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO: el uso comercial requiere licencia empresarial de Ultralytics; no es apto para uso comercial sin acuerdo.
- El dataset de entrenamiento es CC BY 4.0 y obliga a citar a los autores (Haider, Zandonella Callegher & Koester, 2026) y las fuentes de imágenes de Roboflow indicadas por el autor.
- Métricas declaradas con `verified: false`; no han sido auditadas por terceros.
- Riesgo de confusión en imágenes con objetos parcialmente visibles (`*_truncated`) y con solapamientos densos, dada la resolución fija de 640 px.
- Al ser un modelo de visión, no procesa texto ni mantiene contexto conversacional; no aplica a tareas lingüísticas.
- Repo con 0 descargas y 0 likes en el momento de la ficha: sin evidencia pública de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/sinergia-pv-components-yolo11s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/sinergia-pv-components-yoloseg
- DOI del dataset en Zenodo: https://doi.org/10.5281/zenodo.25087376
- Modelo en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/gunes-paneli-sistemi-bilesenleri-bolutleme-si-yolo11s-seg
- Ultralytics YOLO (librería): https://github.com/ultralytics/ultralytics
