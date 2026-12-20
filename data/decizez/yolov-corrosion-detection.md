# Decizez/yolov-corrosion-detection

## Resumen

`Decizez/yolov-corrosion-detection` es un paquete de dos modelos de segmentación de instancias basados en la familia YOLO de Ultralytics, especializados en detectar y delimitar a nivel de píxel regiones con corrosión u óxido sobre superficies metálicas. Lo desarrolla el usuario Decizez y se publica en Hugging Face bajo la librería `ultralytics` y la licencia AGPL-3.0. El objetivo es cuantificar el área corroída (o el porcentaje de corrosión de una pieza) a partir de máscaras de segmentación, algo relevante para inspección industrial, mantenimiento predictivo y monitorización de infraestructuras.

El repositorio incluye dos variantes con compromisos distintos: `Basic_YOLO11_v1.pt`, basada en `yolo11l-seg` con entrada de 1280 px y unos 111 MB, orientada a máxima precisión en GPU; y `Lite_YOLO8_v1.pt`, basada en `yolov8n-seg` con entrada de 640 px y unos 7 MB, pensada para inferencia rápida en CPU y dispositivos edge. Ambas se entrenaron desde pesos preentrenados en COCO sobre el dataset público `roboflow/rust-detection-38s6e`, con 10 clases que mezclan tipos de corrosión y niveles de severidad.

La relevancia actual es práctica: ofrece un pipeline listo para usar (descarga de pesos, inferencia y cálculo de porcentaje de área corroída) con métricas publicadas, aunque con precisión moderada (~0,5) y clases solapadas que obligan a validar y ajustar umbrales antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (Ultralytics): `yolo11l-seg` (Large) y `yolov8n-seg` (Nano), segmentación de instancias |
| Parametros totales | no disponible (tamaños de pesos: ~111 MB YOLO11-L, ~7 MB YOLOv8-N) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 1280 px y 640 px respectivamente) |
| Tipos de cuantizacion | no disponible (pesos `.pt` de Ultralytics; exportación a otros formatos no documentada en la model card) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo es visual, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) |

## Arquitectura y entrenamiento

Ambos modelos son redes de segmentación de instancias de la familia YOLO de Ultralytics, con backbone y cabeza de segmentación que predicen máscaras a nivel de píxel además de cajas delimitadoras. La variante principal usa `yolo11l-seg` con resolución de entrada de 1280 px; la variante ligera usa `yolov8n-seg` con 640 px. La model card advierte explícitamente que la diferencia de precisión entre ambas no debe atribuirse solo a YOLO11 frente a YOLOv8, porque también cambian el tamaño del modelo y la resolución de entrada.

El entrenamiento se realizó con Ultralytics 8.3.248 partiendo de pesos preentrenados en COCO, con aumentos por defecto (mosaic 1.0, flip horizontal 0.5, mosaic desactivado en las últimas 10 épocas), optimizador `auto`, `lr0` 0.01 y semilla 0. Para YOLO11-L: imagen 1280, batch 12, 150 épocas planificadas y 104 ejecutadas (mejor época 104), ~12,1 h en NVIDIA A100. Para YOLOv8-N: imagen 640, batch 32, 100 épocas planificadas y 83 ejecutadas con early stopping (paciencia 20, mejor época 63), ~1,6 h en A100. La run de YOLO11-L terminó con el mAP de validación aún subiendo ligeramente, por lo que un entrenamiento más largo podría mejorarla. No se documenta uso de RLHF/DPO ni técnicas de decodificación especulativa, al no ser aplicables a este tipo de modelo.

## Capacidades

- Segmentación de instancias a nivel de píxel de regiones corroídas u oxidadas sobre superficies metálicas.
- Detección con cajas delimitadoras además de máscaras (la model card publica métricas de box y de mask).
- Predicción de 10 clases del dataset fuente: `Rust`, `car`, `copper corrosion`, `corroded-part`, `corrosion`, `iron rust`, `mild-corrosion`, `moderate-corrosion`, `rust`, `severe-corrosion`.
- Codificación aproximada de severidad mediante las clases `mild-corrosion`, `moderate-corrosion` y `severe-corrosion`.
- Cálculo del porcentaje de área corroída de una imagen a partir de la unión de máscaras (ejemplo de código incluido en la model card).
- Inferencia en GPU (variante Large a 1280 px) y en CPU o dispositivos edge (variante Nano a 640 px).
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente ni procesamiento de lenguaje; es un modelo puramente visual.

## Casos de uso

- Inspección de estructuras metálicas en mantenimiento industrial: el modelo genera máscaras de las zonas oxidadas y permite calcular el porcentaje de superficie afectada por pieza o por imagen, útil para priorizar reparaciones.
- Monitorización de infraestructuras (puentes, tuberías, tanques): la variante Lite a 640 px puede ejecutarse en dispositivos edge o cámaras con CPU para cribado continuo, y la variante Large a 1280 px para revisiones de mayor precisión en GPU.
- Control de calidad en líneas de fabricación: integrado en un pipeline de visión que analice piezas metálicas tras el proceso, usando las clases de severidad (`mild`, `moderate`, `severe`) para clasificar el grado de corrosión y descartar o marcar piezas.
- Análisis de flotas o activos (por ejemplo, carrocerías, dado que el dataset incluye la clase `car`): detección de óxido en superficies pintadas o metálicas para estimar el deterioro y planificar mantenimiento.
- Documentación y auditoría de inspecciones: generar máscaras y métricas de área corroída como evidencia cuantitativa en informes, siempre con revisión humana dado que no es una herramienta certificada.
- Prototipado rápido de aplicaciones de visión: el paquete incluye pesos ligeros (~7 MB) descargables desde Hugging Face y un ejemplo de uso con `ultralytics`, lo que permite montar una demo funcional en pocas líneas.
- Investigación en detección de corrosión: servir como línea base reproducible (semilla 0, hiperparámetros documentados) para comparar con otros enfoques de segmentación.

## Benchmarks y rendimiento

Evaluados sobre el split de validación del dataset de Roboflow (mejor checkpoint de cada run).

**Máscara (segmentación)**

| Modelo | mAP@0.5 | mAP@0.5:0.95 | Precision | Recall |
|---|---|---|---|---|
| YOLO11-L (1280) | 0.560 | 0.383 | 0.491 | 0.601 |
| YOLOv8-N (640) | 0.434 | 0.298 | 0.404 | 0.460 |

**Caja (detección)**

| Modelo | mAP@0.5 | mAP@0.5:0.95 | Precision | Recall |
|---|---|---|---|---|
| YOLO11-L (1280) | 0.576 | 0.432 | 0.480 | 0.635 |
| YOLOv8-N (640) | 0.440 | 0.348 | 0.391 | 0.466 |

La model card indica que YOLO11-L alcanza aproximadamente un 29 % más de mAP@0.5 de máscara que la línea base YOLOv8-N, recordando que la comparación mezcla tamaño de modelo y resolución de entrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Como referencia orientativa, la variante Large (YOLO11-L, ~111 MB de pesos) a 1280 px requiere GPU para un rendimiento cómodo, mientras que la Nano (~7 MB) está pensada para CPU y edge.
- GPU recomendadas: la model card indica que YOLO11-L "necesita una GPU"; el entrenamiento se realizó en NVIDIA A100. No se especifican modelos concretos de GPU para inferencia.
- Cabe en GPU de consumo: la variante Lite (YOLOv8-N, 640 px) está diseñada para CPU y dispositivos edge, por lo que es apta para hardware modesto; la variante Large no está pensada para CPU.
- Opciones de despliegue: librería `ultralytics` (ejemplo con `huggingface_hub.hf_hub_download` y `YOLO(weights)`); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión).
- Latencia y throughput: no disponibles; solo se documentan tiempos de entrenamiento (~12,1 h para YOLO11-L y ~1,6 h para YOLOv8-N en A100).

## Comparativa con modelos similares

No se han documentado en la información disponible comparativas con otros modelos de segmentación de corrosión de terceros. La única comparación interna es entre las dos variantes del propio repositorio:

| Modelo | Base | Entrada | Tamaño | mAP@0.5 máscara | Licencia |
|---|---|---|---|---|---|
| Basic_YOLO11_v1.pt | yolo11l-seg | 1280 px | ~111 MB | 0.560 | AGPL-3.0 |
| Lite_YOLO8_v1.pt | yolov8n-seg | 640 px | ~7 MB | 0.434 | AGPL-3.0 |

## Limitaciones y advertencias

- Entrenado sobre un único dataset público con fotos mayoritariamente diurnas y sobre el agua; no se ha probado en imágenes subacuáticas, nocturnas, térmicas ni de muy baja calidad.
- Los nombres de clase se solapan (`Rust`, `rust`, `iron rust`, `corrosion`), lo que hace ruidosos los resultados por clase; las máscaras de corrosión son más fiables que la etiqueta exacta de clase.
- Precisión en torno a 0,5: cabe esperar falsos positivos (pintura de color óxido, suciedad, sombras); es necesario ajustar el umbral `conf` según el caso de uso.
- No es una herramienta de inspección certificada; no debe usarse como única base para decisiones de seguridad.
- Licencia AGPL-3.0: el uso comercial sin abrir el código del proyecto requiere una licencia Enterprise de Ultralytics; además debe revisarse la licencia del dataset fuente en Roboflow.
- La run de YOLO11-L se detuvo en la época 104 con el mAP aún subiendo ligeramente, por lo que el rendimiento publicado podría no ser el máximo alcanzable.

## Enlaces

- Hugging Face: https://huggingface.co/Decizez/yolov-corrosion-detection
- Dataset fuente: roboflow/rust-detection-38s6e (referenciado en la model card)
- Licencia Ultralytics: https://ultralytics.com/license
- Modelo base YOLO11: Ultralytics/YOLO11 (referenciado en la model card)
- Modelo base YOLOv8: Ultralytics/YOLOv8 (referenciado en la model card)
