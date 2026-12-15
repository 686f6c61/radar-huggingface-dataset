# anan19990108/regnety-008-pycls-int8

## Resumen

`anan19990108/regnety-008-pycls-int8` es una versión cuantizada a INT8 del modelo de clasificación de imágenes `timm/regnety_008.pycls_in1k`, publicado por el usuario anan19990108. Se trata de un clasificador de imágenes que recibe un recorte RGB de 224x224 píxeles y lo asigna a una de las 1.000 clases de ImageNet. El paquete distribuye tres artefactos de despliegue: ONNX, TFLite y un contexto QNN nativo para el HTP de Qualcomm (QCS8550).

La relevancia del modelo radica en su enfoque de despliegue en el borde: pesos y activaciones en 8 bits, entrada y salida en bytes (sin fronteras float), y una reducción de latencia medida del 21-24% frente a una referencia reconstruida con la cuantización W8A8 por defecto de Qualcomm AI Hub. El autor reporta pérdidas de precisión inferiores a 1 punto porcentual frente a FP32 en tres particiones de ImageNetV2.

El modelo base es una red de la familia RegNetY con aproximadamente 8 millones de parámetros (la variante `008` de RegNetY), pensada para inferencia de baja latencia en dispositivos móviles y plataformas embebidas con aceleración NPU/DSP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (red convolucional de la familia RegNet, variante 008) |
| Parametros totales | no disponible (la variante RegNetY-008 del modelo base ronda los 8 millones, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones, W8A8) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (6,34 MiB), TFLite (6,55 MiB), QNN context (7,05 MiB) |

## Arquitectura y entrenamiento

El modelo es una red convolucional RegNetY, una familia de arquitecturas diseñadas mediante búsqueda de diseño de redes que parametriza la anchura y profundidad de los bloques mediante una función lineal por etapas. La variante `008` es la más pequeña de la familia RegNetY y está orientada a inferencia de bajo coste computacional. El modelo base `timm/regnety_008.pycls_in1k` fue entrenado sobre ImageNet-1k con la receta de `timm` (prefijo `pycls_in1k`), es decir, siguiendo la configuración de entrenamiento del framework pycls.

La contribución de esta versión es la cuantización a INT8 con cuantización completa de pesos y activaciones, incluyendo la normalización dentro del grafo del modelo. El autor indica que la entrada es RGB en bruto (NCHW para ONNX y nativo, NHWC con signo para TFLite) y que el modelo incorpora la normalización internamente. La calibración se realizó con un conjunto de 400 imágenes según la referencia de Qualcomm AI Hub, y el autor señala que la superposición con el conjunto de preentrenamiento es desconocida. No se documenta el número exacto de tokens ni de épocas de entrenamiento (no aplica a un modelo de visión), ni si hubo técnicas de regularización específicas más allá de la receta estándar de `timm`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224 píxeles.
- Inferencia cuantizada INT8 con pesos y activaciones en 8 bits, con entrada y salida en bytes (sin fronteras float).
- Despliegue en tres formatos: ONNX (CPU ONNX Runtime, Linux QNN EP), TFLite (CPU LiteRT, Linux QNN delegate) y contexto QNN nativo para HTP de Qualcomm (QCS8550, Linux aarch64, QAIRT 2.47.0.260601114230).
- Normalización integrada en el grafo: la entrada son píxeles RGB en bruto.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles y embebidos: el modelo está optimizado para inferencia de baja latencia (p95 de aproximadamente 0,9-2,2 ms en QCS8550 HTP según el runtime) y un tamaño de artefacto de 6-7 MiB, lo que lo hace adecuado para apps de cámara o IoT con presupuesto de memoria reducido.
- Etiquetado automático de grandes volúmenes de imágenes: con una latencia sub-milisegundo en ONNX/TFLite sobre CPU, puede procesar lotes masivos para preetiquetado o curación de datasets antes de una revisión humana.
- Moderación y filtrado de contenido visual en el borde: al ejecutarse en NPU/DSP de Qualcomm sin depender de la nube, permite clasificar contenido en el propio dispositivo con privacidad de datos.
- Sistemas de visión en robótica o drones con SoC Qualcomm: el contexto QNN nativo para HTP de QCS8550 permite integrar el clasificador en pipelines de percepción con latencia determinista y sin sobrecarga de frameworks Python en el dispositivo.
- Clasificación de productos o especies en aplicaciones de campo: el tamaño reducido y la licencia MIT facilitan incrustar el modelo en apps de inventario, agricultura o biodiversidad que operan sin conectividad.
- Componente de un pipeline de visión más amplio: puede actuar como cabecera de clasificación sobre recortes generados por un detector de objetos, aprovechando su entrada de 224x224 y su bajo coste para clasificar múltiples regiones por imagen.
- Validación de despliegue en plataformas Qualcomm: el paquete incluye scripts de inferencia para ONNX, TFLite y nativo, útil como referencia para equipos que necesitan comparar latencia y precisión entre runtimes en el mismo hardware.

## Benchmarks y rendimiento

El autor publica resultados de precisión sobre tres particiones de ImageNetV2 comparando FP32 con las tres rutas INT8 (ONNX, TFLite y nativo, que reportan los mismos valores):

| Partición ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | INT8 Top-1 / Top-5 |
|---|---:|---|---|
| mf | 10.000 | 63,43% / 84,55% | 62,73% / 83,95% |
| disjoint | 3.902 | 72,17% / 91,00% | 72,01% / 90,70% |
| topimages-confirm | 3.869 | 81,31% / 95,99% | 80,41% / 95,84% |

La pérdida relativa en cada partición es inferior a 1 punto porcentual. El autor advierte que el preprocesamiento difiere de los benchmarks del editor y del paper, que la superposición con el preentrenamiento es desconocida y que no se midió la validación completa de ImageNet-1k.

Latencia medida en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), p95 en milisegundos, con 10 calentamientos y 500 imágenes por ejecución, orden ABBABAAB, mediana de cuatro valores p95 por brazo:

| Runtime | Referencia por defecto p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,412 | 1,065 | 24,5% |
| tflite | 1,171 | 0,922 | 21,2% |
| native | 2,866 | 2,226 | 22,3% |

La referencia se reconstruyó desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración existente de 400 imágenes; no es un modelo publicado por Qualcomm. La referencia mantiene E/S float en las fronteras, mientras que este modelo usa E/S en bytes. El autor aclara que la comparación es entre artefactos desplegables con distintos presupuestos de optimización local, no entre algoritmos de cuantización aislados.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible como cifra explícita; el artefacto pesa entre 6,34 MiB (ONNX) y 7,05 MiB (QNN), por lo que el consumo de memoria es muy reducido y cabe en cualquier dispositivo con unos pocos cientos de MiB libres.
- GPU recomendadas: no disponible. El modelo está orientado a CPU (ONNX Runtime, LiteRT) y a NPU/DSP de Qualcomm (HTP de QCS8550). No se documentan requisitos de GPU de escritorio.
- Cabe en GPU consumer: no disponible; no se reportan pruebas en GPU consumer. Por tamaño, cabría en cualquier GPU, pero el diseño apunta a inferencia en el borde.
- Opciones de despliegue: ONNX Runtime (CPU y Linux QNN EP), LiteRT/TFLite (CPU y Linux QNN delegate), y ejecución nativa con `qnn-net-run` y `libQnnHtp.so` en Linux aarch64 con QAIRT 2.47.0.260601114230.
- Latencia y throughput estimados: p95 de 1,065 ms (ONNX), 0,922 ms (TFLite) y 2,226 ms (nativo) en QCS8550 HTP, incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga y creación de contexto. El throughput no se reporta explícitamente.
- Entorno de referencia: Python 3.12 sobre host Linux para los ejemplos; el paquete nativo requiere mantener la estructura de directorios en el objetivo Linux.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información proporcionada. Como referencia estructural, el modelo base `timm/regnety_008.pycls_in1k` es el punto de partida en FP32, y la comparación de latencia del autor se realiza contra una referencia reconstruida con W8A8 por defecto de Qualcomm AI Hub (no contra un modelo publicado por Qualcomm). No hay datos de comparación con otras familias de clasificadores cuantizados (por ejemplo, MobileNet, EfficientNet o ResNet cuantizados) en la información disponible.

## Limitaciones y advertencias

- No se ha medido la validación completa de ImageNet-1k; los resultados de precisión provienen de tres particiones de ImageNetV2 y el preprocesamiento difiere de los benchmarks del editor y del paper.
- La superposición entre el conjunto de calibración (400 imágenes) y el preentrenamiento es desconocida, lo que impide descartar fuga de datos en la evaluación.
- La comparación de latencia se hace contra una referencia reconstruida localmente, no contra un artefacto publicado por Qualcomm; el autor lo advierte explícitamente.
- El modelo nativo QNN está atado a hardware y software concretos: QCS8550 HTP, Linux aarch64 y QAIRT 2.47.0.260601114230. No se garantiza compatibilidad con otras versiones de QAIRT ni con otros SoC.
- La ruta nativa requiere que el usuario aporte por separado `qnn-net-run`, `libQnnHtp.so` y las bibliotecas de runtime/DSP del objetivo; no vienen incluidas en el paquete.
- El modelo es exclusivamente de clasificación de imágenes en 1.000 clases de ImageNet; no soporta texto, audio, detección, segmentación ni otras tareas.
- No se documentan sesgos específicos del modelo ni evaluación de robustez frente a dominios fuera de ImageNet.
- La licencia es MIT, lo que permite uso comercial, pero el paquete incluye ficheros de atribución y licencias de terceros (`NOTICE`, `THIRD_PARTY_LICENSES.txt`) que deben respetarse.
- El repositorio tiene un tamaño de 0,0 GB reportado y 51 descargas, con 0 likes; la adopción y validación comunitaria son muy limitadas.
- Los ejemplos requieren Python 3.12 en host Linux; no se documenta soporte para Windows ni macOS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/regnety-008-pycls-int8
- Paquete con artefactos ONNX/TFLite/QNN: https://huggingface.co/anan19990108/regnety-008-pycls-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/regnety_008.pycls_in1k
- Checkpoint original: https://huggingface.co/timm/regnety_008.pycls_in1k/resolve/ad27a8e42099466890afc4dbcc24cce1340776b9/model.safetensors
- README del modelo base (commit fijado): https://huggingface.co/timm/regnety_008.pycls_in1k/blob/ad27a8e42099466890afc4dbcc24cce1340776b9/README.md
