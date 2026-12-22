# berkimren/maizemask-uav-maize-weed-yolo26s-seg-640-v1

## Resumen

maizemask-uav-maize-weed-yolo26s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, entrenado por el usuario berkimren para detectar y segmentar maíz y regiones de malas hierbas en imágenes RGB de drones (UAV) de bajo coste. El modelo parte de pesos preentrenados en COCO y se ajusta durante hasta 100 épocas a 640 px sobre el conjunto MaizeMask v1.1, que define cinco clases: cuatro grupos de apariencia de maíz (maize2, maize4, maize6 y maize_u para plantas inciertas u ocluidas) y una clase weed que representa regiones de cobertura de malas hierbas, no plantas individuales.

El modelo es relevante para el sector de agricultura de precisión porque demuestra que un detector-segmentador ligero tipo YOLO puede operar sobre imágenes de drones de bajo coste con una resolución moderada (640 px), lo que facilita el despliegue en plataformas de teledetección agrícola con recursos computacionales limitados. Su licencia AGPL-3.0, derivada del uso de Ultralytics YOLO, condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (detector-segmentador de instancias de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | best.pt (PyTorch, compatible con Ultralytics) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26S-SEG de Ultralytics, un detector-segmentador de instancias de una sola etapa que predice simultáneamente cajas delimitadoras y máscaras de instancia para cada objeto. Se inicializó desde pesos preentrenados en COCO y se entrenó desde cero en la tarea específica durante hasta 100 épocas a una resolución de entrada de 640 px sobre una única GPU en la plataforma EVREN.

Los datos de entrenamiento provienen del conjunto MaizeMask v1.1 (DOI 10.5281/zenodo.23683960), compuesto por 332 mosaicos de 640x640 px procedentes de tres campos agrícolas. Las 12.892 máscaras COCO RLE originales se convirtieron en 13.286 polígonos YOLO (las máscaras multiparte se dividieron y los fragmentos diminutos se descartaron). Se mantuvo la partición espacialmente protegida del conjunto original: 235 imágenes de entrenamiento, 48 de validación y 49 de test. Las clases son maize_u (maíz incierto u ocluido), maize2, maize4 y maize6 (grupos de apariencia, no estadios V) y weed (región de cobertura de malas hierbas, no plantas individuales). No se documenta el uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un modelo de visión.

## Capacidades

- Segmentación de instancias de maíz y regiones de malas hierbas en imágenes RGB aéreas de drones.
- Detección de cajas delimitadoras y máscaras de instancia por objeto en cinco clases (maize2, maize4, maize6, maize_u, weed).
- Inferencia sobre imágenes de 640x640 px con la librería Ultralytics.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo: es un modelo puramente visual de segmentación.
- No se documenta modo de razonamiento ni capacidades de audio.

## Casos de uso

- Monitorización de cultivos de maíz con drones: el modelo segmenta instancias de maíz y regiones de malas hierbas en mosaicos de 640 px, permitiendo estimar la cobertura relativa de cada clase por parcela a partir de vuelos UAV de bajo coste.
- Agricultura de precisión y mapas de prescripción: las máscaras de la clase weed permiten generar mapas de zonas con cobertura de malas hierbas para dirigir tratamientos herbicidas localizados y reducir el volumen de producto aplicado.
- Seguimiento fenológico aproximado: los grupos de apariencia maize2, maize4 y maize6 permiten clasificar visualmente el estado del cultivo entre vuelos sucesivos, aunque no corresponden a estadios V oficiales.
- Investigación agronómica y teledetección: el modelo sirve como línea base reproducible (partición espacialmente protegida 235/48/49) para comparar algoritmos de segmentación en imágenes UAV de bajo coste.
- Integración en pipelines de análisis de imágenes agrícolas: mediante la API de Ultralytics, el modelo puede encadenarse a flujos de procesamiento por lotes que reciben imágenes de dron y generan máscaras y estadísticas por clase.
- Detección de zonas ocluidas o inciertas: la clase maize_u permite marcar plantas de maíz con apariencia dudosa u ocluidas para revisión manual o para excluirlas de recuentos automáticos.
- Prototipado en plataformas de borde: al ser un modelo YOLO-S de 640 px, es candidato para despliegue en equipos con GPU modesta o en estaciones de campo, siempre que se respete la licencia AGPL-3.0.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 65,1 % | 63,7 % |
| mAP@50-95 | 46,8 % | 34,5 % |
| Precision | 57,1 % | 60,0 % |
| Recall | 68,0 % | 63,1 % |

Resultados por clase (AP@50, precision, recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| maize4 | 76,8 % | 66,0 % | 79,3 % |
| maize2 | 76,0 % | 60,5 % | 75,7 % |
| maize6 | 62,3 % | 46,3 % | 76,9 % |
| maize_u | 60,6 % | 57,0 % | 60,5 % |
| weed | 49,9 % | 57,2 % | 47,1 % |

El model-index oficial declara box mAP@50 = 0,65078 y box mAP@50-95 = 0,46779 sobre el conjunto berkimren/maizemask-uav-maize-weed-yoloseg. La clase weed es la de peor rendimiento (AP@50 de 49,9 % y recall de 47,1 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; por el tamaño del modelo (YOLO26S-SEG a 640 px) se espera un consumo moderado, apto para GPU de gama media, pero no se aporta cifra concreta.
- GPU recomendadas: no disponible; el entrenamiento se realizó en 1 GPU en la plataforma EVREN sin especificar modelo.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el tamaño S y la resolución de 640 px son compatibles con el rango habitual de tarjetas de consumo, pero no se confirma en la información proporcionada.
- Opciones de despliegue: Ultralytics (carga de best.pt con `YOLO(...)` y `model.predict(..., imgsz=640)`); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de categoría, el propio modelo se define como línea base YOLO26S-SEG preentrenada en COCO y ajustada a MaizeMask v1.1; no se aportan datos de alternativas como YOLOv8-SEG, YOLO11-SEG u otros segmentadores agrícolas.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maizemask-uav-maize-weed-yolo26s-seg-640-v1 | no disponible | 640 px | box mAP@50 65,1 %; mask mAP@50 63,7 % | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del conjunto MaizeMask (Pham et al., 2026, DOI 10.5281/zenodo.23683960).
- El conjunto de entrenamiento es pequeño (332 mosaicos de 640x640 px de tres campos), lo que limita la generalización a otras variedades, condiciones de iluminación, altitudes de vuelo o cultivos.
- La clase weed representa regiones de cobertura de malas hierbas, no plantas individuales; no debe interpretarse como recuento de malas hierbas.
- Las clases maize2, maize4 y maize6 son grupos de apariencia, no estadios fenológicos V; no deben usarse como clasificación fenológica validada.
- La clase weed obtiene el peor rendimiento (AP@50 49,9 %, recall 47,1 %), por lo que su uso en producción para prescripciones herbicidas debe validarse en campo.
- La clase maize_u agrupa plantas inciertas u ocluidas, con una precisión y recall moderados (57,0 % y 60,5 %).
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos en segmentación: la precisión global de cajas es del 57,1 %, lo que implica una tasa apreciable de detecciones incorrectas.
- No se documentan sesgos específicos, ni cuantizaciones disponibles, ni rendimiento en idiomas (no aplica).
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/maizemask-uav-maize-weed-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/maizemask-uav-maize-weed-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.23683960
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/iha-goruntulerinde-misir-ve-yabani-ot-bolutle-yolo26s-seg
