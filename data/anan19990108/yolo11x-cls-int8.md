# anan19990108/yolo11x-cls-int8

## Resumen

YOLO11x-cls-int8 es un paquete de despliegue del checkpoint oficial de clasificación YOLO11x de Ultralytics, convertido a INT8 y empaquetado en tres formatos: ONNX, TFLite y un contexto compilado de QNN HTP para Linux AArch64. Lo publica el usuario anan19990108 y no es un modelo entrenado desde cero, sino una derivación cuantizada del checkpoint oficial `yolo11x-cls.pt` (release v8.4.0 de Ultralytics). Resuelve el problema de llevar un clasificador de imágenes de 1.000 clases ImageNet a aceleradores Qualcomm con una pérdida de precisión inferior al punto porcentual.

El modelo clasifica un recorte RGB de 224 × 224 píxeles en las 1.000 clases de ImageNet. La relevancia de este paquete está en su orientación a hardware: incluye un `context.bin` compilado para el backend HTP de Qualcomm (SoC ID 603, QAIRT 2.47.0), además de artefactos ONNX y TFLite ejecutables con los EPs QNN de ONNX Runtime y LiteRT. El tamaño del repositorio es de 0,1 GB y cada artefacto ronda los 28,8-29 MiB.

La model card reporta latencias p95 de 1,676 ms (TFLite QNN), 2,428 ms (ONNX QNN EP) y 4,815 ms (QNN nativo) sobre placa Linux AArch64, incluyendo decodificación JPEG, redimensionado y ranking en host. La licencia es AGPL-3.0, heredada de Ultralytics, con implicaciones importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de clasificación (familia YOLO11, checkpoint `yolo11x-cls`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (post-training quantization, calibración determinista) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (28,92 MiB), TFLite (28,97 MiB), QNN context.bin (28,81 MiB) |

## Arquitectura y entrenamiento

Se trata de un clasificador convolucional de la familia YOLO11 en su variante "x" (la de mayor capacidad de la gama YOLO11), especializado en clasificación de imágenes en lugar de detección. La entrada es un recorte RGB de 224 × 224 y la salida son probabilidades sobre las 1.000 clases de ImageNet. El autor no documenta el número de parámetros ni la composición del dataset de entrenamiento original; el checkpoint base es el publicado por Ultralytics en su release v8.4.0.

La innovación técnica del paquete no está en el entrenamiento, sino en el pipeline de cuantización y empaquetado. Se aplica PTQ (post-training quantization) a INT8 con una receta de calibración determinista documentada en `examples/rebuild/README.md`, junto con transformaciones de grafo para hacer el modelo compatible con el backend QNN HTP. La model card indica que las codificaciones internas de atención requieren una normalización específica para el target, y que las comparativas de latencia usan una referencia "compatible" con esas mismas codificaciones, no el modelo oficial sin modificar. No se menciona RLHF, DPO ni fine-tuning adicional.

## Capacidades

- Clasificación de imágenes en 1.000 clases ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia en tres runtimes: ONNX Runtime con EP QNN, LiteRT/TFLite con delegado QNN y QNN nativo (HTP).
- Ejecución en CPU mediante los ejemplos Python incluidos (`examples/classify.py`).
- Salida de las cinco etiquetas con mayor probabilidad y sus probabilidades.
- Preprocesado integrado en los ejemplos: decodificación JPEG, redimensionado y recorte, empaquetado de tensores.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni generación de texto: es exclusivamente un clasificador de imágenes.
- Capacidades multilingües: no aplica.

## Casos de uso

- Clasificación en dispositivos edge con acelerador Qualcomm: el `context.bin` compilado permite ejecutar la inferencia en el HTP de SoCs Qualcomm (ID 603) con latencias p95 por debajo de 5 ms, adecuado para sistemas embebidos con requisitos de tiempo real.
- Preetiquetado de datasets de imágenes: usar el modelo para generar etiquetas ImageNet preliminares sobre grandes volúmenes de imágenes y reducir el trabajo de anotación manual, con la ventaja de que la pérdida de precisión frente a FP32 es inferior a un punto porcentual.
- Moderación de contenido visual por categoría: clasificar imágenes entrantes en categorías ImageNet (por ejemplo, armas, animales, vehículos) como primer filtro antes de un modelo más específico.
- Pipelines de visión en producción con ONNX Runtime: integrar el `model.onnx` en un servicio existente que ya use el EP QNN, sin necesidad de reentrenar ni recalibrar.
- Aplicaciones móviles y de bajo consumo con LiteRT: el artefacto TFLite con delegado QNN es el de menor latencia medida (1,676 ms p95) y el más indicado para apps Android/Linux embebidas.
- Validación de pipelines de cuantización: el paquete incluye receta de reconstrucción determinista y checksums, útil como referencia para equipos que quieran replicar el flujo PTQ INT8 sobre otros checkpoints de la familia YOLO11.
- Clasificación por lotes en CPU para entornos sin acelerador: los ejemplos Python funcionan en CPU, lo que permite usar el modelo en servidores convencionales para tareas de throughput moderado.

## Benchmarks y rendimiento

Precisión top-1 / top-5 reportada por el autor sobre subconjuntos de ImageNetV2 (medición del 2026-12-10):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 68,23% / 87,89% | 67,90% / 86,89% | 68,09% / 87,02% | 67,90% / 86,89% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 75,96% / 93,80% | 76,09% / 93,36% | 76,09% / 93,34% | 76,09% / 93,36% |
| ImageNetV2 TopImages (confirmación disjunta) | 3869 | 84,16% / 97,21% | 83,92% / 96,92% | 84,08% / 97,03% | 83,92% / 96,92% |

Latencia Linux (JPEG a top-5, p95, mediana de cuatro mediciones por brazo, 500 imágenes por ejecución, 10 warmups, orden ABBABAAB, misma placa y afinidad de CPU):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 2,428 ms | 2,563 ms | 5,27% |
| TFLite QNN delegate | 1,676 ms | 1,797 ms | 6,69% |
| QNN nativo | 4,815 ms | 5,047 ms | 4,61% |

El autor advierte que estas mediciones no sustituyen el benchmark oficial de validación de ImageNet, que el solapamiento con el conjunto de entrenamiento es desconocido y que la referencia de latencia no es el modelo oficial sin modificar. Consumo de energía, térmica y memoria no fueron medidos.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es de 28,8-29 MiB en INT8 y está pensado para ejecución en CPU o aceleradores integrados, no en GPU dedicada.
- GPU recomendadas: no aplica; el paquete está orientado a Qualcomm HTP (SoC ID 603) y a CPU.
- Cabe en cualquier GPU de consumo, pero no se documenta ejecución en CUDA ni en GPUs NVIDIA.
- Aceleradores soportados: backend QNN HTP de Qualcomm en Linux AArch64, con QAIRT 2.47.0.
- Opciones de despliegue: ONNX Runtime (EP QNN), LiteRT/TFLite (delegado QNN), QNN nativo mediante `examples/run-native.sh`, y Python en CPU con los ejemplos incluidos.
- Latencia: p95 de 1,676 ms (TFLite QNN), 2,428 ms (ONNX QNN) y 4,815 ms (QNN nativo) en la placa de referencia, incluyendo preprocesado en host.
- Throughput: no disponible de forma explícita; puede estimarse a partir de las latencias p95, pero el autor no publica cifras de imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Clases | Formato | Licencia |
|---|---|---|---|---|---|
| yolo11x-cls-int8 (este) | Clasificador YOLO11x cuantizado | 224 × 224 RGB | 1000 | ONNX, TFLite, QNN | AGPL-3.0 |
| yolo11x-cls (oficial Ultralytics) | Clasificador YOLO11x FP32 | 224 × 224 RGB | 1000 | PyTorch (.pt) | AGPL-3.0 |
| Otros clasificadores ImageNet (ResNet, EfficientNet, ViT) | CNN/Transformer | 224 × 224 RGB | 1000 | varios | variable |

La comparación con alternativas genéricas de clasificación ImageNet no está disponible en la información proporcionada: no se aportan métricas de modelos como ResNet-50, EfficientNet-B0 o ViT-B/16 que permitan una comparación numérica rigurosa. El único punto de comparación documentado es el propio checkpoint FP32 de origen, frente al cual la versión INT8 pierde menos de un punto porcentual en top-1 y top-5 en las tres distribuciones evaluadas.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet; cualquier categoría fuera de ese vocabulario se mapeará a la clase más cercana, con riesgo de error silencioso.
- El solapamiento entre los subconjuntos de evaluación y el conjunto de entrenamiento es desconocido, lo que impide descartar fuga de datos en las cifras reportadas.
- Las mediciones de precisión no sustituyen el benchmark oficial de validación de ImageNet.
- La comparativa de latencia usa una referencia "compatible" con las codificaciones internas requeridas por el target, no el modelo oficial sin modificar; la calidad del modelo oficial con configuración por defecto en HTP no fue remedida.
- El `context.bin` está compilado para un target concreto (SoC ID 603, QAIRT 2.47.0, Linux AArch64); no es portable a otros SoCs ni versiones de QAIRT sin recompilar.
- No se midieron consumo de energía, comportamiento térmico ni uso de memoria.
- Licencia AGPL-3.0: el uso comercial en servicios de red puede obligar a liberar el código fuente de la aplicación que lo integra; conviene revisar los términos de Ultralytics antes de desplegar en producción.
- El modelo no es un LLM: no soporta texto, tool calling, agentes ni razonamiento; cualquier caso de uso que requiera esas capacidades queda fuera de su alcance.
- El repositorio tiene 34 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolo11x-cls-int8
- ONNX: https://huggingface.co/anan19990108/yolo11x-cls-int8/resolve/main/onnx/model.onnx?download=true
- TFLite: https://huggingface.co/anan19990108/yolo11x-cls-int8/resolve/main/tflite/model.tflite?download=true
- QNN context: https://huggingface.co/anan19990108/yolo11x-cls-int8/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint oficial YOLO11x-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo11x-cls.pt
- Receta de reconstrucción: https://huggingface.co/anan19990108/yolo11x-cls-int8/blob/main/examples/rebuild/README.md
- Detalles de evaluación: https://huggingface.co/anan19990108/yolo11x-cls-int8/blob/main/evaluation/results.json
- Licencia Ultralytics: https://www.ultralytics.com/license
