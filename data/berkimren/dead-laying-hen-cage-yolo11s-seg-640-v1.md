# berkimren/dead-laying-hen-cage-yolo11s-seg-640-v1

## Resumen

`dead-laying-hen-cage-yolo11s-seg-640-v1` es un modelo de segmentación de instancias basado en YOLO11s-SEG desarrollado por el usuario berkimren mediante la librería Ultralytics. Su objetivo es detectar y segmentar gallinas ponedoras muertas en imágenes de jaulas comerciales, una tarea directamente relacionada con el bienestar animal y la monitorización automatizada de explotaciones avícolas. Pertenece a la categoría de modelos de visión por computador especializados y de un solo dominio.

Se trata de un baseline entrenado desde pesos preentrenados de COCO durante hasta 100 épocas a una resolución de 640 px sobre un conjunto de 126 imágenes con 125 polígonos etiquetados, distribuido en tres particiones (73/25/28) y con una única clase (`dead_hen`). El propio autor advierte en la model card que las métricas son bajas y que el modelo debe considerarse un punto de partida, no un detector listo para producción.

Su relevancia es limitada pero clara: publica de forma abierta un primer intento documentado de segmentación de gallinas muertas en jaulas comerciales, con dataset y DOI asociados (Zenodo, CC BY 4.0), lo que sienta una base reproducible para futuras iteraciones o para comparar arquitecturas de segmentación en este dominio específico.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s-SEG (Ultralytics, segmentación de instancias, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (pesos en `.pt` compatibles con exportación de Ultralytics, pero no documentada en la ficha) |
| Idiomas soportados | no disponible (tarea de visión) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (PyTorch / Ultralytics), descargable como `best.pt` vía `huggingface_hub` |
| Resolución de entrada | 640 px (según `imgsz=640` en el ejemplo de uso) |
| Número de clases | 1 (`dead_hen`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO11s-SEG de Ultralytics, un detector-segmentador de una sola etapa que predice simultáneamente cajas delimitadoras y máscaras de instancia mediante cabezales acoplados a un backbone y un neck de tipo PAN. La variante `s` (small) es la talla compacta de la familia YOLO11, adecuada para inferencia en GPUs de consumo. No se proporciona en la ficha información detallada sobre el número exacto de bloques, la intervención de atención o los parámetros totales.

El entrenamiento parte de pesos preentrenados de COCO, se ejecuta a 640 px durante hasta 100 épocas en una única GPU y utiliza el dataset `berkimren/dead-laying-hen-cage-yoloseg`. Este dataset contiene 126 imágenes con 125 polígonos (61 gallinas muertas distintas en 5 sesiones, con apariciones múltiples en fotogramas consecutivos) y mantiene la partición original por sesión de recogida (73/25/28). No se mencionan técnicas de ajuste adicional como RLHF o DPO (no aplicables a visión), ni datos de aumento, mixup o mosaic concretos. El modelo se entrenó en la plataforma EVREN.

## Capacidades

- Segmentación de instancias de una única clase (`dead_hen`) en imágenes de jaulas comerciales.
- Devuelve cajas delimitadoras y máscaras por instancia mediante la API estándar de Ultralytics (`results[0].show()`).
- Inferencia sobre imágenes individuales o lotes mediante `model.predict(imagen, imgsz=640)`.
- Compatible con exportación a formatos de despliegue de Ultralytics (no documentada en la ficha).
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües.
- No dispone de modo de pensamiento ni capacidades de audio.

## Casos de uso

- Monitorización de mortalidad en naves avícolas: el modelo puede integrarse en cámaras fijas sobre jaulas para señalar automáticamente imágenes con gallinas muertas y priorizar la revisión humana, dado que su salida es una máscara por instancia.
- Investigación en bienestar animal: uso como baseline reproducible para comparar futuras arquitecturas de segmentación sobre el mismo dataset (126 imágenes, 125 polígonos, partición 73/25/28).
- Anotación asistida: preetiquetado preliminar de nuevas imágenes del mismo dominio con revisión manual posterior, aprovechando la máscara de instancia que produce el modelo.
- Auditoría de datasets: ejecución del modelo sobre lotes de imágenes etiquetadas para detectar discrepancias entre predicción y anotación y depurar etiquetas del corpus.
- Docencia y prototipado: ejemplo mínimo de entrenamiento YOLO11-SEG sobre un dominio de un solo objeto y clase, con métricas públicas declaradas por el autor.
- Validación de linaje de datos: vinculación del modelo a un dataset con DOI (Zenodo, CC BY 4.0), útil en trabajos que exigen trazabilidad de datos y licencia de uso.
- No es adecuado como detector de producción sin reentrenamiento, dadas las métricas (ver sección de benchmarks).

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la tabla de validación de la model card (sin verificación externa):

| Métrica | Caja (box) | Máscara (mask) |
|---|---|---|
| mAP@50 | 12.311 % (0.12311) | 11.5 % |
| mAP@50-95 | 8.693 % (0.08693) | 8.1 % |
| Precision | 26.7 % | 26.7 % |
| Recall | 24.0 % | 24.0 % |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| dead_hen | 0.3 % | 0.3 % | 24.0 % |

No se han publicado en la información disponible comparaciones con otros modelos ni resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Como referencia de la familia YOLO11s-SEG a 640 px, una GPU de consumo media suele ser suficiente, pero no se aportan cifras concretas.
- GPU recomendadas: no especificadas. El entrenamiento se realizó en una única GPU (modelo no indicado).
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; por tamaño de la variante `s` de YOLO11 es plausible en GPUs de consumo (RTX con 8-12 GB), pero no es un dato declarado.
- Opciones de despliegue: `ultralytics` (PyTorch/`.pt`), con la posibilidad de exportar a otros formatos soportados por la librería aunque no estén documentados aquí.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 0.0 GB (según metadatos de Hugging Face, probablemente redondeado), coherente con un único `best.pt` de un modelo `s`.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos comparables específicos de segmentación de gallinas muertas en jaulas. Los modelos genéricos de la misma familia y talla (YOLO11s-SEG de Ultralytics) son la referencia natural, pero la ficha no incluye comparativas.

| Modelo | Tarea | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|
| `dead-laying-hen-cage-yolo11s-seg-640-v1` | Segmentación de instancias | 1 (`dead_hen`) | AGPL-3.0 | Hugging Face (autor berkimren) |
| YOLO11s-SEG (Ultralytics, COCO) | Segmentación de instancias | 80 | AGPL-3.0 / Enterprise | Ultralytics |
| Otros detectores/sementadores de ganado | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Métricas muy bajas: mAP@50 de caja 12.311 % y de máscara 11.5 %; AP@50 por clase de 0.3 %, con recall 24.0 % y precision 26.7 %. El autor recomienda explícitamente tratarlo como baseline, no como detector finalizado.
- Dataset pequeño: 126 imágenes, 125 polígonos y 61 gallinas únicas en 5 sesiones, lo que implica sesgo hacia las condiciones de captura de esas sesiones y riesgo de sobreajuste.
- Limitaciones de contexto e idioma no aplicables, pero sí de dominio: no hay evidencia de generalización a otras razas, condiciones de iluminación, jaulas ni aves no muertas.
- Riesgo de alucinación equivalente en visión: falsos positivos por confusión con aves acostadas, sombras u otros objetos, especialmente con precisión por debajo del 27 %.
- Licencia AGPL-3.0 heredada de Ultralytics: el uso comercial requiere una licencia Enterprise de Ultralytics; la licencia de los datos de entrenamiento es CC BY 4.0 y obliga a citar a los autores del dataset (Costa, Siriani y Mollo Neto, 2026, Zenodo DOI 10.5281/zenodo.25166725).
- No se documentan cuantizaciones ni formatos exportados (ONNX, TensorRT, CoreML, GGUF) en la ficha, por lo que el despliegue debe validarse caso a caso.
- Al ser un modelo de un solo autor y sin likes ni descargas (0 en el momento de la captura), carece de validación comunitaria.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/berkimren/dead-laying-hen-cage-yolo11s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/dead-laying-hen-cage-yoloseg
- DOI del dataset en Zenodo: https://doi.org/10.5281/zenodo.25166725
- Página del modelo en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/ticari-kafeslerde-olu-yumurta-tavugu-bolutlem-yolo11s-seg
- Librería Ultralytics: https://github.com/ultralytics/ultralytics
