# anan19990108/regnety-002-pycls-int8

## Resumen

RegNetY-002-pycls INT8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes timm/regnety_002.pycls_in1k, publicado por el usuario anan19990108. Clasifica recortes RGB de 224x224 píxeles en las 1.000 clases de ImageNet y se distribuye en tres formatos de despliegue: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm. La cuantización aplica pesos y activaciones de 8 bits, lo que reduce el tamaño de los artefactos a entre 3,30 MiB y 4,34 MiB.

El modelo está pensado para inferencia en el borde (edge) sobre hardware Qualcomm, en particular el SoC QCS8550 con Linux aarch64. Incluye la normalización dentro del propio grafo y acepta píxeles RGB en bruto como entrada, lo que simplifica el pipeline de despliegue. La model card reporta comparativas de precisión frente al modelo FP32 original y de latencia frente a una referencia reconstruida con la cuantización W8A8 por defecto de Qualcomm AI Hub.

Su relevancia radica en que demuestra un flujo completo de cuantización y empaquetado para clasificación de imágenes en dispositivos con NPU, con artefactos pequeños y latencias sub-milisegundo en el HTP del QCS8550.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (red neuronal convolucional de la familia RegNet, variante con Squeeze-and-Excitation) |
| Parametros totales | no disponible (el modelo base timm/regnety_002.pycls_in1k tiene aproximadamente 3,2 M de parámetros; no se indica en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones de 8 bits, W8A8) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (3,30 MiB), TFLite (3,44 MiB), QNN context para HTP (4,34 MiB) |

## Arquitectura y entrenamiento

El modelo base timm/regnety_002.pycls_in1k es una red convolucional de la familia RegNetY, diseñada mediante búsqueda de diseño de espacios de red y preentrenada en ImageNet-1k. La variante Y incorpora bloques de Squeeze-and-Excitation. Sobre ese checkpoint se ha aplicado una cuantización de 8 bits (W8A8) para generar los tres artefactos desplegables.

La model card no detalla el proceso de calibración más allá de mencionar que la referencia de comparación se reconstruyó con la cuantización W8A8 por defecto de Qualcomm AI Hub y un conjunto de calibración de 400 imágenes. No se indica el número de tokens ni datos de entrenamiento adicionales, ya que se trata de un modelo de visión. Tampoco se menciona RLHF ni técnicas de ajuste por preferencias. La innovación destacable es la inclusión de la normalización dentro del grafo y el uso de E/S de bytes en lugar de fronteras en coma flotante, lo que reduce la latencia en el HTP.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224x224 píxeles.
- Inferencia en tres formatos: ONNX Runtime en CPU, LiteRT/TFLite en CPU, y contexto nativo QNN en el HTP de Qualcomm.
- Entrada de píxeles RGB en bruto (NCHW para ONNX/nativo, NHWC con signo para TFLite), con normalización integrada.
- Devuelve los cinco mejores IDs de clase, etiquetas y probabilidades cuantizadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo exclusivamente de visión.
- No dispone de modo de razonamiento ni de capacidades de audio.

## Casos de uso

- Clasificación de imágenes en dispositivos IoT con NPU Qualcomm: el modelo se ejecuta en el HTP del QCS8550 con latencias p95 inferiores a 1 ms en ONNX y TFLite, lo que lo hace adecuado para cámaras inteligentes que necesitan clasificar fotogramas en tiempo real sin salir del dispositivo.
- Control de calidad en líneas de producción: con 3,30 MiB de artefacto ONNX, puede desplegarse en equipos industriales con Linux para clasificar piezas o defectos en recortes de 224x224, manteniendo la inferencia local y sin dependencia de la nube.
- Prototipado rápido en CPU: la versión ONNX se ejecuta en CPU con ONNX Runtime, lo que permite validar pipelines de clasificación en portátiles antes de portar al hardware final.
- Aplicaciones móviles con LiteRT: la versión TFLite (3,44 MiB) se integra en apps Android o Linux embebido mediante el delegado QNN, útil para clasificación de escenas o productos en aplicaciones de consumo.
- Filtrado y etiquetado automático de imágenes en servidores: el modelo puede procesar lotes de imágenes en CPU para preetiquetar datasets o moderar contenido, aprovechando su reducido tamaño y su licencia MIT.
- Evaluación de pipelines de cuantización: sirve como caso de referencia para ingenieros que comparan la precisión y latencia de distintas estrategias de cuantización W8A8 frente a FP32 en hardware Qualcomm.

## Benchmarks y rendimiento

La model card reporta precisión Top-1/Top-5 en tres particiones de ImageNetV2, comparando FP32 con los tres artefactos cuantizados (ONNX, TFLite y nativo):

| Partición ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 55,86% / 78,56% | 55,82% / 78,46% | 55,82% / 78,46% | 55,82% / 78,46% |
| disjoint | 3.902 | 64,97% / 87,37% | 64,81% / 87,47% | 64,81% / 87,47% | 64,81% / 87,47% |
| topimages-confirm | 3.869 | 75,58% / 93,82% | 75,76% / 93,93% | 75,76% / 93,93% | 75,76% / 93,93% |

La pérdida relativa de cada formato respecto a FP32 es inferior a 1 punto porcentual. No se midió la validación completa de ImageNet-1k y se desconoce el solapamiento con el preentrenamiento.

Latencia p95 medida en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), incluyendo decodificación JPEG, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de archivos y carga de contexto:

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,367 | 0,964 | 29,5% |
| tflite | 1,185 | 0,947 | 20,1% |
| nativo | 2,805 | 2,218 | 20,9% |

La referencia se reconstruyó desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y un conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm.

## Requisitos de hardware

- VRAM/RAM: al tratarse de un modelo de 3-4 MiB, el requisito de memoria es mínimo (decenas de MiB incluyendo runtime y buffers).
- GPU recomendadas: no aplica para GPU de escritorio; el objetivo principal es el HTP de Qualcomm (QCS8550) y CPU genérica.
- Cabe en cualquier GPU consumer y en CPU de bajo consumo; no requiere aceleración dedicada para funcionar en ONNX Runtime o LiteRT en CPU.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegado QNN), y ejecución nativa con qnn-net-run sobre Linux aarch64 con QAIRT 2.47.0.260601114230.
- Latencia estimada: p95 de 0,964 ms (ONNX), 0,947 ms (TFLite) y 2,218 ms (nativo) en QCS8550 HTP, según la model card.
- Requiere Python 3.12 en host Linux para los ejemplos de inferencia; el despliegue nativo necesita las librerías de runtime y DSP de Qualcomm suministradas por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| anan19990108/regnety-002-pycls-int8 | no disponible (base ~3,2 M) | 224x224 RGB | MIT | ONNX, TFLite, QNN | Cuantizado INT8, optimizado para HTP Qualcomm |
| timm/regnety_002.pycls_in1k | ~3,2 M | 224x224 RGB | MIT | safetensors | Modelo base FP32, sin cuantizar |
| Otras variantes RegNetY de timm (p. ej. regnety_004, regnety_008) | mayores | 224x224 RGB | MIT | safetensors | Mayor capacidad y precisión, mayor coste de cómputo |

No se dispone de datos de benchmarks comparativos frente a otros modelos cuantizados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: al estar entrenado en ImageNet-1k, hereda los sesgos de clase y de representación del dataset original; no se documentan análisis de sesgo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación puede ser errónea en imágenes fuera de dominio o con clases poco representadas.
- Limitaciones de contexto o idioma: no aplica; es un modelo de visión con entrada fija de 224x224 y sin componente textual.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución según el archivo NOTICE del repositorio.
- Caveats para producción: la precisión se evaluó en particiones de ImageNetV2, no en la validación completa de ImageNet-1k; se desconoce el solapamiento con el preentrenamiento. El despliegue nativo QNN requiere las librerías de runtime y DSP de Qualcomm suministradas aparte, y está probado específicamente en QCS8550 con QAIRT 2.47.0.260601114230. La comparación de latencia se hizo frente a una referencia reconstruida, no a un modelo oficial de Qualcomm.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anan19990108/regnety-002-pycls-int8
- Paquete de descarga (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/regnety-002-pycls-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/regnety_002.pycls_in1k
- Checkpoint original: https://huggingface.co/timm/regnety_002.pycls_in1k/resolve/3c4d5882de76610654d238ecd8f265519505aa51/model.safetensors
- README del modelo base: https://huggingface.co/timm/regnety_002.pycls_in1k/blob/3c4d5882de76610654d238ecd8f265519505aa51/README.md
