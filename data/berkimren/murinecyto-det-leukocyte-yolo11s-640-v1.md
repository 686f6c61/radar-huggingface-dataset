# berkimren/murinecyto-det-leukocyte-yolo11s-640-v1

## Resumen
`murinecyto-det-leukocyte-yolo11s-640-v1` es un modelo de detección de objetos basado en Ultralytics YOLO11S, desarrollado por el usuario `berkimren`, para la detección de leucocitos en citología de lavado broncoalveolar (BAL) murino. Se trata de un modelo de visión artificial especializado en microscopía con 5 clases: macrófago/monocito, neutrófilo, eosinófilo, linfocito y célula desconocida/Debris (auxiliar).

El modelo se entrenó partiendo de pesos preentrenados en COCO a una resolución de 640 px, con dataloaders de hasta 100 epochs en una única GPU sobre el dataset MurineCyto-Det (333 tiles de 1024×1024 px con 14.544 cajas anotadas). Su relevancia radica en que proporciona un baseline reproducible para cuantificación automatizada de leucocitos en modelos murinos de inflamación pulmonar, un tipo de análisis que habitualmente se realiza de forma manual y que resulta clave en estudios de fibrosis, asma o infecciones respiratorias.

La arquitectura es YOLO11S (variante "small" de YOLO11 de Ultralytics), con licencia AGPL-3.0 en los pesos, lo que condiciona fuertemente su uso en productos comerciales sin licencia Enterprise de Ultralytics.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics YOLO11, CNN single-stage object detector) |
| Parámetros totales | No disponible en la información proporcionada |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica, es un modelo de visión) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponible (no aplica, tarea de visión) |
| Licencia | AGPL-3.0 (pesos); uso comercial requiere licencia Enterprise de Ultralytics |
| Formato de pesos | `best.pt` (formato PyTorch nativo de Ultralytics) |

## Arquitectura y entrenamiento
YOLO11S es un detector de objetos single-stage de la familia YOLO11 de Ultralytics, caracterizado por su backbone basado en bloques con conexiones residuales y atención parcial, un cuello PAN-FPN y una cabeza de detección anclada/des-anclada según configuración. El modelo se entrenó desde pesos COCO-pretrained con `imgsz=640` y hasta 100 epochs sobre una sola GPU. No se han documentado detalles adicionales de hiperparámetros, augmentations o composición del dataset en la información proporcionada.

El dataset de entrenamiento es MurineCyto-Det (v2.0, DOI 10.5281/zenodo.23734073), que contiene 333 tiles de 1024×1024 px a 0,23 µm/px con 14.544 cajas. Se respetó un split mouse-holdout (242/47/44) de modo que todos los tiles de un mismo ratón permanecen en el mismo subset, evitando fuga de información. Las clases anotadas son Macrophage_Monocyte, Neutrophil, Eosinophil, Lymphocyte (con solo 51 cajas) y Unknown_cell_Debris (clase auxiliar). El entrenamiento se realizó en la plataforma EVREN (`evren.ssyz.org.tr`).

## Capacidades
- Detección de objetos en imágenes de microscopía de citología murina.
- Clasificación y localización simultánea de 5 clases: Macrophage_Monocyte, Neutrophil, Eosinophil, Lymphocyte, Unknown_cell_Debris.
- Generación de bounding boxes con puntuación de confianza y etiqueta de clase.
- Inferencia sobre imágenes de entrada a 640 px mediante la API de Ultralytics (`YOLO(...).predict(...)`).
- Soporte de visualización directa de resultados (`results[0].show()`).
- Integrable en pipelines con la librería `ultralytics`, lo que permite exportación a otros formatos si el usuario lo requiere (no documentado para este modelo).
- No dispone de tool calling, razonamiento multi-paso, capacidades de lenguaje natural ni multimodalidad más allá de visión.

## Casos de uso
- Cuantificación automatizada de leucocitos en BAL murino: el modelo detecta y cuenta automáticamente macrófagos, neutrófilos, eosinófilos y linfocitos en tiles de citología, sustituyendo el conteo manual en estudios de inflamación pulmonar.
- Estudios preclínicos de asma alérgica en ratón: la clase Eosinophil (AP@50 93,1%) permite cuantificar reclutamiento eosinofílico en modelos OVA o HDM, un biomarcador clásico de inflamación tipo 2.
- Modelos de infección respiratoria bacteriana: la clase Neutrophil (AP@50 95,1%, recall 96,1%) permite medir infiltración neutrofílica en BAL tras instilación de patógenos.
- Fenotipado de macrófagos alveolares: la clase Macrophage_Monocyte (AP@50 98,8%, recall 98,4%) permite conteos robustos, útil en estudios de depleción con clodronato o activación M1/M2.
- Filtrado de debris y células no identificadas: la clase Unknown_cell_Debris permite excluir artefactos del recuento, aunque con precisión limitada (55,6%).
- Screening de imágenes de alta resolución: procesar tiles de 1024×1024 px procedentes de escáneres de portaobjetos y agregar detecciones por tile en un análisis por ratón.
- Prototipado de pipelines de investigación: el modelo sirve como baseline reproducible (mAP@50 86,5%) sobre el que entrenar variantes o comparar con detectores alternativos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Métrica (box) | Valor |
|---|---|
| mAP@50 | 86,471% (86,5%) |
| mAP@50-95 | 70,569% (70,6%) |
| Precision | 88,2% |
| Recall | 80,5% |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Macrophage_Monocyte | 98,8% | 91,1% | 98,4% |
| Neutrophil | 95,1% | 86,3% | 96,1% |
| Eosinophil | 93,1% | 87,8% | 90,0% |
| Lymphocyte | 70,0% | 68,7% | 49,1% |
| Unknown_cell_Debris | 68,6% | 55,6% | 81,0% |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Por el tamaño reducido de YOLO11S, se espera que quepa ampliamente en GPUs consumer, pero no se han publicado medidas concretas.
- GPU recomendadas: no disponible. YOLO11S con entrada 640×640 es típicamente ejecutable en GPUs de gama media/alta y en CPU con latencias mayores, pero el autor no proporciona datos.
- Cabe en GPU consumer: previsiblemente sí (YOLO11S es una variante "small"), aunque no se documenta en la información disponible.
- Opciones de despliegue: librería `ultralytics` (Python) mediante `YOLO(...).predict()`; exportación a otros formatos (ONNX, TensorRT, etc.) no documentada para este modelo concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| murinecyto-det-leukocyte-yolo11s-640-v1 | YOLO11S | Detección de leucocitos en BAL murino (5 clases) | 86,47% | AGPL-3.0 | Hugging Face, 0 descargas |
| Otros detectores YOLO11 (n/s/m/l/x) | YOLO11 variantes | Detección general / detección de células | no disponible | AGPL-3.0 | Ultralytics |
| Detectores generales COCO (YOLOv8, Faster R-CNN) | CNN | Detección general | no disponible | AGPL-3.0 / Apache-2.0 | Ultralytics, torchvision |

No disponible información sobre otros modelos específicos comparables en citología murina de lavado broncoalveolar en la información proporcionada.

## Limitaciones y advertencias
- Licencia AGPL-3.0 en los pesos: cualquier uso comercial del modelo requiere una licencia Enterprise de Ultralytics; es una restricción significativa para productos cerrados.
- Uso previsto exclusivamente de investigación / no diagnóstico: no se ha validado para diagnóstico clínico ni para uso en humanos; el dominio es citología murina.
- Clase Lymphocyte con muy pocas muestras (51 cajas) y recall bajo (49,1%): probablemente infradetecta linfocitos en producción.
- Clase Unknown_cell_Debris con precisión baja (55,6%): los artefactos pueden contaminar recuentos si no se filtra con umbral alto.
- Posible sesgo por la procedencia del dataset (tinción, microscopio, protocolo de BAL específicos); la generalización a otras tinciones o instrumentos no está validada.
- Riesgo de alucinación de detecciones (falsos positivos) en imágenes fuera de dominio, dado que el modelo no está entrenado para rechazar entradas no relacionadas.
- No hay benchmarks verificados por terceros; los valores reportados los declara el propio autor y están marcados como `verified: false` en el model-index.
- La métrica mAP@50-95 (70,6%) sugiere localización imprecisa en clases difíciles; conviene validar con datos propios antes de uso en producción.
- Sin información sobre cuantización, no se han publicado pesos alternativos (ONNX, TensorRT, GGUF) que faciliten despliegues ligeros.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/berkimren/murinecyto-det-leukocyte-yolo11s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/murinecyto-det-leukocyte-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.23734073
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/fare-bronkoalveoler-lavaj-sitolojisinde-lokos-yolo11s
- Ultralytics (librería y licencia): https://github.com/ultralytics/ultralytics
