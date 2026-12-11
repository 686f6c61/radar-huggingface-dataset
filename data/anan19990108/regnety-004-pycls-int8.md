# anan19990108/regnety-004-pycls-int8

## Resumen

regnety-004-pycls-int8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes timm/regnety_004.pycls_in1k, publicado por el usuario anan19990108. El modelo clasifica un recorte RGB de 224x224 píxeles en una de las 1.000 clases de ImageNet y se distribuye en tres formatos de despliegue: ONNX, TFLite y un contexto QNN para el acelerador HTP de Qualcomm. La cuantización es W8A8 (pesos y activaciones de 8 bits) y el modelo incorpora la normalización internamente, por lo que la entrada son bytes RGB en crudo.

El interés de esta ficha es eminentemente práctico: no se trata de un modelo nuevo, sino de un artefacto de despliegue optimizado para inferencia en el borde (edge). El autor reporta latencias p95 en el SoC QCS8550 con el runtime QAIRT 2.47.0 y pérdidas de precisión inferiores a un punto porcentual respecto al modelo FP32 de referencia en tres particiones de ImageNetV2. La licencia MIT del modelo base se mantiene.

La arquitectura subyacente es RegNetY-004, una red convolucional del espacio de diseño RegNet con bloques residuales y atención squeeze-and-excitation, en su variante pycls entrenada en ImageNet-1k. El repositorio tiene un tamaño de 0,0 GB según la ficha de Hugging Face y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY-004 (CNN con bloques residuales y squeeze-and-excitation) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes, entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite, contexto QNN (context.bin) |

## Arquitectura y entrenamiento

El modelo base es timm/regnety_004.pycls_in1k, una RegNetY-004 entrenada con el framework pycls sobre ImageNet-1k. RegNetY combina el diseño paramétrico de RegNet (ancho y profundidad definidos por una función lineal por etapas) con bloques de atención squeeze-and-excitation. La entrada es un recorte RGB de 224x224 píxeles en formato NCHW para ONNX y nativo, y NHWC con signo para TFLite; la normalización está incluida en el grafo, de modo que el modelo acepta bytes RGB en crudo.

No se dispone de información sobre el proceso de cuantización más allá de lo indicado en la model card: la referencia de comparación es un artefacto reconstruido desde el mismo checkpoint con la configuración por defecto W8A8 de Qualcomm AI Hub y un conjunto de calibración de 400 imágenes. El autor advierte explícitamente que esta comparación mide artefactos desplegables con presupuestos de optimización distintos y no algoritmos de cuantización aislados. No se detalla la composición del dataset de calibración ni si hubo ajuste fino posterior a la cuantización.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia en CPU mediante ONNX Runtime y LiteRT (TFLite).
- Inferencia acelerada en el HTP de Qualcomm (SoC QCS8550) mediante el runtime QAIRT 2.47.0.260601114230 en Linux aarch64.
- Entrada de bytes RGB en crudo con normalización integrada en el grafo.
- Salida de cinco identificadores de clase, etiquetas y probabilidades cuantizadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el artefacto QNN permite ejecutar la inferencia en el HTP de un SoC QCS8550 con una latencia p95 de 2,576 ms (medida end-to-end incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5), adecuado para pipelines de visión en tiempo real embebidos.
- Preprocesado en cámaras y wearables: al aceptar bytes RGB en crudo y llevar la normalización integrada, se elimina el coste de preprocesado en el host y se simplifica la integración en firmware con recursos limitados.
- Etiquetado automático de grandes volúmenes de imágenes: la variante ONNX en CPU permite clasificar lotes en servidores sin GPU, con una pérdida de precisión inferior a un punto porcentual respecto a FP32.
- Filtrado y enrutamiento en aplicaciones móviles: la variante TFLite con delegado QNN en Linux permite descartar o etiquetar imágenes antes de enviarlas a un modelo mayor, reduciendo el consumo de red y cómputo.
- Detección de contenido y moderación básica: la clasificación en 1.000 clases sirve como primera etapa de triaje en sistemas de moderación que después aplican modelos especializados.
- Benchmarking de runtimes de cuantización: el modelo y sus scripts de evaluación permiten comparar el rendimiento de ONNX Runtime, LiteRT y QNN sobre el mismo checkpoint y el mismo conjunto de calibración.
- Prototipado de visión en investigación: al ser un artefacto pequeño y con licencia MIT, es adecuado para experimentos de despliegue en hardware Qualcomm sin depender de pesos propietarios.

## Benchmarks y rendimiento

Precisión sobre ImageNetV2 (Top-1 / Top-5), comparando FP32 con los tres artefactos INT8 (ONNX, TFLite y nativo, que obtienen resultados idénticos):

| Particion | Imagenes | FP32 Top-1 / Top-5 | INT8 Top-1 / Top-5 |
|---|---:|---|---|
| mf | 10.000 | 60,45% / 82,34% | 60,10% / 81,62% |
| disjoint | 3.902 | 68,61% / 89,98% | 67,94% / 89,62% |
| topimages-confirm | 3.869 | 79,81% / 95,37% | 79,48% / 95,22% |

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), medida end-to-end sin E/S de ficheros ni creación de contexto, con 10 calentamientos y 500 imágenes por ejecución:

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,694 | 1,280 | 24,4% |
| tflite | 1,450 | 1,209 | 16,6% |
| native | 3,215 | 2,576 | 19,9% |

Advertencias del autor: el preprocesado difiere de los benchmarks del paper y del publicador, se desconoce el solapamiento con el conjunto de preentrenamiento y no se midió la validación completa de ImageNet-1k. La referencia es un artefacto reconstruido por el autor, no un modelo publicado por Qualcomm.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo de clasificación de 224x224 con cuantización INT8, la huella es muy reducida y no requiere GPU dedicada.
- GPU recomendadas: no aplica; el modelo está orientado a CPU y al acelerador HTP de Qualcomm.
- Compatibilidad con GPU de consumo: no se documenta; la inferencia está pensada para CPU (ONNX Runtime, LiteRT) y para el HTP del QCS8550.
- Despliegue: ONNX Runtime (CPU y EP QNN en Linux), LiteRT (CPU y delegado QNN en Linux) y ejecución nativa con qnn-net-run sobre QAIRT 2.47.0.260601114230 en Linux aarch64.
- Latencia: p95 de 1,280 ms (ONNX), 1,209 ms (TFLite) y 2,576 ms (nativo) en QCS8550 HTP.
- Requisitos del entorno: Python 3.12 en host Linux; el despliegue nativo requiere el directorio RUNTIME_DIR con qnn-net-run, lib/libQnnHtp.so y las librerías de runtime y DSP del target, suministradas por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnety-004-pycls-int8 | no disponible | 224x224 RGB | INT8 W8A8 | MIT | ONNX, TFLite, QNN |
| timm/regnety_004.pycls_in1k (base) | no disponible | 224x224 RGB | FP32 | MIT | safetensors |
| Otras variantes cuantizadas de RegNetY-004 | no disponible | 224x224 RGB | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada. La comparación más directa es con el checkpoint base FP32, cuyos resultados en ImageNetV2 se recogen en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet; no cubre categorías fuera de ese vocabulario.
- La validación completa de ImageNet-1k no se midió; los resultados se limitan a tres particiones de ImageNetV2.
- El preprocesado difiere del usado en los benchmarks del paper y del publicador, y se desconoce el solapamiento con el conjunto de preentrenamiento, por lo que los números no son directamente comparables con los publicados.
- La comparación de latencia se hace contra un artefacto reconstruido por el autor con distinto presupuesto de optimización y distinto contrato de E/S (byte frente a float), no contra un modelo oficial de Qualcomm.
- El despliegue nativo depende de librerías de runtime y DSP de Qualcomm suministradas por separado y de una versión concreta de QAIRT; cambios de versión pueden romper la compatibilidad.
- Riesgo de sesgo heredado del dataset ImageNet-1k, con posibles desequilibrios por clase y dominio.
- Riesgo de alucinación de clase: el modelo siempre devuelve una predicción entre las 1.000 clases, incluso ante entradas fuera de distribución o de baja calidad.
- Licencia MIT: permite uso comercial, pero se debe conservar la atribución indicada en NOTICE y revisar las licencias de los ejemplos y etiquetas en THIRD_PARTY_LICENSES.txt.
- El repositorio figura con 0,0 GB y sin descargas ni likes; no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/regnety-004-pycls-int8
- Modelo base: https://huggingface.co/timm/regnety_004.pycls_in1k
- Checkpoint original (pinneado): https://huggingface.co/timm/regnety_004.pycls_in1k/resolve/9a992e3b1048eea5a20877cca4722720733c3dcc/model.safetensors
- README del modelo base (pinneado): https://huggingface.co/timm/regnety_004.pycls_in1k/blob/9a992e3b1048eea5a20877cca4722720733c3dcc/README.md
- Contrato de tensores: config.json (en el repositorio del modelo)
- Etiquetas: assets/labels.json (en el repositorio del modelo)
- Detalles de evaluación: evaluation/results.json (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
- Atribución: NOTICE (en el repositorio del modelo)
- Licencias de ejemplos y etiquetas: THIRD_PARTY_LICENSES.txt (en el repositorio del modelo)
- Sumas de verificación: SHA256SUMS (en el repositorio del modelo)
