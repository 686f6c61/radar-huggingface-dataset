# anan19990108/yolo11n-cls-int8-onnx-tflite-qnn

## Resumen

`yolo11n-cls-int8-onnx-tflite-qnn` es un clasificador de imágenes derivado del checkpoint de clasificación YOLO11n de Ultralytics, exportado y cuantizado a INT8 en tres formatos: ONNX (con entrada de bytes sin signo), TFLite (INT8 con signo) y un contexto compilado de Qualcomm QNN para Linux AArch64. El modelo predice 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224 píxeles y está orientado a despliegue en dispositivos con aceleradores de Qualcomm (QCS8550, HTP), así como a ejecución portable en CPU mediante ONNX Runtime o LiteRT.

Lo relevante de esta ficha no es tanto el modelo base —una red de clasificación de la familia YOLO11 en su variante más pequeña, «n» de nano— como el empaquetado: el autor publica artefactos listos para producción con cuantización INT8, junto con scripts de ejemplo, un `config.json` que documenta el orden de clases, las reglas de redimensionado y recorte, y los formatos de tensor. El repositorio ocupa menos de 1 MB en total (los tres artefactos pesan en torno a 2,9 MiB cada uno), lo que facilita su integración en pipelines de inferencia en el borde.

El modelo se publica bajo licencia AGPL-3.0, heredada de Ultralytics, lo que condiciona su uso comercial. No es un modelo generativo ni multimodal: es un clasificador de imagen puro, sin capacidades de texto, tool calling ni razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (variante clasificación, red convolucional de Ultralytics) |
| Parametros totales | no disponible (el checkpoint base es YOLO11n-cls; no se publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | INT8 (ONNX con entrada uint8, TFLite con INT8 con signo, contexto QNN compilado) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de clase en inglés estándar de ImageNet) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (2,92 MiB), TFLite (2,88 MiB), QNN context.bin (2,89 MiB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint de clasificación `yolo11n-cls.pt` de Ultralytics (release v8.4.0). YOLO11n es la variante nano de la familia YOLO11, una red convolucional diseñada para clasificación de imágenes en el borde; en esta tarea recibe un recorte RGB de 224 × 224 y produce un vector de 1.000 logits correspondiente a las clases de ImageNet. No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento original ni si hubo etapas de ajuste fino o calibración adicionales más allá de la cuantización.

La innovación técnica destacable está en el proceso de cuantización y empaquetado. El autor documenta un flujo de reconstrucción reproducible (`examples/rebuild/README.md`) con huellas del checkpoint, entradas de calibración y programas de compilación. Se comparan tres rutas de ejecución: TFLite con delegado QNN, ONNX con QNN EP y QNN nativo, todas ejecutando el grafo neuronal en el HTP (Hexagon Tensor Processor) de Qualcomm, mientras que la decodificación JPEG, el recorte y el ranking se ejecutan en el host.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia cuantizada INT8 optimizada para aceleradores Qualcomm (HTP) y ejecución portable en CPU.
- Tres formatos de despliegue intercambiables: ONNX Runtime, LiteRT/TFLite y QNN nativo.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni multilingüismo.
- Soporte de entrada nativa (`rgb.raw`) y lectura de puntuaciones nativas para integración con `qnn-net-run`.

## Casos de uso

- Clasificación en dispositivos de borde con Qualcomm QCS8550: el contexto QNN compilado permite ejecutar el grafo en el HTP con latencias p95 de 2,0 ms (JPEG a Top-5), adecuado para cámaras inteligentes o sistemas embebidos con presupuesto de cómputo ajustado.
- Filtrado rápido de imágenes en pipelines de datos: el modelo ONNX de 2,92 MiB se integra en scripts Python para etiquetar o descartar imágenes antes de un procesamiento más costoso, con 64,0 % Top-1 y 87,6 % Top-5 sobre Imagenette.
- Clasificación en tiempo real en Linux AArch64: la ruta TFLite con delegado QNN alcanza 0,706 ms p95 de JPEG a Top-5, lo que permite procesar flujos de vídeo a alta frecuencia en placas compatibles.
- Prototipado portable en CPU: el ejemplo `classify.py` ejecuta ONNX en CPU sin necesidad de acelerador, útil para validar el pipeline antes de desplegar en hardware Qualcomm.
- Clasificación de recortes en aplicaciones de inventario o control de calidad: el modelo acepta recortes de 224 × 224 y devuelve las cinco etiquetas más probables, suficiente para tareas de categorización cerrada.
- Integración en sistemas de visión con LiteRT: el artefacto TFLite con INT8 con signo se puede desplegar en dispositivos Android o Linux con LiteRT y, opcionalmente, delegado QNN, manteniendo el mismo orden de clases documentado en `config.json`.
- Benchmarking de cuantización: el autor publica detalles de evaluación (`evaluation/results.json`) que permiten reproducir la comparativa entre FP32, TFLite QNN, ONNX QNN y QNN nativo.

## Benchmarks y rendimiento

Evaluación sobre 500 imágenes de Imagenette (diez clases, manteniendo la salida completa de 1.000 clases) en Linux, con el grafo neuronal en HTP y la decodificación/recorte/ranking en host. Los tiempos excluyen lecturas de fichero e inicialización del modelo.

| Runtime | Top-1 | Top-5 | JPEG a Top-5 p95 | Qualcomm default p95 |
|---|---:|---:|---:|---:|
| TFLite QNN delegate | 64,2 % | 89,2 % | 0,706 ms | 0,789 ms |
| ONNX QNN EP | 64,0 % | 87,6 % | 0,744 ms | 0,914 ms |
| QNN native | 64,0 % | 87,6 % | 2,012 ms | 2,327 ms |
| FP32 export (referencia) | 62,6 % | 87,6 % | no disponible | no disponible |

La línea base es una reconstrucción del flujo W8A8 por defecto de Qualcomm AI Hub a partir de los mismos pesos y 400 imágenes de entrenamiento. Ambos brazos usaron la misma placa Linux, orden de imágenes y afinidad de CPU.

## Requisitos de hardware

- VRAM/RAM estimada: los artefactos pesan entre 2,88 y 2,92 MiB, por lo que el modelo cabe holgadamente en cualquier dispositivo; el consumo real de memoria depende del runtime y del tamaño de lote.
- GPU/aceleradores recomendados: Qualcomm QCS8550 (HTP) para las rutas QNN y TFLite con delegado QNN; el ONNX también se ha probado con QNN EP en Linux.
- Cabe en GPU de consumo: no se han publicado pruebas en GPU de consumo (RTX 4090, etc.); el ejemplo por defecto ejecuta ONNX en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o QNN EP), LiteRT/TFLite (con o sin delegado QNN) y QNN nativo con `qnn-net-run` (QAIRT 2.47.0, Linux AArch64).
- Latencia: 0,706 ms p95 (TFLite QNN) y 0,744 ms p95 (ONNX QNN EP) de JPEG a Top-5 en la placa evaluada; 2,012 ms p95 en QNN nativo.
- Throughput: no disponible de forma explícita; puede derivarse de las latencias p95 anteriores en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 (Imagenette, 1.000 clases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo11n-cls-int8 (este) | no disponible (YOLO11n-cls) | no aplica | 64,2 % (TFLite QNN) | AGPL-3.0 | Hugging Face |
| yolo11n-cls FP32 (Ultralytics) | no disponible | no aplica | 62,6 % | AGPL-3.0 | Ultralytics |
| Baseline W8A8 Qualcomm AI Hub | no disponible | no aplica | no disponible | según Ultralytics | Qualcomm AI Hub |

No se dispone de datos de benchmarks de otros clasificadores comparables (por ejemplo, ResNet-50 INT8 o MobileNetV3) en la información proporcionada, por lo que la comparativa se limita a las variantes del propio modelo y a la línea base documentada por el autor.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial puede requerir cumplir obligaciones de copyleft o adquirir una licencia comercial de Ultralytics; conviene revisar los términos antes de integrarlo en productos propietarios.
- Modelo de clasificación cerrado a 1.000 clases de ImageNet: no generaliza a categorías fuera de ese conjunto ni ofrece detección, segmentación ni localización.
- Riesgo de alucinación de etiquetas: al ser un clasificador, siempre devuelve una de las 1.000 clases con una probabilidad, incluso ante entradas fuera de dominio; es necesario aplicar umbrales de confianza.
- Precisión moderada: 64,2 % Top-1 en Imagenette con la salida completa de 1.000 clases; no es adecuado para tareas que exijan alta precisión sin verificación posterior.
- Dependencia de hardware Qualcomm para las rutas más rápidas: las latencias de 0,7 ms p95 solo se han medido con QNN en HTP; en CPU el rendimiento será sustancialmente menor y no se ha publicado.
- Entrada fija de 224 × 224 RGB: cualquier integración debe respetar las reglas de redimensionado y recorte documentadas en `config.json`; no se documentan variantes de resolución.
- Sin información sobre sesgos: no se han publicado análisis de sesgo por clase, demografía o dominio.
- Compatibilidad de runtime: la ruta QNN nativa requiere QAIRT 2.47.0 y Linux AArch64; versiones distintas pueden no ser compatibles.
- Repositorio con muy poca tracción (29 descargas, 0 likes) y sin validación externa conocida; conviene reproducir la evaluación antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolo11n-cls-int8-onnx-tflite-qnn
- Descarga ONNX: https://huggingface.co/anan19990108/yolo11n-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx
- Descarga TFLite: https://huggingface.co/anan19990108/yolo11n-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite
- Descarga QNN context: https://huggingface.co/anan19990108/yolo11n-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin
- Checkpoint base YOLO11n-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo11n-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Repositorio Ultralytics: https://github.com/ultralytics
