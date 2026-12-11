# anan19990108/regnety-002-pycls-int8

## Resumen

regnety-002-pycls-int8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes timm/regnety_002.pycls_in1k, publicado por el usuario anan19990108. El modelo clasifica un recorte RGB de 224x224 píxeles en una de las 1.000 clases de ImageNet y se distribuye en tres formatos de despliegue: ONNX, TFLite y un contexto QNN nativo para el acelerador HTP de Qualcomm. La cuantización aplica pesos y activaciones de 8 bits, lo que reduce el coste computacional y de memoria frente al checkpoint original en FP32.

El interés de esta ficha no reside en la arquitectura base, que es una RegNetY-002 de pequeñas dimensiones, sino en el trabajo de empaquetado y validación: el autor documenta la pérdida de precisión respecto a FP32 sobre tres particiones de ImageNetV2 y mide latencias en el SoC QCS8550 con el runtime QAIRT 2.47.0. Los resultados muestran una degradación de Top-1 inferior a un punto porcentual en todos los conjuntos evaluados y reducciones de latencia p95 de entre el 20% y el 29,5% frente a una referencia reconstruida con la cuantización W8A8 por defecto de Qualcomm AI Hub.

Es relevante para desarrolladores que necesitan un clasificador de imágenes ligero y desplegable en dispositivos edge con aceleración NPU, ya que ofrece artefactos listos para ONNX Runtime, LiteRT y el HTP de Qualcomm, con contratos de tensor documentados y licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RegNetY-002 (red convolucional con bloques residuales y atención squeeze-and-excitation) |
| Parámetros totales | no disponible (el modelo base RegNetY-002 tiene del orden de 3,2 M de parámetros, dato no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 224x224 RGB) |
| Tipos de cuantización | INT8 (pesos y activaciones de 8 bits); checkpoint base en FP32 |
| Idiomas soportados | no disponible (clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite y contexto QNN nativo (context.bin) para HTP |

## Arquitectura y entrenamiento

El modelo base es timm/regnety_002.pycls_in1k, una RegNetY-002 preentrenada en ImageNet-1k. Las RegNetY combinan un diseño de espacio de diseño parametrizado de redes convolucionales con bloques residuales y módulos de atención squeeze-and-excitation. La entrada es un recorte RGB de 224x224 píxeles y la salida es una distribución sobre 1.000 clases. El proceso de cuantización a INT8 se realizó con la herramienta de Qualcomm AI Hub usando un conjunto de calibración de 400 imágenes y cuantización W8A8; el autor indica que el artefacto final emplea E/S de tipo byte en lugar de fronteras en coma flotante, a diferencia de la referencia.

No se detalla en la información proporcionada el número de tokens ni la composición exacta del dataset de entrenamiento original más allá de ImageNet-1k, ni si hubo etapas de ajuste fino adicionales. La model card advierte que el preprocesamiento difiere de los benchmarks del paper original y que se desconoce el solapamiento con el conjunto de preentrenamiento.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia en CPU mediante ONNX Runtime y LiteRT.
- Inferencia acelerada en el HTP de Qualcomm (SoC QCS8550) mediante el contexto QNN nativo.
- Salida de cinco clases principales con identificadores, etiquetas y probabilidades cuantizadas.
- Normalización integrada en el modelo: la entrada son píxeles RGB en bruto (NCHW para ONNX y nativo, NHWC con signo para TFLite).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con NPU Qualcomm: el contexto QNN para HTP permite ejecutar la inferencia en el acelerador del QCS8550 con una latencia p95 de 2,218 ms, adecuada para pipelines de visión en tiempo real embebidos.
- Etiquetado automático de lotes de imágenes en servidores CPU: el artefacto ONNX funciona con ONNX Runtime en CPU y ofrece una latencia p95 de 0,964 ms, útil para preetiquetar datasets antes de una revisión humana.
- Aplicaciones móviles de clasificación con LiteRT: el modelo TFLite se integra en el runtime LiteRT con delegado QNN en Linux, lo que permite desplegar clasificación de imágenes en dispositivos con recursos limitados.
- Filtrado y moderación de contenido visual: al clasificar recortes en categorías ImageNet, puede usarse como primera etapa para descartar o enrutar imágenes antes de modelos más costosos.
- Verificación de pipelines de cuantización: sirve como referencia reproducible para comparar la precisión y latencia de distintas estrategias de cuantización INT8 en hardware Qualcomm, dado que el autor documenta la metodología ABBABAAB y los conjuntos de evaluación.
- Prototipado rápido de visión por computadora: con un repositorio pequeño y licencia MIT, es adecuado para pruebas de concepto que necesiten un clasificador preentrenado sin entrenamiento adicional.
- Indexación y búsqueda de imágenes por categoría: las etiquetas Top-5 permiten construir metadatos aproximados para catálogos de imágenes en aplicaciones de archivo o comercio.

## Benchmarks y rendimiento

Precisión sobre ImageNetV2 (Top-1 / Top-5):

| Partición | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 55,86% / 78,56% | 55,82% / 78,46% | 55,82% / 78,46% | 55,82% / 78,46% |
| disjoint | 3.902 | 64,97% / 87,37% | 64,81% / 87,47% | 64,81% / 87,47% | 64,81% / 87,47% |
| topimages-confirm | 3.869 | 75,58% / 93,82% | 75,76% / 93,93% | 75,76% / 93,93% | 75,76% / 93,93% |

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), extremo a extremo incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5:

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,367 | 0,964 | 29,5% |
| tflite | 1,185 | 0,947 | 20,1% |
| nativo | 2,805 | 2,218 | 20,9% |

El autor advierte que la referencia se reconstruyó con la cuantización W8A8 por defecto de Qualcomm AI Hub y un conjunto de calibración de 400 imágenes, no es un modelo publicado por Qualcomm, y que la comparación enfrenta artefactos con distintos presupuestos de optimización local. No se midió la validación completa de ImageNet-1k.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo INT8 de pocos millones de parámetros, el peso de los artefactos es de decenas de megabytes, pero no se proporciona la cifra exacta.
- GPU recomendadas: no se documentan requisitos de GPU; el modelo está orientado a CPU (ONNX Runtime, LiteRT) y a la NPU HTP de Qualcomm.
- Compatibilidad con GPU de consumo: no disponible; no se han publicado pruebas en RTX 4090, A100 ni H100.
- Despliegue: ONNX Runtime en CPU, LiteRT en CPU con delegado QNN, y runtime nativo QNN con qnn-net-run, libQnnHtp.so y librerías DSP del target (suministradas por separado).
- Hardware de referencia probado: SoC Qualcomm QCS8550 con HTP, Linux aarch64 y QAIRT 2.47.0.260601114230.
- Latencia: p95 de 0,947 a 2,218 ms según runtime en el hardware de referencia; no se documenta throughput agregado.
- Entorno de ejemplo: Python 3.12 sobre host Linux.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Contexto | Licencia | Formatos | Precisión documentada |
|---|---|---|---|---|---|---|
| regnety-002-pycls-int8 (este) | no disponible | 224x224 RGB | no aplica | MIT | ONNX, TFLite, QNN | Top-1 55,82% en ImageNetV2 mf |
| timm/regnety_002.pycls_in1k (base) | no disponible | 224x224 RGB | no aplica | MIT | safetensors | Top-1 55,86% en ImageNetV2 mf (FP32) |
| Referencia Qualcomm AI Hub W8A8 (reconstruida por el autor) | no disponible | 224x224 RGB | no aplica | no disponible | ONNX, TFLite, nativo | no disponible (solo se comprobó en 500 imágenes de diagnóstico) |

No se dispone de datos de otros clasificadores ligeros comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo clasifica imágenes en las 1.000 clases de ImageNet; no genera texto ni admite otras modalidades.
- La precisión se midió sobre ImageNetV2, no sobre la validación completa de ImageNet-1k, y el preprocesamiento difiere del usado en el paper original.
- Se desconoce el solapamiento entre el conjunto de preentrenamiento y los conjuntos de evaluación, lo que puede inflar las cifras de precisión.
- La comparación de latencia frente a la referencia no aísla el algoritmo de cuantización: los artefactos tienen distintos presupuestos de optimización y distinto tipo de E/S.
- El contexto QNN nativo requiere librerías de runtime y DSP de Qualcomm suministradas por separado y un layout de paquete concreto en el target Linux; no es un artefacto autónomo.
- Las entradas deben respetar el contrato de tensor (NCHW para ONNX y nativo, NHWC con signo para TFLite) y la normalización está integrada, por lo que un preprocesamiento adicional alteraría los resultados.
- No se documentan sesgos específicos, pero al derivar de ImageNet-1k hereda los sesgos de etiquetas y distribución de dicho dataset.
- Licencia MIT permite uso comercial, pero se debe conservar la atribución indicada en NOTICE y las licencias de ejemplos y etiquetas en THIRD_PARTY_LICENSES.txt.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/regnety-002-pycls-int8
- Modelo base: https://huggingface.co/timm/regnety_002.pycls_in1k
- Checkpoint original: https://huggingface.co/timm/regnety_002.pycls_in1k/resolve/3c4d5882de76610654d238ecd8f265519505aa51/model.safetensors
- README del modelo base fijado: https://huggingface.co/timm/regnety_002.pycls_in1k/blob/3c4d5882de76610654d238ecd8f265519505aa51/README.md
- Detalles de evaluación: evaluation/results.json (dentro del repositorio)
- Contrato de tensor: config.json (dentro del repositorio)
- Etiquetas: assets/labels.json (dentro del repositorio)
