# ethan0502/ttpla-yolo11-seg

## Resumen

TTPLA YOLO11s-seg es un modelo de segmentación de instancias basado en la arquitectura YOLO11s-seg de Ultralytics, ajustado por el usuario ethan0502 para detectar líneas eléctricas y torres de transmisión en imágenes aéreas capturadas desde la cámara frontal de drones de baja altitud. El modelo parte del checkpoint preentrenado `yolo11s-seg.pt` de Ultralytics y se afina sobre el conjunto de datos TTPLA (Abdelfattah et al., ACCV 2020), que contiene anotaciones poligonales de cables y torres.

La decisión de entrenar con supervisión de segmentación en lugar de detección por cajas se justifica porque las anotaciones originales de TTPLA son polígonos: convertir un cable fino en una caja axis-aligned desperdicia la mayor parte del área como fondo. Al mantener las máscaras, el modelo conserva la forma real del cable y permite evaluar riesgo a nivel de píxel en la evitación de obstáculos, aunque en inferencia también se pueden extraer solo las cajas para una ruta más ligera.

El modelo se distribuye en tres checkpoints (1280 px, 640 px y una exportación ONNX para Jetson) y está pensado como señal de advertencia en tiempo real para el piloto, no como sistema certificado de sense-and-avoid. Su relevancia actual radica en el despliegue embarcado en NVIDIA Jetson Orin Nano Super con ONNX Runtime a 640 px, un escenario de bajo consumo muy común en inspección de infraestructuras y drones de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s-seg (Ultralytics), segmentación de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (exportación ONNX opset 12; cuantización no documentada) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | `.pt` (Ultralytics), `.onnx` (opset 12) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11s-seg de Ultralytics, una red de segmentación de instancias en una sola etapa que combina un backbone convolucional con una cabeza de predicción que produce simultáneamente cajas y máscaras por instancia. Se parte del checkpoint preentrenado `yolo11s-seg.pt` y se afina sobre TTPLA, un conjunto de imágenes aéreas con anotaciones poligonales de tendidos eléctricos. El autor remapea las clases originales de TTPLA a dos clases: `Line` (cable eléctrico) y `Tower` (torre de transmisión).

El entrenamiento se realizó a 1280 px de resolución, generando el checkpoint principal (`yolo11s_seg_1280.pt`). A partir de este se produjo un ajuste fino específico para despliegue a 640 px (`yolo11s_seg_ft640.pt`), que se exportó a ONNX opset 12 para su ejecución con ONNX Runtime en hardware embarcado. La evaluación se realizó sobre el conjunto de test oficial de TTPLA de 220 imágenes, nunca usado en entrenamiento ni en selección de modelo. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF/DPO (no aplicables a un modelo de visión).

## Capacidades

- Detección y segmentación de instancias de dos clases: líneas eléctricas (`Line`) y torres de transmisión (`Tower`).
- Generación de máscaras de píxel por instancia, además de cajas delimitadoras.
- Ruta de inferencia dual: solo cajas (más ligera) o cajas más máscaras para evaluación de riesgo a nivel de píxel.
- Despliegue en tiempo real sobre hardware embarcado (Jetson Orin Nano Super) mediante ONNX Runtime a 640×640.
- Integración con la librería Ultralytics para entrenamiento, validación e inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Advertencia de obstáculos en drones de baja altitud: el modelo detecta y segmenta cables y torres en la cámara frontal del dron y emite una señal de aviso al piloto; su resolución de 640 px y su exportación ONNX lo hacen adecuado para ejecución en tiempo real sobre Jetson Orin Nano Super.
- Inspección de tendidos eléctricos: permite localizar y segmentar torres y cables en imágenes aéreas para priorizar revisiones manuales, aprovechando las máscaras para medir la extensión real del cable en la imagen.
- Planificación de rutas de vuelo: las cajas y máscaras predichas pueden alimentar un módulo de evitación que ajuste la trayectoria antes de acercarse a una línea eléctrica, usando la ruta box-only para menor latencia.
- Análisis de riesgo a nivel de píxel: las máscaras permiten calcular la distancia aparente entre el cable y el centro de la imagen, útil en sistemas de alerta temprana que no requieren certificación safety-critical.
- Procesamiento por lotes de grabaciones de vuelo: el checkpoint a 1280 px puede usarse offline sobre vídeos ya grabados para auditar la proximidad a tendidos y generar informes de incidencias.
- Prototipado en investigación con TTPLA: sirve como línea base reproducible para experimentos de segmentación de infraestructuras eléctricas, con splits oficiales y metodología documentada en el repositorio de código.
- Despliegue en flotas de drones de bajo coste: la exportación ONNX opset 12 y el checkpoint a 640 px reducen los requisitos de cómputo y permiten integrar el modelo en pipelines de inspección con hardware modesto.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test oficial de TTPLA (220 imágenes), con remapeo a 2 clases. La línea base del paper de TTPLA usa el setup original de clases (torres separadas), por lo que no es directamente comparable.

| Modelo | mAP50 | mAP50-95 |
|---|---|---|
| Línea base del paper TTPLA — YOLACT ResNet-101@700 (Abdelfattah et al., ACCV 2020) | 43,19 % | 22,96 % |
| yolo11s_seg (entrenamiento/inferencia a 1280 px) | 76,59 % | 62,84 % |
| yolo11s_seg_ft640 (ajuste fino para despliegue a 640 px) | 74,24 % | 60,37 % |

Resultados por clase del modelo principal (no hay cifras por clase del paper original para comparar):

| Clase | mAP50 | mAP50-95 |
|---|---|---|
| Line (cable eléctrico) | 69,6 % | 54,9 % |
| Tower | 83,6 % | 70,8 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB) y la naturaleza del modelo YOLO11s-seg, el consumo es reducido y apto para hardware embarcado.
- GPU recomendadas: NVIDIA Jetson Orin Nano Super (objetivo de despliegue probado, ONNX Runtime, 640 px). Para el checkpoint a 1280 px se recomienda una GPU de escritorio con suficiente memoria, aunque no se especifica el modelo concreto.
- Cabe en GPU de consumo: sí, por el tamaño del modelo y los formatos distribuidos; no se detallan modelos concretos en la información disponible.
- Opciones de despliegue: Ultralytics (inferencia con `.pt`), ONNX Runtime (con `.onnx`), scripts de despliegue del repositorio de código (`deploy/drone_obstacle_avoidance_seg.py` y `deploy/drone_obstacle_avoidance_seg_boxonly.py`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | mAP50 (TTPLA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo11s_seg (este modelo) | no disponible | no aplica | 76,59 % | AGPL-3.0-or-later | Hugging Face |
| YOLACT ResNet-101@700 (línea base del paper TTPLA) | no disponible | no aplica | 43,19 % | no disponible | no disponible |
| yolo11s_seg_ft640 (variante de despliegue) | no disponible | no aplica | 74,24 % | AGPL-3.0-or-later | Hugging Face |

No se dispone de información sobre otros modelos comparables de segmentación de tendidos eléctricos en la documentación proporcionada.

## Limitaciones y advertencias

- No validado para uso safety-critical ni para evitación de colisiones totalmente autónoma: debe tratarse como señal de advertencia para el piloto u operador, no como sistema certificado de sense-and-avoid.
- El rendimiento se ha medido únicamente sobre TTPLA; no hay evidencia de generalización a otras condiciones de iluminación, sensores o entornos.
- La comparación con la línea base del paper TTPLA no es directa porque el modelo usa un remapeo a 2 clases frente al setup original de clases del paper.
- Riesgo de falsos negativos y positivos inherente a la detección de objetos finos (cables) en imágenes aéreas; las máscaras ayudan a evaluar riesgo, pero no eliminan el error.
- Licencia AGPL-3.0-or-later: el uso en productos de código cerrado requiere una licencia Enterprise de Ultralytics; los pesos derivan de `yolo11s-seg.pt`, también AGPL-3.0.
- El conjunto de datos TTPLA no se redistribuye con el modelo; debe obtenerse por separado según las instrucciones del repositorio de código.
- No hay datos publicados sobre sesgos, robustez frente a adversarios ni comportamiento en dominios distintos al de entrenamiento.
- No se documentan requisitos mínimos de hardware ni latencias, lo que dificulta dimensionar despliegues sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethan0502/ttpla-yolo11-seg
- Repositorio de código y pipeline de entrenamiento: https://github.com/ethan0502/ttpla-yolo11-seg
- Metodología de benchmarks: https://github.com/ethan0502/ttpla-yolo11-seg/blob/main/benchmarks/README.md
- Dataset TTPLA: https://github.com/R3ab/ttpla_dataset
- Paper TTPLA (Abdelfattah et al., ACCV 2020): no disponible como enlace directo en la información proporcionada
