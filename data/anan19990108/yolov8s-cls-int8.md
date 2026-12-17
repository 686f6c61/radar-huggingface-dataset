# anan19990108/yolov8s-cls-int8

## Resumen

YOLOv8s-cls-int8 es un paquete de modelos de clasificación de imágenes derivado del checkpoint oficial de clasificación YOLOv8s de Ultralytics, cuantizado a INT8 y exportado a tres formatos: ONNX, TFLite y un contexto nativo compilado para el backend HTP de Qualcomm (QNN). El modelo predice las 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224 píxeles. Lo publica el usuario anan19990108 en Hugging Face bajo licencia AGPL-3.0.

El interés del paquete reside en que ofrece una única cadena de cuantización verificada con precisión medida frente al modelo FP32 original en tres distribuciones de evaluación, junto con latencias medidas en hardware Qualcomm Linux AArch64 (SoC ID 603, QAIRT 2.47.0). Los tres artefactos pesan en torno a 6,2-6,3 MiB, lo que lo hace adecuado para despliegue en dispositivos con recursos limitados.

No se trata de un modelo de lenguaje: es un clasificador de imágenes convolucional, por lo que no dispone de contexto textual, capacidades de generación ni soporte multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s de clasificación (red convolucional, checkpoint oficial Ultralytics) |
| Parametros totales | no disponible (pesos INT8 de ~6,26 MiB por artefacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (post-training quantization) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite (LiteRT) y contexto QNN nativo (context.bin) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint oficial de clasificación `yolov8s-cls.pt` de Ultralytics (v8.4.0). La arquitectura es la red de clasificación YOLOv8s, que procesa un recorte RGB de 224 × 224 y produce puntuaciones para las 1.000 clases de ImageNet. Sobre ese checkpoint se aplican transformaciones de grafo y una receta de calibración determinista para cuantizar a INT8, tal como se documenta en el ejemplo `examples/rebuild/README.md` del repositorio.

No se proporcionan datos sobre el conjunto de entrenamiento original (número de tokens no aplica; número de imágenes, composición del dataset o técnicas de aumento no están disponibles en la información). La cuantización se valida comparando la precisión de cada runtime INT8 (ONNX, TFLite y nativo) frente al modelo FP32 sobre los mismos recortes RGB. Los hashes del checkpoint están en `config.json`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y contexto QNN nativo sobre HTP.
- Salida de las cinco etiquetas y probabilidades con mayor puntuación (ejemplo `examples/classify.py`).
- Ejecución en CPU para el ejemplo Python (ONNX/TFLite) y en HTP para el contexto nativo.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en dispositivos Qualcomm Linux AArch64: el paquete incluye un contexto QNN compilado para SoC ID 603 con QAIRT 2.47.0, lo que permite ejecutar la inferencia en el HTP con latencias p95 por debajo de 1 ms en los runtimes ONNX y TFLite.
- Pipelines de visión en el borde con presupuesto de memoria reducido: cada artefacto ocupa ~6,26 MiB en INT8, adecuado para dispositivos embebidos donde un modelo FP32 no cabría.
- Preprocesado y etiquetado automático de lotes de imágenes: el ejemplo `classify.py` procesa un JPEG y devuelve las cinco clases más probables, útil para triaje rápido de datasets.
- Integración en aplicaciones LiteRT/TFLite existentes: el delegado QNN permite sustituir un clasificador FP32 por esta versión INT8 manteniendo la precisión dentro de un punto porcentual.
- Validación de cuantización en producción: el paquete incluye `evaluation/results.json` con auditorías de precisión y checksums, útil para verificar que un despliegue INT8 no degrada la precisión esperada.
- Prototipado de clasificación ImageNet en CPU: el ejemplo Python funciona en CPU sin necesidad de hardware Qualcomm, lo que facilita pruebas locales antes de desplegar en el HTP.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos (medido el 2026-12-10):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 61,05% / 82,95% | 60,37% / 82,17% | 60,52% / 82,28% | 60,37% / 82,17% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 70,22% / 90,42% | 70,19% / 89,42% | 70,07% / 89,65% | 70,19% / 89,42% |
| ImageNetV2 TopImages (confirmación disjunta final) | 3869 | 79,14% / 95,66% | 78,75% / 95,32% | 78,73% / 95,32% | 78,75% / 95,32% |

Latencia Linux (JPEG a top-5, p95, mediana de cuatro mediciones, 500 imágenes por ejecución, 224 × 224, afinidad de CPU fija):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 0,817 ms | 0,973 ms | 16,06% |
| TFLite QNN delegate | 0,763 ms | 0,841 ms | 9,21% |
| QNN nativo | 2,095 ms | 2,379 ms | 11,93% |

La referencia es el mismo checkpoint cuantizado con el flujo PTQ train400 por defecto de Qualcomm, reconstruido para la comparación. El tiempo incluye decodificación JPEG en memoria, redimensionado/recorte, empaquetado, inferencia en HTP y ranking; excluye lecturas de fichero e inicialización. El autor advierte que estas mediciones no sustituyen el benchmark oficial de validación de ImageNet y que el solapamiento con el conjunto de entrenamiento es desconocido.

## Requisitos de hardware

- VRAM/tamaño: cada artefacto INT8 ocupa ~6,26 MiB (ONNX y TFLite) y ~6,23 MiB (context.bin), por lo que cabe en cualquier dispositivo con unos pocos MiB de memoria libre.
- GPU recomendadas: no se reportan requisitos de GPU; el despliegue medido es en CPU (ejemplo Python) y en el HTP de Qualcomm (SoC ID 603, QAIRT 2.47.0).
- Cabe en GPU de consumo: no aplica ni se documenta; el modelo está orientado a CPU y aceleradores HTP.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, y QNN nativo mediante `examples/run-native.sh` con el runtime QNN.
- Latencia y throughput: p95 de 0,763-0,817 ms en ONNX/TFLite QNN y 2,095 ms en nativo (ver tabla de benchmarks). Consumo, térmica y memoria no están medidos.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El único punto de comparación documentado es el propio checkpoint FP32 de YOLOv8s-cls y la referencia PTQ train400 de Qualcomm, cuyos resultados aparecen en las tablas de benchmarks.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft para uso comercial y distribución; hay que revisar también la licencia de Ultralytics.
- Precisión evaluada solo en ImageNetV2 y subconjuntos disjuntos; el solapamiento con el conjunto de entrenamiento es desconocido y las mediciones no sustituyen el benchmark oficial de ImageNet.
- El contexto nativo está compilado para una plataforma concreta (Linux AArch64, SoC ID 603, QAIRT 2.47.0); no es portable a otros SoC sin recompilación.
- Consumo energético, comportamiento térmico y uso de memoria no están medidos.
- Al ser un clasificador de 1.000 clases fijas, no generaliza a categorías fuera de ImageNet ni ofrece detección, segmentación o descripción textual.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre robustez ante distribuciones fuera de ImageNetV2.
- El repositorio figura con tamaño 0.0 GB en los metadatos de Hugging Face, aunque los artefactos declarados pesan ~6,2 MiB cada uno; conviene verificar las descargas.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov8s-cls-int8
- Checkpoint oficial YOLOv8s-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8s-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Descarga ONNX: https://huggingface.co/anan19990108/yolov8s-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/yolov8s-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolov8s-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
