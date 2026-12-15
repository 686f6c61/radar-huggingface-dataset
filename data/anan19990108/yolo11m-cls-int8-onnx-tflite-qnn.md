# anan19990108/yolo11m-cls-int8-onnx-tflite-qnn

## Resumen

YOLO11m-cls-int8-onnx-tflite-qnn es un paquete de artefactos de inferencia cuantizados a INT8 del modelo de clasificación de imágenes YOLO11m de Ultralytics, publicado por el usuario anan19990108. El modelo toma una imagen RGB de 224 × 224 píxeles y predice una de las 1.000 clases de ImageNet. El paquete incluye tres formatos: ONNX, TFLite y un contexto QNN compilado para el HTP (Hexagon Tensor Processor) de Qualcomm en Linux AArch64.

Su relevancia radica en que demuestra un flujo de despliegue edge completo: cuantización INT8 con preservación de precisión (menos de un punto porcentual de pérdida frente a FP32 en las tres distribuciones evaluadas) y latencias de milisegundo bajo en el acelerador NPU de Qualcomm, con medidas reproducibles y hashes de artefactos documentados. Está orientado a desarrolladores que necesitan clasificación de imágenes en dispositivos con SoC Qualcomm (ID 603) usando ONNX Runtime QNN EP, LiteRT/TFLite o el runtime nativo QNN.

El repositorio es pequeño (0,0 GB declarados, aunque los artefactos suman unos 34 MiB) y tiene un uso muy bajo (30 descargas, 0 likes), lo que sugiere un proyecto experimental o de nicho más que un modelo de producción ampliamente adoptado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11m de clasificación (CNN, Ultralytics) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes, entrada 224 × 224 RGB) |
| Tipos de cuantización | INT8 (pesos y activaciones en 8 bits; sesgos y acumulación en INT32) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (11,46 MiB), TFLite (11,46 MiB), contexto QNN nativo context.bin (11,36 MiB) |

## Arquitectura y entrenamiento

El modelo es la variante de clasificación de YOLO11m de Ultralytics, una red convolucional que recibe un recorte RGB de 224 × 224 y produce puntuaciones sobre 1.000 clases de ImageNet. El paquete deriva del checkpoint oficial `yolo11m-cls.pt` (v8.4.0) y aplica transformaciones de grafo y una receta de calibración determinista para la cuantización INT8, documentadas en el ejemplo de reconstrucción del repositorio.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino adicionales. La cuantización es de tipo PTQ (post-training quantization) con pesos y activaciones en 8 bits, sesgos y acumulación en INT32, y una codificación específica de atención soportada por el HTP de Qualcomm. El paquete incluye `config.json` con etiquetas, preprocesado, layouts de tensores y codificaciones de probabilidad, además de hashes del checkpoint.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia cuantizada INT8 en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y QNN nativo sobre HTP.
- Ejecución en CPU mediante los ejemplos Python incluidos (salida de las cinco etiquetas y probabilidades más altas).
- Soporte de entrada/salida nativa en crudo (`rgb.raw`, `scores_native.raw`) para integración con el runtime QNN.
- No dispone de tool calling, generación de texto, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con SoC Qualcomm: el contexto QNN compilado permite ejecutar la inferencia en el HTP con latencias p95 de 1,0–2,6 ms, adecuado para cámaras o dispositivos móviles con NPU.
- Filtrado rápido de imágenes en pipelines de datos: clasificar lotes de recortes 224 × 224 para etiquetar o descartar imágenes antes de etapas más costosas, con el modelo ONNX en CPU o NPU.
- Prototipado de aplicaciones de reconocimiento visual en Linux AArch64: los ejemplos incluidos (`examples/classify.py`) permiten validar el flujo completo con una foto y obtener top-5 en segundos.
- Integración en aplicaciones LiteRT/TFLite para Android o Linux embebido: el artefacto TFLite con delegado QNN ofrece la latencia más baja medida (1,025 ms p95) y es el punto de entrada natural en ecosistemas TFLite.
- Evaluación de técnicas de cuantización INT8: el paquete documenta precisión por runtime y distribuciones (ImageNetV2 MatchedFrequency, Threshold0.7, TopImages), útil como referencia reproducible para comparar recetas de PTQ.
- Benchmarking de aceleradores NPU: las mediciones con orden ABBABAAB, diez warmups y 500 imágenes por ejecución sirven como plantilla para medir latencia y precisión en otros SoCs o runtimes.
- Clasificación de bajo consumo en sistemas embebidos: al mantener la precisión dentro de un punto porcentual de FP32, es apto para aplicaciones donde el presupuesto térmico o de energía es limitado (aunque el autor indica que no hay medidas de potencia ni térmicas).

## Benchmarks y rendimiento

Precisión top-1 / top-5 sobre recortes RGB idénticos, 1.000 clases:

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 65,58% / 86,53% | 65,54% / 85,94% | 65,48% / 86,07% | 65,54% / 85,94% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 74,04% / 92,93% | 74,14% / 92,49% | 74,47% / 92,31% | 74,14% / 92,49% |
| ImageNetV2 TopImages (confirmación disjunta final) | 3869 | 82,97% / 96,59% | 83,02% / 96,54% | 83,28% / 96,46% | 83,02% / 96,54% |

Latencia Linux (JPEG a top-5, p95, mediana de cuatro medidas p95 por brazo):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 1,276 ms | 1,441 ms | 11,43% |
| TFLite QNN delegate | 1,025 ms | 1,114 ms | 7,99% |
| QNN nativo | 2,649 ms | 2,979 ms | 11,07% |

Las mediciones se realizaron el 2026-12-10 sobre el mismo checkpoint, placa, entradas y afinidad de núcleos, con orden ABBABAAB, diez warmups y 500 imágenes por ejecución. El tiempo incluye decodificación JPEG en memoria, recorte, empaquetado, inferencia y ranking; excluye lecturas de fichero y setup. El autor advierte de que no son resultados oficiales de validación de ImageNet y que el solapamiento con el conjunto de entrenamiento es desconocido.

## Requisitos de hardware

- VRAM estimada: no disponible. Los artefactos pesan unos 11,4 MiB cada uno, por lo que la huella de memoria es reducida, pero no se publican medidas de memoria.
- GPU recomendadas: no aplica; el objetivo es el HTP de Qualcomm (SoC ID 603) en Linux AArch64 con QAIRT 2.47.0. También se ejecuta en CPU mediante los ejemplos Python.
- GPU de consumo: no se reportan pruebas en GPUs consumer (RTX 4090, etc.); el modelo está pensado para NPU Qualcomm y CPU.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, QNN nativo (context.bin) y ejecución en CPU con Python 3.12.
- Latencia: p95 de 1,025 ms (TFLite), 1,276 ms (ONNX QNN EP) y 2,649 ms (QNN nativo) en el hardware de referencia. Throughput no disponible.
- Potencia, térmica y memoria: el autor indica explícitamente que no están disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11m-cls-int8 (este) | no disponible | 224 × 224 RGB | no aplica | AGPL-3.0 | ONNX, TFLite, QNN (Hugging Face) |
| YOLO11m-cls oficial (Ultralytics) | no disponible | 224 × 224 RGB | no aplica | AGPL-3.0 | Checkpoint PyTorch (GitHub) |
| Otros clasificadores ImageNet cuantizados INT8 | no disponible | variable | no aplica | variable | no disponible |

La comparativa se limita al checkpoint oficial de Ultralytics del que deriva y a la categoría genérica de clasificadores ImageNet cuantizados; no se dispone de datos de benchmarks de alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos o servicios en red puede obligar a liberar el código fuente correspondiente; revisar la licencia de Ultralytics antes de integrarlo.
- Precisión no oficial: los resultados son sobre subconjuntos de ImageNetV2, no sobre la validación oficial de ImageNet, y el solapamiento con el entrenamiento es desconocido.
- Riesgo de error de clasificación inherente a un modelo de 1.000 clases; no se documentan sesgos específicos ni análisis de robustez.
- Solo clasificación de imágenes: no soporta texto, tool calling ni razonamiento; no es un modelo de lenguaje.
- Dependencia de hardware: el contexto QNN nativo está compilado para un SoC Qualcomm concreto (ID 603) y QAIRT 2.47.0; en otros dispositivos habrá que recompilar o usar ONNX/TFLite.
- Sin medidas de potencia, térmica ni memoria publicadas, lo que dificulta dimensionar despliegues en producción.
- Repositorio con muy poca tracción (30 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de mantenimiento continuado.
- Los tiempos de latencia excluyen lecturas de fichero y setup, por lo que la latencia real de extremo a extremo será mayor.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolo11m-cls-int8-onnx-tflite-qnn
- Checkpoint oficial YOLO11m-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo11m-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Detalles de evaluación: https://huggingface.co/anan19990108/yolo11m-cls-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Ejemplo de reconstrucción: https://huggingface.co/anan19990108/yolo11m-cls-int8-onnx-tflite-qnn/blob/main/examples/rebuild/README.md
- Configuración: https://huggingface.co/anan19990108/yolo11m-cls-int8-onnx-tflite-qnn/blob/main/config.json
