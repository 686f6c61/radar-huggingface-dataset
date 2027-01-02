# berkimren/himalayan-landslide-hlad-yolo11s-640-v1

## Resumen

`berkimren/himalayan-landslide-hlad-yolo11s-640-v1` es un detector de objetos basado en Ultralytics YOLO11S (variante small), entrenado a 640 px durante hasta 100 epocas sobre una unica GPU para detectar deslizamientos de tierra en imagenes de teledeteccion del Himalaya (Butan, Nepal y Sikkim). El modelo parte de pesos preentrenados en COCO y se ha ajustado sobre el conjunto HLAD (Himalayan Landslide Annotation Dataset), con una unica clase (`landslide`).

Se trata de un baseline de referencia mas que de un modelo de proposito general: su valor esta en ofrecer un punto de partida reproducible (pesos, dataset y metricas declaradas) para tareas de deteccion de desastres naturales con vision por computador. Con 986 imagenes de 640x640 px y una caja por imagen, el modelo reporta un mAP@50 del 86,0 % y un mAP@50-95 del 57,1 % en validacion, cifras utiles para evaluar rapidamente si la aproximacion YOLO11S es suficiente antes de escalar a modelos mayores o datasets mas amplios.

Su relevancia actual es practica: permite incorporar deteccion de corrimientos de tierra en pipelines de respuesta a emergencias o analisis de imagenes satelitales con requisitos de computo modestos, siempre teniendo en cuenta la licencia AGPL-3.0 derivada de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, detector one-stage basado en CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo es la variante small de YOLO11 de Ultralytics, un detector one-stage que predice cajas delimitadoras y clases en una sola pasada sobre la imagen. Se inicializa desde pesos preentrenados en COCO y se ajusta a 640 px de resolucion de entrada durante hasta 100 epocas en una unica GPU sobre la plataforma EVREN.

Los datos de entrenamiento proceden del dataset `berkimren/himalayan-landslide-hlad-yolo` (licencia CC BY 4.0, DOI 10.5281/zenodo.22811448). El conjunto contiene 986 imagenes de 640x640 px con una caja por imagen. La carpeta original de entrenamiento incluia 3.156 copias aumentadas de 690 imagenes; el autor conservo una sola copia por imagen (2.466 eliminadas), manteniendo el split original (690 / 197 / 99). La copia conservada puede ser a su vez una version aumentada, ya que el archivo original no permite distinguirlas. Las mascaras de pixel mencionadas en la fuente no estan incluidas en el archivo. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Deteccion de objetos de una unica clase: `landslide` (deslizamientos de tierra).
- Localizacion mediante cajas delimitadoras sobre imagenes de teledeteccion a 640 px.
- Inferencia directa con la API de Ultralytics (`YOLO.predict(..., imgsz=640)`).
- Integracion con ecosistemas Ultralytics (entrenamiento, validacion, exportacion a otros formatos si la libreria lo soporta).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues por tratarse de un modelo de vision.
- No dispone de modo de razonamiento, vision multimodal avanzada ni entrada de audio.

## Casos de uso

- Monitorizacion post-evento en imagenes satelitales: aplicar el modelo sobre ortofotos o imagenes de dron de zonas afectadas del Himalaya para localizar rapidamente deslizamientos y priorizar inspeccion de campo.
- Triaje de alertas en sistemas de gestion de desastres: procesar lotes de imagenes recibidas de fuentes publicas o de agencias locales y filtrar las que contienen deslizamientos antes de revision humana.
- Analisis de riesgo en corredores de infraestructura: pasar imagenes de carreteras y corredores de transporte en zonas de montana para identificar corrimientos cercanos a vias.
- Validacion de cambios interanuales: comparar imagenes de la misma region en distintos momentos y usar las detecciones para localizar zonas donde han aparecido nuevos deslizamientos.
- Baseline para investigacion en teledeteccion: punto de partida reproducible para comparar modelos mayores (YOLO11m/l/x) o distintos esquemas de aumento sobre el mismo dataset HLAD.
- Prototipado rapido de aplicaciones de emergencia: el modelo cabe en GPUs de consumo, lo que permite desplegar una primera version en equipos portatiles o en el borde en escenarios con conectividad limitada.
- Integracion en pipelines de analisis geoespacial: usar las cajas predichas como entrada a herramientas SIG para generar capas vectoriales de zonas afectadas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (model-index, verificados: no).

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,86013 |
| box mAP@50-95 | 0,571 |
| Precision | 81,8 % |
| Recall | 81,7 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| landslide | 84,2 % | 80,5 % | 84,0 % |

Dataset de evaluacion: HLAD (1 clase, Butan, Nepal y Sikkim), `berkimren/himalayan-landslide-hlad-yolo`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; por el tamano de la variante YOLO11S y la entrada de 640 px, es esperable un consumo bajo (por debajo de 2 GB en precision FP16), aunque el autor no proporciona cifras.
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizo en 1 GPU en la plataforma EVREN sin detallar el modelo.
- Cabe en GPU de consumo: si, por el tamano reducido de la variante small; no se indica un modelo concreto de consumer GPU.
- Opciones de despliegue: Ultralytics (Python, `YOLO.predict`); exportacion a formatos alternativos (ONNX, TensorRT, etc.) segun las capacidades de Ultralytics, no documentadas en la model card para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento HLAD | Licencia |
|---|---|---|---|---|---|
| himalayan-landslide-hlad-yolo11s-640-v1 | YOLO11S | no disponible | no aplica | mAP@50 86,0 %; mAP@50-95 57,1 % | AGPL-3.0 |
| Otras variantes YOLO11 (n/m/l/x) | YOLO11 | no disponible | no aplica | no disponible | AGPL-3.0 |
| Otros detectores genericos COCO (p. ej. YOLOv8) | YOLO | no disponible | no aplica | no disponible | AGPL-3.0 |

No se dispone de resultados comparativos publicados en la informacion facilitada para otros detectores sobre este mismo dataset.

## Limitaciones y advertencias

- Conjunto de datos muy pequeno (986 imagenes, 1 clase) y limitado a tres regiones del Himalaya (Butan, Nepal y Sikkim); el rendimiento fuera de esa geografia o con otras condiciones de imagen no esta garantizado.
- La model card advierte de que la copia conservada por imagen puede ser una version aumentada, lo que introduce incertidumbre sobre la composicion real del entrenamiento.
- Riesgo de alucinacion y falsos positivos en entornos con texturas similares a deslizamientos (taludes, zonas erosionadas, sombras de montana); la precision declarada es del 81,8 %, por lo que se recomienda revision humana en aplicaciones criticas.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia enterprise de Ultralytics.
- Los datos de entrenamiento estan bajo CC BY 4.0 y exigen atribucion a los autores del dataset (Bhutia & Sharma, 2026, Zenodo, DOI 10.5281/zenodo.22811448).
- No se documentan cuantizaciones, latencias ni requisitos de hardware concretos; la verificacion en produccion requerira pruebas propias.
- No apto para tareas fuera de la deteccion de deslizamientos; no es un modelo multimodal ni de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/himalayan-landslide-hlad-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/himalayan-landslide-hlad-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.22811448
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/himalaya-heyelan-tespiti-bhutan-nepal-ve-sikk-yolo11s
