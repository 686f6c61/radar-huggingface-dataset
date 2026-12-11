# anan19990108/seresnext26d-32x4d-bt-int8

## Resumen

El modelo `seresnext26d-32x4d-bt-int8` es una versión cuantizada a INT8 del checkpoint `timm/seresnext26d_32x4d.bt_in1k`, una red convolucional SE-ResNeXt de 26 bloques con factor de cardinalidad 32x4d, preentrenada en ImageNet-1k mediante el procedimiento "bt" (balanced training) del repositorio timm. Lo publica el usuario `anan19990108` y su propósito es ofrecer un artefacto listo para despliegue en dispositivos con aceleración Qualcomm, empaquetado en tres formatos: ONNX, TFLite y contexto QNN para el HTP de la plataforma QCS8550.

A diferencia de una publicación de investigación, este repositorio es un artefacto de ingeniería de despliegue: el modelo original se ha convertido a pesos y activaciones de 8 bits, se ha integrado la normalización dentro del grafo y se ha expuesto una entrada de bytes RGB crudos (NCHW para ONNX y nativo, NHWC con signo para TFLite), eliminando la necesidad de preprocesar en float fuera del modelo. El autor documenta la pérdida de precisión frente a FP32 (inferior a 1 punto porcentual en Top-1 y Top-5 sobre tres particiones de ImageNetV2) y las latencias p95 medidas en el HTP del QCS8550.

Es relevante para desarrolladores que necesitan clasificación de imágenes en el borde (edge computing) con un modelo convolucional compacto, licencia Apache-2.0 y artefactos verificables, en lugar de un transformer multimodal. No es un modelo generativo ni de lenguaje: su única tarea es clasificar un recorte RGB de 224x224 píxeles en una de las 1.000 clases de ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SE-ResNeXt (ResNeXt con módulos Squeeze-and-Excitation), 26 bloques, cardinalidad 32x4d; CNN de clasificación de imágenes |
| Parametros totales | no disponible (el checkpoint base `timm/seresnext26d_32x4d.bt_in1k` es una SE-ResNeXt-26 de tamaño compacto; el autor no publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de una imagen RGB de 224x224 píxeles (recorte bilineal de 224 píxeles) |
| Tipos de cuantizacion | INT8 (pesos y activaciones, W8A8); se distribuyen ONNX, TFLite y contexto QNN; el checkpoint base FP32 no se incluye en este repo |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés derivadas de WordNet/ImageNet) |
| Licencia | Apache-2.0 (con licencia de etiquetas WordNet en `THIRD_PARTY_LICENSES.txt`) |
| Formato de pesos | ONNX (`onnx/model.onnx`), TFLite (`tflite/model.tflite`), contexto QNN (`qnn/linux-aarch64-htp/context.bin`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es una SE-ResNeXt-26d con cardinalidad 32 y ancho 4d, es decir, bloques residuales agrupados con módulos de atención por canal (Squeeze-and-Excitation). El checkpoint base `timm/seresnext26d_32x4d.bt_in1k` fue entrenado sobre ImageNet-1k con el procedimiento "bt" de timm (balanced training, con aumentos y recetas de entrenamiento específicas del repositorio). El autor de esta ficha no documenta el número de tokens/épocas, la composición exacta del dataset ni si hubo destilación o ajuste fino adicional; esa información no está disponible en la model card.

La innovación de esta publicación no está en el entrenamiento, sino en la cadena de cuantización y despliegue. Se generan tres artefactos INT8 ejecutados de forma independiente sobre el HTP de Linux aarch64 (QAIRT 2.47.0.260601114230): ONNX Runtime con EP QNN, LiteRT con delegado QNN y ejecución nativa con `qnn-net-run`. El modelo incorpora la normalización internamente y acepta bytes RGB crudos, lo que reduce el trabajo de preprocesado en el host. El autor compara contra una referencia reconstruida desde el mismo checkpoint con el calibrador W8A8 por defecto de Qualcomm AI Hub y 400 imágenes de calibración, y documenta que la referencia mantiene E/S en float mientras este modelo usa E/S en bytes; por tanto, la comparación de latencia mide artefactos desplegables con presupuestos de optimización distintos, no algoritmos de cuantización aislados.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224 píxeles.
- Salida de Top-5 con IDs de clase, etiquetas y probabilidades cuantizadas.
- Inferencia en CPU (ONNX Runtime, LiteRT) y en acelerador Qualcomm HTP (EP QNN, delegado QNN, contexto nativo).
- Preprocesado integrado: normalización dentro del grafo y entrada de bytes RGB crudos (NCHW para ONNX/nativo, NHWC con signo para TFLite).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión general (detección, segmentación, VQA) ni audio.
- Capacidades multilingües: no aplica; las etiquetas de salida están en inglés (WordNet/ImageNet).

## Casos de uso

- Clasificación de imágenes en dispositivos móviles y de borde: el artefacto TFLite con delegado QNN está pensado para ejecutarse en el HTP de un SoC Qualcomm, con latencias p95 de 1,161 ms en el QCS8550, lo que permite clasificar fotogramas de cámara en tiempo real sin salir del dispositivo.
- Filtrado y moderación de contenido visual en el borde: dado un recorte de 224x224, el modelo devuelve Top-5 de clases ImageNet que pueden usarse como señal preliminar para descartar o etiquetar imágenes antes de enviarlas a un servicio en la nube.
- Preetiquetado en pipelines de anotación: clasificación automática de recortes para sugerir categorías a anotadores humanos, reduciendo el coste de etiquetado en datasets de imágenes de dominio general.
- Indexación y búsqueda de imágenes por categoría: usar la clase predicha como metadato para organizar bibliotecas fotográficas o catálogos, con la ventaja de que el modelo cabe en 0,1 GB de repositorio y se ejecuta en CPU.
- Prototipado de visión en Linux aarch64: el paquete incluye scripts de inferencia ONNX/TFLite y un flujo nativo con `qnn-net-run`, útil para validar la cadena de despliegue Qualcomm antes de integrar modelos mayores.
- Evaluación comparativa de cuantización: sirve como referencia reproducible para medir la pérdida de precisión INT8 frente a FP32 (documentada por debajo de 1 punto porcentual) y la mejora de latencia frente a una referencia W8A8 por defecto.
- Clasificación en entornos con recursos limitados y sin GPU: al ser una CNN compacta cuantizada, puede ejecutarse en CPU con ONNX Runtime o LiteRT en dispositivos sin acelerador dedicado.

## Benchmarks y rendimiento

Precisión sobre ImageNetV2 (recorte bilineal de 224 píxeles; FP32 frente a los tres caminos INT8 sobre HTP Linux):

| Particion ImageNetV2 | Imagenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 65,04% / 85,38% | 64,76% / 84,96% | 64,76% / 84,96% | 64,76% / 84,96% |
| disjoint | 3.902 | 73,30% / 92,41% | 72,73% / 91,59% | 72,73% / 91,59% | 72,73% / 91,59% |
| topimages-confirm | 3.869 | 81,70% / 96,82% | 81,52% / 96,41% | 81,52% / 96,41% | 81,52% / 96,41% |

Latencia p95 extremo a extremo en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230; incluye decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5; excluye E/S de fichero, carga y creación de contexto; 10 calentamientos y 500 imágenes por ejecución, orden ABBABAAB, mediana de cuatro valores p95 por brazo):

| Runtime | Referencia por defecto p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,781 | 1,389 | 22,0% |
| tflite | 1,447 | 1,161 | 19,8% |
| nativo | 3,327 | 2,682 | 19,4% |

El autor advierte que el preprocesado difiere de los benchmarks del editor y del paper, que el solapamiento con el preentrenamiento es desconocido y que no se midió la validación completa de ImageNet-1k. La referencia de latencia se reconstruyó con el calibrador W8A8 por defecto de Qualcomm AI Hub, no es un modelo publicado por Qualcomm y mantiene E/S en float.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es una CNN compacta cuantizada a INT8 y está orientado a inferencia en CPU o en el HTP de un SoC, no a GPU de escritorio.
- GPU recomendadas: no aplica; el autor documenta ejecución en CPU (ONNX Runtime, LiteRT) y en el HTP del QCS8550. No se publican requisitos para A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No se documenta; el tamaño del repositorio es de 0,1 GB, por lo que el artefacto es pequeño, pero el autor no publica pruebas en GPU de consumo.
- Opciones de despliegue: ONNX Runtime (CPU y EP QNN en Linux), LiteRT (CPU y delegado QNN), y ejecución nativa con `qnn-net-run` sobre Linux aarch64 con QAIRT 2.47.0.260601114230 (requiere `RUNTIME_DIR` con `qnn-net-run`, `lib/libQnnHtp.so` y las librerías de runtime/DSP del target, suministradas aparte).
- Latencia y throughput: latencias p95 documentadas en el QCS8550 HTP (ver tabla de benchmarks): 1,389 ms (ONNX), 1,161 ms (TFLite) y 2,682 ms (nativo). No se publica throughput (imágenes por segundo) ni latencias en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seresnext26d-32x4d-bt-int8 (este) | no disponible (SE-ResNeXt-26 32x4d) | imagen 224x224 | ImageNetV2 mf Top-1 64,76% (INT8); 65,04% (FP32) | Apache-2.0 | ONNX, TFLite, QNN |
| timm/seresnext26d_32x4d.bt_in1k (base) | mismo backbone | imagen 224x224 | no disponible en esta ficha (FP32 de referencia del autor: 65,04% Top-1 en ImageNetV2 mf) | Apache-2.0 | safetensors (FP32) |
| Otras CNN compactas de ImageNet (p. ej. ResNet-50, MobileNetV3) | no disponible | imagen 224x224 | no disponible en esta ficha | varía | varía |

No se dispone de datos de benchmarks de terceros en la información proporcionada para establecer una comparación cuantitativa con alternativas; la comparación con el checkpoint base se limita a la pérdida de precisión documentada por el autor.

## Limitaciones y advertencias

- Solo clasifica imágenes en las 1.000 clases de ImageNet; no es un modelo generativo, no responde a texto y no soporta tool calling, agentes ni razonamiento.
- El preprocesado difiere del usado en los benchmarks del editor y del paper original, y el solapamiento con el conjunto de preentrenamiento es desconocido; los números de precisión no son directamente comparables con los publicados por timm.
- No se midió la validación completa de ImageNet-1k; las cifras de precisión provienen de tres particiones de ImageNetV2.
- La comparación de latencia se hace contra una referencia reconstruida con el calibrador W8A8 por defecto de Qualcomm AI Hub (no publicada por Qualcomm) y con E/S en float, mientras este modelo usa E/S en bytes; mide artefactos con distinto presupuesto de optimización, no algoritmos de cuantización aislados.
- La ejecución nativa requiere QAIRT 2.47.0.260601114230 y librerías de runtime/DSP suministradas aparte; no es un artefacto autónomo.
- Sesgos conocidos: no documentados por el autor; al entrenarse en ImageNet, hereda los sesgos de clase y de representación de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar con alta confianza una clase incorrecta en imágenes fuera de distribución o con recortes pobres.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las etiquetas WordNet tienen su propia licencia (`THIRD_PARTY_LICENSES.txt`) que debe revisarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente de los artefactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8
- Modelo base: https://huggingface.co/timm/seresnext26d_32x4d.bt_in1k
- README del checkpoint base (pinneado): https://huggingface.co/timm/seresnext26d_32x4d.bt_in1k/blob/1214c4b9e7470f613b1ffb1f3c0243ce2736b925/README.md
- Checkpoint original (safetensors): https://huggingface.co/timm/seresnext26d_32x4d.bt_in1k/resolve/1214c4b9e7470f613b1ffb1f3c0243ce2736b925/model.safetensors
- Licencia Apache-2.0: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8/blob/main/NOTICE
- Licencias de terceros (WordNet): https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Sumas de verificación: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8/blob/main/SHA256SUMS
- Contrato de tensores: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8/blob/main/assets/labels.json
- Detalles de evaluación: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8/blob/main/evaluation/results.json
- ONNX: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8/blob/main/onnx/model.onnx
- TFLite: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8/blob/main/tflite/model.tflite
- Contexto QNN: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8/blob/main/qnn/linux-aarch64-htp/context.bin
