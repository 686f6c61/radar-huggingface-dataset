# anan19990108/yolov5m-cls-int8

## Resumen

YOLOv5m-cls-int8 es una versión cuantizada a INT8 del checkpoint de clasificación de YOLOv5m, publicada por el usuario anan19990108. No se trata de un modelo de lenguaje, sino de un clasificador de imágenes que predice las 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224 píxeles. El paquete se distribuye en tres formatos: ONNX, TFLite y un contexto compilado para el backend HTP de Qualcomm (QNN), todos con pesos de 8 bits.

La relevancia de esta ficha es acotada: el modelo no es un LLM ni un modelo generativo, sino un artefacto de despliegue orientado a inferencia de clasificación de imágenes en hardware Qualcomm. Su interés técnico reside en la receta de cuantización y en las mediciones de latencia y precisión que acompañan a los artefactos, útiles para quien necesite desplegar clasificación de imágenes en SoCs Qualcomm con aceleración HTP.

El repositorio tiene un tamaño declarado de 0.0 GB, 33 descargas y 0 likes en el momento de la consulta. La información disponible se limita a la model card del autor; no hay paper, blog ni resultados de benchmarks oficiales de ImageNet más allá de las evaluaciones internas que el propio autor reporta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (YOLOv5m, rama de clasificación) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 × 224 RGB) |
| Tipos de cuantización | INT8 (ONNX, TFLite y contexto QNN compilado) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (12.67 MiB), TFLite (12.69 MiB), context.bin QNN (12.64 MiB) |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint oficial de clasificación YOLOv5m (`yolov5m-cls.pt`, release v7.0 de Ultralytics). La rama de clasificación de YOLOv5 emplea una CNN con backbone tipo CSPDarknet y una cabeza de clasificación sobre 1.000 clases de ImageNet. La model card no detalla el número de parámetros, la composición del dataset de entrenamiento ni el número de tokens o épocas; solo indica que parte del checkpoint oficial y que las modificaciones específicas del clasificador se publican bajo AGPL-3.0.

La innovación técnica del paquete es la receta de cuantización: se proporciona una transformación de grafo y un procedimiento de calibración determinista documentado en `examples/rebuild/README.md`, junto con los hashes del checkpoint en `config.json`. La normalización de ImageNet se ejecuta dentro del grafo INT8. Los tensores de entrada difieren por runtime: ONNX y nativo toman uint8 RGB en formato NCHW, mientras que TFLite toma int8 RGB en NHWC. El recorte con Pillow difiere ligeramente del recorte legacy con OpenCV del upstream.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224.
- Inferencia INT8 en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y QNN nativo sobre HTP.
- Ejecución en CPU mediante los ejemplos en Python incluidos (ONNX y TFLite).
- Ejecución en hardware Qualcomm con contexto compilado para SoC ID 603 y QAIRT 2.47.0 sobre Linux AArch64.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No es un modelo generativo: no produce texto, código ni matemáticas.

## Casos de uso

- Clasificación de imágenes en dispositivos Qualcomm: el contexto compilado para HTP permite ejecutar la inferencia en el acelerador neural del SoC, con latencias p95 reportadas de 1.063 ms (TFLite QNN delegate) a 2.967 ms (QNN nativo) por imagen JPEG a top-5.
- Etiquetado automático de datasets de imágenes: el modelo predice las 1.000 clases de ImageNet y puede usarse para pre-anotar imágenes y reducir el trabajo manual en pipelines de curación de datos.
- Filtrado y enrutado en aplicaciones móviles: al caber en un artefacto de ~12.6 MiB, puede integrarse en apps Android/Linux para decidir si una imagen contiene una clase concreta antes de invocar un modelo mayor.
- Clasificación de bajo consumo en edge: la cuantización INT8 y la ejecución en HTP lo hacen adecuado para escenarios donde el consumo y la memoria están restringidos, aunque el autor no reporta mediciones de potencia ni térmicas.
- Validación de pipelines de cuantización: sirve como referencia para comparar la precisión INT8 frente a FP32 en tres runtimes distintos, con diferencias de menos de un punto porcentual en las métricas reportadas.
- Prototipado de clasificación en CPU: los ejemplos en Python con ONNX y TFLite permiten ejecutar el modelo sin hardware Qualcomm, útil para pruebas de integración y verificación de preprocesado.
- Benchmarking de latencia en SoCs Qualcomm: el paquete incluye una comparación frente a una referencia PTQ por defecto de Qualcomm, con reducciones de p95 del 3.22% al 13.98% según runtime.

## Benchmarks y rendimiento

El autor reporta precisión top-1 / top-5 sobre recortes RGB idénticos, comparando FP32 con cada runtime INT8. No son resultados del benchmark oficial de validación de ImageNet.

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 63.45% / 83.80% | 63.22% / 83.54% | 63.23% / 83.61% | 63.22% / 83.54% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 71.71% / 91.47% | 71.53% / 91.16% | 71.53% / 91.16% | 71.53% / 91.16% |
| ImageNetV2 TopImages (confirmación final disjunta) | 3869 | 80.98% / 95.53% | 80.67% / 95.48% | 80.56% / 95.50% | 80.67% / 95.48% |

Latencia en Linux (JPEG a top-5 p95, mediciones del 2026-12-03, mismo checkpoint, misma placa, entrada 224 × 224, orden ABBABAAB, 10 calentamientos y 500 imágenes por ejecución, mediana de cuatro mediciones p95 por brazo):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 1.647 ms | 1.702 ms | 3.22% |
| TFLite QNN delegate | 1.063 ms | 1.236 ms | 13.98% |
| QNN nativo | 2.967 ms | 3.225 ms | 7.98% |

El autor advierte que el solapamiento con el conjunto de entrenamiento es desconocido y que estas mediciones no sustituyen al benchmark oficial de validación de ImageNet. No se reportan mediciones de potencia, térmicas ni de memoria.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es un clasificador de ~12.6 MiB en INT8 y no requiere GPU dedicada para inferencia en CPU.
- GPU recomendadas: no aplica; el despliegue objetivo es CPU y aceleradores Qualcomm HTP. No se documenta soporte CUDA.
- Cabe en cualquier hardware consumer: el artefacto de 12.6 MiB puede ejecutarse en CPU de escritorio y en SoCs Qualcomm.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, QNN nativo sobre HTP (Linux AArch64, SoC ID 603, QAIRT 2.47.0). También ejecución en CPU vía los ejemplos en Python.
- Latencia: p95 de 1.063 ms a 2.967 ms por imagen JPEG a top-5 según runtime, en la placa y condiciones descritas por el autor.
- Throughput: no disponible de forma explícita; puede derivarse de la latencia p95 reportada, pero el autor no lo publica.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Cuantización | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv5m-cls-int8 (este) | CNN YOLOv5m clasificación | 224 × 224 RGB | INT8 (ONNX/TFLite/QNN) | 63.22% / 83.54% top-1/top-5 en ImageNetV2 MatchedFrequency | AGPL-3.0 | Hugging Face |
| YOLOv5m-cls (checkpoint oficial FP32) | CNN YOLOv5m clasificación | 224 × 224 RGB | FP32 | 63.45% / 83.80% top-1/top-5 en la misma evaluación | AGPL-3.0 | GitHub Ultralytics |
| Referencia PTQ por defecto de Qualcomm (train400) | Mismo checkpoint | 224 × 224 | INT8 | no disponible en la ficha | no disponible | No descargable; reconstruida por el autor |

No se dispone de comparación con otros clasificadores INT8 de la misma categoría en la información proporcionada. Los datos de la fila de referencia Qualcomm corresponden a una reconstrucción del autor para comparar latencia, no a un modelo descargable.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni razonamiento. Cualquier uso en esos escenarios es inadecuado.
- Solo clasifica 1.000 clases de ImageNet; no cubre clases fuera de ese conjunto.
- El solapamiento del conjunto de evaluación con el de entrenamiento es desconocido, según el propio autor.
- Las métricas reportadas son evaluaciones internas sobre ImageNetV2 y subconjuntos disjuntos, no el benchmark oficial de validación de ImageNet.
- No se reportan mediciones de potencia, comportamiento térmico ni uso de memoria.
- El recorte con Pillow difiere del recorte legacy con OpenCV del upstream, lo que puede introducir diferencias de precisión frente a pipelines basados en OpenCV.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribución; conviene revisar las condiciones de Ultralytics antes de uso comercial.
- El contexto QNN nativo está compilado para un SoC y versión de QAIRT concretos (SoC ID 603, QAIRT 2.47.0); no es portable a otros SoC sin recompilar.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con confianza alta en imágenes fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolov5m-cls-int8
- ONNX: https://huggingface.co/anan19990108/yolov5m-cls-int8/resolve/main/onnx/model.onnx?download=true
- TFLite: https://huggingface.co/anan19990108/yolov5m-cls-int8/resolve/main/tflite/model.tflite?download=true
- Contexto QNN: https://huggingface.co/anan19990108/yolov5m-cls-int8/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint oficial YOLOv5m-cls: https://github.com/ultralytics/yolov5/releases/download/v7.0/yolov5m-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
