# berkimren/cabbage-row-seg-yolo11s-seg-640-v1

## Resumen

cabbage-row-seg-yolo11s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO11S-SEG, entrenado por el usuario berkimren para detectar y segmentar plantas de col (cabbage) en imágenes de campo agrícola organizadas en filas. El modelo parte de pesos preentrenados en COCO y se ha ajustado durante hasta 100 épocas a resolución de 640 px sobre el conjunto de datos CabbageRowSeg, con una partición row-disjoint en la que la fila de validación nunca se ha visto durante el entrenamiento.

La relevancia de esta ficha radica en que proporciona una línea base reproducible y bien documentada para monitorización de cultivos, con métricas de validación muy altas en el dominio específico (box mAP@50 de 0,98774 y box mAP@50-95 de 0,94757) y una arquitectura ligera (variante S de YOLO11) que puede ejecutarse en hardware modesto. Es un modelo de un solo autor, con 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse una publicación reciente y poco contrastada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11S-SEG (segmentación de instancias, familia YOLO11, variante S) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible en la model card; los pesos se distribuyen en formato PyTorch (best.pt) compatible con exportación de Ultralytics (TensorRT, ONNX, etc., no confirmado por el autor) |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | AGPL-3.0 (los pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (best.pt) cargado mediante la librería ultralytics |

## Arquitectura y entrenamiento

El modelo es una instancia de Ultralytics YOLO11S-SEG, la variante pequeña ("s") de la arquitectura YOLO11 para segmentación de instancias. Se ha entrenado desde pesos preentrenados en COCO, a resolución de 640 px, durante hasta 100 épocas y con una única GPU según la model card. La tarea que resuelve es la segmentación de instancias de la clase "cabbage", esto es, la generación simultánea de cajas delimitadoras y máscaras por planta.

El conjunto de datos es CabbageRowSeg (ID `berkimren/cabbage-row-seg-yoloseg`, licencia CC BY 4.0, DOI 10.5281/zenodo.23828667), procedente del fold F1 y con partición row-disjoint: fila R1 para entrenamiento (344 imágenes), fila R2 para validación (295 imágenes) y fila R3 para test (290 imágenes), con un total de 1.281 máscaras. La fila de validación nunca se ha visto en entrenamiento, lo que reduce el riesgo de fuga de información entre filas adyacentes. El entrenamiento se realizó en la plataforma EVREN. No se documentan en la información disponible técnicas como RLHF/DPO, decodificación especulativa ni atención lineal; se trata de un ajuste supervisado estándar de un detector-segmentador.

## Capacidades

- Segmentación de instancias de plantas de col (cabbage) en imágenes de campo, con salida de cajas y máscaras por objeto.
- Detección y localización de plantas individuales en filas de cultivo, útil para conteo y monitorización.
- Inferencia a 640 px con la API estándar de Ultralytics (método `predict`).
- Capacidad de integración en pipelines de visión clásicos (exportación a formatos de despliegue de Ultralytics, no confirmada por el autor).
- No documenta tool calling, function calling ni soporte de agentes (no aplica a un modelo de segmentación).
- No documenta capacidades multilingües ni modos de razonamiento (modelo puramente visual).
- Sin capacidades de visión generativa, audio o vídeo más allá del procesamiento de fotogramas independientes.

## Casos de uso

- Conteo de plantas por fila en agricultura de precisión: el modelo segmenta cada planta de col en imágenes de campo, permitiendo contar individuos y estimar densidad de plantación a partir de las máscaras generadas.
- Monitorización de cultivos desde dron o cámara fija: al operar a 640 px y con arquitectura YOLO11S, puede embeberse en sistemas de captura periódica para seguir la evolución de las filas a lo largo del ciclo de cultivo.
- Detección de huecos y fallos de plantación: la comparación entre máscaras esperadas y detectadas permite identificar marras en la fila, un indicador directo de calidad de siembra.
- Integración en plataformas de gestión agrícola: las máscaras y cajas por instancia se exportan a sistemas de información geográfica o de gestión de parcelas para asociar cada planta a una coordenada de campo.
- Línea base para investigación en segmentación agrícola: al publicar el dataset, la partición row-disjoint y las métricas de validación, sirve como referencia reproducible para comparar futuros modelos en el mismo dominio.
- Automatización de inventario en invernadero o parcela experimental: el modelo permite registrar individualmente cada planta y generar series temporales de crecimiento o estado por individuo.
- Preprocesado para modelos aguas abajo: las máscaras por instancia pueden alimentar clasificadores de plagas, enfermedades o estadio fenológico, reduciendo el ruido de fondo del campo.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados por un tercero):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 98,8 % | 98,8 % |
| mAP@50-95 | 94,8 % | 92,8 % |
| Precision | 91,2 % | 91,2 % |
| Recall | 98,7 % | 98,7 % |

Desglose por clase (cabbage):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| cabbage | 98,7 % | 93,8 % | 93,9 % |

Dataset de evaluación: Cabbage instance segmentation in field rows with row-disjoint split (CabbageRowSeg). No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. La variante S de YOLO11-SEG es una arquitectura ligera, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada; por familia (YOLO11S-SEG) es habitual su ejecución en GPU de gama media y en GPU de servidor (A100, H100), pero estos datos no están confirmados por el autor.
- Cabe en GPU de consumo: no confirmado por la información disponible; la variante S de YOLO11 está diseñada para hardware modesto, aunque no se aportan cifras concretas.
- Opciones de despliegue: la model card muestra el uso con la librería Ultralytics (`ultralytics.YOLO` + `hf_hub_download("...", "best.pt")`), con inferencia mediante `model.predict("image.jpg", imgsz=640)`. No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de segmentación).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cabbage-row-seg-yolo11s-seg-640-v1 | YOLO11S-SEG, segmentación de instancias | no disponible | 640 px | AGPL-3.0 | Hugging Face, 0 descargas |
| YOLO11S-SEG (Ultralytics, pesos base) | YOLO11S-SEG preentrenado en COCO | no disponible | 640 px | AGPL-3.0 | Repo Ultralytics |
| YOLOv8S-SEG (Ultralytics) | Segmentación de instancias | no disponible | 640 px | AGPL-3.0 | Repo Ultralytics |
| Modelos específicos de segmentación de cultivos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables directamente en la información proporcionada más allá de los pesos base de la familia YOLO; los datos de parámetros y rendimiento de las alternativas no están disponibles en esta consulta.

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos: cualquier uso comercial requiere una licencia Enterprise de Ultralytics, tal como advierte la propia model card.
- El dataset de entrenamiento tiene licencia CC BY 4.0: es obligatorio citar a los autores del dataset (Nguyen et al., 2026, CabbageRowSeg, Zenodo) si se utiliza el modelo.
- Dominio muy restringido: una única clase ("cabbage") y entrenamiento sobre el fold F1 de un único dataset; no se documenta su generalización a otras parcelas, variedades, iluminaciones o resoluciones distintas de 640 px.
- Riesgo de sobreajuste al dominio: las métricas de validación (box mAP@50 de 98,8 %) proceden de una fila distinta (R2) pero del mismo conjunto de capturas; el rendimiento en campo nuevo no está verificado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de texto generativo; sin embargo, el modelo puede producir detecciones espurias (falsos positivos) o máscaras imprecisas en condiciones de oclusión, fondo complejo o plantas solapadas.
- Modelo sin verificación externa: las métricas están declaradas por el autor (verified: false) y la publicación tiene 0 descargas y 0 likes, sin validación de terceros.
- No se documenta la composición demográfica o geográfica del dataset ni condiciones de captura, lo que dificulta evaluar la robustez ante cambios de estación o cámara.
- La model card no detalla el número de parámetros, la VRAM ni los tiempos de inferencia; cualquier planificación de despliegue en producción debe medir estos datos empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/cabbage-row-seg-yolo11s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/cabbage-row-seg-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.23828667
- Entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/cabbagerowseg-tarlada-lahana-bolutleme-satir-yolo11s-seg
- Repositorio de Ultralytics YOLO: no disponible en esta consulta
- Paper o blog del autor: no disponible en esta consulta
