# anan19990108/yolov5m-cls-int8

## Resumen

YOLOv5m-cls-int8 es un paquete de modelos de clasificación de imágenes derivado del checkpoint oficial YOLOv5m-cls de Ultralytics, cuantizado a INT8 y exportado a tres formatos de despliegue: ONNX, TFLite y un contexto nativo compilado para el backend QNN HTP de Qualcomm. El modelo clasifica una recorte RGB de 224 × 224 píxeles en las 1.000 clases de ImageNet. Lo publica el usuario anan19990108 en Hugging Face, con licencia AGPL-3.0.

El interés del paquete está en su enfoque de despliegue en el borde: los tres artefactos (12,64–12,69 MiB cada uno) están pensados para ejecutarse en SoCs Qualcomm bajo Linux AArch64, con la normalización de ImageNet integrada dentro del grafo INT8 y una latencia JPEG-a-top-5 p95 inferior a 3 ms en el hardware de referencia. La model card documenta una evaluación de precisión sobre subconjuntos de ImageNetV2 y mediciones de latencia comparadas con una referencia PTQ por defecto de Qualcomm.

No es un modelo de lenguaje: es un clasificador de imágenes convolucional, sin capacidades de generación de texto, razonamiento, tool calling ni multilingüismo. Su relevancia radica en servir como ejemplo reproducible de cuantización INT8 con receta determinista y verificación de precisión frente a FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (YOLOv5m classification head, Ultralytics v7.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (PTQ con receta de calibración determinista) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN HTP compilado (context.bin) |

## Arquitectura y entrenamiento

El modelo es una red convolucional YOLOv5m en su variante de clasificación, derivada del checkpoint oficial `yolov5m-cls.pt` de Ultralytics v7.0. La entrada es un recorte RGB de 224 × 224 píxeles y la salida son probabilidades sobre las 1.000 clases de ImageNet. No se dispone de datos sobre el número de parámetros, la composición del dataset de entrenamiento original ni el número de tokens o épocas, más allá de que proviene del entrenamiento estándar de Ultralytics sobre ImageNet.

La contribución técnica del paquete es la cuantización: se aplica cuantización post-entrenamiento (PTQ) a INT8 con una receta de calibración determinista documentada en el ejemplo de reconstrucción (`examples/rebuild/README.md`), que incluye las transformaciones de grafo necesarias. La normalización de ImageNet se integra dentro del grafo INT8. Los layouts de tensor difieren por runtime: ONNX y el contexto nativo esperan RGB uint8 en formato NCHW; TFLite espera RGB int8 en formato NHWC. El recorte con Pillow difiere ligeramente del recorte legacy con OpenCV usado por Ultralytics. Los hashes del checkpoint están en `config.json`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con QNN delegate y contexto nativo QNN HTP.
- Normalización de ImageNet integrada en el grafo INT8, sin preprocesado numérico externo.
- Precisión INT8 dentro de un punto porcentual de FP32 en top-1 y top-5 sobre los subconjuntos evaluados.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en dispositivos Qualcomm: el paquete incluye un contexto QNN HTP compilado para SoC ID 603 con QAIRT 2.47.0, pensado para ejecutarse en Linux AArch64 con latencia p95 de 1–3 ms por imagen, adecuado para cámaras o pipelines de visión embebida.
- Etiquetado automático de datasets: con 63,2 % de top-1 en ImageNetV2 MatchedFrequency, puede usarse como preetiquetador rápido en CPU o NPU para filtrar y priorizar imágenes antes de una revisión humana.
- Moderación y filtrado de contenido por categoría: la salida de 1.000 clases permite mapear clases concretas (por ejemplo, armas, animales, vehículos) a reglas de negocio con umbrales de probabilidad.
- Búsqueda y organización de bibliotecas de imágenes: clasificación por lotes en el borde para indexar fotos por clase sin enviar datos a la nube, aprovechando el tamaño reducido (12,7 MiB) y la ejecución local.
- Detección de anomalías en líneas de producción: clasificación de recortes de producto en tiempo real con latencia sub-3 ms, integrable en un bucle de control industrial.
- Evaluación de pipelines de cuantización: el paquete sirve como referencia reproducible para comparar recetas PTQ (la model card incluye una comparativa frente al flujo PTQ por defecto de Qualcomm con reducciones de p95 del 3,22 % al 13,98 %).
- Prototipado en móvil y edge con TFLite: el artefacto TFLite de 12,69 MiB con delegate QNN permite integrar clasificación en aplicaciones Android/Linux sin dependencias de ONNX Runtime.

## Benchmarks y rendimiento

Precisión top-1 / top-5 sobre recortes RGB idénticos, medida el 2026-12-10:

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Native |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 63,45 % / 83,80 % | 63,22 % / 83,54 % | 63,23 % / 83,61 % | 63,22 % / 83,54 % |
| ImageNetV2 Threshold0.7, subconjunto disjunto | 3902 | 71,71 % / 91,47 % | 71,53 % / 91,16 % | 71,53 % / 91,16 % | 71,53 % / 91,16 % |
| ImageNetV2 TopImages, confirmación disjunta final | 3869 | 80,98 % / 95,53 % | 80,67 % / 95,48 % | 80,56 % / 95,50 % | 80,67 % / 95,48 % |

Latencia JPEG a top-5 p95 en Linux (medición del 2026-12-03, mismo checkpoint, placa, entrada 224 × 224 y afinidad de CPU; orden ABBABAAB, diez warmups y 500 imágenes por ejecución; mediana de cuatro mediciones p95):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 1,647 ms | 1,702 ms | 3,22 % |
| TFLite QNN delegate | 1,063 ms | 1,236 ms | 13,98 % |
| QNN native | 2,967 ms | 3,225 ms | 7,98 % |

La referencia es el mismo checkpoint cuantizado con el flujo PTQ train400 por defecto de Qualcomm, reconstruido para la comparativa. Los tiempos incluyen decodificación JPEG en memoria, redimensionado/recorte, empaquetado, inferencia en HTP y ranking; excluyen lectura de ficheros e inicialización. La aritmética neuronal corre en HTP; el preprocesado JPEG y el ranking en el host. Consumo, temperatura y memoria no se midieron.

## Requisitos de hardware

- Tamaño de artefactos: 12,67 MiB (ONNX), 12,69 MiB (TFLite) y 12,64 MiB (context.bin). El modelo cabe holgadamente en cualquier dispositivo con unos pocos cientos de MiB de memoria libre.
- Ejecución nativa QNN: Linux AArch64 sobre SoC Qualcomm ID 603 con QAIRT 2.47.0; el contexto compilado está atado a ese target.
- Ejecución ONNX/TFLite: ONNX Runtime con QNN EP o LiteRT/TFLite con QNN delegate en Linux; el ejemplo Python de la model card se ejecuta en CPU con Python 3.12 y Pillow.
- GPU de escritorio: no se documenta soporte ni rendimiento en A100, H100 o RTX 4090; el paquete está orientado a NPU Qualcomm y CPU.
- Despliegue: ONNX Runtime, LiteRT/TFLite y QNN HTP nativo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia: p95 de 1,063–2,967 ms por imagen en el hardware Qualcomm de referencia, incluyendo decodificación JPEG y ranking. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión top-1 (ImageNetV2 MF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv5m-cls-int8 (este) | no disponible | 224 × 224 RGB | 63,22 % (ONNX INT8) | AGPL-3.0 | Hugging Face, 73 descargas |
| YOLOv5m-cls FP32 (Ultralytics v7.0) | no disponible | 224 × 224 RGB | 63,45 % | AGPL-3.0 | GitHub Ultralytics |
| Referencia PTQ train400 Qualcomm | no disponible | 224 × 224 RGB | no disponible (verificada sobre fixture de 500 imágenes) | no disponible | no disponible |

No se dispone de datos de otros clasificadores comparables (por ejemplo, ResNet o EfficientNet en INT8) en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos o servicios en red puede obligar a liberar el código fuente correspondiente; revisar la licencia de Ultralytics antes de integrarlo.
- Precisión: los resultados son sobre subconjuntos de ImageNetV2, no sobre el benchmark oficial de validación de ImageNet; el solapamiento con el conjunto de entrenamiento es desconocido.
- El contexto nativo QNN está compilado para un SoC y versión de QAIRT concretos (SoC ID 603, QAIRT 2.47.0); no es portable a otro hardware sin recompilación.
- Los layouts de tensor y el preprocesado varían entre runtimes (NCHW uint8 en ONNX/nativo, NHWC int8 en TFLite); un uso incorrecto produce predicciones erróneas.
- El recorte con Pillow difiere ligeramente del recorte legacy con OpenCV de Ultralytics, lo que puede introducir pequeñas diferencias frente a evaluaciones upstream.
- Sin datos de sesgos, robustez ante dominios fuera de ImageNet ni comportamiento con imágenes corruptas.
- Consumo, temperatura y memoria no medidos; no hay garantías de rendimiento sostenido en despliegues prolongados.
- Repositorio con 0 likes y 73 descargas; el mantenimiento y soporte no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov5m-cls-int8
- Paquete completo (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/yolov5m-cls-int8-onnx-tflite-qnn
- Checkpoint oficial YOLOv5m-cls: https://github.com/ultralytics/yolov5/releases/download/v7.0/yolov5m-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Detalles de evaluación: `evaluation/results.json` (en el repositorio)
- Receta de reconstrucción: `examples/rebuild/README.md` (en el repositorio)
