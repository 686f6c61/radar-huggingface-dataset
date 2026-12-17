# atharvmitkari/roadwatch-models

## Resumen

RoadWatch es un conjunto de exportaciones ONNX de dos modelos YOLOv8 de segmentación de instancias (YOLOv8s-seg y YOLOv8n-seg) entrenados para detectar dos clases de daño en la calzada: `pothole` (bache, clase 0) y `crack` (grieta, clase 1). Lo desarrolla atharvmitkari como parte de la aplicación RoadWatch, que combina una página de cámara en el móvil, una API `/predict` y un mapa en vivo de reportes. Los pesos se obtuvieron por ajuste fino desde pesos COCO mediante Ultralytics YOLOv8.

El repositorio publica seis variantes ONNX (opset 17) con entradas estáticas de 320, 416, 480 y 640 píxeles, diferenciando entre la variante `s` (47 MB, mayor precisión) y la `n` (14 MB, orientada a móvil). La segmentación de instancias devuelve simultáneamente cajas, puntuaciones de clase y máscaras por objeto, lo que permite medir el área dañada y no solo localizarla. Es relevante para casos de mantenimiento viario, inspección con vehículos o crowdsourcing ciudadano con despliegue en el borde.

No es un modelo de lenguaje: no procesa texto ni tiene ventana de contexto, y su licencia AGPL-3.0 impuesta por Ultralytics condiciona su uso en productos cerrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8-seg (CNN detector + rama de prototipos de máscara) |
| Parametros totales | no disponible (tamaños de fichero: 47 MB para `s`, 14 MB para `n`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen estática) |
| Tipos de cuantizacion | no disponible (solo exportaciones ONNX en precisión original) |
| Idiomas soportados | no aplica (no es modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (opset 17); los pesos `best.pt` están en el repositorio de GitHub |

Resolución de entrada: 320×320, 416×416, 480×480 y 640×640 según variante. Entrada `images` de forma `1×3×S×S`, RGB normalizado a 0–1, con letterbox y relleno gris 114. Salidas: `output0` de forma `1×38×N` (4 valores de caja, 2 puntuaciones de clase, 32 coeficientes de máscara) y `output1` de forma `1×32×S/4×S/4` (prototipos de máscara). NMS no está incluido en el grafo.

## Arquitectura y entrenamiento

Arquitectura YOLOv8-seg de Ultralytics: un backbone y cuello convolucionales tipo CSP que producen predicciones densas por ancla libre, más una cabeza de segmentación que genera 32 prototipos de máscara a resolución S/4 y coeficientes por instancia. El modelo se ajustó desde pesos preentrenados en COCO, con dos clases (`pothole`, `crack`).

Datos de entrenamiento: Potholes Detection Segmentation y Potholes and Roads Instance Segmentation (Roboflow Universe), CRACK500 y DeepCrack. No se indica el número de imágenes ni de épocas en la información disponible; el autor remite al repositorio de GitHub para el informe de entrenamiento y las licencias de los conjuntos. No se menciona RLHF, DPO ni decodificación especulativa (no aplican a este tipo de modelo).

## Capacidades

- Segmentación de instancias de dos clases: baches y grietas en imágenes de calzada.
- Detección con cajas delimitadoras y puntuaciones de confianza por objeto, además de máscaras binarias por instancia.
- Inferencia en el borde: las variantes `n` (14 MB) están pensadas para móvil y servidores pequeños; las `s` (47 MB) para el endpoint `/predict`.
- Múltiples resoluciones de entrada para equilibrar precisión y latencia (320 a 640).
- Exportación ONNX portable, ejecutable con ONNX Runtime en Python y en JavaScript (hay referencias de pre y post-procesado en `app/detector.py` y `app/static/js/yolo.js`).
- No incluye NMS en el modelo: el consumidor debe aplicar supresión de no máximos y decodificar máscaras a partir de `output0` y `output1`.
- No tiene capacidades de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Inspección viaria con vehículo: montar una cámara en un coche o dron y ejecutar `y8s_640.onnx` sobre fotogramas para inventariar baches y grietas con su área estimada a partir de la máscara, priorizando reparaciones por superficie dañada.
- Aplicación ciudadana de reportes: la variante `y8n_480.onnx` o `y8n_320.onnx` en el móvil permite validar la foto antes de subirla, reduciendo falsos positivos en el mapa en vivo de RoadWatch.
- Endpoint de servidor para crowdsourcing: `y8s_640.onnx` detrás de una API `/predict` procesa en lote imágenes recibidas de usuarios y devuelve máscaras y cajas para geolocalizar incidencias.
- Mantenimiento preventivo municipal: procesar archivos de cámaras de tráfico o de vehículos de barrido para generar series temporales de degradación por tramo y planificar el asfaltado.
- Monitorización en directo con recursos limitados: `y8n_416.onnx` sobre flujos de vídeo en un servidor modesto o en un dispositivo embebido, con latencia baja gracias a la entrada reducida.
- Análisis de grietas en proximidad: aunque el autor advierte que los conjuntos de grietas son fotos de cerca, las variantes `s` a 640 pueden usarse en inspección peatonal o con cámara cenital para clasificar severidad de fisuras.
- Integración en pipelines de mantenimiento: exportar las máscaras a GeoJSON o a un SIG para cruzar detecciones con el catastro de viales y abrir órdenes de trabajo.

## Benchmarks y rendimiento

mAP@50 de máscara en el conjunto de test (10 % reservado):

| Modelo | pothole | crack | global |
|---|---|---|---|
| YOLOv8s-seg | 0.806 | 0.537 | 0.672 |
| YOLOv8n-seg | 0.765 | 0.543 | 0.654 |

No se han publicado resultados de latencia, throughput ni de benchmarks adicionales (mAP@50:95, precisión/recall por clase) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de fichero, las variantes `n` (14 MB) caben en cualquier GPU consumer y en CPU, y las `s` (47 MB) requieren muy poca memoria adicional (del orden de cientos de MB con buffers de activación a 640×640).
- GPU recomendadas: no hay recomendaciones del autor; cualquier GPU con soporte ONNX Runtime (RTX 3060 o superior, A100, H100) es sobrada. La variante `n` está pensada para móvil y CPU.
- Cabe en GPU consumer: sí, en todas las variantes, incluidas GPUs de gama baja.
- Opciones de despliegue: ONNX Runtime (Python y JavaScript), integrable en servidores Node o en el navegador; no se mencionan vLLM, llama.cpp ni TGI (no aplican).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de categoría, los propios YOLOv8-seg preentrenados en COCO (Ultralytics) son la alternativa directa, pero no están especializados en baches y grietas; los resultados de la tabla anterior son la única referencia cuantitativa disponible.

## Limitaciones y advertencias

- El autor reconoce pocos datos de baches y que los conjuntos de grietas (CRACK500, DeepCrack) son fotografías de cerca, lo que puede degradar la detección de grietas en tomas a distancia o con perspectiva de vehículo.
- El rendimiento en grietas es claramente inferior al de baches (mAP@50 de 0.537–0.543 frente a 0.765–0.806).
- El modelo no incluye NMS; un post-procesado incorrecto produce detecciones duplicadas o máscaras mal alineadas.
- Licencia AGPL-3.0 heredada de Ultralytics YOLOv8: el uso en productos o servicios en red obliga a liberar el código fuente derivado; no es apta para integración en software propietario sin cumplir la AGPL.
- No hay información sobre sesgos, dominios de cámara, condiciones de iluminación o clima; el rendimiento fuera de las condiciones de entrenamiento es incierto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación externa ni mantenimiento demostrado.
- No se especifican versiones de ONNX Runtime compatibles ni requisitos de cuantización para despliegue en móvil.

## Enlaces

- Hugging Face: https://huggingface.co/atharvmitkari/roadwatch-models
- Repositorio de código, entrenamiento y pesos `best.pt`: https://github.com/atharv030602/ML_Assignment_Potholes-Crack-detection
- Conjuntos de datos citados: Potholes Detection Segmentation y Potholes and Roads Instance Segmentation (Roboflow Universe), CRACK500, DeepCrack (enlaces y licencias en el repositorio de GitHub).
