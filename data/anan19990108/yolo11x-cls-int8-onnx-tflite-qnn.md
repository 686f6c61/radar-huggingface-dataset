# anan19990108/yolo11x-cls-int8-onnx-tflite-qnn

## Resumen

Paquete de artefactos de inferencia cuantizados a INT8 del modelo YOLO11x de clasificación de imágenes de Ultralytics, publicado por el usuario anan19990108. Incluye tres formatos listos para desplegar: ONNX (28,92 MiB), TFLite (28,97 MiB) y un contexto compilado de QNN para el backend HTP de Qualcomm en Linux AArch64 (28,81 MiB). El modelo predice las 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224 píxeles.

El interés de este paquete no está en la arquitectura en sí (YOLO11x-cls, un clasificador de la familia YOLO11), sino en la cadena de cuantización y en la validación cruzada entre tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y el contexto nativo QNN. El autor reporta que las tres implementaciones INT8 se mantienen dentro de un punto porcentual del modelo FP32 en Top-1 y Top-5 sobre ImageNetV2 en varias distribuciones, con latencias p95 de 1,676 ms a 4,815 ms en el objetivo Linux probado.

Es relevante para desarrolladores que necesitan desplegar clasificación de imágenes de alta precisión en SoCs Qualcomm con aceleración NPU (HTP), donde la conversión a INT8 y la generación de contextos compilados suelen ser el cuello de botella. El repositorio ocupa 0,1 GB y tiene 37 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11x-cls (clasificador de la familia YOLO11, checkpoint oficial de Ultralytics) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224 × 224 RGB) |
| Tipos de cuantización | INT8 (PTQ por defecto, reconstruido por el autor) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN compilado (context.bin) |
| Tamaño del repositorio | 0,1 GB |
| Entrada | Imagen RGB 224 × 224, layout CHW en float para la referencia ONNX/nativa |
| Salida | 1.000 clases ImageNet con probabilidades |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El modelo base es el checkpoint oficial de clasificación YOLO11x de Ultralytics (`yolo11x-cls.pt`, versión v8.4.0), una red convolucional de la familia YOLO11 adaptada a clasificación de imágenes sobre las 1.000 clases de ImageNet. El paquete no reentrena el modelo: parte del checkpoint FP32 y aplica transformaciones de grafo y una receta de calibración determinista para producir los artefactos INT8. Los hashes del checkpoint están en `config.json` y las transformaciones y la receta de calibración se documentan en `examples/rebuild/README.md`.

La cuantización es PTQ (post-training quantization) por defecto, reconstruida por el autor. Para ONNX y el contexto nativo se aplica una normalización obligatoria de la codificación de atención en ambas ramas de comparación; TFLite usa el valor por defecto sin cambios. El autor advierte explícitamente que no se trata de un modelo oficial de Qualcomm descargado, sino de un modelo reconstruido con codificaciones internas compatibles con el objetivo. No se dispone de datos sobre el número de tokens de entrenamiento (no aplica), composición del dataset original de YOLO11x-cls ni si hubo RLHF/DPO (no aplica a un clasificador).

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia INT8 validada en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y contexto nativo QNN HTP.
- Ejecución en CPU mediante los ejemplos Python incluidos (`examples/classify.py`), que imprimen las cinco etiquetas y probabilidades más altas.
- Ejecución nativa en el backend QNN HTP de Qualcomm en Linux AArch64 (SoC ID 603, QAIRT 2.47.0).
- Flujo de trabajo con entrada/salida nativa: escritura de entrada RGB cruda (`--write-native-input`) y lectura de puntuaciones nativas (`--read-native-scores`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos Qualcomm con NPU: el contexto QNN compilado (`context.bin`) permite ejecutar la inferencia directamente en el HTP con latencias p95 de 4,815 ms por imagen (JPEG a top-5, incluyendo decodificación y resize en host), adecuado para cámaras o dispositivos edge con SoC Qualcomm.
- Filtrado y etiquetado automático de catálogos de imágenes: con un Top-1 del 68,23 % en ImageNetV2 MatchedFrequency en FP32 y 67,90 % en ONNX INT8, el modelo sirve para preetiquetar grandes volúmenes de imágenes antes de revisión humana.
- Pipelines de visión en producción con ONNX Runtime: el artefacto ONNX de 28,92 MiB se integra en servicios existentes de ONNX Runtime con QNN EP, con una reducción de latencia p95 del 5,27 % frente a la referencia compatible.
- Despliegue en aplicaciones móviles o embebidas con TFLite/LiteRT: el `model.tflite` de 28,97 MiB es el artefacto con menor latencia p95 reportada (1,676 ms, reducción del 6,69 % frente a la referencia), adecuado para apps Android o Linux embebido con delegado QNN.
- Validación de calidad de cuantización en CI: el repositorio incluye `evaluation/results.json` con auditorías de precisión y checksums de artefactos, lo que permite comparar métricas tras cambios en la cadena de conversión.
- Prototipado rápido en CPU: los ejemplos Python con Python 3.12 y `requirements.txt` permiten ejecutar clasificación en CPU sin hardware Qualcomm, útil para pruebas funcionales y depuración de preprocesado.
- Benchmarking de runtimes NPU: las mediciones ABBABAAB con 10 calentamientos y 500 imágenes por ejecución sirven como referencia para comparar ONNX EP, TFLite delegate y QNN nativo en el mismo tablero y con la misma afinidad de CPU.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos, medida el 2026-12-10. FP32 y cada runtime INT8 predicen las 1.000 clases:

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 68,23 % / 87,89 % | 67,90 % / 86,89 % | 68,09 % / 87,02 % | 67,90 % / 86,89 % |
| ImageNetV2 Threshold0.7, subconjunto disjunto | 3902 | 75,96 % / 93,80 % | 76,09 % / 93,36 % | 76,09 % / 93,34 % | 76,09 % / 93,36 % |
| ImageNetV2 TopImages, confirmación final disjunta | 3869 | 84,16 % / 97,21 % | 83,92 % / 96,92 % | 84,08 % / 97,03 % | 83,92 % / 96,92 % |

Latencia Linux (JPEG a top-5, p95, mismo checkpoint, mismo tablero, entrada 224 × 224, afinidad de CPU, orden ABBABAAB, 10 calentamientos y 500 imágenes por ejecución, mediana de cuatro mediciones p95 por brazo; incluye decodificación JPEG en memoria, resize/crop, empaquetado, inferencia HTP y ranking; excluye lecturas de fichero e inicialización):

| Runtime | p95 JPEG a top-5 | p95 referencia | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 2,428 ms | 2,563 ms | 5,27 % |
| TFLite QNN delegate | 1,676 ms | 1,797 ms | 6,69 % |
| QNN nativo | 4,815 ms | 5,047 ms | 4,61 % |

El autor advierte que estas mediciones no sustituyen el benchmark oficial de validación de ImageNet, que el solapamiento con el conjunto de entrenamiento es desconocido y que no se midieron consumo de potencia, comportamiento térmico ni uso de memoria.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 0,1 GB; cada artefacto pesa entre 28,81 y 28,97 MiB, por lo que la huella de memoria del modelo es pequeña y apta para dispositivos embebidos.
- GPU recomendadas: no disponible para GPU de escritorio; el paquete está orientado a CPU (ejemplos Python) y a la NPU HTP de Qualcomm (SoC ID 603, QAIRT 2.47.0, Linux AArch64).
- Cabe en GPU de consumo: no se reportan datos de ejecución en GPU de consumo; los runtimes validados son ONNX Runtime QNN EP, LiteRT/TFLite QNN delegate y QNN nativo sobre HTP.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, QNN nativo mediante `examples/run-native.sh`, y ejecución en CPU con los ejemplos Python (`examples/classify.py`, con `--runtime tflite` para TFLite).
- Latencia y throughput: p95 de 1,676 ms (TFLite), 2,428 ms (ONNX QNN EP) y 4,815 ms (QNN nativo) por imagen de extremo a extremo en el tablero probado; no se reporta throughput agregado ni latencias en otros hardware.
- Requisitos de entorno: Python 3.12 para los ejemplos; los ficheros públicos no requieren inicio de sesión.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia estructural, el propio paquete compara tres implementaciones del mismo checkpoint (FP32, ONNX INT8, TFLite INT8 y QNN nativo INT8) en las tablas de precisión y latencia anteriores, pero no frente a otros clasificadores como ResNet, EfficientNet o ViT.

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11x-cls INT8 (este paquete) | no disponible | no aplica (224 × 224) | 68,23 % / 87,89 % Top-1/Top-5 en ImageNetV2 MatchedFrequency (FP32) | AGPL-3.0 | Hugging Face (37 descargas) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribución; para uso comercial propietario debe revisarse la licencia de Ultralytics y la compatibilidad con AGPL-3.0.
- El modelo no es un artefacto oficial de Qualcomm: el autor indica explícitamente que la cuantización es PTQ reconstruida por él y que las codificaciones internas se ajustaron para compatibilidad con el objetivo, por lo que la calidad HTP con el valor por defecto original no se volvió a medir.
- Las métricas de precisión se midieron sobre ImageNetV2 y subconjuntos disjuntos, no sobre el benchmark oficial de validación de ImageNet; el solapamiento con el conjunto de entrenamiento es desconocido.
- El modelo solo predice las 1.000 clases de ImageNet; no cubre clases fuera de ese vocabulario ni tareas de detección o segmentación.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en imágenes fuera de dominio; el Top-1 del 68,23 % en ImageNetV2 MatchedFrequency implica un 31,77 % de errores top-1.
- No se midieron consumo de potencia, comportamiento térmico ni uso de memoria en el dispositivo objetivo.
- La latencia reportada corresponde a un tablero concreto con afinidad de CPU y orden ABBABAAB; no es extrapolable a otros SoC, versiones de QAIRT o cargas concurrentes.
- El contexto QNN compilado está atado a Linux AArch64, SoC ID 603 y QAIRT 2.47.0; fuera de esa combinación no es portable.
- No hay información sobre sesgos del modelo base YOLO11x-cls en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolo11x-cls-int8-onnx-tflite-qnn
- Descarga ONNX: https://huggingface.co/anan19990108/yolo11x-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/yolo11x-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolo11x-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint oficial YOLO11x-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo11x-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Configuración del paquete: https://huggingface.co/anan19990108/yolo11x-cls-int8-onnx-tflite-qnn/blob/main/config.json
- Receta de reconstrucción: https://huggingface.co/anan19990108/yolo11x-cls-int8-onnx-tflite-qnn/blob/main/examples/rebuild/README.md
- Detalles de evaluación: https://huggingface.co/anan19990108/yolo11x-cls-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Licencia del paquete: https://huggingface.co/anan19990108/yolo11x-cls-int8-onnx-tflite-qnn/blob/main/LICENSE
