# anan19990108/yolov5l-cls-int8-onnx-tflite-qnn

## Resumen

El modelo `anan19990108/yolov5l-cls-int8-onnx-tflite-qnn` es un paquete de clasificación de imágenes derivado del checkpoint oficial `yolov5l-cls.pt` de Ultralytics, cuantizado a INT8 y exportado a tres formatos: ONNX, TFLite y un contexto nativo compilado para el backend QNN HTP de Qualcomm. Clasifica 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224 píxeles. Lo publica el usuario `anan19990108` y está pensado para despliegue en SoCs Qualcomm con aceleración HTP.

La relevancia del paquete reside en que ofrece una cadena de cuantización reproducible (receta PTQ determinista, transformaciones de grafo documentadas y hashes de checkpoint en `config.json`) con tres runtimes verificados sobre el mismo checkpoint. Los datos publicados muestran que la cuantización INT8 mantiene la precisión dentro de un punto porcentual respecto a FP32 en Top-1 y Top-5 sobre ImageNetV2, y que las latencias p95 extremo a extremo (JPEG a top-5) se sitúan entre 1,42 ms y 3,52 ms según el runtime en el hardware de referencia Linux AArch64.

Es un artefacto de despliegue, no un modelo entrenado desde cero: no hay información sobre datos de entrenamiento propios, y toda la precisión depende del checkpoint original de YOLOv5l clasificador. El tamaño del repositorio es de 0,1 GB y cada artefacto pesa alrededor de 25,6-25,8 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN YOLOv5l en modo clasificación (derivada de `yolov5l-cls.pt`); grafo cuantizado INT8 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (PTQ determinista, calibración documentada); FP32 solo como referencia de evaluación |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés de ImageNet) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (25,78 MiB), TFLite (25,82 MiB), contexto QNN nativo `context.bin` (25,61 MiB) |

## Arquitectura y entrenamiento

El modelo es una red convolucional YOLOv5l configurada para clasificación de imagen única, no para detección. Toma un recorte RGB de 224 × 224 y produce un vector de 1.000 logits/probabilidades correspondientes a las clases de ImageNet. El paquete no entrena pesos nuevos: parte del checkpoint oficial `yolov5l-cls.pt` (release v7.0 de Ultralytics) y aplica transformaciones de grafo y cuantización post-entrenamiento (PTQ) para generar los tres artefactos.

La innovación técnica está en la cadena de exportación y en la reproducibilidad: `config.json` documenta etiquetas, preprocesado, layouts de tensor y codificación de probabilidades; el directorio `examples/rebuild/` incluye las transformaciones de grafo y la receta de calibración determinista; y los hashes del checkpoint están registrados en `config.json`. La normalización de ImageNet se ejecuta dentro del grafo INT8. Los layouts difieren entre runtimes: ONNX y nativo usan uint8 RGB NCHW, mientras que TFLite usa int8 RGB NHWC. El recorte con Pillow difiere ligeramente del recorte legacy con OpenCV usado aguas arriba. No se proporcionan datos sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO), ya que corresponde al checkpoint de Ultralytics.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y contexto nativo QNN HTP.
- Preprocesado integrado: normalización de ImageNet dentro del grafo INT8 y decodificación JPEG en memoria incluida en las mediciones de latencia.
- Ejecución en CPU para el ejemplo Python (ONNX/TFLite) y en HTP para el ejemplo nativo en Linux AArch64.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un clasificador de imagen.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos Qualcomm: el paquete incluye un `context.bin` compilado para QTI Linux AArch64 con SoC ID 603 y QAIRT 2.47.0, lo que permite ejecutar la inferencia directamente en el HTP sin recompilar el grafo.
- Etiquetado automático de catálogos de producto: con latencias p95 de 1,42 ms (TFLite QNN) a 3,52 ms (nativo) por imagen, el modelo puede procesar lotes grandes de recortes de producto para asignar categorías ImageNet en pipelines de curación de datos.
- Filtrado previo en pipelines de visión: usar la clasificación como etapa rápida de descarte o enrutado antes de un modelo más costoso, aprovechando que la precisión INT8 se mantiene dentro de un punto porcentual de FP32.
- Prototipado en edge con TFLite: el artefacto TFLite (25,82 MiB, int8 NHWC) encaja en dispositivos con memoria limitada y permite integrar el clasificador en aplicaciones móviles o embebidas con LiteRT.
- Validación de cadenas de cuantización: el paquete sirve como referencia reproducible para comparar ONNX QNN EP, TFLite QNN delegate y QNN nativo sobre el mismo checkpoint, con métricas de precisión y latencia documentadas y checksums de artefactos.
- Investigación de robustez de cuantización: los subconjuntos disjuntos de ImageNetV2 (Threshold0.7 y TopImages) y el detalle de evaluación en `evaluation/results.json` permiten auditar la degradación de precisión por runtime y por distribución.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos (medido el 2026-12-10):

| Evaluacion | Imagenes | FP32 | ONNX | TFLite | Native |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 65,76% / 85,77% | 65,68% / 85,42% | 65,60% / 85,46% | 65,68% / 85,42% |
| ImageNetV2 Threshold0.7, subconjunto disjunto | 3902 | 74,63% / 92,36% | 74,88% / 92,26% | 74,63% / 92,41% | 74,88% / 92,26% |
| ImageNetV2 TopImages, confirmacion final disjunta | 3869 | 83,33% / 96,67% | 83,10% / 96,74% | 83,28% / 96,72% | 83,10% / 96,74% |

Latencia Linux (JPEG a top-5, p95, medidas el 2026-12-03; mismo checkpoint, placa, entrada 224 × 224 y afinidad de CPU; orden ABBABAAB, diez warmups y 500 imágenes por ejecución; mediana de cuatro mediciones p95 por brazo; incluye decodificación JPEG en memoria, resize/crop, empaquetado, inferencia HTP y ranking; excluye lecturas de fichero e inicialización):

| Runtime | p95 | Referencia p95 | Reduccion |
|---|---:|---:|---:|
| ONNX QNN EP | 2,229 ms | 2,278 ms | 2,13% |
| TFLite QNN delegate | 1,420 ms | 1,624 ms | 12,54% |
| QNN native | 3,516 ms | 3,905 ms | 9,98% |

La referencia es el mismo checkpoint cuantizado con el flujo PTQ por defecto de Qualcomm (train400), reconstruido para la comparación. La precisión de la referencia se comprobó sobre el fixture de 500 imágenes de las mediciones de latencia. No se midieron consumo, temperatura ni memoria.

## Requisitos de hardware

- VRAM/memoria estimada: cada artefacto pesa entre 25,61 y 25,82 MiB en INT8; la huella en memoria es reducida y compatible con dispositivos embebidos, aunque no se publican cifras exactas de consumo de memoria.
- GPU/aceleradores recomendados: el paquete está orientado a SoCs Qualcomm con HTP (SoC ID 603, QAIRT 2.47.0, Linux AArch64). El ejemplo Python con ONNX/TFLite puede ejecutarse en CPU.
- Cabe en GPU de consumo: no se documenta soporte CUDA; el diseño apunta a aceleradores Qualcomm y CPU, no a GPU de escritorio.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, y QNN nativo mediante `examples/run-native.sh`. Requiere Python 3.12 para los ejemplos.
- Latencia y throughput estimados: p95 extremo a extremo de 1,420 ms (TFLite QNN), 2,229 ms (ONNX QNN EP) y 3,516 ms (QNN nativo) en el hardware de referencia Linux AArch64. El throughput no se publica de forma explícita.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|---|
| `anan19990108/yolov5l-cls-int8-onnx-tflite-qnn` | no disponible | 224 × 224 RGB | no aplica | AGPL-3.0 | ONNX, TFLite, QNN context | Clasificador ImageNet INT8 para Qualcomm HTP |
| `yolov5l-cls.pt` (Ultralytics v7.0) | no disponible | 224 × 224 RGB | no aplica | AGPL-3.0 | PyTorch | Checkpoint FP32 de origen |
| Clasificadores ImageNet de referencia (ResNet, EfficientNet, etc.) | no disponible en esta ficha | 224 × 224 | no aplica | variable | variable | No se dispone de cifras comparativas en la información proporcionada |

No se han publicado comparativas frente a otros clasificadores de ImageNet en la información disponible. La única comparación documentada es interna: el mismo checkpoint cuantizado con el flujo PTQ por defecto de Qualcomm (train400), frente al cual este paquete reduce la latencia p95 entre un 2,13% y un 12,54% según el runtime.

## Limitaciones y advertencias

- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial o la distribución en red pueden requerir liberar el código correspondiente. Ultralytics ofrece licencias comerciales alternativas.
- Las mediciones de precisión se realizan sobre ImageNetV2 y subconjuntos disjuntos, no sobre el benchmark oficial de validación de ImageNet; el solapamiento con el conjunto de entrenamiento es desconocido.
- El recorte con Pillow difiere ligeramente del recorte legacy con OpenCV usado aguas arriba, lo que puede introducir pequeñas diferencias de precisión frente a evaluaciones originales.
- Los layouts de tensor difieren entre runtimes (ONNX/nativo: uint8 RGB NCHW; TFLite: int8 RGB NHWC); un uso incorrecto del layout produce resultados erróneos.
- El contexto nativo `context.bin` está compilado para un target concreto (QTI Linux AArch64, SoC ID 603, QAIRT 2.47.0); no es portable a otros SoCs o versiones de QAIRT sin recompilar.
- No se han medido consumo energético, temperatura ni uso de memoria, por lo que no hay garantías de rendimiento sostenido en producción.
- El modelo es exclusivamente un clasificador de imagen: no soporta texto, tool calling, agentes ni capacidades multilingües.
- El número de descargas es bajo (39) y no hay likes, lo que reduce la evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov5l-cls-int8-onnx-tflite-qnn
- Descarga ONNX: https://huggingface.co/anan19990108/yolov5l-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/yolov5l-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolov5l-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint oficial YOLOv5l clasificador: https://github.com/ultralytics/yolov5/releases/download/v7.0/yolov5l-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Repositorio Ultralytics YOLOv5: https://github.com/ultralytics/yolov5
