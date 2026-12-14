# anan19990108/yolo26s-cls-int8

## Resumen

YOLO26s-cls-int8 es un paquete de artefactos cuantizados a INT8 del checkpoint oficial de clasificación YOLO26s de Ultralytics, publicado por el usuario anan19990108 en Hugging Face. El modelo original resuelve clasificación de imágenes sobre las 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224 píxeles. Este paquete no aporta pesos nuevos: ofrece el mismo clasificador convertido a formatos optimizados para despliegue en el borde, concretamente ONNX, TFLite y un contexto compilado para el backend HTP de Qualcomm (QAIRT 2.47.0, SoC ID 603, Linux AArch64).

La relevancia del paquete es práctica: permite ejecutar un clasificador de 1.000 clases con precisión prácticamente idéntica a FP32 (dentro de un punto porcentual en Top-1 y Top-5 sobre tres subconjuntos de ImageNetV2) pero con pesos y activaciones de 8 bits, latencias de inferencia por debajo de 1 ms en el acelerador neuronal y artefactos de apenas 6,7 MiB. Está pensado para integradores que despliegan visión en dispositivos Qualcomm con Linux, no para entrenamiento ni ajuste fino.

El alcance es deliberadamente estrecho: es un modelo de clasificación de imágenes, no un detector, y no soporta generación de texto, razonamiento, código ni tool calling. Su licencia AGPL-3.0, heredada de Ultralytics, condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de clasificación (YOLO26s-cls de Ultralytics), cuantizada a INT8 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones de 8 bits, sesgo/acumulación INT32); checkpoint base FP32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (6,71 MiB), TFLite (6,70 MiB), contexto QNN HTP compilado (6,63 MiB) |
| Clases de salida | 1.000 clases ImageNet |
| Entrada | Recorte RGB 224 × 224 |
| Runtime probado | ONNX Runtime QNN EP, LiteRT/TFLite QNN delegate, QTI Linux AArch64 con QAIRT 2.47.0 |

## Arquitectura y entrenamiento

El modelo base es el checkpoint oficial de clasificación YOLO26s de Ultralytics (yolo26s-cls.pt, release v8.4.0), una red convolucional entrenada para clasificar las 1.000 clases de ImageNet. Este paquete no reentrena ni ajusta el modelo: aplica cuantización post-entrenamiento (PTQ) por defecto con una receta de calibración determinista documentada, y realiza transformaciones de grafo específicas para cada runtime. Según la model card, el grafo neuronal corregido es compartido entre las variantes ONNX y nativa, con E/S en coma flotante restauradas; el artefacto TFLite usa la referencia compilada por defecto.

La innovación técnica no está en la arquitectura sino en el empaquetado: se incluye un contexto QNN HTP precompilado para un SoC Qualcomm concreto, junto con hashes de los checkpoints en config.json y un ejemplo de reconstrucción offline que reproduce las transformaciones de grafo y la calibración. El preprocesado JPEG y el ranking de las cinco mejores clases se ejecutan en el host; solo los pesos y activaciones INT8 se ejecutan en el acelerador HTP.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Salida de puntuaciones por clase con codificación de probabilidad definida en config.json; el ejemplo de Python imprime las cinco etiquetas con mayor puntuación y su probabilidad.
- Inferencia en CPU mediante ONNX Runtime y TFLite (ejemplo en Python 3.12), y en el acelerador HTP de Qualcomm mediante el backend nativo.
- Despliegue en el borde con artefactos de ~6,7 MiB, aptos para dispositivos con memoria limitada.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general (detección, segmentación), tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en dispositivos Qualcomm con Linux: el contexto QNN HTP precompilado permite ejecutar inferencias en el acelerador neuronal con latencias p95 por debajo de 1 ms en el backend ONNX QNN EP, adecuado para sistemas embebidos de visión.
- Preetiquetado y triaje de grandes lotes de imágenes: con ~6,7 MiB por artefacto y tiempos de inferencia sub-milisegundo, se puede clasificar corpus masivos en el host o en el borde antes de un filtrado humano.
- Moderación y enrutado de contenido visual: clasificar recortes en categorías ImageNet para decidir qué pipeline posterior (OCR, detección de objetos, revisión manual) debe procesar cada imagen.
- Aplicaciones móviles o de cámara con TFLite: el artefacto TFLite con delegate QNN encaja en apps Android/Linux que necesitan clasificación local sin conexión y con bajo consumo.
- Prototipado rápido en Python: los ejemplos classify.py con ONNX y TFLite permiten validar la precisión del modelo en CPU antes de comprometerse con el despliegue nativo en hardware Qualcomm.
- Benchmarking de runtimes de inferencia: el paquete incluye mediciones comparativas entre ONNX QNN EP, TFLite QNN delegate y QNN nativo, útil para evaluar qué backend conviene en un SoC concreto.
- Automatización de control de calidad industrial: clasificación de piezas o productos en cadenas de inspección donde la latencia y el tamaño del modelo son críticos.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos, medida el 2026-12-10 (no son los resultados oficiales de validación de ImageNet):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 63,29% / 84,59% | 62,93% / 83,90% | 63,11% / 83,83% | 62,93% / 83,90% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 72,35% / 91,65% | 72,17% / 91,13% | 72,22% / 90,90% | 72,17% / 91,13% |
| ImageNetV2 TopImages (confirmación disjunta) | 3869 | 81,57% / 96,17% | 81,75% / 95,86% | 81,88% / 95,86% | 81,75% / 95,86% |

Latencia en Linux (JPEG a top-5, p95, mediana de cuatro mediciones por brazo, 500 imágenes por ejecución):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 0,888 ms | 1,048 ms | 15,32% |
| TFLite QNN delegate | 0,817 ms | 0,889 ms | 8,06% |
| QNN nativo | 2,197 ms | 2,496 ms | 11,98% |

Las cifras incluyen decodificación JPEG en memoria, recorte, empaquetado, inferencia y ranking; excluyen lectura de ficheros y setup. No hay mediciones de potencia, térmica ni memoria.

## Requisitos de hardware

- Inferencia en CPU: cualquier máquina con Python 3.12 y ONNX Runtime o TFLite; el modelo ocupa ~6,7 MiB y no requiere GPU.
- Aceleración neuronal: SoC Qualcomm con ID 603 y QAIRT 2.47.0 sobre Linux AArch64 para el contexto HTP compilado; el delegate QNN de TFLite y el EP QNN de ONNX Runtime requieren el mismo entorno Qualcomm.
- GPU de consumo: no aplica; no se documenta soporte CUDA ni ejecución en RTX 4090, A100 o H100.
- Despliegue: ONNX Runtime (QNN EP), LiteRT/TFLite (QNN delegate) y runtime QNN nativo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia: p95 de 0,817 a 2,197 ms según runtime en el hardware Qualcomm de referencia. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión Top-1 (ImageNetV2 MF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26s-cls-int8 (este paquete) | no disponible | 224 × 224 | 62,93% (ONNX) | AGPL-3.0 | ONNX, TFLite, contexto QNN |
| YOLO26s-cls FP32 (base Ultralytics) | no disponible | 224 × 224 | 63,29% | AGPL-3.0 | Checkpoint .pt |
| Otras variantes YOLO26-cls | no disponible | no disponible | no disponible | AGPL-3.0 | no disponible |

No se dispone de datos de benchmarks de otros clasificadores comparables (por ejemplo, MobileNet o EfficientNet cuantizados) en la información proporcionada, por lo que la comparación cruzada de rendimiento no está disponible.

## Limitaciones y advertencias

- Es un clasificador de 1.000 clases ImageNet; no detecta objetos, no segmenta y no genera texto. No debe presentarse como un modelo de propósito general.
- Las métricas de precisión se han medido sobre subconjuntos de ImageNetV2, no sobre la validación oficial de ImageNet; el solapamiento con el conjunto de entrenamiento es desconocido.
- El contexto QNN compilado está atado a un SoC Qualcomm concreto (ID 603), QAIRT 2.47.0 y Linux AArch64; no es portable a otros aceleradores sin recompilar.
- Las comparativas de latencia son una autoevaluación del autor con un grafo corregido y E/S en coma flotante restauradas, no una exportación ONNX por defecto intacta ni un modelo Qualcomm descargado.
- No hay mediciones de potencia, consumo térmico ni memoria, datos relevantes para despliegues en el borde.
- Licencia AGPL-3.0: el uso comercial en productos o servicios en red puede obligar a liberar el código fuente bajo la misma licencia; conviene revisar las condiciones de Ultralytics antes de integrarlo.
- Riesgo de alucinación no aplica, pero sí de clasificaciones erróneas en clases visualmente próximas o en dominios alejados de ImageNet.
- Sesgos: no documentados en la información disponible; hereda los del dataset de entrenamiento original de Ultralytics.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolo26s-cls-int8
- Descarga ONNX: https://huggingface.co/anan19990108/yolo26s-cls-int8/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/yolo26s-cls-int8/resolve/main/tflite/model.tflite?download=true
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolo26s-cls-int8/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint oficial YOLO26s-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26s-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
