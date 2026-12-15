# anan19990108/regnety-006-pycls-int8-onnx-tflite-qnn

## Resumen

RegNetY-006-pycls INT8 es un paquete de artefactos de clasificación de imágenes cuantizados a 8 bits, derivado del checkpoint `timm/regnety_006.pycls_in1k`. Lo publica el usuario anan19990108 y ofrece tres formatos listos para despliegue: ONNX, TFLite y un contexto nativo de QNN para el HTP de Qualcomm. El modelo clasifica un recorte RGB de 224x224 píxeles en una de las 1.000 clases de ImageNet.

El interés de esta ficha radica en que no es un modelo nuevo, sino un paquete de cuantización orientado a inferencia en el borde, con métricas de precisión y latencia medidas empíricamente sobre el acelerador HTP de un QCS8550 (Linux aarch64, QAIRT 2.47.0). Incluye normalización interna y acepta píxeles RGB en bruto, lo que simplifica la integración en pipelines de visión.

Con un tamaño de fichero de entre 6,15 y 6,84 MiB por formato, el paquete está pensado para dispositivos con recursos muy limitados. La pérdida de precisión frente al modelo FP32 original se mantiene por debajo de un punto porcentual en las tres particiones de ImageNetV2 evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (red convolucional de la familia RegNet, variante con Squeeze-and-Excitation), según el modelo base `timm/regnety_006.pycls_in1k` |
| Parametros totales | no disponible en la información proporcionada (el checkpoint base RegNetY-006 tiene del orden de 5,9 M de parámetros; dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 224x224 RGB) |
| Tipos de cuantizacion | INT8 con pesos y activaciones de 8 bits (W8A8); entrada/salida en bytes |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés de ImageNet-1k) |
| Licencia | MIT |
| Formato de pesos | ONNX (6,15 MiB), TFLite (6,36 MiB), QNN context bin (6,84 MiB) |

## Arquitectura y entrenamiento

El modelo base es `timm/regnety_006.pycls_in1k`, una red convolucional de la familia RegNetY preentrenada y ajustada para clasificación en ImageNet-1k (1.000 clases). RegNetY combina los bloques de diseño de RegNet con módulos de Squeeze-and-Excitation. La model card no detalla la arquitectura interna ni los datos de entrenamiento del checkpoint original, más allá de la referencia al modelo de timm.

El paquete publicado aplica cuantización de 8 bits a pesos y activaciones. La model card indica que los tres artefactos (ONNX, TFLite y contexto QNN nativo) se ejecutaron de forma independiente en el HTP de Linux y comparten el mismo recorte bilineal de 224 píxeles. El modelo incorpora la normalización internamente: la entrada son píxeles RGB en bruto, en formato NCHW para ONNX y nativo, y NHWC con signo para TFLite. El contexto QNN nativo está compilado para QCS8550 HTP con QAIRT 2.47.0.260601114230. No se documenta si hubo calibración con un conjunto de datos concreto para esta cuantización, ni detalles de RLHF/DPO (no aplica a un modelo de clasificación).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia cuantizada INT8 en tres runtimes: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegado QNN en Linux) y QNN nativo sobre HTP de Qualcomm.
- Normalización de entrada integrada: acepta píxeles RGB en bruto sin preprocesado adicional de media/desviación.
- Salida de las cinco clases con mayor probabilidad (IDs, etiquetas y probabilidades cuantizadas) mediante los scripts de ejemplo.
- Ejecución en dispositivos de borde con huella de memoria mínima (menos de 7 MiB por artefacto).
- No soporta tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni capacidades multilingües: es un clasificador de imágenes puro.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles y de borde: el artefacto TFLite de 6,36 MiB se ejecuta con LiteRT en CPU o con el delegado QNN en Linux, lo que permite clasificar fotos en un teléfono o cámara conectada sin acceso a la nube.
- Inferencia acelerada en SoC Qualcomm: el contexto QNN nativo está compilado para el HTP del QCS8550 y logra un p95 de 2,280 ms por imagen (frente a 1,046 ms en ONNX y 0,962 ms en TFLite), adecuado para aplicaciones de visión en tiempo real en hardware embebido.
- Filtrado y etiquetado masivo de imágenes en servidores CPU: el modelo ONNX de 6,15 MiB se ejecuta en ONNX Runtime sin GPU, útil para preetiquetar datasets o indexar catálogos fotográficos con un coste computacional muy bajo.
- Pipeline de visión en robótica o IoT industrial: con entrada RGB en bruto y normalización integrada, se integra directamente en cámaras que entregan frames sin preprocesado, reduciendo la latencia de extremo a extremo.
- Prototipado de aplicaciones de reconocimiento de objetos: sirve como clasificador de respaldo o componente de un pipeline mayor (detección + clasificación de recortes) gracias a su tamaño reducido y a la disponibilidad de etiquetas en `assets/labels.json`.
- Validación de cuantización en flujos de despliegue: el paquete incluye scripts de inferencia y resultados de evaluación, por lo que puede usarse como referencia para comparar la precisión y latencia de ONNX, TFLite y QNN nativo en un mismo dispositivo.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (recorte bilineal de 224 píxeles, mismo preprocesado para FP32 y los tres caminos HTP):

| Partición ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 61,72% / 83,23% | 61,37% / 82,75% | 61,37% / 82,75% | 61,37% / 82,75% |
| disjoint | 3.902 | 69,53% / 90,93% | 68,96% / 90,47% | 68,96% / 90,47% | 68,96% / 90,47% |
| topimages-confirm | 3.869 | 79,43% / 95,27% | 79,35% / 95,12% | 79,35% / 95,12% | 79,35% / 95,12% |

La pérdida relativa de cada formato respecto a FP32 es inferior a 1 punto porcentual. La model card advierte de que el preprocesado difiere de los benchmarks del publicador/paper, que el solapamiento con el preentrenamiento es desconocido y que no se midió la validación completa de ImageNet-1k.

Latencia en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230; p95 en milisegundos, mediana de cuatro valores p95 por brazo, 10 calentamientos y 500 imágenes por ejecución, orden ABBABAAB; incluye decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluye E/S de fichero, carga y creación de contexto):

| Runtime | Referencia por defecto p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,435 | 1,046 | 27,1% |
| tflite | 1,208 | 0,962 | 20,4% |
| nativo | 2,918 | 2,280 | 21,9% |

La referencia se reconstruyó desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración existente de 400 imágenes; no es un modelo publicado por Qualcomm. La referencia conserva E/S en coma flotante en los límites, mientras que este modelo usa E/S en bytes.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: menos de 7 MiB de pesos por artefacto (6,15 MiB ONNX, 6,36 MiB TFLite, 6,84 MiB QNN); el consumo total de memoria depende del runtime y del búfer de entrada (224x224x3 bytes).
- GPU recomendadas: no requiere GPU; está orientado a CPU (ONNX Runtime, LiteRT) y al HTP de Qualcomm (QCS8550) para aceleración.
- Cabe en cualquier GPU de consumo y en dispositivos embebidos sin GPU dedicada; también en Raspberry Pi y similares mediante ONNX Runtime o LiteRT en CPU.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegado QNN en Linux), QNN nativo con `qnn-net-run` y librerías `libQnnHtp.so` en Linux aarch64.
- Latencia y throughput: p95 de 1,046 ms (ONNX), 0,962 ms (TFLite) y 2,280 ms (nativo) en QCS8550 HTP, incluyendo decodificación JPEG, recorte, empaquetado, inferencia y Top-5. No se proporcionan cifras de throughput en CPU genérica.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RegNetY-006-pycls INT8 (este paquete) | no disponible en la card (base RegNetY-006) | 224x224 RGB | ImageNetV2 mf: 61,37% Top-1 (INT8) | MIT | Hugging Face (ONNX, TFLite, QNN) |
| `timm/regnety_006.pycls_in1k` (FP32) | no disponible en la card | 224x224 RGB | ImageNetV2 mf: 61,72% Top-1 (FP32) | MIT | Hugging Face (safetensors) |
| MobileNetV3-Small (referencia de la misma categoría) | no disponible | 224x224 RGB | no disponible en la información proporcionada | Apache 2.0 (según timm) | timm / Hugging Face |
| EfficientNet-B0 (referencia de la misma categoría) | no disponible | 224x224 RGB | no disponible en la información proporcionada | Apache 2.0 (según timm) | timm / Hugging Face |

No se han publicado en la información disponible comparativas directas con otros modelos cuantizados de la misma categoría; los datos de MobileNetV3-Small y EfficientNet-B0 no se incluyen en la model card y no se han verificado aquí.

## Limitaciones y advertencias

- Es un clasificador de 1.000 clases de ImageNet; no genera texto, no razona y no admite otras tareas de visión como detección o segmentación.
- La precisión se evaluó en ImageNetV2 con un preprocesado distinto al de los benchmarks del paper; el solapamiento con el preentrenamiento es desconocido y no se midió la validación completa de ImageNet-1k.
- La cuantización INT8 introduce una pérdida de hasta ~0,6 puntos porcentuales de Top-1 frente a FP32 en las particiones evaluadas; en dominios fuera de ImageNet el impacto puede ser mayor.
- El contexto QNN nativo está compilado específicamente para QCS8550 HTP con QAIRT 2.47.0.260601114230; no es portable a otros SoC ni a otras versiones del runtime sin recompilación.
- El modelo base y este paquete tienen licencia MIT, pero los scripts de ejemplo y las etiquetas tienen licencias de terceros recogidas en `THIRD_PARTY_LICENSES.txt`; conviene revisarlas antes de uso comercial.
- La entrada debe ser un recorte RGB de 224x224 con el mismo esquema de recorte bilineal usado en la evaluación para reproducir las cifras de precisión.
- No se documentan sesgos del modelo base ni su comportamiento en imágenes fuera de distribución; al ser un clasificador de ImageNet, hereda los sesgos de sus etiquetas y datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/regnety-006-pycls-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/regnety_006.pycls_in1k
- Checkpoint original (safetensors): https://huggingface.co/timm/regnety_006.pycls_in1k/resolve/19da2f91f8b56021ec9ea4060fc99cd4317e753a/model.safetensors
- README del modelo base (commit fijado): https://huggingface.co/timm/regnety_006.pycls_in1k/blob/19da2f91f8b56021ec9ea4060fc99cd4317e753a/README.md
- Descarga ONNX: https://huggingface.co/anan19990108/regnety-006-pycls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/regnety-006-pycls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga QNN context: https://huggingface.co/anan19990108/regnety-006-pycls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Licencia MIT: https://huggingface.co/anan19990108/regnety-006-pycls-int8-onnx-tflite-qnn/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/regnety-006-pycls-int8-onnx-tflite-qnn/blob/main/NOTICE
- Licencias de ejemplos y etiquetas: https://huggingface.co/anan19990108/regnety-006-pycls-int8-onnx-tflite-qnn/blob/main/THIRD_PARTY_LICENSES.txt
- Sumas de verificación: https://huggingface.co/anan19990108/regnety-006-pycls-int8-onnx-tflite-qnn/blob/main/SHA256SUMS
