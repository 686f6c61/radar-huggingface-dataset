# kenantabak/yolo11s-pcb-defect-inspection-6class-tr

## Resumen

El modelo `yolo11s-pcb-defect-inspection-6class-tr` es un detector de objetos basado en la arquitectura YOLO11s de Ultralytics, ajustado específicamente para la inspección automática óptica (AOI) de placas de circuito impreso (PCB) en líneas de fabricación electrónica. Lo desarrolla Kenan Tabak en el marco de la plataforma turca EVREN (SSYZ), y resuelve el problema de la detección automática de seis tipos de defectos de fabricación sobre PCB: agujero faltante, mordedura de ratón, circuito abierto, cortocircuito, rebaba y cobre espurio.

El modelo es relevante porque ofrece un rendimiento muy alto en su dominio específico (mAP@50 del 99,15 % y F1 del 98,55 % en el conjunto de validación) con un peso muy reducido (19,2 MB) y un coste de entrenamiento de apenas 0,324 horas GPU, lo que lo convierte en una opción viable para despliegue en entornos industriales con hardware modesto. Está entrenado a resolución 640×640 y expone los pesos en formato Ultralytics (`.pt`) y exportable a ONNX, lo que facilita su integración en pipelines de inspección en tiempo real.

Se trata de un modelo de nicho, no de propósito general: no es un LLM ni un modelo multimodal, sino un detector de objetos convolucional especializado. Su valor reside en la calidad del ajuste fino sobre un conjunto de datos equilibrado (unas 2.700 cajas por clase) y en la reproducibilidad del pipeline de entrenamiento documentado por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), detector de objetos de una etapa |
| Parámetros totales | no disponible (peso del checkpoint: 19,2 MB en `.pt`) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 640×640 px) |
| Tipos de cuantización | no disponible en la información proporcionada (exportable a ONNX; cuantización INT8/FP16 no documentada por el autor) |
| Idiomas soportados | tr, en (etiquetas y documentación; el modelo no procesa texto) |
| Licencia | CC BY 4.0 (componente Ultralytics bajo AGPL-3.0) |
| Formato de pesos | `.pt` (Ultralytics); exportable a ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11s, un detector de objetos de una sola etapa con backbone convolucional y cabezal de predicción densa, en la variante "s" (small) de la familia YOLO11 de Ultralytics. La entrada es de 640×640 píxeles y la salida son cajas delimitadoras con clase y confianza para las seis categorías de defecto. No se dispone de información sobre el número exacto de parámetros ni sobre la composición detallada del backbone en la documentación proporcionada.

El entrenamiento se realizó durante 50 épocas (mejor época en la 49) con batch de 32, paciencia de 16, `cos_lr=True` y un coste declarado de 0,324 horas GPU. Se aplicó aumento de datos con `mosaic=0.75`, `close_mosaic=12`, `fliplr=0.5`, `flipud=0.5`, `degrees=10.0`, `scale=0.35`, `erasing=0.0` y variaciones HSV (`hsv_h=0.01`, `hsv_s=0.25`, `hsv_v=0.3`). El conjunto de datos está equilibrado con aproximadamente 2.700 cajas por clase, y el autor indica que se usaron hiperparámetros específicos para el dominio, con `flipud=0.5` y `erasing=0.0` para preservar la integridad de las trazas y soldaduras finas. No se documenta el uso de RLHF, DPO ni técnicas de destilación.

## Capacidades

- Detección de objetos en imágenes de PCB con seis clases de defecto: `missing_hole`, `spur`, `open_circuit`, `mouse_bite`, `spurious_copper` y `short`.
- Localización de cajas delimitadoras con puntuación de confianza por instancia.
- Inferencia a resolución fija 640×640 con umbrales configurables (`conf`, `iou`).
- Exportación a ONNX para despliegue en entornos sin dependencia de PyTorch.
- Integración nativa con la librería Ultralytics (`YOLO(...).predict(...)`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto.
- Capacidades multilingües limitadas a etiquetas y documentación en turco e inglés; el modelo no procesa lenguaje natural.

## Casos de uso

- Inspección automática óptica (AOI) en línea de fabricación de PCB: el modelo se integra tras la cámara de la línea para detectar en tiempo real agujeros faltantes, cortocircuitos y circuitos abiertos, sustituyendo o asistiendo la revisión visual humana gracias a su mAP@50 del 99,15 % en el dominio.
- Control de calidad post-soldadura: se emplea para verificar la presencia de rebabas (`spur`) y cobre espurio (`spurious_copper`) en placas recién soldadas, con umbrales de confianza ajustables según la tolerancia del cliente.
- Clasificación y triaje de lotes defectuosos: las detecciones se agregan por clase para generar informes de tasa de defecto por tipo, alimentando sistemas MES/ERP de la planta.
- Detección temprana en prototipos: durante la validación de nuevas placas, el modelo permite identificar patrones de defecto recurrentes antes de escalar la producción.
- Integración en pipelines CI/CD de fabricación: al exportarse a ONNX, puede desplegarse en servicios de inferencia ligeros o en dispositivos edge junto a la línea, con latencias compatibles con cadencias industriales.
- Auditoría y trazabilidad: el modelo puede ejecutarse sobre imágenes archivadas de lotes anteriores para reanalizar defectos no detectados por sistemas previos, aprovechando su bajo coste computacional (checkpoint de 19,2 MB).
- Formación y benchmarking interno: sirve como referencia para comparar nuevos modelos de inspección de PCB dentro de la organización, dado que el autor documenta hiperparámetros y métricas por clase.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Métrica | Valor |
|---|---:|
| mAP@50 (%) | 99,15 |
| mAP@50-95 (%) | 60,63 |
| Precisión (%) | 98,03 |
| Exhaustividad (recall) (%) | 99,14 |
| F1 (%) | 98,55 |
| Mejor época / total | 49/50 |
| Coste de entrenamiento | 0,324 horas GPU |

Rendimiento por clase (declarado por el autor):

| Clase | mAP@50 | Precisión | Recall | F1 |
|---|---:|---:|---:|---:|
| `missing_hole` | 99,50 | 99,41 | 99,56 | 99,49 |
| `spur` | 99,43 | 98,49 | 99,59 | 99,04 |
| `open_circuit` | 99,31 | 98,28 | 99,61 | 98,94 |
| `mouse_bite` | 99,22 | 98,37 | 99,29 | 98,13 |
| `spurious_copper` | 99,13 | 96,31 | 98,73 | 97,51 |
| `short` | 97,82 | 97,18 | 97,84 | 97,51 |

No se han publicado en la información disponible resultados comparativos con otros modelos en el mismo conjunto de datos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un checkpoint de 19,2 MB en FP32 ocupa del orden de decenas de MB en memoria, por lo que la inferencia cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegue en servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada e incluso en CPU para inferencia por lotes pequeños (latencia mayor).
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, TensorRT (previa exportación), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del hardware y del runtime elegido.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | mAP@50 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `yolo11s-pcb-defect-inspection-6class-tr` (este) | YOLO11s | 640×640 | 99,15 % (declarado) | CC BY 4.0 (Ultralytics AGPL-3.0) | Hugging Face |
| YOLO11s base (Ultralytics) | YOLO11s | 640×640 | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| YOLOv8s (Ultralytics) | YOLOv8s | 640×640 | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| Otros detectores de defectos PCB | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados en la información proporcionada para modelos de la misma tarea sobre el mismo conjunto de datos.

## Limitaciones y advertencias

- Modelo de nicho: solo detecta las seis clases de defecto documentadas; no generaliza a otros tipos de defecto ni a otros dominios visuales.
- Riesgo de sobreajuste al conjunto de validación: el mAP@50 del 99,15 % procede de un único conjunto y no ha sido verificado de forma independiente (`verified: false` en el model-index).
- Sensibilidad a condiciones de captura: el rendimiento puede degradarse con cambios de iluminación, resolución, ángulo de cámara o tipo de PCB distintos a los del conjunto de entrenamiento.
- Sesgos conocidos: no documentados por el autor; el conjunto está equilibrado por clase (~2.700 cajas), pero se desconoce la diversidad de fabricantes, materiales y acabados de las placas.
- Limitaciones de idioma: las etiquetas y la documentación están en turco e inglés; no hay soporte para otros idiomas en la interfaz.
- Restricciones de licencia: los pesos se distribuyen bajo CC BY 4.0, pero el componente Ultralytics está bajo AGPL-3.0, lo que puede imponer obligaciones de copyleft en despliegues comerciales que incorporen el framework; conviene revisar la compatibilidad antes de uso en producción.
- Alucinación: en un detector de objetos el riesgo se manifiesta como falsos positivos; el umbral de confianza (`conf`) debe calibrarse por aplicación.
- Para producción: se recomienda validar con imágenes reales de la línea, ajustar `conf` e `iou`, y monitorizar la deriva del modelo ante cambios en el proceso de fabricación.

## Enlaces

- Hugging Face: https://huggingface.co/kenantabak/yolo11s-pcb-defect-inspection-6class-tr
- Página del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/baskili-devre-karti-pcb-6-uretim-kusuru-tespiti-modeli
- Conjunto de datos de entrenamiento (EVREN): https://evren.ssyz.org.tr/datasets/u19979974710e/baskili-devre-karti-pcb-6-uretim-kusuru-tespiti-6-sinif
- Perfil del desarrollador en EVREN: https://evren.ssyz.org.tr/users/u19979974710e
- Catálogo de conjuntos de datos de visión por computador en turco: https://huggingface.co/datasets/kenantabak/evren-turkish-computer-vision-316-datasets
- Framework Ultralytics (YOLO11): https://github.com/ultralytics/ultralytics
