# anan19990108/yolo11m-cls-int8

## Resumen

YOLO11m-cls-int8 es un paquete de inferencia optimizada para clasificacion de imagenes derivado del checkpoint oficial YOLO11m de Ultralytics. El modelo original clasifica 1000 clases de ImageNet a partir de recortes RGB de 224 x 224 pixeles, y este repositorio distribuye los pesos cuantizados a INT8 en tres formatos: ONNX, TFLite y un contexto compilado para el backend HTP de Qualcomm (QNN). El autor es el usuario de Hugging Face anan19990108.

El interes de este paquete no reside en la arquitectura en si, sino en la cadena de despliegue: pesos de 8 bits, grafo corregido y mediciones reproducibles de precision y latencia sobre hardware Qualcomm Linux AArch64 (SoC ID 603, QAIRT 2.47.0). Los tres runtimes se mantienen a menos de un punto porcentual del modelo FP32 en las tres distribuciones de evaluacion reportadas, con latencias p95 de 1.025 a 2.649 ms por imagen incluyendo decodificacion JPEG en memoria.

El repositorio esta pensado para desarrolladores que necesitan ejecutar clasificacion de imagenes en dispositivos con NPU Qualcomm o en entornos ligeros sin GPU, con un contrato claro de preprocesado y etiquetas definido en `config.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de clasificacion YOLO11m (Ultralytics), no disponible el detalle de capas en la informacion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224 x 224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones); bias y acumulacion en INT32 |
| Idiomas soportados | no aplica (clasificacion de imagenes); no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (11.46 MiB), TFLite (11.46 MiB), contexto QNN HTP compilado (11.36 MiB) |

## Arquitectura y entrenamiento

Se trata de un modelo de vision por computador para clasificacion de imagenes de una sola etiqueta, derivado del checkpoint oficial `yolo11m-cls.pt` de Ultralytics (release v8.4.0). La entrada es un recorte RGB de 224 x 224 y la salida son probabilidades sobre las 1000 clases de ImageNet. El paquete aplica transformaciones de grafo y una receta de calibracion determinista para producir los artefactos INT8; el repositorio incluye un ejemplo de reconstruccion (`examples/rebuild/README.md`) con las transformaciones y los hashes del checkpoint en `config.json`.

No se proporcionan en la informacion disponible datos sobre el numero de tokens o imagenes de entrenamiento, composicion del dataset, ni sobre tecnicas de ajuste como RLHF o DPO (no aplicables a un clasificador). La innovacion tecnica documentada es la cuantizacion PTQ por defecto combinada con una codificacion de atencion soportada por el backend y E/S en coma flotante restaurada, lo que permite comparar de forma aislada el efecto del despliegue frente a la referencia.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet a partir de recortes RGB de 224 x 224.
- Inferencia en CPU mediante ONNX Runtime y LiteRT/TFLite, y en NPU Qualcomm HTP mediante el contexto QNN compilado.
- Ejecucion nativa en Linux AArch64 sobre SoC Qualcomm ID 603 con QAIRT 2.47.0.
- Salida de las cinco etiquetas con mayor probabilidad y sus probabilidades (ejemplo `examples/classify.py`).
- Contrato de preprocesado, layouts de tensores y codificacion de probabilidades documentado en `config.json`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue: es exclusivamente un clasificador de vision.

## Casos de uso

- Clasificacion en dispositivos moviles o embebidos con NPU Qualcomm: el contexto QNN HTP permite ejecutar inferencia a 2.649 ms p95 por imagen sin GPU, adecuado para aplicaciones de camara en tiempo real.
- Filtrado y triaje de imagenes en pipelines de datos: con 1.025 ms p95 en TFLite QNN delegate se pueden etiquetar lotes grandes de recortes antes de un modelo mayor o de una revision humana.
- Moderacion de contenido basada en categorias visuales: las 1000 clases de ImageNet cubren objetos, animales, escenas y articulos, utiles como primera capa de senalizacion.
- Clasificacion en el borde para agricultura, retail o industria: modelos de ~11 MiB caben en memoria flash reducida y permiten inferencia local sin conexion.
- Verificacion de calidad en lineas de produccion: la latencia sub-3 ms y la reproducibilidad de la calibracion facilitan integrar el modelo en sistemas de inspeccion visual.
- Benchmarking de despliegue en NPU: el repositorio incluye mediciones ABBABAAB con 500 imagenes, hashes de artefactos y scripts de reconstruccion, util para comparar backends ONNX, TFLite y nativo en el mismo hardware.

## Benchmarks y rendimiento

Precision Top-1 / Top-5 sobre recortes RGB identicos, 1000 clases:

| Evaluacion | Imagenes | FP32 | ONNX | TFLite | Native |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 65.58% / 86.53% | 65.54% / 85.94% | 65.48% / 86.07% | 65.54% / 85.94% |
| ImageNetV2 Threshold0.7 disjoint subset | 3902 | 74.04% / 92.93% | 74.14% / 92.49% | 74.47% / 92.31% | 74.14% / 92.49% |
| ImageNetV2 TopImages final disjoint confirmation | 3869 | 82.97% / 96.59% | 83.02% / 96.54% | 83.28% / 96.46% | 83.02% / 96.54% |

Latencia Linux (JPEG a top-5, p95, 500 imagenes por ejecucion, orden ABBABAAB, 10 warmups):

| Runtime | p95 | Referencia p95 | Reduccion |
|---|---:|---:|---:|
| ONNX QNN EP | 1.276 ms | 1.441 ms | 11.43% |
| TFLite QNN delegate | 1.025 ms | 1.114 ms | 7.99% |
| QNN native | 2.649 ms | 2.979 ms | 11.07% |

Las mediciones se realizaron el 2026-12-10. El autor advierte que no son resultados oficiales de validacion de ImageNet y que el solapamiento con el conjunto de entrenamiento es desconocido. No se reportan mediciones de potencia, temperatura ni memoria.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; los artefactos pesan entre 11.36 y 11.46 MiB y estan disenados para ejecucion en CPU o NPU.
- GPU recomendadas: no se documenta soporte GPU; el objetivo es CPU y NPU Qualcomm HTP.
- Cabe en cualquier dispositivo con ~12 MiB de almacenamiento libre; el contexto nativo requiere Linux AArch64 con SoC Qualcomm ID 603 y QAIRT 2.47.0.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con QNN delegate, y ejecucion nativa QNN mediante `examples/run-native.sh`.
- Latencia estimada: 1.025 ms (TFLite QNN delegate), 1.276 ms (ONNX QNN EP) y 2.649 ms (QNN native) p95 por imagen, incluyendo decodificacion JPEG en memoria, recorte, empaquetado, inferencia y ranking.
- Throughput: no disponible de forma explicita; a partir de las latencias p95 se infiere del orden de varios cientos de imagenes por segundo en un solo hilo, sin medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO11m-cls-int8 (este) | no disponible | 224 x 224 RGB | ONNX, TFLite, QNN | AGPL-3.0 | INT8, orientado a NPU Qualcomm |
| YOLO11m-cls oficial (Ultralytics) | no disponible | 224 x 224 RGB | PyTorch (.pt) | AGPL-3.0 | Checkpoint FP32 de origen, sin cuantizar |
| Clasificadores ImageNet INT8 genericos (p. ej. MobileNetV3, ResNet50) | no disponible en la informacion | 224 x 224 RGB | ONNX, TFLite | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se han publicado en la informacion disponible comparativas directas frente a otros clasificadores INT8 en el mismo hardware.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos distribuidos o servicios en red puede obligar a liberar el codigo fuente; revisar la licencia de Ultralytics antes de integrar.
- Las cifras de precision proceden de ImageNetV2 y subconjuntos disjuntos, no de la validacion oficial de ImageNet; el solapamiento con el entrenamiento es desconocido.
- Riesgo de clasificacion erronea en clases visualmente similares y en dominios alejados de ImageNet (imagenes medicas, industriales, baja resolucion).
- El contexto nativo QNN esta compilado para un SoC y version de QAIRT concretos (SoC ID 603, QAIRT 2.47.0); no es portable a otro hardware sin recompilar.
- El repositorio aparece con tamano 0.0 GB en los metadatos de Hugging Face, aunque la model card describe artefactos de ~11 MiB; verificar la descarga real.
- No hay mediciones de consumo energetico, temperatura ni memoria, relevantes para despliegues en dispositivos con restricciones termicas.
- No se documentan sesgos especificos del modelo; al heredar el checkpoint de Ultralytics, arrastra los sesgos del dataset de entrenamiento original.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolo11m-cls-int8
- Paquete de descarga referenciado en la model card: https://huggingface.co/anan19990108/yolo11m-cls-int8-onnx-tflite-qnn
- Checkpoint oficial YOLO11m-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo11m-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
