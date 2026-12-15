# anan19990108/regnetx-006-pycls-int8-onnx-tflite-qnn

## Resumen

RegNetX-006-pycls INT8 es un paquete de artefactos cuantizados a 8 bits (ONNX, TFLite y QNN) derivado del modelo de clasificación de imágenes timm/regnetx_006.pycls_in1k. Lo publica el usuario anan19990108 y resuelve un problema muy concreto de despliegue: llevar un clasificador ImageNet de 1.000 clases a entornos de borde con pesos y activaciones en INT8, incluyendo ejecución nativa sobre el DSP HTP de Qualcomm (QCS8550) mediante el runtime QNN.

El modelo base es una red convolucional de la familia RegNetX (diseño de espacio de búsqueda de redes neuronales de Facebook AI Research), con unas 6,2 millones de parámetros en FP32. Esta versión cuantizada reduce el tamaño de cada artefacto a entre 6,20 MiB (ONNX) y 7,49 MiB (contexto QNN), lo que permite desplegarlo en dispositivos móviles y embebidos con memoria muy limitada.

Su relevancia actual radica en que proporciona tres formatos de despliegue listos para producción con una pérdida de precisión inferior a 1 punto porcentual respecto al modelo FP32 en los conjuntos de validación medidos (ImageNetV2), además de latencias p95 inferiores a 1 ms en el HTP de QCS8550 para las rutas ONNX y TFLite. La licencia MIT facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetX (red convolucional, familia RegNet de Facebook AI Research) |
| Parametros totales | Aproximadamente 6,2 millones (modelo base timm/regnetx_006.pycls_in1k) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones, W8A8) |
| Idiomas soportados | No disponible (modelo de clasificación de imágenes, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (6,20 MiB), TFLite (6,37 MiB), QNN context (7,49 MiB) |

## Arquitectura y entrenamiento

El modelo subyacente es RegNetX-006, una red convolucional diseñada mediante búsqueda sistemática del espacio de diseño de redes (RegNet, "Designing Network Design Spaces", Radosavovic et al., 2020). RegNetX emplea bloques residuales con convoluciones agrupadas y una parametrización uniforme de la anchura y la profundidad por etapa; la variante 006 corresponde a la configuración más pequeña de la familia, con unos 6,2 millones de parámetros.

El checkpoint base timm/regnetx_006.pycls_in1k fue preentrenado por el equipo de timm sobre ImageNet-1k con el pipeline de entrenamiento estándar de PyTorch Image Models (aumento de datos, optimizador SGD/LAMB y receta de clasificación de imágenes). Sobre ese checkpoint, el autor de esta ficha aplicó cuantización post-entrenamiento a INT8 (pesos y activaciones), generando tres artefactos: ONNX para ONNX Runtime en CPU y QNN EP en Linux, TFLite para LiteRT en CPU y delegado QNN en Linux, y un contexto QNN nativo para el HTP de QCS8550 con QAIRT 2.47.0.260601114230.

El modelo incorpora la normalización de entrada dentro del grafo: la entrada son píxeles RGB en bruto, en formato NCHW para ONNX/nativo y NHWC con signo para TFLite. No se documenta si hubo ajuste fino tras la cuantización ni el conjunto de calibración utilizado más allá de la referencia a un conjunto de 400 imágenes empleado por Qualcomm AI Hub para la comparativa de latencia.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224x224 píxeles.
- Inferencia cuantizada a INT8 con pesos y activaciones de 8 bits en los tres formatos.
- Ejecución en CPU mediante ONNX Runtime y LiteRT, y en el DSP HTP de Qualcomm mediante QNN (contexto nativo y delegados).
- Normalización de entrada integrada en el modelo (no requiere preprocesado externo de normalización).
- Salida con los cinco mejores IDs de clase, etiquetas y probabilidades cuantizadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imágenes puro.
- No dispone de modo de razonamiento (thinking) ni de entrada de texto o audio.

## Casos de uso

- Clasificación en el borde en dispositivos Android: el artefacto TFLite (6,37 MiB) se integra en aplicaciones móviles mediante LiteRT y clasifica recortes de cámara en tiempo real sin conexión, con un coste de memoria mínimo.
- Procesamiento de imágenes en DSP de Qualcomm: el contexto QNN (7,49 MiB) se ejecuta en el HTP de QCS8550 con latencia p95 inferior a 1 ms (0,953 ms en TFLite, 0,964 ms en ONNX, 2,192 ms en nativo), adecuado para pipelines de visión en tiempo real en dispositivos con ese SoC.
- Etiquetado automático de grandes volúmenes de imágenes: con ONNX Runtime en CPU se pueden procesar lotes de recortes 224x224 para generar etiquetas ImageNet a gran escala sin GPU, aprovechando el tamaño reducido del modelo.
- Filtrado previo en pipelines de visión: usar el clasificador como etapa rápida de descarte (por ejemplo, detectar si un recorte contiene una clase de interés) antes de invocar modelos más pesados.
- Prototipado de sistemas de búsqueda visual: generar embeddings o etiquetas de clase para indexar catálogos de imágenes en entornos con recursos limitados.
- Validación de despliegue en CI: los tres formatos y los scripts de ejemplo permiten verificar en integración continua que la cuantización no degrada la precisión más allá del umbral de 1 punto porcentual documentado.
- Educación y demostraciones de cuantización: el paquete incluye scripts de inferencia y comparativas de latencia que sirven como referencia reproducible de un flujo de cuantización W8A8 de principio a fin.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (recorte bilineal de 224 píxeles, misma preprocesación para FP32 y las tres rutas cuantizadas):

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 59,82% / 82,08% | 59,51% / 81,39% | 59,51% / 81,39% | 59,51% / 81,39% |
| disjoint | 3.902 | 68,91% / 89,16% | 68,61% / 88,72% | 68,61% / 88,72% | 68,61% / 88,72% |
| topimages-confirm | 3.869 | 79,48% / 95,06% | 78,99% / 95,01% | 78,99% / 95,01% | 78,99% / 95,01% |

La pérdida relativa de cada ruta cuantizada frente a FP32 es inferior a 1 punto porcentual. No se midió la validación completa de ImageNet-1k y se desconoce el solapamiento con el preentrenamiento.

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230; tiempo extremo a extremo con decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5; 10 calentamientos y 500 imágenes por ejecución, orden ABBABAAB; mediana de cuatro valores p95 por brazo):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,346 | 0,964 | 28,4% |
| tflite | 1,199 | 0,953 | 20,5% |
| nativo | 2,805 | 2,192 | 21,8% |

La referencia se reconstruyó desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. La comparativa mide artefactos desplegables con presupuestos de optimización local distintos, no algoritmos de cuantización aislados.

## Requisitos de hardware

- Tamaño de artefactos: 6,20 MiB (ONNX), 6,37 MiB (TFLite), 7,49 MiB (contexto QNN); caben en cualquier dispositivo con unos pocos megabytes de memoria libre.
- VRAM estimada para inferencia: no aplica en el sentido de GPU; el modelo está pensado para CPU y DSP. En una GPU convencional el consumo sería mínimo (del orden de decenas de megabytes incluyendo buffers de activación), pero no se documentan requisitos de VRAM.
- GPU recomendadas: no se documentan; el modelo no está orientado a GPU. El destino principal es el HTP de Qualcomm QCS8550 y CPU Linux aarch64/x86.
- Cabe en cualquier GPU de consumo y en dispositivos móviles/embebidos; el límite real es la memoria del dispositivo (menos de 10 MiB para los pesos).
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegado QNN en Linux), y ejecución nativa con qnn-net-run y las bibliotecas libQnnHtp.so del runtime QNN (QAIRT 2.47.0.260601114230), que deben aportarse por separado.
- Latencia y throughput estimados: p95 de 0,953 ms (TFLite), 0,964 ms (ONNX) y 2,192 ms (nativo) en QCS8550 HTP, incluyendo decodificación JPEG en memoria y empaquetado. No se documenta throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Precisión (ImageNetV2 mf Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RegNetX-006 INT8 ONNX/TFLite/QNN) | ~6,2 M | Imagen 224x224 RGB | 59,51% (cuantizado); 59,82% FP32 | MIT | Hugging Face |
| timm/regnetx_006.pycls_in1k (FP32) | ~6,2 M | Imagen 224x224 RGB | 59,82% | MIT | Hugging Face |
| Referencia Qualcomm AI Hub (mismo checkpoint, W8A8 por defecto) | ~6,2 M | Imagen 224x224 RGB | No disponible en la información (verificada en 500 imágenes de diagnóstico) | No disponible | No disponible |
| Otras variantes RegNetX de timm (p. ej. regnetx_008, regnetx_016) | Mayor (no disponible en la información) | Imagen 224x224 RGB | No disponible | MIT (según timm) | Hugging Face |

No se dispone de datos comparativos frente a otros clasificadores cuantizados de tamaño similar (por ejemplo, MobileNetV3 o EfficientNet-Lite) en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de 1.000 clases de ImageNet; no genera texto, no razona y no admite entradas fuera de imágenes RGB de 224x224.
- La precisión se midió en subconjuntos de ImageNetV2, no en la validación completa de ImageNet-1k; el solapamiento con los datos de preentrenamiento es desconocido.
- La preprocesación (recorte bilineal de 224 píxeles) difiere de la de los benchmarks del autor original, por lo que las cifras no son directamente comparables con las publicadas para el checkpoint FP32.
- La ruta nativa QNN requiere bibliotecas de runtime y DSP proporcionadas por separado (qnn-net-run, libQnnHtp.so y bibliotecas de target/DSP compatibles con QAIRT 2.47.0.260601114230); no es un paquete autocontenido para ese modo.
- La latencia nativa (2,192 ms p95) es más alta que las rutas ONNX y TFLite en el mismo dispositivo; la elección de ruta debe basarse en la medición en el hardware objetivo.
- Riesgo de sesgo y alucinación: como todo clasificador entrenado en ImageNet, hereda los sesgos de las clases y etiquetas del conjunto; puede asignar etiquetas erróneas con alta confianza en imágenes fuera de distribución.
- El modelo no incluye detección de objetos ni localización; solo clasifica un recorte ya extraído.
- La licencia MIT permite uso comercial, pero se recomienda revisar NOTICE y THIRD_PARTY_LICENSES.txt para las atribuciones de ejemplos y etiquetas.
- El repositorio indica un tamaño de 0,0 GB y no se documentan idiomas soportados ni datos de entrenamiento propios más allá del checkpoint base.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/regnetx-006-pycls-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/regnetx_006.pycls_in1k
- Checkpoint original: https://huggingface.co/timm/regnetx_006.pycls_in1k/resolve/dd492dec3433aab0642bfb52a8ea1a2a3010d75b/model.safetensors
- README del modelo base (commit fijado): https://huggingface.co/timm/regnetx_006.pycls_in1k/blob/dd492dec3433aab0642bfb52a8ea1a2a3010d75b/README.md
- Descarga ONNX: https://huggingface.co/anan19990108/regnetx-006-pycls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/regnetx-006-pycls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga QNN context: https://huggingface.co/anan19990108/regnetx-006-pycls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
