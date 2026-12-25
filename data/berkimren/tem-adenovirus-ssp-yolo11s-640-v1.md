# berkimren/tem-adenovirus-ssp-yolo11s-640-v1

## Resumen
El modelo `tem-adenovirus-ssp-yolo11s-640-v1` es un detector de objetos basado en YOLO11 variante S (small) de Ultralytics, entrenado específicamente para localizar partículas de adenovirus en parches de microscopía electrónica de transmisión (TEM). Lo ha desarrollado el usuario `berkimren` y está orientado a la detección de una única clase ("adenovirus") en imágenes de virología.

El modelo se entrenó a una resolución de 640 px, partiendo de pesos preentrenados en COCO, durante un máximo de 100 épocas en una sola GPU. El conjunto de entrenamiento son 145 parches con 327 cajas, generados mediante la herramienta SSP a partir de la clase de adenovirus del TEM Virus Dataset.

Su relevancia práctica reside en que aporta una línea base reproducible de tarea muy específica (detección microscópica de una clase) con métricas declaradas altas (mAP@50 del 96,1%), útil como punto de partida para pipelines de cuantificación viral o para comparar futuras mejoras del mismo dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de detección de objetos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (imagen) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (Ultralytics/PyTorch) |

## Arquitectura y entrenamiento
Se trata de una red detectora YOLO11 en su variante S ("small", del framework Ultralytics), configurada con `imgsz=640` y entrenada desde pesos preentrenados en COCO. El entrenamiento se realizó durante un máximo de 100 épocas en una sola GPU sobre la plataforma EVREN.

Los datos provienen del dataset `berkimren/tem-adenovirus-ssp-yolo` (CC BY 4.0), con DOI 10.5281/zenodo.23402752. El dataset consta de 145 parches y 327 cajas de la clase "adenovirus", generados con la herramienta SSP a partir de la clase de adenovirus del TEM Virus Dataset (Matuszewski & Sintorn, 2021). El split de origen se mantuvo (87 / 26 / 32) y se comprobó que los parches procedentes de una misma imagen fuente no cruzan splits. No se menciona el uso de RLHF, DPO ni técnicas de destilación.

## Capacidades
- Detección de partículas de adenovirus en imágenes de microscopía electrónica de transmisión (clase única).
- Predicción de cajas delimitadoras con `imgsz=640` mediante la API `YOLO`.
- Uso directo desde `ultralytics` cargando `best.pt` desde Hugging Face (`hf_hub_download`).
- No soporta tool calling, agentes, multimodalidad texto-imagen ni idioma natural; sus entradas son imágenes.
- No dispone de modo "thinking" ni funciones de razonamiento.

## Casos de uso
- **Cuantificación de partículas virales en TEM**: aplicar el modelo a parches de microscopía para contar adenovirus por campo y obtener recuentos automatizados reproducibles en ensayos de virología.
- **Triaje preselección de muestras**: filtrar placas TEM para identificar rápidamente regiones con partículas virales antes de la revisión humana.
- **Control de calidad en pipelines de anotación**: usar el detector como asistente para preanotar cajas en nuevas imágenes antes de pasar por revisión manual.
- **Monitorización de ensayos virológicos in vitro**: procesar lotes de imágenes TEM de cultivos infectados para estimar carga viral relativa.
- **Línea base para comparativas de modelos**: emplear las métricas declaradas (mxAP@50 0.96051 y mAP@50-95 0.6986) como referencia al evaluar variantes más grandes de YOLO u otras arquitecturas de detección sobre el mismo dataset.
- **Integración en flujos con GPU de consumo**: al ser YOLO11S y usar pesos `.pt`, se puede desplegar en estaciones de trabajo con GPU RTX o incluso CPU con la API de Ultralytics, integrada con scripts propios de análisis de imagen.

## Benchmarks y rendimiento

Métricas declaradas por el autor (model-index y model card):

| Métrica | Valor |
|---|---|
| mAP@50 (box) | 0.96051 |
| mAP@50-95 (box) | 0.6986 |
| Precisión | 0.928 |
| Recall | 0.935 |

Clase "adenovirus":

| Clase | AP@50 | Precisión | Recall |
|---|---|---|---|
| adenovirus | 0.960 | 0.928 | 0.935 |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU o HumanEval) en la información disponible, dado que es un modelo de detección de objetos.

## Requisitos de hardware
- **VRAM estimada**: no disponible; al tratarse de YOLO11S a 640 px, cabría esperar un requisito bajo, pero no hay cifra confirmada en la información.
- **GPU recomendadas**: no especificadas; el entrenamiento se hizo en 1 GPU (modelo concreto no disponible).
- **GPU de consumo**: no disponible si cabe en RTX 4090 u otras; por tamaño del modelo presumiblemente sí, pero no está documentado.
- **Despliegue**: Ultralytics (`from ultralytics import YOLO`), carga de `best.pt` desde Hugging Face vía `hf_hub_download`. No se documentan otras opciones (vLLM, ONNX, TensorRT, etc.).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares
No disponible: no se han documentado modelos comparables en la información proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tem-adenovirus-ssp-yolo11s-640-v1 | no disponible | no aplica | mAP@50 0.96051 | AGPL-3.0 | Hugging Face (berkimren) |
| Alternativas YOLO11S/MS/ML/X | no disponible | no aplica | no disponible | AGPL-3.0 (Ultralytics) | Ultralytics |
| Otras arquitecturas de detección vírica en TEM | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- **Licencia AGPL-3.0**: los pesos se produjeron con Ultralytics YOLO; el uso comercial puede requerir una licencia Enterprise de Ultralytics.
- **Licencia del dataset**: los datos de entrenamiento son CC BY 4.0; si se usa el modelo conviene citar a los autores (Rukundo, 2026, Zenodo DOI 10.5281/zenodo.23402752).
- **Tamaño de entrenamiento reducido**: 145 parches y 327 cajas; el rendimiento en dominios o microscopios distintos al de origen puede degradarse.
- **Clase única**: solo detecta adenovirus, no otras clases del TEM Virus Dataset.
- **Falsos positivos y alucinaciones de detección**: como cualquier detector entrenado sobre muestras pequeñas, puede generar detecciones espurias en fondos complejos; se recomienda validación específica en el dominio de aplicación.
- **Sesgos por sesgo de anotación**: el dataset de origen (SSP tool + TEM Virus Dataset) puede contener sesgos propios de la fuente y no documentados.
- **No verificado**: las métricas del model-index figuran con `verified: false`.
- **Idiomas y multimodalidad**: no aplicable (modelo de imagen, sin capacidades de texto).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/berkimren/tem-adenovirus-ssp-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/tem-adenovirus-ssp-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.23402752
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/adenovirus-tem-yolo11s
- Framework Ultralytics YOLO: https://github.com/ultralytics/ultralytics
