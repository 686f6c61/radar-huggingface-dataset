# anan19990108/yolov5s-cls-int8

## Resumen

El modelo `anan19990108/yolov5s-cls-int8` es una versión cuantizada a INT8 del checkpoint oficial de clasificación de YOLOv5s (Ultralytics v7.0), preparada para inferencia en el borde (edge) sobre hardware Qualcomm. Clasifica recortes RGB de 224 × 224 píxeles en las 1.000 clases de ImageNet y se distribuye en tres formatos: ONNX (5,40 MiB), TFLite (5,40 MiB) y un contexto compilado para el backend HTP de QNN en Linux AArch64 (5,38 MiB).

El interés del paquete no reside en el modelo base —una red de clasificación pequeña y conocida— sino en el flujo de cuantización y despliegue: incluye transformaciones de grafo, una receta de calibración determinista y mediciones de latencia y precisión frente a un flujo PTQ de referencia de Qualcomm. Está orientado a desarrolladores que necesitan ejecutar clasificación de imágenes con latencia sub-milisegundo en SoCs Qualcomm (ID 603) usando ONNX Runtime QNN EP, el delegado QNN de LiteRT/TFLite o el runtime nativo QNN.

El repositorio tiene 55 descargas y 0 likes, y se publicó en diciembre de 2026. La licencia es AGPL-3.0, heredada del checkpoint original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5s en tarea de clasificación (backbone CSP + cabeza clasificadora) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (PTQ con receta de calibración determinista) |
| Idiomas soportados | no aplica (clasificación de imágenes, etiquetas en inglés de ImageNet) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN compilado (context.bin) |
| Entrada | 224 × 224 RGB; ONNX/nativo uint8 NCHW, TFLite int8 NHWC |
| Normalización | ImageNet, integrada dentro del grafo INT8 |
| Salida | 1.000 clases ImageNet con probabilidades |
| Tamano de artefactos | 5,40 MiB (ONNX), 5,40 MiB (TFLite), 5,38 MiB (context.bin) |
| Runtime probado | ONNX Runtime QNN EP, LiteRT/TFLite QNN delegate, QNN nativo (QAIRT 2.47.0, SoC ID 603) |

## Arquitectura y entrenamiento

El modelo es el checkpoint `yolov5s-cls.pt` de la release v7.0 de Ultralytics, una red convolucional de la familia YOLOv5 adaptada a clasificación de imagen completa en lugar de detección. La entrada es un recorte RGB de 224 × 224 y la salida son 1.000 logits correspondientes a las clases de ImageNet. No se proporcionan detalles sobre el número de parámetros, la composición del dataset de entrenamiento ni si hubo fases de ajuste fino adicionales.

La contribución técnica del paquete es la cadena de cuantización y despliegue. Se aplican transformaciones de grafo específicas para el clasificador y una receta de calibración determinista, cuyo código fuente correspondiente se publica en `examples/rebuild/README.md`. La normalización de ImageNet se integra dentro del grafo INT8, de modo que el consumidor entrega píxeles uint8 o int8 sin preprocesar. El paquete incluye además un contexto QNN precompilado para el backend HTP (Hexagon Tensor Processor) de Qualcomm en Linux AArch64, lo que elimina la compilación en el dispositivo. El recorte con Pillow que se usa en los ejemplos difiere ligeramente del recorte legacy con OpenCV del flujo original de Ultralytics.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia INT8 con precisión cercana a FP32 (dentro de un punto porcentual en top-1 y top-5 según las mediciones del autor).
- Ejecución en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y QNN nativo sobre HTP.
- Preprocesamiento integrado: normalización ImageNet dentro del grafo, entrada uint8/int8 sin escalado manual.
- Aceleración por hardware en el Hexagon DSP de SoCs Qualcomm (SoC ID 603) mediante el contexto compilado.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Clasificación en tiempo real en dispositivos Qualcomm: el modelo se ejecuta sobre el HTP con latencias p95 de 0,874 ms (TFLite) a 2,546 ms (QNN nativo) por imagen, incluyendo decodificación JPEG en memoria, lo que permite procesar vídeo o ráfagas de capturas en el propio dispositivo sin enviar datos a la nube.
- Etiquetado automático de grandes colecciones de imágenes: con 5,40 MiB de peso y ejecución en CPU o NPU, se puede recorrer un dataset completo para preetiquetar y filtrar antes de una revisión humana.
- Filtrado previo en pipelines de visión: usar el clasificador como primera etapa para descartar o enrutar imágenes según su clase antes de pasar a un detector o a un modelo mayor, reduciendo el coste computacional.
- Aplicaciones de cámara en el borde: integración en firmware o aplicaciones Android/Linux embebido que necesitan clasificar escenas o productos sin conexión y con presupuesto de memoria muy reducido.
- Control de calidad industrial: clasificación de piezas o productos en líneas de producción con latencia inferior a 3 ms, adecuada para inspección a alta cadencia.
- Prototipado de modelos de visión en NPU: el paquete sirve como referencia reproducible para validar el flujo de cuantización INT8, la calibración y el despliegue con QNN antes de aplicar el mismo proceso a modelos propios.
- Moderación o triaje de contenido en el dispositivo: clasificación rápida de imágenes entrantes para decidir si requieren análisis más profundo o revisión humana.

## Benchmarks y rendimiento

Precisión top-1 / top-5 sobre recortes RGB idénticos, comparando FP32 con cada runtime INT8:

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 58,22% / 80,12% | 57,82% / 79,80% | 57,92% / 79,83% | 57,82% / 79,80% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 66,74% / 88,36% | 66,53% / 87,70% | 66,27% / 87,78% | 66,53% / 87,70% |
| ImageNetV2 TopImages (confirmación final disjunta) | 3869 | 76,74% / 94,11% | 76,51% / 93,95% | 76,43% / 93,85% | 76,51% / 93,95% |

Latencia en Linux (JPEG a top-5, p95, mediana de cuatro mediciones, 10 warmups y 500 imágenes por ejecución, mismo checkpoint y placa, 224 × 224, afinidad de CPU fijada):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 1,265 ms | 1,315 ms | 3,79% |
| TFLite QNN delegate | 0,874 ms | 1,036 ms | 15,65% |
| QNN nativo | 2,546 ms | 2,752 ms | 7,47% |

La referencia es el mismo checkpoint cuantizado con el flujo PTQ por defecto de Qualcomm (train400) y recompilado para la comparación; no es un modelo descargado de Qualcomm. Los tiempos incluyen decodificación JPEG en memoria, resize/crop, empaquetado, inferencia en HTP y ranking; excluyen lectura de ficheros e inicialización. La aritmética neuronal corre en HTP y el preprocesamiento JPEG y el ranking en el host. El autor advierte que estas mediciones no sustituyen al benchmark oficial de validación de ImageNet y que el solapamiento con el conjunto de entrenamiento es desconocido. No se midieron consumo, temperatura ni memoria.

## Requisitos de hardware

- Tamaño muy reducido: 5,40 MiB por artefacto, apto para dispositivos con memoria limitada.
- Ejecución en CPU: los ejemplos en Python (Python 3.12) corren en CPU con ONNX Runtime o TFLite y devuelven las cinco etiquetas con mayor probabilidad.
- Aceleración en NPU/DSP: el contexto QNN compilado requiere Linux AArch64 sobre SoC Qualcomm ID 603 y QAIRT 2.47.0; el HTP ejecuta la aritmética neuronal.
- GPU: no se documenta uso de GPU; el paquete está orientado a CPU y al HTP de Qualcomm.
- Despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y runtime nativo QNN; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia: p95 de 0,874 ms (TFLite QNN delegate), 1,265 ms (ONNX QNN EP) y 2,546 ms (QNN nativo) en el hardware de referencia.
- Throughput: no disponible de forma explícita; a partir de las latencias p95 se sitúa en el orden de cientos a más de mil imágenes por segundo en el hardware probado.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Entrada | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| yolov5s-cls-int8 (este) | Clasificación ImageNet | no disponible | 224 × 224 RGB | INT8 (ONNX/TFLite/QNN) | AGPL-3.0 | Hugging Face, 3 artefactos |
| YOLOv5s-cls FP32 (Ultralytics v7.0) | Clasificación ImageNet | no disponible | 224 × 224 RGB | FP32 | AGPL-3.0 | Release oficial de Ultralytics |
| MobileNetV3 / EfficientNet-Lite | Clasificación ImageNet | no disponible en esta ficha | 224 × 224 RGB | INT8 disponible en TFLite | Apache-2.0 / licencias variables | TensorFlow Hub, TFLite Model Zoo |

La comparación con MobileNetV3 o EfficientNet-Lite es cualitativa: no se dispone de cifras de precisión ni latencia de esos modelos en la información proporcionada para establecer una comparación numérica rigurosa. Frente al checkpoint FP32 de Ultralytics, la ventaja documentada es la reducción de tamaño a 5,40 MiB y la ejecución en HTP con pérdida inferior a un punto porcentual en top-1 y top-5.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código derivado y puede resultar incompatible con productos propietarios; Ultralytics ofrece licencias comerciales alternativas.
- Precisión medida solo sobre ImageNetV2 con subconjuntos fijos y disjuntos; el solapamiento con el conjunto de entrenamiento es desconocido y las cifras no sustituyen al benchmark oficial de validación de ImageNet.
- El recorte con Pillow difiere ligeramente del recorte legacy con OpenCV, por lo que los resultados pueden variar frente a evaluaciones previas del modelo original.
- Dependencia fuerte de hardware: el contexto QNN compilado solo funciona en Linux AArch64 sobre SoC Qualcomm ID 603 con QAIRT 2.47.0; en otro hardware hay que usar ONNX o TFLite.
- No se han medido consumo energético, temperatura ni uso de memoria, datos relevantes para despliegues en producción con restricciones térmicas.
- Riesgo de sesgo y alucinación propio de un clasificador entrenado en ImageNet: las 1.000 clases son fijas y no cubren categorías fuera de ese vocabulario; la precisión puede degradarse en dominios alejados de ImageNet.
- Repositorio con muy poca tracción (55 descargas, 0 likes) y sin validación independiente por parte de la comunidad.
- El README enlaza a un ID de repositorio distinto (`yolov5s-cls-int8-onnx-tflite-qnn`) en las URLs de descarga, lo que conviene verificar antes de integrarlo en un pipeline automatizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolov5s-cls-int8
- Checkpoint original de Ultralytics: https://github.com/ultralytics/yolov5/releases/download/v7.0/yolov5s-cls.pt
- Repositorio de Ultralytics YOLOv5: https://github.com/ultralytics/yolov5
- Licencia de Ultralytics: https://www.ultralytics.com/license
- Detalles de evaluación (referenciado en la model card): `evaluation/results.json`
- Receta de reconstrucción y calibración (referenciada en la model card): `examples/rebuild/README.md`
