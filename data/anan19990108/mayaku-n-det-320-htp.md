# anan19990108/mayaku-n-det-320-htp

## Resumen

Mayaku Nano Detection 320 es un modelo de detección de objetos de la familia Mayaku, publicado por el usuario anan19990108 a partir del checkpoint `mayaku-n-det.pth` del zoo de modelos de Datamarkin (revisión 2026-11-03). Detecta las 365 categorías del conjunto Objects365 a partir de una imagen RGB de 320 × 320 píxeles y se distribuye empaquetado en varios formatos de despliegue: ONNX FP32, TFLite (referencia FP16 e INT8 W8A8) y un contexto QNN compilado para el HTP v73 del SoC Qualcomm QCS8550.

El interés del paquete no reside en la arquitectura del detector en sí (no se documenta en la model card), sino en la cadena de exportación y cuantización para hardware heterogéneo: el mismo modelo se ofrece en una versión de referencia de 21,10 MB para CPU, una versión INT8 de 5,74 MB para Linux aarch64 con delegado QNN y una variante "pool-optimized" de 5,69 MB con el mismo resultado numérico byte a byte. El preprocesado y la NMS se ejecutan en el host, no dentro del grafo.

Es relevante para desarrolladores que necesitan un detector compacto y desplegable en dispositivos Qualcomm (robótica, edge computing, Android) con métricas de latencia medidas sobre hardware real: el paquete incluye resultados de AP y tiempos de `Invoke` en subconjuntos de COCO val2017.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (detector de objetos; la model card no describe la topología) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada fija de 320 × 320 RGB) |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (TFLite referencia, pesos FP16 con E/S FP32), INT8 W8A8 (TFLite, E/S FP32) |
| Idiomas soportados | No aplica (modelo de visión sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, QNN context binary (`context_qnn.bin`) |
| Tarea | Object detection (365 clases de Objects365) |
| Resolución de entrada | 320 × 320 RGB |
| Tamano del repositorio | 0,1 GB |
| Descargas | 183 |
| Modelo base | `anan19990108/mayaku-n-det-htp-onnx-tflite-qnn` |

Artefactos publicados:

| Formato | Fichero | Tamano | Precision y compatibilidad |
|---|---|---|---|
| ONNX FP32 | `onnx/model.onnx` | 21,10 MB | ONNX Runtime CPU |
| TFLite referencia | `tflite/model.tflite` | 10,59 MB | Pesos FP16, E/S FP32; CPU; requiere delegado QNN para HTP |
| QNN context | `qnn/qcs8550-android-qairt2.47/context_qnn.bin` | 11,61 MB | Android, QCS8550 HTP v73, QAIRT 2.47 |
| TFLite INT8 | `tflite/model_int8.tflite` | 5,74 MB | W8A8, E/S FP32; Linux aarch64, QCS8550 HTP v73, QAIRT 2.47.0.260601, TFLite C 2.11.1 con delegado QNN |
| TFLite INT8 pool-optimized | `tflite/model_pool_optimized_int8.tflite` | 5,69 MB | W8A8, E/S FP32; Linux aarch64, HTP v73, QAIRT 2.47.0.260601 con delegado QNN de TFLite |

## Arquitectura y entrenamiento

La model card no proporciona detalles de la arquitectura interna del detector: no se indica si es una CNN, un transformer de visión o un híbrido, ni el número de parámetros, capas o cabezas. Tampoco se documenta el proceso de entrenamiento: no hay información sobre el número de imágenes, la composición del dataset de entrenamiento, técnicas de aumento de datos ni si se empleó destilación o ajuste fino sobre el checkpoint original.

Lo que sí se documenta es la cadena de conversión y cuantización. El checkpoint de origen es `mayaku-n-det.pth` del zoo de Datamarkin (revisión 2026-11-03, Apache-2.0), y la exportación a 320 píxeles deriva de una build previa a 640 píxeles (`anan19990108/mayaku-n-det-htp-onnx-tflite-qnn`). La cuantización INT8 es W8A8 con entradas y salidas en FP32, lo que permite mantener el preprocesado y la NMS en el host sin cambios. La variante pool-optimized reduce el tamaño en 0,05 MB y, según la evaluación del autor, produce salidas byte a byte idénticas a la versión de comparación en las 128 imágenes evaluadas. El repositorio incluye `SHA256SUMS`, `LICENSE`, `NOTICE` y `THIRD_PARTY_LICENSES.txt`, además de un `config.json` con la especificación de entrada/salida y postprocesado.

## Capacidades

- Detección de objetos en 365 categorías del conjunto Objects365 sobre imágenes RGB de 320 × 320.
- Salida de cajas delimitadoras, puntuaciones de confianza e identificadores de clase; el ejemplo de inferencia en ONNX CPU escribe esos tres campos en un JSON (`detections.json`).
- Preprocesado y NMS en el host, lo que facilita integrar el modelo en pipelines existentes sin reimplementar la lógica de postprocesado dentro del grafo.
- Ejecución en CPU mediante ONNX Runtime y en aceleradores Qualcomm HTP v73 (QCS8550) mediante el delegado QNN de TFLite o el contexto QNN precompilado.
- Soporte de cuantización INT8 W8A8 con E/S FP32 para despliegue en Linux aarch64.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni multilingüismo: es exclusivamente un detector de objetos.

## Casos de uso

- Detección de objetos en dispositivos edge con Qualcomm QCS8550: el paquete incluye un `context_qnn.bin` compilado para HTP v73 y QAIRT 2.47, de modo que puede desplegarse directamente en Android o Linux aarch64 sin pasar por el compilador de QNN en el dispositivo.
- Inspección visual en línea de producción: con 0,890 ms de mediana en `Invoke` para la versión INT8 sobre HTP, el modelo admite cámaras industriales a decenas de fotogramas por segundo siempre que el preprocesado y la NMS en el host no dominen el presupuesto de latencia.
- Vigilancia y análisis de vídeo en el borde: la ventana de 320 × 320 reduce el coste de cómputo y permite procesar flujos de vídeo en SoCs de bajo consumo, a costa de menor precisión en objetos pequeños.
- Prototipado rápido en CPU: la versión ONNX FP32 de 21,10 MB se ejecuta con ONNX Runtime sin GPU ni acelerador, lo que sirve para validar pipelines de datos y umbrales de confianza antes de pasar a la build INT8.
- Sistemas de conteo y clasificación de categorías Objects365: al cubrir 365 clases, puede emplearse en tareas de inventario, señalización o análisis de escenas donde el vocabulario de COCO (80 clases) resulta insuficiente.
- Integración en aplicaciones Android: el contexto QNN para Android y los ejemplos flotantes del repositorio permiten incorporar el detector a una app nativa con el delegado QNN, manteniendo el postprocesado en Java/Kotlin o en código nativo del host.
- Evaluación comparativa de cuantización: el repositorio publica resultados de AP y latencia para las variantes flotante e INT8 sobre el mismo subconjunto de 100 imágenes, lo que lo convierte en una referencia útil para medir la pérdida de precisión de W8A8 en un detector real.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el mismo subconjunto de 100 imágenes de COCO val2017, restringido a las 69 clases compartidas con Objects365. Tiempos de `Invoke` en TFLite sobre HTP de Linux, con 10 calentamientos:

| Variante | AP | AP50 | AP75 | Invoke p50 / p95 (ms) |
|---|---|---|---|---|
| Línea base flotante | 0,3179 | 0,4392 | 0,3549 | 1,397 / 1,426 |
| INT8 completa | 0,3165 | 0,4299 | 0,3407 | 0,890 / 0,932 |

Variante pool-optimized INT8, sobre 128 imágenes reservadas de COCO val2017:

| Metrica | Valor |
|---|---|
| AP | 0,2859 |
| AP75 | 0,3169 |
| Salidas HTP idénticas byte a byte a la versión de comparación | 128 de 128 |
| Invoke p95 medio (comparación ABBA) | 0,868 ms frente a 0,907 ms (4,32 % menor) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, mAP completo sobre Objects365 val) en la información disponible. Los resultados de la tabla anterior corresponden a subconjuntos reducidos y deben interpretarse como medidas internas del autor, no como comparaciones homogéneas con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo está pensado para CPU y aceleradores integrados. El fichero ONNX FP32 ocupa 21,10 MB, la build TFLite FP16 10,59 MB y las builds INT8 entre 5,69 y 5,74 MB, por lo que el peso en memoria es reducido.
- GPU recomendadas: no se documenta soporte de GPU. Las rutas publicadas son ONNX Runtime CPU, TFLite CPU y el HTP v73 del Qualcomm QCS8550.
- Cabe en GPU de consumo: no hay información sobre ejecución en GPU de consumo; la model card no menciona CUDA, ROCm ni Metal.
- Opciones de despliegue: ONNX Runtime (CPU), TFLite C 2.11.1 con delegado QNN, QAIRT 2.47/2.47.0.260601 para el contexto QNN, y el paquete `ai-edge-litert` para la ruta TFLite en Python.
- Latencia y throughput: `Invoke` p50/p95 de 1,397/1,426 ms en flotante y 0,890/0,932 ms en INT8 sobre HTP de Linux; la variante pool-optimized baja el p95 medio de 0,907 a 0,868 ms. No se publica throughput en imágenes por segundo ni latencias de extremo a extremo incluyendo preprocesado y NMS.
- Requisitos de plataforma: la build INT8 y el contexto QNN están atados a QCS8550 con HTP v73 y a versiones concretas de QAIRT (2.47 y 2.47.0.260601) y TFLite C (2.11.1); el contexto QNN de Android está compilado para QAIRT 2.47.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros detectores en la información proporcionada. La model card no incluye comparaciones frente a alternativas como YOLO, SSD, EfficientDet ni otros detectores de la familia Mayaku, y las métricas publicadas corresponden a subconjuntos propios que no son directamente equiparables a los benchmarks estándar de esos modelos. Cualquier comparación numérica requeriría ejecutar los modelos sobre el mismo conjunto de evaluación.

## Limitaciones y advertencias

- La arquitectura y el número de parámetros no están documentados, lo que dificulta estimar el coste computacional teórico o comparar con otros detectores.
- La evaluación publicada se limita a subconjuntos de 100 y 128 imágenes de COCO val2017 restringidos a las 69 clases compartidas con Objects365; no hay métricas sobre el conjunto completo de Objects365 ni sobre dominios distintos de COCO.
- La resolución de entrada de 320 × 320 limita la detección de objetos pequeños; no se publica un desglose de AP por tamaño de objeto.
- Las builds INT8 y el contexto QNN están acopladas a hardware y versiones de software concretas (QCS8550, HTP v73, QAIRT 2.47/2.47.0.260601, TFLite C 2.11.1); cambiar de SoC o de versión de QAIRT puede invalidar el contexto compilado.
- El preprocesado y la NMS se ejecutan en el host, de modo que la latencia de extremo a extremo será mayor que los tiempos de `Invoke` publicados.
- La cuantización INT8 introduce una pérdida de precisión medible: AP pasa de 0,3179 a 0,3165 y AP75 de 0,3549 a 0,3407 en el subconjunto de 100 imágenes.
- La variante pool-optimized se evaluó sobre un subconjunto distinto (128 imágenes) con AP 0,2859, por lo que sus métricas no son directamente comparables con las de la tabla de 100 imágenes.
- No se documentan sesgos del modelo ni el desglose demográfico o de dominio del dataset de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio incluye `NOTICE` y `THIRD_PARTY_LICENSES.txt` que deben revisarse antes de redistribuir el paquete.
- El autor indica que la descarga directa original del checkpoint `mayaku-n-det.pth` no estaba disponible en el momento de la verificación; la procedencia se apoya en un manifiesto archivado y en el SHA-256 recogido en `evaluation/results.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/mayaku-n-det-320-htp
- Modelo base (exportación a 640): https://huggingface.co/anan19990108/mayaku-n-det-htp-onnx-tflite-qnn
- Repositorio de origen (Datamarkin Mayaku model zoo): https://github.com/emrahnazif/mayaku#models
- Fichero ONNX FP32: https://huggingface.co/anan19990108/mayaku-n-det-320-htp-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Fichero TFLite de referencia: https://huggingface.co/anan19990108/mayaku-n-det-320-htp-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Contexto QNN para Android: https://huggingface.co/anan19990108/mayaku-n-det-320-htp-onnx-tflite-qnn/resolve/main/qnn/qcs8550-android-qairt2.47/context_qnn.bin?download=true
- TFLite INT8: https://huggingface.co/anan19990108/mayaku-n-det-320-htp-onnx-tflite-qnn/resolve/main/tflite/model_int8.tflite?download=true
- TFLite INT8 pool-optimized: https://huggingface.co/anan19990108/mayaku-n-det-320-htp-onnx-tflite-qnn/resolve/main/tflite/model_pool_optimized_int8.tflite?download=true
- Resultados completos de evaluación: https://huggingface.co/anan19990108/mayaku-n-det-320-htp-onnx-tflite-qnn/blob/eafc862d4f45c9d9de9eb7a95747c3b163e0b260/README.md
