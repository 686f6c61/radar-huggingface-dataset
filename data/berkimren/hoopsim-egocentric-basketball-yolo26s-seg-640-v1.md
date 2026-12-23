# berkimren/hoopsim-egocentric-basketball-yolo26s-seg-640-v1

## Resumen

`hoopsim-egocentric-basketball-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren, especializado en la detección y segmentación de una única clase: balones de baloncesto en fotogramas egocéntricos capturados con HoloLens 2 en el entorno de simulación HoopSim. El modelo parte de pesos preentrenados en COCO y se ha ajustado durante hasta 100 épocas a resolución de 640 px en una sola GPU.

El modelo resuelve un problema muy concreto: localizar el balón en imágenes de cámara en primera persona para aplicaciones de realidad aumentada y análisis deportivo. Su relevancia radica en que el dataset de entrenamiento incluye 375 fotogramas sin balón visible como negativos difíciles, lo que reduce los falsos positivos en escenarios donde la pelota sale de cuadro o queda ocluida, una situación habitual en visión egocéntrica.

Se distribuye como pesos Ultralytics (`best.pt`) bajo licencia AGPL-3.0, con un tamaño de repositorio de 0.0 GB según los metadatos de Hugging Face. No se dispone de información sobre arquitectura interna detallada, número de parámetros ni longitud de contexto, ya que se trata de un modelo de visión por computador y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (segmentación de instancias, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no aplica) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | Ultralytics `.pt` (`best.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, orientada a segmentación de instancias, con entrada de imagen a 640 px. Se inicializó desde pesos preentrenados en COCO y se ajustó durante un máximo de 100 épocas en una única GPU. No se proporciona información sobre el número de parámetros, la composición exacta de capas ni innovaciones técnicas específicas de la variante SEG de YOLO26 más allá de lo que indica la propia librería Ultralytics.

El conjunto de entrenamiento es el dataset `berkimren/hoopsim-egocentric-basketball-yolo` (CC BY 4.0, DOI 10.5281/zenodo.24395501), compuesto por 1.069 fotogramas de 320x320 px con 747 cajas anotadas y 375 fotogramas sin balón visible conservados como negativos difíciles. Los rostros fueron enmascarados con rectángulos opacos por la fuente original. La partición mantiene el split de origen (858 / 158 / 53) a nivel de fotograma dentro de las mismas sesiones, por lo que pueden aparecer fotogramas similares en varias particiones. El entrenamiento se realizó en la plataforma EVREN.

## Capacidades

- Detección y segmentación de instancias de una única clase: balón de baloncesto.
- Generación de máscaras de segmentación además de cajas delimitadoras (salida box y mask).
- Funcionamiento en imágenes egocéntricas de cámara en primera persona (HoloLens 2).
- Robustez frente a negativos difíciles: el entrenamiento incluye 375 fotogramas sin balón visible.
- Inferencia a resolución de 640 px mediante la API de Ultralytics (`model.predict(..., imgsz=640)`).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No se documentan capacidades de visión más allá de la segmentación de la clase balón.

## Casos de uso

- Realidad aumentada deportiva: el modelo segmenta el balón en fotogramas de HoloLens 2 para superponer elementos gráficos o métricas sobre la pelota en tiempo real, aprovechando su entrenamiento específico en imágenes egocéntricas de ese dispositivo.
- Análisis de entrenamiento con cámara en primera persona: permite registrar la posición del balón en cada fotograma para calcular trayectorias, ángulos de tiro o tiempos de posesión en sesiones de baloncesto grabadas con gafas de realidad mixta.
- Simulación y robótica: en el entorno HoopSim, el modelo puede alimentar agentes simulados que necesitan localizar el balón desde una perspectiva egocéntrica para planificar agarres o lanzamientos.
- Control de aplicaciones interactivas: la detección del balón en el campo de visión puede activar eventos en una aplicación de AR (por ejemplo, iniciar un contador de tiros o mostrar la distancia al aro) cuando el balón entra en cuadro.
- Filtrado de fotogramas relevantes: gracias a los negativos difíciles del entrenamiento, el modelo puede descartar fotogramas sin balón en pipelines de vídeo egocéntrico antes de pasarlos a etapas más costosas de análisis.
- Prototipado rápido con Ultralytics: al distribuirse como `best.pt` y cargarse con `YOLO(hf_hub_download(...))`, se integra en pocas líneas en notebooks y scripts de experimentación para validar detección de balón en nuevos vídeos egocéntricos.
- Evaluación de datasets deportivos: puede usarse como línea base para comparar el rendimiento de otros detectores o segmentadores sobre el mismo dataset HoopSim.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 96.1% | 96.1% |
| mAP@50-95 | 64.2% | 57.1% |
| Precision | 91.7% | 91.7% |
| Recall | 90.2% | 90.2% |

Resultados por clase (dataset Basketball detection in egocentric HoloLens 2 frames, HoopSim, 1 clase):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| basketball | 96.1% | 91.7% | 90.2% |

En el model-index oficial se declaran box mAP@50 = 0.96112 y box mAP@50-95 = 0.64221, ambos marcados como `verified: false`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de la variante S (small) de YOLO26-SEG a 640 px, es previsible que quepa en GPUs de consumo, pero no se aportan cifras.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se realizó en 1 GPU, sin especificar el modelo.
- Cabe en GPU de consumo: no confirmado en la documentación; la variante S de YOLO suele ser ligera, pero no hay datos verificados.
- Opciones de despliegue: librería Ultralytics (`YOLO(...).predict(...)`), con pesos en formato `.pt`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, el modelo pertenece a la familia Ultralytics YOLO (variante SEG de YOLO26 en tamaño S), pero no se dispone de métricas de otras variantes o detectores sobre el mismo dataset HoopSim para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hoopsim-egocentric-basketball-yolo26s-seg-640-v1 | no disponible | no aplica | box mAP@50 96.1%, mAP@50-95 64.2% | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente con fotogramas de HoloLens 2 en el entorno HoopSim; su rendimiento fuera de ese dominio (otras cámaras, iluminación, canchas reales) no está validado.
- Riesgo de alucinación: como detector/segmentador, puede producir falsos positivos en objetos redondos o naranjas que se parezcan a un balón, aunque los negativos difíciles del entrenamiento mitigan este riesgo.
- Limitaciones de contexto o idioma: no aplica por ser un modelo de visión; no obstante, solo detecta una clase (balón) y no otras entidades del juego (aro, jugadores, canasta).
- Fuga entre particiones: la partición del dataset es a nivel de fotograma dentro de las mismas sesiones, por lo que fotogramas similares pueden aparecer en train y test; las métricas podrían estar optimistas respecto a una evaluación en sesiones completamente nuevas.
- Resolución de entrenamiento: las imágenes originales son de 320x320 px y la inferencia se hace a 640 px; el impacto de este reescalado no se documenta.
- Restricciones de licencia: los pesos están bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a sus autores.
- Caveat de producción: los resultados de benchmarks están marcados como no verificados (`verified: false`) y el repositorio tiene 0 descargas y 0 likes, sin evidencia de validación independiente.
- Tamaño del repositorio reportado como 0.0 GB en los metadatos, lo que puede indicar que los pesos no están realmente alojados o que el dato está redondeado; conviene verificarlo antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/hoopsim-egocentric-basketball-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/hoopsim-egocentric-basketball-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24395501
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/birinci-sahis-kamerada-basketbol-topu-tespiti-yolo26s-seg
