# berkimren/staphylococcus-aureus-sim-cells-yolo26s-seg-640-v1

## Resumen

`staphylococcus-aureus-sim-cells-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, entrenado para detectar y segmentar células de *Staphylococcus aureus* en imágenes de microscopía de fluorescencia SIM (Structured Illumination Microscopy). Lo publica el usuario `berkimren` en Hugging Face y resuelve un problema muy concreto de bioimagen: separar instancias individuales de bacterias en imágenes de alta resolución con una única clase.

El modelo parte de pesos preentrenados en COCO, se entrena a una resolución de entrada de 640 px y utiliza una arquitectura de detección/segmentación en una etapa con predicción de máscaras por instancia. Su relevancia actual reside en el auge de pipelines automatizados de análisis microscópico y en la facilidad de integración con la librería Ultralytics, que permite cargar los pesos desde el Hub con `hf_hub_download` y ejecutar inferencia con pocas líneas de código.

El repositorio tiene un tamaño de 0,0 GB según Hugging Face, sin descargas ni "likes" en el momento de la consulta, y la licencia es AGPL-3.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (detección y segmentación de instancias en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | AGPL-3.0 (los pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`) cargable con Ultralytics |

## Arquitectura y entrenamiento

YOLO26S-SEG es un modelo de segmentación de instancias en una sola etapa que predice cajas delimitadoras y máscaras por objeto a partir de una imagen de entrada redimensionada a 640 px. El entrenamiento parte de pesos preentrenados en COCO y se ejecuta durante hasta 100 épocas en una única GPU, sobre una única clase ("Staphylococcus aureus cell").

El conjunto de datos de entrenamiento es `berkimren/staphylococcus-aureus-sim-cells-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.15169018) y contiene 198 recortes (tiles) de 810x810 px con 7.378 polígonos, extraídos de 22 imágenes de 2430x2430 px de células wild type y tratadas con PC190723. Los valores de 16 bits se escalaron a 8 bits y las máscaras de instancia se convirtieron a polígonos. El split es 72 de entrenamiento / 18 de validación / 108 de test, manteniendo el conjunto de test original. El entrenamiento se realizó en la plataforma EVREN. La model card no detalla si hubo ajuste fino adicional, aumento de datos o estrategias de regularización más allá de la configuración estándar de Ultralytics.

## Capacidades

- Segmentación de instancias de células de *Staphylococcus aureus* en imágenes de fluorescencia SIM, con una única clase.
- Predicción conjunta de cajas delimitadoras (box) y máscaras de segmentación (mask).
- Inferencia sobre imágenes de entrada a 640 px con la API de Ultralytics (`model.predict`).
- Soporte de carga directa desde Hugging Face con `hf_hub_download`.
- No dispone de capacidades de texto, razonamiento, código, tool calling, agentes, visión general ni multilingüismo.

## Casos de uso

- Cuantificación automatizada de biomasa bacteriana: el modelo permite contar y segmentar instancias individuales de *S. aureus* en campos de microscopía SIM, sustituyendo el etiquetado manual y facilitando el cálculo de área y número de células por imagen.
- Análisis de efecto de antibióticos: con imágenes de células tratadas con PC190723 y wild type, el modelo puede emplearse para comparar morfología y densidad celular entre condiciones experimentales.
- Pipelines de cribado de alto rendimiento: al integrarse en scripts de Python con Ultralytics, permite procesar lotes de imágenes de forma automática y exportar máscaras y métricas por instancia.
- Control de calidad en laboratorio: la detección de instancias con alta precisión (99,4% box) lo hace adecuado para verificar la calidad de adquisiciones microscópicas antes de análisis posteriores.
- Segmentación previa a análisis morfológico: las máscaras generadas pueden alimentar herramientas posteriores de medición de área, perímetro y forma celular.
- Reproducción de experimentos científicos: al publicarse el dataset y los pesos, permite reproducir y validar resultados de segmentación en estudios con las mismas condiciones de imagen.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 99,5% | 99,5% |
| mAP@50-95 | 83,5% | 72,5% |
| Precision | 99,4% | 99,2% |
| Recall | 99,1% | 98,9% |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Staphylococcus aureus cell | 99,5% | 99,5% | 99,1% |

En el `model-index` se reportan `box mAP@50 = 0.99487` y `box mAP@50-95 = 0.83491`. No se han publicado resultados de benchmarks frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; por el tamaño del modelo (YOLO26S-SEG) y la resolución de entrada de 640 px, es un modelo ligero que puede ejecutarse en GPU de consumo.
- GPU recomendadas: no especificadas en la información disponible; el entrenamiento se realizó en una única GPU (no se detalla el modelo).
- Cabe en GPU de consumo: sí, por el tamaño "S" de YOLO26-SEG y la entrada de 640 px, aunque no se indica VRAM mínima exacta.
- Opciones de despliegue: Ultralytics (PyTorch), carga directa desde Hugging Face con `hf_hub_download`; no se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. No hay resultados de benchmarks frente a alternativas como Cellpose, StarDist u otros modelos de segmentación de bacterias en la model card ni en los metadatos consultados.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para una clase (*Staphylococcus aureus* cell) y para imágenes de fluorescencia SIM; no debe asumirse su generalización a otras especies, modalidades de microscopía o condiciones de adquisición.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- El dataset de entrenamiento es limitado (198 tiles de 810x810 px, 7.378 polígonos, 22 imágenes fuente); el rendimiento puede degradarse en distribuciones diferentes.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics, según indica la model card.
- Los datos de entrenamiento están bajo CC BY 4.0 y exigen citar a los autores del dataset si se utiliza el modelo.
- El modelo se marca como "research use only" en la model card.
- No se dispone de información sobre sesgos, robustez a variaciones de iluminación, ruido o artefactos de imagen.
- El repositorio tiene 0 descargas y 0 "likes", sin tamaño de pesos especificado (0,0 GB), por lo que la trazabilidad de la versión y la integridad de los artefactos no se pueden verificar a partir de los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/staphylococcus-aureus-sim-cells-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/staphylococcus-aureus-sim-cells-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.15169018
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/staphylococcus-aureus-hucre-bolutleme-yapilan-yolo26s-seg
