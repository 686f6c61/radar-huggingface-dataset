# berkimren/honeybee-comb-cells-yolo26s-seg-640-v1

## Resumen

`honeybee-comb-cells-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, entrenado por el usuario berkimren para detectar y segmentar celdas de panal de abeja melífera, distinguiendo entre celdas visibles y celdas ocluidas (dos clases). El modelo parte de pesos preentrenados en COCO y se ha ajustado a resolución de 640 px durante un máximo de 100 épocas sobre una única GPU.

Su relevancia radica en la aplicación robótica y agrícola: la segmentación fiable de celdas visibles y parcialmente ocultas es un paso previo para la cartografía automática de panales mediante robots o drones. El modelo se distribuye en formato de pesos Ultralytics (`best.pt`) y está integrado en el ecosistema Ultralytics, lo que permite cargarlo directamente con la librería `ultralytics` y el `huggingface_hub`.

La ficha se basa exclusivamente en la información publicada en la model card y en el `model-index` del autor; los datos no declarados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), segmentación de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrenamiento 640 px) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` de Ultralytics) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo es un detector-segmentador YOLO26S-SEG de Ultralytics, entrenado desde pesos preentrenados en COCO a una resolución de entrada de 640 px y durante un máximo de 100 épocas en una sola GPU. La tarea es segmentación de instancias con dos clases: celda visible y celda ocluida. No se han publicado detalles sobre número de parámetros, composición exacta del backbone o técnicas de aumento de datos.

El conjunto de datos de entrenamiento, `berkimren/honeybee-comb-cells-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.15042164), contiene 182 imágenes en escala de grises de 1920×1080 px con 10 543 polígonos: 3 703 de celda visible y 6 840 de celda ocluida. Las máscaras originales se generaron con Segment Anything (SAM) y fueron clasificadas por los autores; se conservó la región mayor de cada máscara RLE como polígono y se descartaron las máscaras que no eran celdas. Se eliminaron 78 imágenes sin ninguna etiqueta de celda y se mantuvo la partición original (136/22/24). Las imágenes PNG se convirtieron a JPEG con calidad 95. El entrenamiento se realizó en la plataforma EVREN.

## Capacidades

- Segmentación de instancias de celdas de panal en imágenes, con máscaras por instancia además de cajas delimitadoras.
- Clasificación en dos clases: celda visible y celda ocluida.
- Detección de celdas parcialmente ocultas, con rendimiento declarado inferior en la clase ocluida (AP@50 de 88,2 %) frente a la visible (95,1 %).
- Inferencia sobre imágenes en escala de grises a 1920×1080 px redimensionadas a 640 px.
- Integración con la API de Ultralytics (`YOLO(...).predict(...)`) y descarga vía `huggingface_hub`.
- No dispone de capacidades de texto, tool calling, agentes, visión general, audio ni multilingüismo; es un modelo puramente de visión para una tarea específica.

## Casos de uso

- Cartografía automática de panales en robótica: un robot o dron captura imágenes del panal y el modelo segmenta cada celda (visible u ocluida) para construir un mapa de ocupación y localizar celdas vacías o con cría. La distinción entre visible y ocluida es clave en vistas oblicuas.
- Inspección de salud de la colmena: contar y localizar celdas visibles y ocluidas permite estimar el porcentaje de celdas operculadas o cubiertas y detectar anomalías en la estructura del panal.
- Control de calidad en apicultura industrial: procesar lotes de imágenes de cuadros para medir la regularidad geométrica de las celdas y detectar zonas dañadas o mal construidas.
- Sistemas de visión para manipuladores: las máscaras por instancia permiten a un brazo robótico planificar puntos de agarre o de intervención sobre celdas concretas (por ejemplo, celdas ocluidas a limpiar).
- Monitorización temporal de colmenas: comparar segmentaciones entre capturas para medir cambios en la proporción de celdas visibles y ocluidas a lo largo del tiempo.
- Dataset y línea base para investigación: servir como punto de partida (baseline) para entrenar variantes YOLO26 más grandes o para comparar métodos de segmentación en el dominio apícola.
- Análisis de imágenes en campo con despliegue en edge: al ser un modelo YOLO de tamaño S, puede ejecutarse en dispositivos con GPU modesta en granjas o colmenares.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto `berkimren/honeybee-comb-cells-yoloseg`:

| Metrica | Caja (box) | Mascara (mask) |
|---|---|---|
| mAP@50 | 91,7 % (0,91654) | 91,2 % |
| mAP@50-95 | 77,3 % (0,77297) | 59,2 % |
| Precision | 81,6 % | 81,9 % |
| Recall | 87,4 % | 86,1 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Celda visible | 95,1 % | 84,2 % | 89,4 % |
| Celda ocluida | 88,2 % | 79,0 % | 85,4 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; al tratarse de un YOLO26S-SEG a 640 px, es un modelo de tamaño pequeño, pero el autor no declara cifras de VRAM.
- GPU recomendadas: no disponibles. El entrenamiento se realizó en una única GPU en la plataforma EVREN, sin especificar modelo.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por el tamaño S de la familia YOLO y la resolución de 640 px, es plausible su ejecución en GPU de consumo, pero no hay dato publicado.
- Opciones de despliegue: Ultralytics (`YOLO(...).predict(...)`), descarga mediante `huggingface_hub.hf_hub_download`. No se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni despliegue con vLLM/TGI (no aplica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia de categoría, el propio autor indica que se trata de un baseline YOLO26S-SEG preentrenado en COCO; no hay datos de comparación con otras variantes YOLO (n/s/m/l/x) ni con otros modelos de segmentación aplicados a este dataset.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| honeybee-comb-cells-yolo26s-seg-640-v1 | no disponible | no aplica (640 px) | box mAP@50 91,7 %; mask mAP@50 91,2 % | AGPL-3.0 | Hugging Face |
| Alternativas YOLO26 / otros segmentadores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos y cobertura del dataset: solo 182 imágenes en escala de grises de 1920×1080 px, procedentes de una fuente concreta; el modelo puede generalizar mal a otras condiciones de iluminación, cámaras o razas de abeja.
- Etiquetado incompleto: las celdas no detectadas por SAM permanecen sin etiquetar, lo que introduce ruido en el entrenamiento y puede infravalorar el rendimiento real o provocar falsos negativos.
- Clase ocluida más difícil: el rendimiento es claramente inferior en celdas ocluidas (AP@50 88,2 %, precisión 79,0 %) que en visibles.
- Riesgo de alucinación/falsos positivos: como todo detector, puede predecir celdas inexistentes en texturas de panal dañadas o en imágenes fuera de dominio; no hay estudio de calibración publicado.
- Restricciones de licencia: los pesos están bajo AGPL-3.0 debido al uso de Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores (Janota et al., 2025).
- Resolución fija de entrenamiento (640 px): la inferencia a resoluciones muy distintas puede degradar la precisión; no se documenta comportamiento a otras escalas.
- Sin datos de parámetros, VRAM ni latencia: no es posible dimensionar el despliegue en producción sin medirlo directamente.
- Uso previsto limitado a segmentación de celdas de panal; no es un modelo generalista de visión ni de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/honeybee-comb-cells-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/honeybee-comb-cells-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.15042164
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/bal-arisi-peteginde-goz-bolutleme-robotik-pet-yolo26s-seg
