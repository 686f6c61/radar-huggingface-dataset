# anan19990108/regnetx-004-pycls-int8

## Resumen

regnetx-004-pycls-int8 es una versión cuantizada a INT8 del modelo de clasificación de imágenes RegNetX-004, originalmente publicado por el equipo de timm (PyTorch Image Models) bajo el identificador timm/regnetx_004.pycls_in1k. Lo desarrolla el usuario anan19990108 y su aportación principal no es un modelo nuevo, sino un conjunto de artefactos desplegables en tres formatos (ONNX, TFLite y un contexto nativo QNN para el HTP de Qualcomm) que ejecutan la misma red con pesos y activaciones de 8 bits.

El modelo resuelve una tarea acotada y bien definida: clasificar un recorte RGB de 224x224 píxeles en una de las 1.000 clases de ImageNet. La relevancia de esta ficha no está en la arquitectura (un CNN RegNetX estándar de la familia de 4 GFLOPS), sino en la ingeniería de despliegue: el autor demuestra que los tres caminos de ejecución en Linux sobre el acelerador HTP del SoC QCS8550 producen exactamente las mismas predicciones y que la pérdida de precisión frente a FP32 se mantiene por debajo de 1 punto porcentual.

Se trata, por tanto, de un artefacto de inferencia en el borde (edge), orientado a dispositivos con acelerador neuronal Qualcomm, no de un modelo generativo ni multimodal. No dispone de contexto textual, tool calling ni capacidades de razonamiento: es un clasificador de visión puro.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RegNetX-004 (CNN, familia RegNet de Facebook AI Research) |
| Parámetros totales | no disponible (el modelo base RegNetX-004 ronda los 5,2 M de parámetros, dato no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 224x224 RGB) |
| Tipos de cuantización | INT8 (pesos y activaciones, W8A8) en ONNX, TFLite y QNN HTP |
| Idiomas soportados | no disponible (no aplica, tarea de clasificación visual) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite, QNN context binary (context.bin para Linux aarch64 HTP) |

## Arquitectura y entrenamiento

La red subyacente es un RegNetX-004, un CNN de la familia RegNet propuesta por Facebook AI Research, caracterizada por un diseño de espacio de búsqueda paramétrico que produce familias de redes con escalado predecible. El checkpoint base es timm/regnetx_004.pycls_in1k, entrenado por el equipo de timm sobre ImageNet-1k (1.000 clases) con resolución de 224x224. La información proporcionada no detalla el número de tokens, la composición exacta del dataset de preentrenamiento ni si hubo técnicas de ajuste fino adicionales; tampoco se documenta la receta de calibración INT8 más allá de mencionar un conjunto de 400 imágenes de calibración para la referencia de Qualcomm AI Hub.

La innovación técnica de esta versión es la cuantización y el empaquetado multi-runtime. El modelo incorpora la normalización dentro del propio grafo (la entrada son píxeles RGB en crudo, NCHW para ONNX y nativo, NHWC con signo para TFLite), lo que simplifica la integración en pipelines de producción. Los tres artefactos (ONNX, TFLite y QNN) se ejecutan de forma independiente sobre el HTP del QCS8550 y producen resultados idénticos entre sí, lo que sugiere un proceso de cuantización reproducible y consistente entre runtimes.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia INT8 con pesos y activaciones de 8 bits en tres formatos: ONNX (CPU ONNX Runtime y QNN EP en Linux), TFLite (CPU LiteRT y QNN delegate en Linux) y contexto nativo QNN para el HTP del QCS8550.
- Normalización integrada en el grafo: acepta píxeles RGB en crudo, sin preprocesado externo de normalización.
- Salida de Top-5 con IDs de clase, etiquetas y probabilidades cuantizadas.
- Ejecución nativa mediante qnn-net-run con runtime y librerías DSP suministradas por separado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador visual puro.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles y embebidos: el contexto QNN para HTP del QCS8550 permite ejecutar la inferencia en el acelerador neuronal con latencias p95 de 2,068 ms, adecuado para aplicaciones de cámara en tiempo real en dispositivos con ese SoC.
- Moderación de contenido visual en el borde: al clasificar recortes en 1.000 categorías con un modelo de ~5 M de parámetros y formato INT8, se puede desplegar en gateways o cámaras IP para filtrar imágenes antes de enviarlas a la nube.
- Indexación y etiquetado automático de bibliotecas de imágenes: el modelo ONNX puede ejecutarse en CPU con ONNX Runtime para procesar lotes de imágenes y generar etiquetas Top-5 con probabilidades, integrándose en pipelines de gestión de activos digitales.
- Preprocesado para sistemas de búsqueda visual: las probabilidades de clase sirven como señal auxiliar o filtro previo en un sistema de recuperación de imágenes, reduciendo el espacio de búsqueda antes de un modelo de embeddings más pesado.
- Prototipado y validación de pipelines de cuantización: al ofrecer tres artefactos con precisión verificada frente a FP32 en tres splits de ImageNetV2, sirve como referencia para comparar el comportamiento de ONNX Runtime, LiteRT y QNN HTP en el mismo hardware.
- Aplicaciones de robótica y visión industrial de bajo consumo: el modelo TFLite con delegado QNN puede integrarse en sistemas Linux aarch64 con acelerador Qualcomm para tareas de inspección o reconocimiento de objetos en cadenas de producción.
- Evaluación de despliegue en el borde para investigación: investigadores que necesitan un clasificador ligero y reproducible con licencia MIT pueden usar los artefactos como baseline en estudios de eficiencia energética o latencia en SoCs Qualcomm.

## Benchmarks y rendimiento

Precisión sobre ImageNetV2 (Top-1 / Top-5), comparando FP32 con los tres caminos INT8 en Linux HTP:

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 58,04% / 80,14% | 57,77% / 79,78% | 57,77% / 79,78% | 57,77% / 79,78% |
| disjoint | 3.902 | 67,35% / 88,65% | 67,12% / 88,49% | 67,12% / 88,49% | 67,12% / 88,49% |
| topimages-confirm | 3.869 | 78,08% / 94,49% | 77,93% / 94,24% | 77,93% / 94,24% | 77,93% / 94,24% |

Latencia p95 (ms) en QCS8550 HTP, Linux aarch64, QAIRT 2.47.0.260601114230, extremo a extremo incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5:

| Runtime | Referencia por defecto p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,247 | 0,839 | 32,7% |
| tflite | 1,032 | 0,781 | 24,3% |
| nativo | 2,669 | 2,068 | 22,5% |

La referencia es una reconstrucción del mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y un conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. La comparación de latencia mide artefactos desplegables con distintos presupuestos de optimización local, no algoritmos de cuantización aislados. No se midió la validación completa de ImageNet-1k.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo es un CNN de ~5 M de parámetros cuantizado a INT8, por lo que ocupa del orden de unos pocos megabytes en memoria. El contexto QNN está pensado para ejecutarse en el HTP de un SoC, no en una GPU discreta.
- GPU recomendadas: no aplica; el objetivo es el acelerador HTP del QCS8550 (SoC Qualcomm) y CPU en Linux. Para ONNX en CPU, un procesador x86-64 o aarch64 moderno es suficiente.
- ¿Cabe en GPU consumer? No es el caso de uso; el modelo está diseñado para inferencia en el borde con acelerador neuronal integrado.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), LiteRT/TFLite (CPU y QNN delegate), qnn-net-run nativo con QAIRT 2.47.0.260601114230, y Python 3.12 en host Linux para los ejemplos.
- Latencia y throughput: p95 de 0,781 ms (TFLite), 0,839 ms (ONNX) y 2,068 ms (nativo) en QCS8550 HTP, medidas con 10 calentamientos y 500 imágenes por ejecución en orden ABBABAAB, reportando la mediana de cuatro valores p95 por brazo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnetx-004-pycls-int8 (este) | no disponible (~5 M) | 224x224 RGB | 57,77% Top-1 en ImageNetV2 mf (INT8) | MIT | Hugging Face |
| timm/regnetx_004.pycls_in1k (base) | no disponible (~5 M) | 224x224 RGB | 58,04% Top-1 en ImageNetV2 mf (FP32) | MIT | Hugging Face |
| Referencia Qualcomm AI Hub W8A8 (reconstrucción) | mismo checkpoint | 224x224 RGB | verificada en 500 imágenes de diagnóstico | no disponible | no es un modelo publicado |

No se dispone de datos de benchmarks de otros clasificadores ligeros comparables en la información proporcionada, por lo que no se incluyen filas adicionales.

## Limitaciones y advertencias

- Modelo puramente discriminativo de visión: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso conversacional o multimodal queda fuera de su alcance.
- Sesgos: al estar entrenado sobre ImageNet-1k, hereda los sesgos de etiquetado y representación de ese dataset; la información proporcionada no documenta un análisis de sesgos específico.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases ambiguas o imágenes fuera de la distribución de ImageNet.
- Precisión no medida en la validación completa de ImageNet-1k; los resultados se limitan a tres splits de ImageNetV2, y el solapamiento con el preentrenamiento es desconocido.
- El camino nativo requiere suministrar por separado el runtime QNN (qnn-net-run, libQnnHtp.so y librerías DSP) y mantener el layout del paquete en el target Linux aarch64.
- El contexto QNN está atado a un hardware concreto (QCS8550 HTP) y a una versión de QAIRT (2.47.0.260601114230); no es portable a otros aceleradores sin recompilación.
- La comparación de latencia frente a la referencia de Qualcomm AI Hub no aísla el algoritmo de cuantización: mide artefactos con distintos presupuestos de optimización.
- Licencia MIT: permite uso comercial, pero se debe conservar la atribución indicada en NOTICE y respetar las licencias de ejemplo y etiquetas recogidas en THIRD_PARTY_LICENSES.txt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/regnetx-004-pycls-int8
- Modelo base: https://huggingface.co/timm/regnetx_004.pycls_in1k
- README del modelo base (commit fijado): https://huggingface.co/timm/regnetx_004.pycls_in1k/blob/96def0eae670bf27b9c6ae63b829357dd0f4a726/README.md
- Checkpoint original: https://huggingface.co/timm/regnetx_004.pycls_in1k/resolve/96def0eae670bf27b9c6ae63b829357dd0f4a726/model.safetensors
- Licencia MIT del modelo: https://huggingface.co/anan19990108/regnetx-004-pycls-int8/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/regnetx-004-pycls-int8/blob/main/NOTICE
- Licencias de ejemplo y etiquetas: https://huggingface.co/anan19990108/regnetx-004-pycls-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Sumas de verificación: https://huggingface.co/anan19990108/regnetx-004-pycls-int8/blob/main/SHA256SUMS
- Contrato de tensor: https://huggingface.co/anan19990108/regnetx-004-pycls-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/regnetx-004-pycls-int8/blob/main/assets/labels.json
- Detalles de evaluación: https://huggingface.co/anan19990108/regnetx-004-pycls-int8/blob/main/evaluation/results.json
