# berkimren/breast-cancer-nuclei-phase-contrast-yolo11s-seg-640-v1

## Resumen

`breast-cancer-nuclei-phase-contrast-yolo11s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO11S-SEG, desarrollado por el usuario berkimren, para detectar y segmentar núcleos de células de cáncer de mama en imágenes de microscopía de contraste de fase. Se trata de un baseline entrenado desde pesos preentrenados en COCO, a resolución de 640 px y durante un máximo de 100 épocas sobre una única GPU.

El modelo resuelve una tarea concreta: segmentar núcleos en una única clase (`nucleus`) a partir exclusivamente del canal de contraste de fase, sin utilizar el canal de fluorescencia que sí se empleó para proponer las máscaras de entrenamiento. El dataset de origen contiene 108 imágenes de las líneas celulares MDA-MB-231 y HCC38 (96 parches de 160x160 px y 12 frames completos de 1408x1040 px), con 1.206 núcleos anotados.

Es relevante como referencia reproducible de un pipeline completo de bioimage analysis: normalización de imágenes de 16 bits a PNG de 8 bits, conversión de máscaras de instancia a polígonos, partición por campo de visión (24/24/60) y evaluación con métricas estándar de Ultralytics. El propio autor advierte de que las puntuaciones son bajas y que debe considerarse un punto de partida, no un detector terminado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics, CNN con cabeza de segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`, librería Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11S-SEG de Ultralytics, una red convolucional de detección y segmentación de instancias en una sola etapa, con una variante de tamaño "small". Se entrenó desde pesos preentrenados en COCO, a resolución de entrada de 640 px y hasta 100 épocas, sobre una sola GPU. El entrenamiento se realizó en la plataforma EVREN.

Los datos provienen del dataset `berkimren/breast-cancer-nuclei-phase-contrast-yoloseg` (CC BY 4.0), derivado del dataset de Zenodo con DOI 10.5281/zenodo.25129361. Las máscaras fueron propuestas automáticamente con Cellpose-SAM sobre el canal de fluorescencia y revisadas manualmente en micro-SAM; la entrada del modelo es únicamente el canal de contraste de fase. Las imágenes de 16 bits se normalizaron a PNG de 8 bits mediante percentiles 1-99,8 y las máscaras de instancia se convirtieron a polígonos. La partición se hizo por campo de visión (24/24/60) e incluye 32 parches vacíos. No se incluyeron las etiquetas automáticas sin revisar del dataset de origen.

## Capacidades

- Segmentación de instancias de núcleos en imágenes de microscopía de contraste de fase, en una única clase (`nucleus`).
- Detección de cajas delimitadoras asociadas a cada instancia segmentada (salida estándar de YOLO11-SEG).
- Inferencia sobre imágenes individuales o lotes mediante la API de Ultralytics (`model.predict`).
- Funcionamiento con entrada a 640 px, compatible con parches pequeños y frames completos reescalados.
- No dispone de capacidades de texto, tool calling, agentes, razonamiento multi-paso ni procesamiento multilingüe.
- No incluye modo de razonamiento ni capacidades de visión generalista más allá de la segmentación entrenada.

## Casos de uso

- Análisis de experimentos de time-lapse en contraste de fase: el modelo puede aplicarse frame a frame sobre secuencias de células MDA-MB-231 o HCC38 para obtener máscaras de núcleo y estudiar movilidad o proliferación, aunque su precisión actual exige revisión manual.
- Conteo aproximado de núcleos en cultivos: usando las cajas y máscaras predichas se puede estimar el número de núcleos por campo como paso preliminar en cribados, con umbral de confianza ajustado.
- Etiquetado asistido (pre-anotación): las predicciones pueden cargarse en herramientas como micro-SAM o CVAT para que un anotador corrija y acelere la generación de nuevas máscaras revisadas.
- Línea base para comparativas internas: sirve como referencia reproducible (mAP@50 de 17,1 %) frente a la que medir modelos entrenados con más datos o con arquitecturas específicas de microscopía.
- Integración en pipelines de bioimage analysis con Python: al cargarse con `ultralytics.YOLO`, puede encadenarse con librerías como scikit-image o napari para medir áreas, circularidad o intensidades por núcleo.
- Validación de calidad de imagen en un servicio de adquisición: aplicar el modelo a imágenes nuevas para detectar campos sin núcleos (falsos negativos evidentes) o con densidad anómala antes de pasar a análisis más costoso.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados externamente):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 17,1 % (0,17128) | 14,5 % |
| mAP@50-95 | 6,3 % (0,06337) | 3,8 % |
| Precision | 29,3 % | 23,5 % |
| Recall | 23,4 % | 21,9 % |

Por clase (`nucleus`): AP@50 de 17,1 %, precision de 29,4 % y recall de 22,9 %.

Dataset de evaluación: `berkimren/breast-cancer-nuclei-phase-contrast-yoloseg` (segmentación de núcleos en microscopía de contraste de fase, 1 clase).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño "small" de YOLO11-SEG a 640 px, es esperable que quepa en GPUs de consumo, aunque el dato no está publicado.
- GPU recomendadas: no disponibles en la información proporcionada. El entrenamiento se realizó en una única GPU (modelo no especificado) durante hasta 100 épocas.
- Cabe en GPU de consumo: previsiblemente sí (YOLO11S-SEG a 640 px), pero sin cifra confirmada por el autor.
- Opciones de despliegue: Ultralytics (Python), exportación a formatos soportados por Ultralytics (ONNX, TensorRT, OpenVINO) aunque no se documenta explícitamente; `llama.cpp`, vLLM, Ollama y TGI no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Notas |
|---|---|---|---|---|
| breast-cancer-nuclei-phase-contrast-yolo11s-seg-640-v1 | YOLO11S-SEG, segmentación de instancias | 640 px, contraste de fase | AGPL-3.0 | Baseline con mAP@50 de 17,1 % (box) y 14,5 % (mask) |
| Cellpose-SAM | Segmentación de células/núcleos de propósito general | Variable | No disponible en la información | Usado por el autor para proponer máscaras de entrenamiento sobre fluorescencia |
| micro-SAM | Segmentación interactiva | Variable | No disponible en la información | Usado por el autor para revisión manual de máscaras |
| YOLO11S-SEG preentrenado en COCO | Detección/segmentación generalista | 640 px | AGPL-3.0 | Punto de partida del entrenamiento; no segmenta núcleos sin ajuste |

Las alternativas citadas se mencionan por su papel en el pipeline del autor; no se dispone de cifras comparativas oficiales entre ellas y este modelo en el mismo dataset.

## Limitaciones y advertencias

- Rendimiento bajo: el autor califica explícitamente los resultados como bajos y recomienda tratar el modelo como baseline y no como detector terminado.
- Riesgo de falsos negativos y positivos elevado (recall de 23,4 % y precision de 29,3 % en cajas), lo que impide su uso directo en aplicaciones clínicas.
- Dominio muy restringido: entrenado solo con MDA-MB-231 y HCC38 en contraste de fase; probable degradación con otras líneas celulares, otros microscopios o modalidades (fluorescencia, brightfield).
- Entrada exclusivamente de contraste de fase: no aprovecha el canal de fluorescencia usado para generar las anotaciones.
- Dataset pequeño (108 imágenes, 1.206 núcleos), con 32 parches vacíos incluidos en la partición.
- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de predicciones espurias sobre parches sin núcleos.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO; el uso comercial requiere licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- No usar en decisiones clínicas sin validación externa y revisión experta.
- Repositorio sin descargas ni "likes" en el momento de la consulta; sin comunidad que haya validado los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/breast-cancer-nuclei-phase-contrast-yolo11s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/breast-cancer-nuclei-phase-contrast-yoloseg
- Dataset original en Zenodo (DOI): https://doi.org/10.5281/zenodo.25129361
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/faz-kontrast-mikroskobunda-meme-kanseri-hucre-yolo11s-seg
- Ultralytics (librería): https://github.com/ultralytics/ultralytics
