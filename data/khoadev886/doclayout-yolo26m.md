# Khoadev886/DocLayout-YOLO26m

## Resumen

DocLayout-YOLO26m es un modelo de detección de objetos especializado en análisis de maquetación de documentos (document layout analysis), desarrollado por el usuario Khoadev886 y publicado bajo licencia Apache 2.0. Se basa en la arquitectura YOLO26m, una variante NMS-free de la familia YOLO, y está afinado a resolución 1024×1024 sobre un subconjunto equilibrado por clases raras de DocLayNet-v1.1. Su propósito es identificar y localizar los distintos elementos estructurales de una página (texto, títulos, tablas, figuras, fórmulas, encabezados, pies de página, listas, etc.) para alimentar pipelines de parsing de PDF y sistemas RAG.

El modelo se distribuye en tres formatos: pesos PyTorch de Ultralytics (44,13 MB), ONNX FP32 (82,0 MB) y ONNX INT8 dinámico (21,17 MB) para inferencia rápida en CPU. La relevancia actual radica en que el parsing estructurado de documentos es una pieza crítica en pipelines RAG y de OCR estructurado, y este modelo ofrece métricas de detección notables (mAP@50 de 88,1%) con un tamaño reducido que permite despliegue en entornos sin GPU dedicada.

El repositorio ocupa 3,4 GB en total, aunque los artefactos de inferencia pesan entre 21 y 82 MB; el resto del espacio corresponde probablemente a artefactos de entrenamiento o checkpoints intermedios no documentados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m (NMS-free, detección de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 1024×1024) |
| Tipos de cuantizacion | FP32 (ONNX opset 17) e INT8 dinámico (ONNX) |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), ONNX FP32, ONNX INT8 dinámico |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26m, una variante de la familia YOLO caracterizada por ser NMS-free (sin supresión de no máximos en post-procesado), lo que simplifica el pipeline de inferencia y reduce latencia. La entrada se procesa a resolución 1024×1024 píxeles, un tamaño superior al estándar de 640 px que mejora la detección de elementos pequeños en páginas densas como notas al pie o títulos.

El entrenamiento se realizó sobre un subconjunto de DocLayNet-v1.1 con 28.000 páginas únicas y 29.206 vistas de entrenamiento, aplicando un sobremuestreo 2× sobre las clases raras `Footnote` y `Title`. Se desactivó el volteo horizontal (`fliplr=0.0`) para preservar la orientación semántica de los documentos y se usó `mosaic=0.2` como augmentación. La evaluación se realizó sobre 3.000 páginas de validación a 1024 px. No se documenta el número total de tokens ni detalles de RLHF/DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Detección de 11 clases de elementos de maquetación documental: Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text y Title.
- Localización con bounding boxes de elementos estructurales en páginas de documentos escaneados o PDF.
- Inferencia NMS-free, lo que simplifica el post-procesado y reduce la latencia.
- Ejecución en CPU mediante ONNX INT8 dinámico y en GPU mediante PyTorch o ONNX FP32.
- Integración con el ecosistema Ultralytics (`YOLO(weights)`), con API estándar de detección.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de modelos de lenguaje; es un modelo puramente de visión por computador.

## Casos de uso

- Parsing de PDF para pipelines RAG: el modelo detecta tablas, figuras, títulos y bloques de texto en cada página, permitiendo segmentar el documento antes de aplicar OCR y chunking semántico. Es adecuado porque identifica la estructura jerárquica necesaria para preservar el orden de lectura.
- Extracción de tablas y figuras en informes financieros o científicos: al localizar `Table` y `Picture` con mAP@50 de 91,8% y 89,4% respectivamente, se pueden recortar regiones y enviarlas a motores especializados de OCR de tablas o descripción de imágenes.
- Digitalización de documentos históricos o escaneados: la detección de `Page-header`, `Page-footer` y `Footnote` permite filtrar ruido (números de página, cabeceras repetidas) antes del OCR, mejorando la calidad del texto extraído.
- Indexación de bibliotecas documentales: en un pipeline batch sobre miles de PDF, el modelo ONNX INT8 (21,17 MB) permite procesar páginas en CPU a bajo coste, clasificando cada bloque para construir índices estructurados.
- Preprocesado para OCR estructurado: al separar `Formula` (mAP@50 de 92,3%) del `Text` circundante, se puede enrutar cada región a un motor distinto (OCR matemático frente a OCR de texto), mejorando la fidelidad de la transcripción.
- Sistemas de búsqueda documental con layout-aware retrieval: los bounding boxes permiten asociar cada fragmento de texto a su contexto estructural (por ejemplo, saber si un párrafo pertenece a un `Caption` o a un `List-item`), lo que mejora la recuperación en preguntas sobre tablas o figuras.
- Automatización de auditoría documental: en entornos legales o administrativos, detectar la presencia y posición de `Title`, `Section-header` y `Page-footer` permite verificar que un documento cumple una plantilla o contiene las secciones obligatorias.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 3.000 páginas de validación a 1024 px:

| Metrica | Valor |
|---|---:|
| mAP@50 | 88,1% |
| mAP@50-95 | 73,3% |
| Precision | 85,4% |
| Recall | 81,1% |

Desglose por clase (mAP@50):

| Clase | mAP@50 |
|---|---:|
| Caption | 87,7% |
| Footnote | 77,7% |
| Formula | 92,3% |
| List-item | 94,7% |
| Page-footer | 91,1% |
| Page-header | 81,3% |
| Picture | 89,4% |
| Section-header | 89,6% |
| Table | 91,8% |
| Text | 96,0% |
| Title | 77,7% |

No se han publicado resultados comparativos frente a otros modelos de document layout analysis en la información disponible. Las clases con menor rendimiento son `Footnote` y `Title` (77,7% ambas), coherente con el sobremuestreo aplicado durante el entrenamiento para mitigar su escasez.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos (44,13 MB en PyTorch, 82 MB en ONNX FP32, 21,17 MB en ONNX INT8), el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; funciona en RTX 3060, RTX 4090, A100, H100 sin limitaciones de memoria. La resolución de entrada 1024×1024 es el factor principal de consumo, no el número de parámetros.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (incluso integradas con soporte ONNX Runtime).
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime (FP32 o INT8), y cualquier runtime compatible con ONNX (TensorRT, OpenVINO, etc., aunque no se documenta explícitamente).
- Latencia y throughput estimados: no disponibles. La variante INT8 dinámica está pensada para inferencia rápida en CPU, pero no se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, existirían otros modelos de document layout analysis (por ejemplo, variantes de DocLayout-YOLO o LayoutLM), pero no se han incluido datos de rendimiento, parámetros ni licencia de esos modelos en la información disponible, por lo que no se presenta tabla comparativa.

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DocLayout-YOLO26m | no disponible | 1024×1024 | mAP@50 88,1% | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento sobre DocLayNet-v1.1 puede heredar los sesgos de ese dataset (predominio de documentos científicos y financieros en inglés).
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo es de falsos positivos o falsos negativos en la detección, con precisión del 85,4% y recall del 81,1%, lo que implica que aproximadamente 1 de cada 7 elementos reales puede no detectarse.
- Limitaciones de contexto o idioma: el modelo es independiente del idioma (opera sobre píxeles), pero su rendimiento puede degradarse en documentos con maquetaciones muy distintas a las de DocLayNet (por ejemplo, periódicos, formularios manuscritos o documentos con layouts no vistos).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones documentadas adicionales.
- Caveats para producción: las clases `Footnote` y `Title` tienen el rendimiento más bajo (77,7% mAP@50), por lo que pipelines que dependan críticamente de esas clases deberían considerar validación adicional. El repositorio ocupa 3,4 GB aunque los artefactos de inferencia sean pequeños, lo que puede afectar a la descarga en entornos con ancho de banda limitado. No se documenta el proceso de entrenamiento completo ni los hiperparámetros, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Khoadev886/DocLayout-YOLO26m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
