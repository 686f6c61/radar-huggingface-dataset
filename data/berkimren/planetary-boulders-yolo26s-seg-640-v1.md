# berkimren/planetary-boulders-yolo26s-seg-640-v1

## Resumen

planetary-boulders-yolo26s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren, para detectar y segmentar bloques rocosos (boulders) en imágenes aéreas de la Tierra, la Luna y Marte. Se trata de un modelo de visión por computador entrenado desde pesos preentrenados en COCO, con un tamaño de entrada de 640 px y una única clase, "boulder".

El modelo se entrenó sobre el conjunto de datos berkimren/planetary-boulders-yoloseg (BOULDERING), compuesto por 4.976 imágenes aéreas y 174.081 polígonos etiquetados manualmente en QGIS. La tarea resulta de interés para geología planetaria y teledetección, donde la cuantificación automática de bloques informa sobre procesos de meteorización, transporte de sedimentos y riesgos para el aterrizaje de naves.

Se publica como baseline funcional, con métricas modestas especialmente en máscara (mAP@50 de 32,1 %), lo que lo sitúa como punto de partida reproducible para desarrollos posteriores en ciencia planetaria. Al estar producido con Ultralytics YOLO, hereda la licencia AGPL-3.0, con implicaciones directas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics, segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | AGPL-3.0 |
| Formato de pesos | pesos Ultralytics (best.pt, formato PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una variante de detección y segmentación de instancias en una sola etapa que produce, por cada objeto detectado, una máscara poligonal. Se inicia desde pesos preentrenados en COCO y se ajusta con una resolución de entrada de 640 px durante un máximo de 100 épocas en una única GPU. No se especifica información adicional sobre funciones de pérdida, aumentos de datos, optimizador o técnicas de refinamiento como RLHF/DPO (no aplicables a este tipo de modelo).

El conjunto de entrenamiento, BOULDERING, contiene 4.976 imágenes aéreas con 174.081 polígonos etiquetados de forma manual; 10 imágenes no contienen bloques etiquetados. Se mantuvo la partición original del origen (3.957 / 739 / 280 imágenes para entrenamiento, validación y prueba). El autor advierte que los recortes (tiles) de un mismo emplazamiento aparecen en varias particiones, lo que puede inflar el rendimiento frente a nuevos emplazamientos, y que la mayoría de los bloques son muy pequeños, por lo que recomienda entrenar a alta resolución. El entrenamiento se realizó en la plataforma EVREN.

## Capacidades

- Segmentación de instancias de una única clase (boulder) en imágenes aéreas y de teledetección.
- Detección de bloques rocosos de tamaño muy pequeño en imágenes de 640 px.
- Funciona sobre imágenes de superficie terrestre, lunar y marciana, ya que las tres procedencias están incluidas en el conjunto de entrenamiento.
- Predicción lista para uso con la API de Ultralytics YOLO (`model.predict`).
- No dispone de capacidades de texto, tool calling, agentes ni razonamiento multi-paso, al ser un modelo puramente visual.
- No se declaran capacidades especiales adicionales como visión multimodal, audio o modo de razonamiento.

## Casos de uso

- **Cartografiado geológico planetario**: cuantificar automáticamente la densidad y distribución de bloques en ortoimágenes de la Luna o Marte para estimar tasas de meteorización o transporte, aprovechando que el modelo se entrenó específicamente sobre esas tres superficies.
- **Evaluación de riesgos de aterrizaje**: identificar concentraciones de bloques de pequeño tamaño en zonas candidatas de aterrizaje para naves planetarias, mediante detección y segmentación sobre imágenes aéreas de alta resolución (se recomienda aumento de resolución según el autor).
- **Procesamiento automatizado de teselas**: sustituir o complementar el etiquetado manual en QGIS en conjuntos masivos; el modelo puede procesar lotes de recortes con la API de Ultralytics y exportar las máscaras para análisis posteriores.
- **Monitorización de entornos terrestres**: detección de bloques en imágenes aéreas de zonas áridas o periglaciares de la Tierra para estudios de dinámica sedimentaria.
- **Benchmark interno de modelos de segmentación**: emplear este baseline reproducible (100 épocas a 640 px, pesos COCO) como referencia en estudios que comparen variantes de segmentación en ciencia planetaria.
- **Enriquecimiento de catálogos científicos**: generar anotaciones automáticas de baja confianza para revisión humana en bases de datos de formaciones rocosas, combinando el modelo con herramientas de visualización como `results[0].show()`.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index, `verified: false`). El benchmark corresponde a la tarea `image-segmentation` sobre el conjunto "Boulder segmentation on Earth, the Moon and Mars (BOULDERING, 1 class)" (`berkimren/planetary-boulders-yoloseg`):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 63,63 % | 32,1 % |
| mAP@50-95 | 25,1 % | 9,7 % |
| Precision | 65,6 % | 39,9 % |
| Recall | 59,8 % | 37,4 % |

Desglose por clase proporcionado por el autor:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| boulder | 63,5 % | 65,7 % | 59,6 % |

No se han publicado en la información disponible resultados comparativos adicionales ni datos de otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la familia YOLO S-Seg con entrada de 640 px y un lote pequeño suele ejecutarse en GPUs con 4-8 GB de VRAM, pero el autor no proporciona cifras.
- GPU recomendadas para entrenamiento: el autor indica que el entrenamiento se realizó en una única GPU durante hasta 100 épocas (el modelo exacto no se especifica).
- Cabe en GPUs de consumo (RTX 4090, RTX 3060 o similares) en inferencia con cuantizaciones no documentadas; no disponible la lista oficial de cuantizaciones.
- Opciones de despliegue: librería `ultralytics` (cargando `best.pt` vía `huggingface_hub`), y formatos exportables estándar de Ultralytics (no detallados en la información).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Clase(s) | mAP@50 (caja) | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| planetary-boulders-yolo26s-seg-640-v1 | Segmentación de instancias | boulder | 63,63 % | 640 px | AGPL-3.0 | Hugging Face |
| YOLO26S-SEG COCO-pretrained | Segmentación de instancias | 80 clases (COCO) | no disponible en la información | no disponible | AGPL-3.0 | Ultralytics |
| Detectron2 (formato de datos del dataset BOULDERING) | Detección/segmentación | boulder | no disponible en la información | no disponible | no disponible | Detectron2 |

No se dispone de información sobre otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento de máscara bajo (mAP@50 de 32,1 %, mAP@50-95 de 9,7 %), adecuado solo como baseline.
- Fuga entre particiones: los tiles de un mismo emplazamiento aparecen en train, val y test, por lo que las métricas pueden ser optimistas para nuevos emplazamientos.
- Los bloques son mayoritariamente muy pequeños; entrenar o inferir a 640 px puede perder precisión; se recomienda alta resolución.
- Una única clase ("boulder"), sin distinción de tipo, tamaño o contexto geológico.
- Licencia AGPL-3.0 impuesta por Ultralytics: el uso comercial requiere licencia Enterprise de Ultralytics.
- El conjunto de datos original es CC BY 4.0; si se usa el modelo, debe citarse a Prieur, N., Amaro, B., Gonzalez, E., & Lapotre, M. (2024), DOI 10.5281/zenodo.14250874.
- No se admiten ventanas de contexto en el sentido de un LLM; la resolución de entrada es fija a 640 px durante el entrenamiento.
- No se han publicado resultados en nuevas ubicaciones ni validaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/planetary-boulders-yolo26s-seg-640-v1
- Dataset BOULDERING: https://huggingface.co/datasets/berkimren/planetary-boulders-yoloseg
- DOI del dataset original: https://doi.org/10.5281/zenodo.14250874
- Plataforma EVREN (registro del modelo): https://evren.ssyz.org.tr/models/u9f8927a84422/dunya-ay-ve-mars-yuzeyinde-kaya-bolutleme-bou-yolo26s-seg
