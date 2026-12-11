# anan19990108/resnet26-bt-int8

## Resumen

resnet26-bt-int8 es una versión cuantizada a int8 del modelo de clasificación de imágenes ResNet-26 con entrenamiento "bt" (bag of tricks) de la librería timm, publicado por el usuario anan19990108. El modelo clasifica un recorte RGB de 224x224 píxeles en una de las 1.000 clases de ImageNet. Su relevancia no reside en la arquitectura en sí, sino en el empaquetado: distribuye tres artefactos int8 (ONNX, TFLite y un contexto QNN para el HTP de Qualcomm) listos para desplegarse en dispositivos con aceleración NPU/DSP, con contratos de entrada de bytes crudos y normalización incluida en el grafo.

La arquitectura subyacente es una ResNet de 26 capas (una variante de ResNet con cuello de botella, del linaje `resnet26.bt_in1k` de timm), un transformer no, sino una CNN clásica con conexiones residuales. El modelo está pensado para inferencia de baja latencia en el borde: el autor reporta mediciones en un SoC QCS8550 con QAIRT 2.47.0, con reducciones de latencia p95 de entre el 19,6 % y el 23,8 % frente a una referencia reconstruida con el flujo por defecto de Qualcomm AI Hub.

El modelo es de nicho y con cero descargas en el momento de la consulta, pero resulta útil como ejemplo de pipeline de cuantización W8A8 multiplataforma (ONNX Runtime, LiteRT y QNN) con evaluación de precisión y latencia documentada. La licencia Apache-2.0 permite uso comercial, aunque las etiquetas WordNet tienen su propia licencia de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-26 (CNN con conexiones residuales, variante "bt" de timm) |
| Parametros totales | no disponible (el modelo base `timm/resnet26.bt_in1k` ronda los 16 M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 RGB) |
| Tipos de cuantizacion | int8 (pesos y activaciones, W8A8) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (etiquetas WordNet con licencia de terceros) |
| Formato de pesos | ONNX, TFLite, contexto QNN (`context.bin`) |

## Arquitectura y entrenamiento

La red es una ResNet-26 en la configuración "bt" (bag of tricks) de timm, es decir, una CNN residual con bloques bottleneck y recetas de entrenamiento mejoradas respecto al ResNet original. El checkpoint base es `timm/resnet26.bt_in1k`, entrenado sobre ImageNet-1k. Sobre ese checkpoint, el autor aplica una cuantización post-entrenamiento a int8 (W8A8) y genera tres artefactos independientes: un grafo ONNX para ONNX Runtime (CPU y QNN EP en Linux), un modelo TFLite para LiteRT (CPU y delegado QNN en Linux) y un contexto QNN precompilado para el HTP del QCS8550 en Linux aarch64 con QAIRT 2.47.0.

Una innovación práctica destacable es que el modelo incorpora la normalización dentro del propio grafo y acepta píxeles RGB crudos como entrada: NCHW para ONNX y nativo, y NHWC con signo para TFLite. Esto elimina el preprocesado en el host y reduce el coste de integración. El autor documenta el contrato de tensores en `config.json` y las etiquetas en `assets/labels.json`. No se detalla en la información disponible el número de tokens de entrenamiento (no aplica), la composición del dataset más allá de ImageNet-1k ni si hubo ajuste fino adicional tras la cuantización.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia int8 con pesos y activaciones de 8 bits en tres runtimes: ONNX Runtime, LiteRT (TFLite) y QNN HTP.
- Normalización integrada: acepta bytes RGB crudos sin preprocesado externo de media/desviación.
- Salida de Top-5 con IDs de clase, etiquetas y probabilidades cuantizadas.
- Despliegue en el borde con aceleración NPU/DSP en Qualcomm QCS8550 (HTP).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles o embebidos: el artefacto TFLite int8 se integra en apps Android o Linux con LiteRT y clasifica recortes de 224x224 con latencia de alrededor de 1 ms p95 en el HTP del QCS8550, adecuado para preetiquetado en cámara.
- Preetiquetado en pipelines de datos: usar el modelo ONNX en CPU para etiquetar grandes lotes de imágenes antes de un entrenamiento supervisado, aprovechando su bajo coste computacional y su precisión Top-1 cercana al 62 % en ImageNetV2-mf.
- Moderación de contenido visual en el borde: clasificación rápida de fotogramas en dispositivos con NPU Qualcomm para filtrar categorías sensibles antes de enviar la imagen a la nube.
- Automatización industrial con visión: inspección de piezas o clasificación de productos en líneas de montaje donde se requiere latencia inferior a 3 ms y no hay GPU disponible, usando el contexto QNN nativo.
- Prototipado de pipelines de cuantización: servir como referencia reproducible de cómo generar y validar artefactos int8 (ONNX, TFLite, QNN) con métricas de precisión y latencia documentadas, útil para equipos que preparan sus propios modelos para Qualcomm AI Hub.
- Clasificación offline en robótica o drones: al caber en el HTP de un SoC móvil y no requerir conexión, permite etiquetar escenas en tiempo real en plataformas con restricciones de energía.
- Benchmark de runtimes en el borde: comparar el rendimiento de ONNX Runtime, LiteRT y QNN sobre el mismo modelo y hardware para decidir la pila de despliegue.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (recorte bilineal de 224 píxeles, mismas condiciones para FP32 e int8):

| Split | Imágenes | FP32 Top-1 / Top-5 | ONNX int8 | TFLite int8 | Nativo int8 |
|---|---:|---|---|---|---|
| mf | 10.000 | 62,15 % / 83,63 % | 61,88 % / 83,47 % | 61,88 % / 83,47 % | 61,88 % / 83,47 % |
| disjoint | 3.902 | 70,84 % / 90,85 % | 70,58 % / 90,47 % | 70,58 % / 90,47 % | 70,58 % / 90,47 % |
| topimages-confirm | 3.869 | 80,87 % / 95,81 % | 81,03 % / 95,74 % | 81,03 % / 95,74 % | 81,03 % / 95,74 % |

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0), extremo a extremo incluyendo decodificación JPEG, recorte, empaquetado, inferencia y Top-5:

| Runtime | Referencia por defecto p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,504 | 1,147 | 23,8 % |
| tflite | 1,287 | 1,034 | 19,6 % |
| nativo | 2,989 | 2,351 | 21,3 % |

Nota del autor: la referencia se reconstruye desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y un conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. La validación completa de ImageNet-1k no se midió.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser un modelo int8 de ~16 M de parámetros (estimación no confirmada), el peso en memoria es del orden de decenas de MB; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican. Para el artefacto ONNX, cualquier CPU moderna o GPU con ONNX Runtime es suficiente; para el artefacto nativo se requiere un SoC con HTP Qualcomm (probado en QCS8550).
- Cabe en GPU consumer: sí, con enorme margen, dado el tamaño reducido del modelo.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegado QNN en Linux), QNN nativo con `qnn-net-run` y QAIRT 2.47.0.260601114230.
- Latencia y throughput: p95 de 1,147 ms (ONNX), 1,034 ms (TFLite) y 2,351 ms (nativo) en QCS8550 HTP, con 10 calentamientos y 500 imágenes por ejecución. No se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet26-bt-int8 (este) | no disponible (~16 M, no confirmado) | 224x224 RGB | 61,88 % Top-1 en ImageNetV2-mf (int8) | Apache-2.0 | HF, ONNX/TFLite/QNN |
| timm/resnet26.bt_in1k (base FP32) | no disponible | 224x224 RGB | 62,15 % Top-1 en ImageNetV2-mf | Apache-2.0 | HF |
| ResNet-50 int8 (referencias habituales de Qualcomm AI Hub) | no disponible | 224x224 RGB | no disponible en esta información | varía | Qualcomm AI Hub |
| MobileNetV3 int8 | no disponible | 224x224 RGB | no disponible en esta información | varía | varias |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada más allá del propio modelo base FP32.

## Limitaciones y advertencias

- Solo clasifica 1.000 clases de ImageNet; cualquier uso fuera de ese vocabulario requerirá reentrenamiento o fine-tuning, no soportado por los artefactos cuantizados.
- La validación completa de ImageNet-1k no se midió; las cifras de precisión proceden de ImageNetV2 y de subconjuntos, y el solapamiento con el preentrenamiento es desconocido.
- La comparación de latencia frente a la referencia usa presupuestos de optimización distintos (byte I/O frente a float boundary I/O), por lo que no aísla el efecto del cuantizador.
- El artefacto nativo exige QAIRT 2.47.0.260601114230 y bibliotecas de runtime y DSP suministradas por separado; no es portable a otras versiones sin recompilar.
- El contexto QNN está compilado para QCS8550 HTP en Linux aarch64; no funcionará en otros SoC sin regeneración.
- Riesgo de sesgo: hereda los sesgos de ImageNet-1k en cuanto a representación de clases y contextos; puede fallar en dominios visuales alejados de las fotos de ImageNet.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Licencia: el modelo es Apache-2.0, pero las etiquetas WordNet tienen licencia de terceros documentada en `THIRD_PARTY_LICENSES.txt`; revisar antes de uso comercial.
- Sin mantenimiento aparente: cero descargas y cero likes en el momento de la consulta; el autor no ofrece garantías de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnet26-bt-int8
- Modelo base: https://huggingface.co/timm/resnet26.bt_in1k
- Checkpoint original: https://huggingface.co/timm/resnet26.bt_in1k/resolve/76ee10a47c8d677cfce096a8ff2c813d0c29b739/model.safetensors
- README del modelo base (fijado): https://huggingface.co/timm/resnet26.bt_in1k/blob/76ee10a47c8d677cfce096a8ff2c813d0c29b739/README.md
- Licencia: https://huggingface.co/anan19990108/resnet26-bt-int8/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/resnet26-bt-int8/blob/main/NOTICE
- Licencias de terceros: https://huggingface.co/anan19990108/resnet26-bt-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Sumas de verificación: https://huggingface.co/anan19990108/resnet26-bt-int8/blob/main/SHA256SUMS
- Contrato de tensores: https://huggingface.co/anan19990108/resnet26-bt-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnet26-bt-int8/blob/main/assets/labels.json
- Detalles de evaluación: https://huggingface.co/anan19990108/resnet26-bt-int8/blob/main/evaluation/results.json
- ONNX: https://huggingface.co/anan19990108/resnet26-bt-int8/blob/main/onnx/model.onnx
- TFLite: https://huggingface.co/anan19990108/resnet26-bt-int8/blob/main/tflite/model.tflite
- Contexto QNN: https://huggingface.co/anan19990108/resnet26-bt-int8/blob/main/qnn/linux-aarch64-htp/context.bin
