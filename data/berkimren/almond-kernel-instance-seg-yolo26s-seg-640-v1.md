# berkimren/almond-kernel-instance-seg-yolo26s-seg-640-v1

## Resumen

`almond-kernel-instance-seg-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario de Hugging Face `berkimren` como línea base para la detección y segmentación de almendras (kernel de almendra) y marcadores ArUco en imágenes de caja de luz. El modelo se entrenó a partir de pesos preentrenados en COCO a resolución de 640 px durante hasta 100 épocas en una única GPU, y está pensado para aplicaciones de control de calidad alimentaria y análisis fenotípico en agricultura.

La tarea que resuelve es la segmentación de instancias de dos clases (`almond` y `marker`), donde los marcadores ArUco permiten derivar la escala física en milímetros de cada imagen. El conjunto de datos de entrenamiento contiene 138 imágenes de 4032x3024 px con 4.695 polígonos de almendra y 552 polígonos de marcador, procedentes de siete cultivares (Lauranne, Belona, Guara, Soleta, Makako, Penta y Marinada) fusionados en una única clase `almond`, con un split a nivel de espécimen (76/38/24).

Su relevancia radica en que ofrece un pipeline reproducible y de código abierto (bajo AGPL-3.0) para segmentación fina de granos en contexto agrícola, con métricas de validación publicadas (mAP@50 de caja del 99,5 % y de máscara del 98,4 %) y una integración directa con la librería Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics, segmentación de instancias, variante small) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch / Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una red de detección y segmentación de instancias de una sola etapa orientada a tiempo real. Se inicializó desde pesos preentrenados en COCO y se ajustó fino a resolución de 640 px durante un máximo de 100 épocas sobre una única GPU, en la plataforma EVREN.

El conjunto de entrenamiento consta de 138 imágenes capturadas con un iPhone 15 Pro Max a 4032x3024 px sobre fondo blanco en caja de luz, con 4.695 polígonos de almendra y 552 polígonos de marcador ArUco (cuatro por imagen, usados para obtener la escala en milímetros). Los siete cultivares se agruparon en una sola clase `almond`. El split se realizó a nivel de espécimen (76/38/24), de modo que cada grano físico aparece en un único subconjunto; las imágenes de test muestran repetidamente los mismos 152 granos. No se documentan técnicas de aumento de datos, funciones de pérdida específicas ni detalles de hiperparámetros más allá de las épocas y la resolución.

## Capacidades

- Segmentación de instancias de dos clases: `almond` (grano de almendra) y `marker` (marcador ArUco para escalado métrico).
- Detección de cajas delimitadoras y máscaras por instancia en imágenes de caja de luz con fondo blanco.
- Inferencia a 640 px mediante `model.predict(..., imgsz=640)` con la librería Ultralytics.
- Integración con el ecosistema Ultralytics (entrenamiento, validación, exportación a otros formatos compatibles con la librería).
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al ser un modelo puramente visual.

## Casos de uso

- Control de calidad en línea de almendras: el modelo segmenta cada grano y su máscara, permitiendo medir área, perímetro y forma por instancia; la clase `marker` aporta la escala física en milímetros para normalizar las medidas.
- Fenotipado de cultivares: al segmentar granos individuales sobre fondo blanco, se pueden extraer distribuciones de tamaño y forma por lote, útil en estudios agronómicos comparativos entre los siete cultivares del dataset.
- Conteo automático de granos: la segmentación por instancia permite contar almendras por imagen sin depender de umbrales de color, reduciendo errores en lotes densos.
- Clasificación de defectos y cribado: las máscaras permiten calcular ratios de aspecto y circularidad para separar granos sanos de partidos o deformes en una línea de procesado.
- Automatización de básculas y dosificación: combinando la escala de los marcadores ArUco con el área segmentada se pueden estimar volúmenes y, con densidad conocida, masas por grano.
- Integración en pipelines de inspección con cámaras: al ser un YOLO de una etapa, puede desplegarse en tiempo real en cámaras industriales para inspección continua en cinta transportadora.
- Generación de datasets anotados: las máscaras predichas pueden servir como preanotaciones para ampliar el conjunto de datos con nuevas imágenes.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 99,5 % | 98,4 % |
| mAP@50-95 | 69,1 % | 68,2 % |
| Precision | 100,0 % | 98,9 % |
| Recall | 100,0 % | 98,9 % |

Resultados por clase (caja):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| almond | 99,5 % | 100,0 % | 100,0 % |
| marker | 99,5 % | 100,0 % | 100,0 % |

El model-index declara `box mAP@50 = 0.995` y `box mAP@50-95 = 0.69146` sobre el dataset `berkimren/almond-kernel-instance-seg-yoloseg`. No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros detectores) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; para un YOLO de variante small a 640 px se espera un consumo moderado, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en una única GPU en la plataforma EVREN sin especificar el modelo.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, pero el tamaño del repositorio (0,0 GB) y la variante small sugieren que es viable en GPU de consumo; no se aportan datos concretos.
- Opciones de despliegue: Ultralytics (carga directa de `best.pt` vía `huggingface_hub`), y exportación a formatos soportados por Ultralytics (no detallados en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros modelos de segmentación de almendras o granos en la información proporcionada. Como referencia de categoría, el propio modelo se presenta como línea base YOLO26S-SEG; no se detallan alternativas concretas ni sus métricas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| almond-kernel-instance-seg-yolo26s-seg-640-v1 | no disponible | no aplica (visión) | box mAP@50 99,5 %; mask mAP@50 98,4 % | AGPL-3.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó exclusivamente con imágenes de caja de luz sobre fondo blanco capturadas con un iPhone 15 Pro Max; su rendimiento fuera de ese dominio (fondo distinto, otra iluminación, otra cámara) no está validado.
- Riesgo de alucinación: no disponible; en segmentación, el riesgo equivalente es la detección de instancias espurias o la omisión de granos solapados, no evaluado fuera del conjunto de test.
- Limitaciones de contexto o idioma: no aplica idioma; la resolución de entrada es 640 px, por lo que granos muy pequeños o muy solapados pueden perder detalle.
- Restricciones de licencia: los pesos están bajo AGPL-3.0 porque se produjeron con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- Caveat de evaluación: el split es a nivel de espécimen y las imágenes de test muestran repetidamente los mismos 152 granos, lo que puede inflar las métricas respecto a una evaluación sobre granos completamente nuevos.
- Métricas no verificadas: los resultados del model-index figuran con `verified: false`.
- Tamaño del dataset: 138 imágenes es un conjunto pequeño; la generalización a nuevos cultivares o condiciones de captura no está demostrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/almond-kernel-instance-seg-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/almond-kernel-instance-seg-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24681350
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/badem-tanesi-ornek-bolutleme-tane-duzeyinde-b-yolo26s-seg
- Librería Ultralytics: https://github.com/ultralytics/ultralytics
