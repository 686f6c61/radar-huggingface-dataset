# berkimren/cytonuke-he-nucleus-cell-yolo26s-seg-640-v1

## Resumen

`cytonuke-he-nucleus-cell-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en la arquitectura YOLO26S-SEG de Ultralytics, desarrollado por el usuario berkimren y publicado en Hugging Face. Su objetivo es segmentar simultáneamente dos clases —núcleo y célula completa— en secciones histológicas de carcinoma de cabeza y cuello teñidas con hematoxilina-eosina (H&E) procedentes del conjunto de datos CytoNuke.

El modelo actúa como una línea base (baseline) entrenada desde pesos preentrenados en COCO a una resolución de 640 píxeles durante un máximo de 100 épocas en una sola GPU. Está pensado para tareas de patología digital donde se requiere cuantificar densidad celular y nuclear de forma automática, y su relevancia reside en que demuestra un flujo reproducible de entrenamiento sobre un dataset abierto con partición por paciente.

Se trata de un modelo pequeño (variante S de YOLO26 con cabecera de segmentación) cuyos pesos se distribuyen en formato `.pt` de Ultralytics bajo licencia AGPL-3.0, lo que restringe su uso comercial sin licencia empresarial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics, detector/segmentador de instancias tipo CNN de una etapa) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); resolución de entrenamiento e inferencia recomendada 640 px |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | no aplica (modelo de visión; sin capacidades de texto) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (checkpoint de Ultralytics; archivo `best.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26 en su variante S con cabeza de segmentación de instancias, implementada en la librería Ultralytics. Se partió de pesos preentrenados en COCO y se entrenó durante un máximo de 100 épocas con resolución de 640 píxeles en una sola GPU, sin que la model card detalle hiperparámetros adicionales (tasa de aprendizaje, aumento de datos, función de pérdida específica).

Los datos de entrenamiento provienen del conjunto `berkimren/cytonuke-he-nucleus-cell-yoloseg` (licencia CC BY 4.0, original DOI 10.5281/zenodo.15310323), compuesto por 83 parches de 256x256 px con 6.598 polígonos anotados (3.991 de núcleo y 2.607 de célula). La partición se realizó por paciente sobre 13 casos con semilla 42, resultando en 56/14/13 parches para entrenamiento/validación/test; las máscaras multiparte se redujeron a la parte mayor (19 casos). Las anotaciones COCO en polígonos se convirtieron a formato YOLO. El entrenamiento se ejecutó en la plataforma EVREN.

## Capacidades

- Segmentación de instancias por píxel para dos clases: núcleo y célula completa en imágenes histológicas H&E.
- Detección de cajas delimitadoras asociadas a cada máscara segmentada (cabeza doble box/mask).
- Inferencia sobre imágenes de resolución de entrada configurable; entrenado a 640 px.
- Procesamiento de parches de histología; orientado a imágenes de 256x256 px procedentes de la fuente original.
- Sin capacidades de texto, razonamiento, código, tool calling, agentes ni multilingüismo; es un modelo estrictamente de visión.
- Integración directa con la API de Ultralytics (`YOLO(...).predict(...)`) para extracción de resultados y visualización.

## Casos de uso

- Cuantificación de densidad celular en patología digital: el modelo segmenta núcleos y células completas en secciones H&E, permitiendo calcular índices de celularidad y ratio núcleo/citoplasma por parche para estudios de carcinoma de cabeza y cuello.
- Análisis de imágenes de biopsias en pipelines de investigación: se puede integrar en flujos que cargan parches de WSI (whole-slide images) de 256x256 px y acumulan máscaras por paciente para análisis morfométrico.
- Preprocesado para clasificadores posteriores: las máscaras generadas sirven como entrada para modelos de clasificación de grado tumoral o predicción de biomarcadores, ya que aíslan objetos individuales.
- Etiquetado asistido (pre-anotación): las detecciones y máscaras del modelo pueden usarse como punto de partida para revisión manual en herramientas de anotación, reduciendo el tiempo de etiquetado en nuevos tejidos.
- Evaluación comparativa de líneas base: sirve como baseline reproducible (mAP@50 box 71,7 %) frente al que medir modelos de segmentación propios en el mismo dataset CytoNuke.
- Control de calidad de muestras histológicas: detectar parches con muy baja densidad nuclear o con artefactos mediante recuento de instancias segmentadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Métrica | Box | Mask |
|---|---|---|
| mAP@50 | 71,7 % (0,71736) | 44,4 % |
| mAP@50-95 | 37,5 % (0,37548) | 24,1 % |
| Precision | 67,2 % | 45,2 % |
| Recall | 71,5 % | 45,3 % |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| nucleus | 83,0 % | 72,5 % | 82,7 % |
| cell | 58,9 % | 61,4 % | 56,2 % |

Evaluado sobre el dataset `berkimren/cytonuke-he-nucleus-cell-yoloseg` (dos clases: núcleo y célula). No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de una variante S de YOLO26 con entrada de 640 px, el consumo esperado es reducido (típicamente inferior a 2 GB en FP16 en GPU modesta), pero la model card no proporciona cifras medidas.
- GPU recomendadas: no especificadas. El entrenamiento se realizó en una sola GPU, cuya identidad no se detalla.
- Cabe en GPU de consumo: la variante S de YOLO en 640 px es compatible con GPUs de consumo tipo RTX 3060/4060 o superiores en términos de memoria; no hay medición oficial.
- Opciones de despliegue: librería Ultralytics (PyTorch); exportación a otros formatos (ONNX, TensorRT, OpenVINO, CoreML) no confirmada en la model card, aunque es habitual en Ultralytics.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cytonuke-he-nucleus-cell-yolo26s-seg-640-v1 | Segmentación de instancias (YOLO26S-SEG) | no disponible | 640 px | AGPL-3.0 | Hugging Face (0 descargas, 0 likes) |
| Otros modelos YOLO-SEG de Ultralytics sobre CytoNuke | Segmentación de instancias | no disponible | 640 px | AGPL-3.0 | no disponible en la información proporcionada |
| Modelos de segmentación celular específicos (p. ej. Cellpose, StarDist) | Segmentación de instancias | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos verificados de modelos comparables en la información proporcionada; la comparativa se limita a indicar la categoría y la licencia del modelo.

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen atribución a los autores del dataset CytoNuke (Raufeisen et al., 2024) y a la fuente de imágenes CPTAC-HNSCC (TCIA, DOI 10.7937/K9/TCIA.2018.UW45NH81).
- El modelo solo cubre dos clases (núcleo y célula) y un dominio muy concreto (secciones H&E de carcinoma de cabeza y cuello); su generalización a otros tejidos, tinciones (IHC, PAS, etc.) o modalidades no está garantizada.
- Rendimiento moderado en la clase `cell` (AP@50 58,9 %, máscara mAP@50 44,4 %), sensiblemente inferior a la clase `nucleus` (83,0 %); las máscaras de célula completa presentan bastante margen de mejora.
- Entrenado sobre 83 parches de 256x256 px: el conjunto es pequeño y la partición por paciente reduce el volumen efectivo de validación a 14 parches; riesgo de sobreajuste y de varianza alta en métricas.
- La evaluación se realizó a 256x256 px en origen pero el modelo se entrena a 640 px; conviene verificar el comportamiento a distintas resoluciones de entrada.
- Riesgo de alucinación en sentido de falsos positivos/negativos en parches con artefactos histológicos, secciones borrosas o solapamientos celulares densos; requiere revisión humana en aplicaciones clínicas.
- No debe usarse como herramienta de diagnóstico clínico sin validación regulatoria ni estudio prospectivo; es una línea base de investigación.
- El repositorio no indica cuantizaciones ni formatos de exportación probados, ni cifras de latencia/VRAM medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/cytonuke-he-nucleus-cell-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/cytonuke-he-nucleus-cell-yoloseg
- DOI del dataset CytoNuke (Zenodo): https://doi.org/10.5281/zenodo.15310323
- DOI de las imágenes CPTAC-HNSCC (TCIA): https://doi.org/10.7937/K9/TCIA.2018.UW45NH81
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/h-e-kesitlerinde-cekirdek-ve-tum-hucre-bolutl-yolo26s-seg
