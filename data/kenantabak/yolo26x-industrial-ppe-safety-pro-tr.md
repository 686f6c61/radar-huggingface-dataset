# kenantabak/yolo26x-industrial-ppe-safety-pro-tr

## Resumen

`yolo26x-industrial-ppe-safety-pro-tr` es un modelo de detección de objetos basado en la arquitectura Ultralytics YOLO26 XLarge, especializado en la detección de equipos de protección individual (EPI) en entornos industriales. Lo desarrolla Kenan Tabak y se distribuye a través de la plataforma EVREN (SSYZ) y de Hugging Face. Resuelve un problema concreto de seguridad laboral: identificar automáticamente a trabajadores y verificar el uso de casco, calzado de seguridad, chaleco reflectante y guantes en imágenes de cámaras de vigilancia de obras, minas, fábricas y plantas energéticas.

El modelo se entrenó durante 80 épocas sobre un conjunto de 5.237 imágenes y 29.861 cajas delimitadoras, con cinco clases (`human`, `helmet`, `boots`, `vest`, `gloves`). Alcanza un mAP@50 del 98,48 % y un mAP@50-95 del 86,17 % según los datos declarados por el autor en la model card. Es relevante porque cubre una tarea de visión artificial de alto valor operativo (auditoría de cumplimiento de EPI) con métricas de precisión muy altas y un formato directamente desplegable con la librería Ultralytics.

La ficha se centra en el uso del modelo como detector de objetos; no es un modelo de lenguaje ni un modelo multimodal generativo, por lo que las secciones de arquitectura y capacidades se adaptan a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26 XLarge (`yolo26x`), red neuronal convolucional para detección de objetos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada de 640 px en entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo incluye pesos nativos Ultralytics; se menciona exportación a ONNX en las etiquetas) |
| Idiomas soportados | tr, en (etiquetas y documentación; las clases del detector están en inglés) |
| Licencia | cc-by-4.0 según metadatos de Hugging Face; la model card indica CC BY-NC 4.0 para esta variante x (ver advertencias) |
| Formato de pesos | Ultralytics `.pt` (PyTorch); exportación a ONNX disponible |
| Tarea | object-detection |
| Numero de clases | 5 (`human`, `helmet`, `boots`, `vest`, `gloves`) |
| Resolucion de entrenamiento | 640 px (`imgsz=640`) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26 en su variante XLarge de Ultralytics, una familia de detectores de una sola etapa orientada a inferencia en tiempo real. Se entrenó durante 80 épocas con `batch=64`, `patience=35`, `imgsz=640` y `close_mosaic=15`, usando el optimizador AdamW (`lr0=0.001`, `lrf=0.01`, programación cosine, `momentum=0.9`) con precisión mixta automática (AMP) activada. El mejor punto de validación se alcanzó en la época 77 de 80. El tiempo total de entrenamiento fue de 0,868 GPU-horas (51 minutos y 49 segundos).

El conjunto de datos de entrenamiento es el «Birleştirilmiş Endüstriyel KKD ve Güvenlik Ekipmanı Tespiti Master v2» (5 clases), con 5.237 imágenes y 29.861 cajas. La model card menciona técnicas de fusión cruzada de etiquetas duplicadas y etiquetado automático con doble profesor (pseudo-labeling) para reforzar la clase `gloves`, que es la más difícil y alcanza un AP@50 del 95,38 %. No se detalla la composición exacta del dataset ni el número de tokens (no aplica). No se indica si hubo aumento de datos específico más allá del pipeline estándar de Ultralytics.

## Capacidades

- Detección de objetos en imágenes con cinco clases de seguridad industrial: trabajador (`human`), casco (`helmet`), calzado de seguridad (`boots`), chaleco reflectante (`vest`) y guantes (`gloves`).
- Inferencia sobre imágenes individuales, lotes y flujos de vídeo mediante la API de Ultralytics (`model.predict`).
- Exportación a formatos de despliegue como ONNX (mencionado en las etiquetas del repo) y otros formatos soportados por Ultralytics.
- Detección con umbrales configurables de confianza (`conf`) e IoU (`iou`) para ajustar precisión y exhaustividad en producción.
- Soporte de etiquetado bilingüe turco-inglés en la documentación y en los nombres de clase.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente ni generación de texto: es exclusivamente un detector visual.
- Capacidades multilingües limitadas a la documentación; las etiquetas de clase son términos en inglés.

## Casos de uso

- Auditoría de cumplimiento de EPI en obras: el modelo procesa fotogramas de cámaras fijas y detecta trabajadores sin casco, chaleco o calzado de seguridad, generando alertas cuando falta una clase obligatoria en la misma región de la imagen.
- Monitorización en tiempo real en plantas industriales: con 640 px de entrada y arquitectura YOLO, puede ejecutarse sobre streams de vídeo y enviar eventos a un sistema de gestión de seguridad cuando se detecta un trabajador sin `helmet` o `vest`.
- Inspección de seguridad en minería y energía: análisis por lotes de imágenes históricas para auditar el cumplimiento de EPI por turno y zona, aprovechando las métricas altas en `human`, `helmet` y `vest`.
- Control de acceso a zonas de riesgo: verificación previa de que un operario lleva el equipo completo antes de autorizar la entrada a un área restringida, usando la detección conjunta de las cinco clases.
- Generación de informes de seguridad automatizados: extracción de estadísticas de detección (conteo de trabajadores con y sin EPI) para dashboards de cumplimiento y KPIs de prevención.
- Investigación y docencia en visión artificial aplicada a seguridad laboral: el modelo sirve como línea base reproducible (época, hiperparámetros y dataset documentados) para comparar detectores en tareas de EPI.
- Despliegue en entornos con GPU de servidor: la variante XLarge prioriza precisión sobre latencia, adecuada para procesamiento por lotes o servidores con GPU dedicada; para edge se recomienda la variante `yolo26s` del mismo autor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente, `verified: false`):

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 98,48 |
| mAP@50-95 (%) | 86,17 |
| F1 (%) | 97,16 |
| Precision (%) | 98,41 |
| Recall (%) | 95,93 |
| Mejor época | 77 / 80 |

Rendimiento por clase (validación, según el autor):

| Clase | AP@50 | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| `human` | 99,50 % | 99,98 % | 98,12 % | 99,04 % |
| `helmet` | 99,39 % | 99,20 % | 99,24 % | 99,22 % |
| `boots` | 99,13 % | 99,45 % | 96,57 % | 97,99 % |
| `vest` | 99,10 % | 98,65 % | 98,13 % | 98,39 % |
| `gloves` | 95,38 % | 94,33 % | 88,22 % | 91,18 % |

No se han publicado comparaciones con otros detectores en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Para un detector YOLO XLarge a 640 px, la inferencia en FP16 suele requerir del orden de 2 a 4 GB de VRAM; el entrenamiento con `batch=64` requiere bastante más (el autor reporta 0,868 GPU-horas, sin especificar la GPU).
- GPU recomendadas: no especificadas por el autor. Por el tamaño de la variante XLarge, se recomienda GPU de servidor (A100, H100, L40S) para entrenamiento y GPU de gama alta (RTX 4090, RTX A6000) para inferencia por lotes.
- GPU de consumo: probablemente ejecutable en GPUs consumer con suficiente VRAM (RTX 3060 12 GB o superior) para inferencia a 640 px, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: Ultralytics (PyTorch nativo), exportación a ONNX y otros formatos soportados por Ultralytics (TensorRT, OpenVINO, CoreML, TFLite, etc., sujeto a la herramienta). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La variante `yolo26s` (19,4 MB) está pensada para edge, Jetson y CPU; la variante XLarge prioriza precisión.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yolo26x-industrial-ppe-safety-pro-tr` (este) | YOLO26 XLarge | 5 EPI | 98,48 % | cc-by-4.0 (metadatos) / CC BY-NC 4.0 (model card) | Hugging Face, EVREN |
| `yolo26s` del mismo autor | YOLO26 Small | 5 EPI | no disponible | CC BY 4.0 | EVREN |
| YOLO11 / YOLOv8 genéricos | YOLO | 80 clases COCO | no disponible para EPI | AGPL-3.0 (Ultralytics) | Ultralytics, Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos específicos de EPI en la información proporcionada; la comparación cuantitativa con terceros queda como no disponible.

## Limitaciones y advertencias

- Inconsistencia de licencia: los metadatos de Hugging Face indican `cc-by-4.0`, pero la model card especifica `CC BY-NC 4.0` para esta variante x. Para uso comercial debe verificarse la licencia aplicable; el autor remite a la variante `yolo26s` (CC BY 4.0) para proyectos comerciales.
- Métricas no verificadas: los resultados del model-index tienen `verified: false`; proceden del propio autor y no de una evaluación independiente.
- Clase `gloves` más débil: AP@50 del 95,38 % y recall del 88,22 %, la más baja de las cinco clases; puede producir falsos negativos en guantes, especialmente con oclusión o mala iluminación.
- Dominio limitado: entrenado sobre un dataset específico de EPI industrial; el rendimiento puede degradarse en condiciones de cámara, iluminación o indumentaria distintas a las del conjunto de entrenamiento.
- Riesgo de falsos positivos y negativos en escenas concurridas: la detección de objetos pequeños (guantes, calzado) a 640 px puede ser limitada.
- Sin capacidades generativas ni de razonamiento: no debe usarse para tareas de texto, tool calling o agentes.
- Idiomas: documentación en turco e inglés; los nombres de clase están en inglés.
- Datos de hardware y latencia no publicados: dificulta la planificación de despliegues en producción.
- El repositorio es pequeño (0,3 GB) y tiene pocas descargas (152) y ningún like, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kenantabak/yolo26x-industrial-ppe-safety-pro-tr
- Página del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/endustriyel-kkd-tespiti-pro
- Variante ligera `yolo26s` (CC BY 4.0): https://evren.ssyz.org.tr/models/u19979974710e/endustriyel-kkd-tespiti
- Dataset de entrenamiento (EVREN): https://evren.ssyz.org.tr/datasets/u19979974710e/birlestirilmis-endustriyel-kkd-ve-guvenlik-ekipmani-tespiti-master-v2-5-sinif
- Perfil del autor en EVREN: https://evren.ssyz.org.tr/users/u19979974710e
- Catálogo de datasets de visión artificial turca: https://huggingface.co/datasets/kenantabak/evren-turkish-computer-vision-316-datasets
