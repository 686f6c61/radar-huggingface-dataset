# iaac-maai/concrete-evidence-rebar

## Resumen

El modelo `concrete-evidence-rebar` es un modelo de segmentación de instancias basado en Ultralytics YOLOv8n-seg, desarrollado por el equipo Concrete Evidence del IAAC MaAI (AAD Research Studio 03, 2026). Su propósito es detectar y segmentar armaduras de columnas de hormigón armado (barras longitudinales, estribos y ganchos) a partir de una fotografía tomada con un teléfono móvil antes del vertido del hormigón, para que la aplicación Concrete Evidence pueda medir cada barra y compararla con el despiece y las normas Eurocode 8 y Eurocode 2.

El modelo se distribuye en formato ONNX (`best.onnx`, 13,8 MB) para ejecutarse con `onnxruntime` en CPU sin necesidad de PyTorch, lo que facilita su integración en aplicaciones móviles o servidores ligeros. La versión actual (v4, entrenada el 2 de diciembre de 2026) sustituye a la v1 del 23 de noviembre de 2026 y amplía el conjunto de datos a 2.760 imágenes reales y sintéticas con cuatro clases: `bar`, `hook_135`, `hook_90` y `stirrup`.

La relevancia del modelo radica en su aplicación práctica en obra: permite verificar la colocación de armaduras antes del vertido mediante una simple foto, reduciendo errores de ejecución y la necesidad de inspecciones manuales costosas. Su licencia AGPL-3.0, heredada de Ultralytics YOLOv8, condiciona su uso en productos propietarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLOv8n-seg (instance segmentation) |
| Parámetros totales | 3,4 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible (solo se distribuye ONNX en precisión original) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`best.onnx`, 13,8 MB, opset 12, sin NMS integrada) y PyTorch Ultralytics (`best_v4.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv8n-seg de Ultralytics, una red de segmentación de instancias de tipo one-stage con backbone CSPDarknet ligero, cuello PAN-FPN y cabezas de detección y máscaras desacopladas. La entrada es fija de 1 × 3 × 640 × 640 píxeles en ONNX (opset 12, sin NMS integrada en el grafo). El modelo se afinó desde la versión v2 en Kaggle con GPU T4, usando AdamW con `lr0` 0,0002, schedule coseno plano (`lrf` 0,5, sin warm-up), `imgsz` 640, batch 8, 60 épocas, paciencia 25 y semilla 0; la mejor época fue la 50.

El conjunto de datos de entrenamiento consta de 2.760 imágenes (2.138 train / 215 valid / 407 test) procedentes del proyecto Roboflow `concrete-evidence-column-cages` versión 3. Las fuentes incluyen los datasets públicos `roomsegment/rebar-seg` y `sitevision-tnmlg/rebar-3dl2l` (CC BY 4.0), fotos reales de obra cedidas por sus autores solo para investigación, fotos web de licencia abierta (Wikimedia Commons / Flickr) y renders sintéticos propios generados con pyrender (solo en train). Antes del entrenamiento se reclasificaron como `stirrup` los contornos de `bar` claramente doblados en train y valid, y se corrigieron a mano las 25 fotos de test con ese error. Las clases `hook_135` y `hook_90` no tienen ejemplos de entrenamiento, por lo que el modelo no detecta ganchos.

## Capacidades

- Segmentación de instancias de barras longitudinales (`bar`) y estribos (`stirrup`) en fotografías de columnas de hormigón armado.
- Detección de cajas delimitadoras y máscaras por instancia para cada elemento detectado.
- Clasificación en cuatro clases declaradas (`bar`, `hook_135`, `hook_90`, `stirrup`), aunque las dos clases de gancho no se detectan por falta de ejemplos de entrenamiento.
- Inferencia en CPU mediante `onnxruntime`, sin dependencia de PyTorch, con entrada fija de 640 × 640.
- Integración con la aplicación Concrete Evidence, que renombra `stirrup` a `tie` mediante `CLASS_RENAME=stirrup=tie` y mide cada barra (polilínea de eje, escala en mm a partir de marcadores o diámetro) frente al despiece y a Eurocode 8 / Eurocode 2.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Verificación de armaduras antes del vertido en obra: el modelo segmenta barras y estribos en una foto de móvil y la app mide cada elemento frente al despiece y a Eurocode 8 / Eurocode 2, permitiendo confirmar o rechazar cada defecto antes del hormigonado.
- Inspección remota de columnas: un técnico fotografía la columna y el modelo, ejecutado en CPU con `onnxruntime`, devuelve cajas, clases y contornos de máscara que la app convierte en mediciones sin necesidad de GPU ni de conexión a un servidor pesado.
- Control de calidad en prefabricación: en talleres de ferralla o prefabricados, el modelo puede procesar lotes de fotos de jaulas de columnas para detectar barras faltantes o mal colocadas antes del montaje.
- Documentación de obra: el modelo genera anotaciones automáticas de barras y estribos que sirven como registro visual trazable de la armadura colocada en cada columna.
- Integración en pipelines de inspección asistida: al ejecutarse como ONNX con `onnxruntime`, puede incrustarse en servidores ligeros o aplicaciones móviles que procesen fotos de campo y presenten sugerencias al operario para su confirmación.
- Investigación y docencia en construcción: el modelo y su conjunto de datos permiten estudiar la detección automática de armaduras y comparar resultados con otros detectores de segmentación de instancias en el dominio de la construcción.
- Detección preliminar de estribos: aunque sus máscaras son aproximadas, la detección por caja (Box mAP50 0,578) permite localizar estribos en la imagen como paso previo a una revisión manual.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test corregido (407 fotos reales no vistas en entrenamiento):

| Clase | Instancias | Mask P | Mask R | Mask mAP50 | Mask mAP50-95 | Box mAP50 |
|---|---|---|---|---|---|---|
| all | 3.501 | 0,626 | 0,460 | 0,455 | 0,189 | 0,678 |
| bar | 2.823 | 0,793 | 0,624 | 0,679 | 0,320 | 0,779 |
| stirrup | 678 | 0,459 | 0,296 | 0,231 | 0,057 | 0,578 |

El conjunto de test es más grande y difícil que el de la v1 (63 fotos, solo barras), por lo que los números no son directamente comparables con la ficha anterior. En la práctica, se detectan aproximadamente 6 de cada 10 barras y alrededor de 8 de cada 10 contornos de barra corresponden a barras reales. Los estribos se localizan mucho mejor como cajas (0,578) que como contornos finos (0,231).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 3,4 M de parámetros y entrada 640 × 640, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse en CPU con `onnxruntime`, por lo que no requiere GPU dedicada.
- Cabe en GPU consumer: sí, con amplio margen (peso ONNX de 13,8 MB).
- Opciones de despliegue: `onnxruntime` (CPU, sin PyTorch) mediante el módulo `concrete_evidence/onnx_seg.py` del repositorio del proyecto; también puede cargarse con Ultralytics usando `best_v4.pt`. El servidor del proyecto se configura con `MODEL_REPO=iaac-maai/concrete-evidence-rebar`, `MODEL_FILE=best.onnx` y `CLASS_RENAME=stirrup=tie`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de la misma familia, el propio autor menciona la versión v1 (23 de noviembre de 2026), entrenada solo con barras y evaluada sobre 63 fotos, cuyos resultados no son comparables directamente con los de la v4 por diferencias en el conjunto de test. No se dispone de datos de otros modelos de segmentación de armaduras para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Los contornos de estribo son aproximados: el modelo suele localizar el estribo, pero su máscara pierde partes de la barra fina doblada.
- Los ganchos no se detectan ni se puntúan: las clases `hook_135` y `hook_90` no tienen ejemplos de entrenamiento; el etiquetado ha comenzado y se añadirán en una versión posterior.
- Las jaulas lejanas rinden peor: las barras finas y los solapamientos numerosos reducen el recall.
- El desorden confunde al modelo: tubos de andamio y objetos rectos similares pueden segmentarse como barras.
- Todos los resultados son sugerencias: en la aplicación, una persona confirma o rechaza cada defecto antes del vertido.
- Diferencias entre ONNX y PyTorch: el padding fijo de 640 × 640 en ONNX frente al padding mínimo en PyTorch provoca pequeñas diferencias en el recuento de barras (comprobado en 3 fotos a conf 0,25: 8/7, 16/16 y 4/3 barras PT/ONNX).
- Licencia AGPL-3.0 (heredada de Ultralytics YOLOv8): impone obligaciones de copyleft que afectan al uso en productos propietarios; debe revisarse antes de un despliegue comercial.
- Datos de entrenamiento: parte de las fotos reales de obra se usaron con permiso de sus autores solo para investigación y no se redistribuyen; el repositorio no almacena fotos de entrenamiento.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/concrete-evidence-rebar
- Dataset `roomsegment/rebar-seg` (Roboflow): https://universe.roboflow.com/roomsegment/rebar-seg
- Dataset `sitevision-tnmlg/rebar-3dl2l` (Roboflow): https://universe.roboflow.com/sitevision-tnmlg/rebar-3dl2l
- Proyecto Roboflow `concrete-evidence-column-cages` (versión 3): no disponible como enlace directo en la información proporcionada
- Repositorio del proyecto Concrete Evidence (módulo `concrete_evidence/onnx_seg.py`): no disponible como enlace directo en la información proporcionada
