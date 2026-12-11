# anan19990108/regnetx-008-pycls-int8

## Resumen

RegNetX-008 INT8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes `timm/regnetx_008.pycls_in1k`, publicada por el usuario anan19990108. El modelo original pertenece a la familia RegNetX, una arquitectura de redes neuronales convolucionales diseñada mediante búsqueda de diseño (design space exploration) por Facebook AI Research, y en este caso concreto se distribuye en tres formatos optimizados para despliegue en el borde: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm.

La relevancia de esta ficha radica en que no se trata de un modelo de lenguaje, sino de un clasificador de imágenes de 1.000 clases ImageNet que opera sobre recortes RGB de 224x224 píxeles. Su interés está en la cuantización INT8 (pesos y activaciones de 8 bits) y en la comparación de latencia y precisión entre tres rutas de ejecución independientes sobre el mismo hardware (QCS8550 HTP, Linux aarch64), lo que lo hace útil para evaluar pipelines de despliegue en dispositivos móviles y embebidos.

El repositorio tiene un tamaño de 0,0 GB (artefactos ligeros por la cuantización), licencia MIT y fue creado en diciembre de 2026. No dispone de descargas ni likes, y la model card está redactada en inglés. La información disponible se limita a la model card y a los metadatos de Hugging Face; no hay paper asociado ni datos de entrenamiento propios, ya que el modelo es una conversión del checkpoint original de timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetX (CNN, familia RegNet, checkpoint timm/regnetx_008.pycls_in1k) |
| Parametros totales | no disponible (RegNetX-008 es el modelo mas pequeno de la familia; el dato exacto no figura en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagenes; entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones de 8 bits, W8A8) |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas ImageNet en ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite, QNN context (context.bin para HTP) |

## Arquitectura y entrenamiento

El modelo base es RegNetX-008, una red convolucional de la familia RegNet propuesta por Facebook AI Research. RegNet se caracteriza por un espacio de diseño parametrizado (ancho, profundidad, grupos, cuello de botella) del que se derivan variantes como RegNetX (sin bloque de cuello de botella adicional) y RegNetY (con Squeeze-and-Excitation). La variante `pycls_in1k` de timm corresponde a un checkpoint entrenado sobre ImageNet-1k con la librería pycls. No se dispone en la información proporcionada del número exacto de parámetros, del número de tokens (en este caso, imágenes) de entrenamiento ni de si hubo técnicas de aumento de datos específicas más allá de las habituales en pycls.

La contribución de esta ficha no es el entrenamiento, sino la cuantización post-entrenamiento a INT8 y la generación de tres artefactos desplegables: ONNX (para ONNX Runtime en CPU y QNN EP en Linux), TFLite (para LiteRT en CPU y QNN delegate en Linux) y un contexto QNN nativo para el HTP de QCS8550 con QAIRT 2.47.0.260601114230. La model card indica que el modelo incorpora la normalización internamente y que la entrada es RGB en bruto: NCHW para ONNX/nativo y NHWC con signo para TFLite. La calibración se realizó con un conjunto de 400 imágenes, y la comparación de latencia se hace contra una referencia reconstruida con el W8A8 por defecto de Qualcomm AI Hub, no contra un modelo publicado por Qualcomm. No se documentan innovaciones como decodificación especulativa ni atención lineal, por tratarse de una CNN de clasificación.

## Capacidades

- Clasificación de imágenes en 1.000 clases ImageNet a partir de un recorte RGB de 224x224 píxeles.
- Salida de cinco clases (Top-5) con IDs, etiquetas y probabilidades cuantizadas.
- Inferencia en CPU mediante ONNX Runtime y LiteRT.
- Inferencia acelerada en el HTP de Qualcomm (QCS8550) mediante QNN, tanto vía ONNX EP y TFLite delegate como vía runtime nativo (qnn-net-run).
- Preprocesamiento integrado (normalización incluida en el grafo), lo que simplifica el pipeline de despliegue.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles y embebidos: el formato TFLite con delegate QNN permite ejecutar el modelo en el HTP de un SoC Qualcomm con latencias p95 inferiores a 1 ms en la ruta TFLite (0,884 ms medidos), adecuado para aplicaciones de cámara en tiempo real.
- Etiquetado automático de imágenes a gran escala: la ruta ONNX en CPU permite procesar lotes de imágenes en servidores sin GPU, con una precisión Top-1 del 61,26% en ImageNetV2-mf, suficiente para tareas de triaje o pre-etiquetado.
- Filtrado y moderación de contenido visual: al clasificar en las 1.000 clases ImageNet, puede usarse como primer filtro para detectar categorías concretas (por ejemplo, armas, animales o vehículos) antes de un modelo más costoso.
- Pipelines de visión en el borde con requisitos de latencia estrictos: la ruta nativa QNN (2,148 ms p95) y las rutas ONNX/TFLite (menos de 1 ms) permiten integrar el clasificador en sistemas de inspección industrial o robótica donde el presupuesto de cómputo es limitado.
- Evaluación comparativa de runtimes de cuantización: el repositorio incluye scripts de inferencia (`examples/infer.py`) y contratos de tensor (`config.json`), lo que lo convierte en un banco de pruebas para comparar ONNX Runtime, LiteRT y QNN sobre el mismo checkpoint.
- Prototipado de aplicaciones de realidad aumentada o asistentes visuales: la clasificación Top-5 con etiquetas JSON (`assets/labels.json`) facilita la integración en apps que necesitan describir el contenido de una escena de forma ligera.
- Investigación en cuantización: sirve como caso de estudio de cuantización post-entrenamiento W8A8 con pérdida de precisión inferior a 1 punto porcentual respecto a FP32 en los conjuntos evaluados.

## Benchmarks y rendimiento

La model card proporciona resultados de precisión sobre tres splits de ImageNetV2, comparando FP32 con las tres rutas INT8 (ONNX, TFLite y nativo), todas con el mismo recorte bilineal de 224 píxeles:

| Split ImageNetV2 | Imagenes | FP32 Top-1 / Top-5 | ONNX Top-1 / Top-5 | TFLite Top-1 / Top-5 | Nativo Top-1 / Top-5 |
|---|---:|---|---|---|---|
| mf | 10.000 | 61,10% / 82,79% | 61,26% / 82,23% | 61,26% / 82,23% | 61,26% / 82,23% |
| disjoint | 3.902 | 69,63% / 90,21% | 69,63% / 89,75% | 69,63% / 89,75% | 69,63% / 89,75% |
| topimages-confirm | 3.869 | 79,71% / 95,43% | 79,74% / 95,30% | 79,74% / 95,30% | 79,74% / 95,30% |

La pérdida relativa de cada ruta INT8 respecto a FP32 es inferior a 1 punto porcentual. La model card advierte que el preprocesamiento difiere de los benchmarks del paper/publicador, que se desconoce el solapamiento con el preentrenamiento y que no se midió la validación completa de ImageNet-1k.

En latencia, medida sobre QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), con 10 calentamientos y 500 imágenes por ejecución, orden ABBABAAB y mediana de cuatro valores p95 por brazo:

| Runtime | p95 referencia por defecto (ms) | p95 este modelo (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,324 | 0,950 | 28,2% |
| tflite | 1,122 | 0,884 | 21,2% |
| nativo | 2,771 | 2,148 | 22,5% |

La referencia se reconstruye desde el mismo checkpoint con el W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración existente de 400 imágenes; no es un modelo publicado por Qualcomm. La referencia mantiene E/S de frontera en coma flotante, mientras que este modelo usa E/S de bytes. Ambas incluyen el empaquetado en la medición. La model card aclara que se comparan artefactos desplegables con distintos presupuestos de optimización local, no algoritmos de cuantización aislados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo INT8 de clasificación de imágenes de pequeño tamaño, la huella de memoria es muy reducida (el repo ocupa 0,0 GB), pero no se publica una cifra exacta de VRAM.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU (ONNX Runtime, LiteRT) y al acelerador HTP de Qualcomm (QCS8550).
- Compatibilidad con GPU de consumo: no documentada. El modelo no está pensado para GPU de escritorio; su despliegue objetivo es CPU y HTP móvil.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT (CPU y QNN delegate en Linux), y runtime nativo QNN (`qnn-net-run`) con QAIRT 2.47.0.260601114230 sobre Linux aarch64.
- Latencia y throughput: p95 de 0,950 ms (ONNX), 0,884 ms (TFLite) y 2,148 ms (nativo) sobre QCS8550 HTP, con decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5 incluidos; se excluyen E/S de fichero, carga y creación de contexto.
- Requisitos de software: Python 3.12 en host Linux; `RUNTIME_DIR` debe contener `qnn-net-run`, `lib/libQnnHtp.so` y las librerías de runtime/DSP del target, suministradas por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnetx-008-pycls-int8 (este) | no disponible (RegNetX-008) | 224x224 RGB | INT8 W8A8 | MIT | Hugging Face (ONNX, TFLite, QNN) |
| timm/regnetx_008.pycls_in1k (base) | no disponible (RegNetX-008) | 224x224 RGB | FP32 | MIT (segun timm) | Hugging Face |
| Referencia Qualcomm AI Hub W8A8 | mismo checkpoint | 224x224 RGB | INT8 W8A8 con E/S float | no disponible | Reconstruida localmente, no publicada |
| Otras variantes RegNetX de timm (p. ej. regnetx_016, regnetx_032) | mayores | 224x224 RGB | FP32 / INT8 segun version | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos con arquitecturas alternativas (ResNet, EfficientNet, MobileNet) en la información proporcionada; la comparación se limita al modelo base FP32 y a la referencia de cuantización de Qualcomm AI Hub.

## Limitaciones y advertencias

- Es un clasificador de imágenes restringido a las 1.000 clases de ImageNet; no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- La precisión se ha medido sobre splits de ImageNetV2, no sobre la validación completa de ImageNet-1k; el rendimiento en dominios distintos puede degradarse.
- El preprocesamiento difiere del usado en los benchmarks del paper/publicador y se desconoce el solapamiento con el conjunto de preentrenamiento, lo que puede inflar o desviar las cifras reportadas.
- La comparación de latencia se hace contra una referencia reconstruida localmente, no contra un modelo publicado por Qualcomm, y con distintos presupuestos de optimización; no debe interpretarse como una comparación de algoritmos de cuantización.
- La ruta nativa QNN requiere librerías de runtime y DSP suministradas por separado y un entorno Linux aarch64 específico (QCS8550, QAIRT 2.47.0.260601114230); no es portable sin adaptación.
- No se documentan sesgos específicos del modelo; al heredar las clases y la distribución de ImageNet, puede reflejar los sesgos de dicho dataset (representación geográfica y cultural desigual, etiquetas potencialmente ofensivas en algunas clases).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Licencia MIT permite uso comercial, pero se debe consultar `NOTICE`, `THIRD_PARTY_LICENSES.txt` y `SHA256SUMS` para las atribuciones y licencias de ejemplos y etiquetas.
- El repositorio no tiene descargas ni validación comunitaria; la reproducibilidad depende de los scripts y contratos incluidos, que no han sido auditados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/regnetx-008-pycls-int8
- Modelo base: https://huggingface.co/timm/regnetx_008.pycls_in1k
- README del modelo base (commit fijado): https://huggingface.co/timm/regnetx_008.pycls_in1k/blob/8b159eee8664b5271d0a327def42232e8a1a65a6/README.md
- Checkpoint original: https://huggingface.co/timm/regnetx_008.pycls_in1k/resolve/8b159eee8664b5271d0a327def42232e8a1a65a6/model.safetensors
- Licencia MIT del modelo: https://huggingface.co/anan19990108/regnetx-008-pycls-int8/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/regnetx-008-pycls-int8/blob/main/NOTICE
- Licencias de ejemplos y etiquetas: https://huggingface.co/anan19990108/regnetx-008-pycls-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Sumas de verificación: https://huggingface.co/anan19990108/regnetx-008-pycls-int8/blob/main/SHA256SUMS
- Contrato de tensor: https://huggingface.co/anan19990108/regnetx-008-pycls-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/regnetx-008-pycls-int8/blob/main/assets/labels.json
- Detalles de evaluación y artefactos: https://huggingface.co/anan19990108/regnetx-008-pycls-int8/blob/main/evaluation/results.json
