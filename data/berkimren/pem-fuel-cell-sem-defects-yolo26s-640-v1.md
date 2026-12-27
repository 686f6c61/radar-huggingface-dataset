# berkimren/pem-fuel-cell-sem-defects-yolo26s-640-v1

## Resumen

`pem-fuel-cell-sem-defects-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, afinado para localizar defectos en imagenes de microscopia electronica de barrido (SEM) de materiales de pilas de combustible de membrana de intercambio protonico (PEM). Lo publica el usuario de Hugging Face `berkimren` como línea base reproducible: parte de pesos preentrenados en COCO, se entrena a 640 px durante hasta 100 epocas en una única GPU y declara resultados en el conjunto de validación del dataset `PEMDefect-1107`.

Es relevante porque aplica un detector de una sola etapa, ligero y bien soportado por la librería `ultralytics`, a una tarea de inspección industrial en ciencia de materiales: la detección temprana de defectos en electrodos, membranas o capas difusoras de celdas PEM. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta, lo que indica un modelo recién publicado y sin validación externa todavía.

No se trata de un modelo de lenguaje: no procesa texto ni tiene ventana de contexto, idiomas ni capacidades de razonamiento. Su única tarea es la detección de cajas delimitadoras de una sola clase (`defect`) sobre imagenes en escala de grises de 640x640 px.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa Ultralytics YOLO26S (variante small de la familia YOLO26) |
| Parametros totales | no disponible (la model card no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje); resolucion de entrada de 640 px |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en `.pt` de Ultralytics; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 para los pesos; uso comercial requiere licencia Enterprise de Ultralytics. Dataset de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (peso `best.pt`, cargable con `ultralytics.YOLO`) |

## Arquitectura y entrenamiento

El modelo es un YOLO26S de Ultralytics, un detector denso de una sola etapa que predice cajas y clases directamente sobre una rejilla de características multiescala. Se inicializa desde pesos preentrenados en COCO y se ajusta fino sobre el dataset `berkimren/pem-fuel-cell-sem-defects-yolo` con entrada de 640 px, hasta 100 epocas y en una sola GPU. La model card indica que el entrenamiento se realizó en la plataforma EVREN, pero no detalla hiperparámetros como tasa de aprendizaje, tamaño de lote, aumentos de datos o estrategia de validación durante el ajuste.

El dataset de entrenamiento, PEMDefect-1107, contiene 1.107 imagenes en escala de grises de 640x640 px y 2.680 cajas etiquetadas, derivadas de 206 micrografías. La partición original se respeta (1.045 / 31 / 31 para entrenamiento, validación y test) y ninguna micrografía aparece en dos particiones, lo que evita fuga de datos entre conjuntos. De las 1.045 imagenes de entrenamiento, 1.008 son versiones aumentadas generadas por el autor del dataset; las de validación y test no están aumentadas. La clase única es `defect`. No se documenta uso de técnicas de RLHF, destilación ni decodificación especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Detección de cajas delimitadoras de una clase (`defect`) sobre micrografías SEM en escala de grises de 640x640 px.
- Inferencia de una sola pasada con API de Ultralytics (`model.predict("image.jpg", imgsz=640)`).
- Salida estándar de Ultralytics con coordenadas de caja, puntuación de confianza y clase, apta para postprocesado e integración en pipelines.
- Carga directa desde Hugging Face mediante `hf_hub_download` y `ultralytics.YOLO`.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, visión generalista ni audio.
- No es multilingüe ni procesa texto: la etiqueta de clase es fija (`defect`) y está definida en el dataset.

## Casos de uso

- Inspección de calidad en línea de electrodos y membranas PEM: el detector se aplica sobre micrografías SEM capturadas en laboratorio o planta para marcar automáticamente regiones con defectos, sustituyendo la revisión manual de 206 micrografías de origen.
- Triaje de imágenes de microscopía: como filtro previo a la revisión experta, el modelo prioriza las micrografías con mayor confianza de defecto y reduce el tiempo del especialista sobre regiones sin hallazgos.
- Validación de nuevos materiales y fabricantes: comparar tasas de defectos detectadas entre lotes o condiciones de fabricación usando las cajas y puntuaciones de confianza como métrica cuantitativa.
- Control de procesos de fabricación de MEA (membrane electrode assembly): detectar defectos superficiales en capas catalíticas, difusoras o membranas antes del ensamblaje de la celda.
- Monitorización de degradación en estudios de envejecimiento: aplicar el modelo a series temporales de micrografías para cuantificar la evolución de la densidad y morfología de defectos.
- Análisis de datos en notebooks de investigación: cargar el modelo con Ultralytics y ejecutar `predict` sobre carpetas de micrografías para obtener estadísticas agregadas de detecciones.
- Prototipado de sistemas de inspección: servir el `.pt` con la API de Ultralytics o exportarlo a formatos de inferencia para integrarlo en un servicio de control de calidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de validación de `PEMDefect-1107` (una clase, `defect`), no verificados de forma independiente:

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,76468 (76,5 %) |
| box mAP@50-95 | 0,47801 (47,8 %) |
| Precision (global) | 80,2 % |
| Recall (global) | 65,6 % |
| AP@50 clase `defect` | 73,0 % |
| Precision clase `defect` | 81,8 % |
| Recall clase `defect` | 63,2 % |

Estos valores son los publicados en la model card y en el `model-index` del repositorio. No se han publicado resultados comparativos con otros detectores en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card; por el tamaño de entrada (640 px) y la variante S de YOLO26, es un modelo apto para GPU de consumo, aunque el autor no publica cifras.
- GPU recomendadas: el entrenamiento se realizó en una sola GPU sin especificar el modelo; la inferencia puede ejecutarse en GPU NVIDIA de gama media o alta (por ejemplo, RTX 3060 en adelante) o en CPU, sin datos de latencia publicados.
- Cabe en GPU de consumo: probable por el tamaño de la variante S y la resolución de 640 px, aunque no hay cifras confirmadas por el autor.
- Opciones de despliegue: librería `ultralytics` con `.pt`; exportación a otros formatos soportados por Ultralytics (no documentada en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Clases | Entrada | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pem-fuel-cell-sem-defects-yolo26s-640-v1 | Detección de defectos en SEM de PEM | 1 (`defect`) | 640x640 px | 0,76468 | AGPL-3.0 (Enterprise para uso comercial) | Hugging Face |
| Otros detectores YOLO (variantes S de YOLOv8/YOLO11) | Detección de objetos general o ajustada | no disponible | no disponible | no disponible | AGPL-3.0 / Enterprise | Ultralytics |
| Modelos de segmentación o clasificación específicos de defectos SEM | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de modelos comparables entrenados sobre el mismo dataset ni de cifras de referencia publicadas en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de validación y test tiene solo 31 imagenes cada uno, por lo que las métricas pueden fluctuar de forma notable; los resultados no deben tratarse como estimaciones estables de generalización.
- El modelo está entrenado con una única clase (`defect`); no distingue tipos, tamaños ni gravedad de defecto.
- Dominio muy restringido: micrografías SEM en escala de grises de 640x640 px de materiales PEM. El rendimiento fuera de esa distribución (otra resolución, otro microscopio, otro material) no está caracterizado.
- El recall es moderado (65,6 % global, 63,2 % en la clase `defect`), lo que implica una proporción relevante de defectos no detectados; conviene combinarlo con revisión humana para decisiones críticas.
- Licencia AGPL-3.0 en los pesos por uso de Ultralytics YOLO: el uso comercial requiere licencia Enterprise de Ultralytics. El dataset de entrenamiento es CC BY 4.0 y exige atribución a los autores (Ray et al., 2025, Zenodo DOI 10.5281/zenodo.18075743).
- No se publican parámetros totales, requisitos de hardware ni latencias; cualquier plan de despliegue debe medirlos empíricamente.
- El repositorio no tiene descargas ni likes ni validación independiente en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/pem-fuel-cell-sem-defects-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/pem-fuel-cell-sem-defects-yolo
- DOI del dataset PEMDefect-1107: https://doi.org/10.5281/zenodo.18075743
- Página de entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/yakit-hucresi-malzemelerinde-kusur-tespiti-se-yolo26s
- Repositorio Ultralytics (librería de inferencia): no se incluye enlace en la model card; usar `pip install ultralytics`
