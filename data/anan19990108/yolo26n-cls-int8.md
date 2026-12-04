# anan19990108/yolo26n-cls-int8

## Resumen

YOLO26n-cls-int8 es una exportación cuantizada a INT8 del checkpoint de clasificación de imagen YOLO26n de Ultralytics, publicada por el usuario anan19990108. El modelo resuelve clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224 píxeles, y su interés principal no está en la arquitectura (heredada de Ultralytics) sino en el empaquetado: ofrece tres formatos de despliegue (ONNX, TFLite y un contexto nativo compilado para QNN) orientados a aceleración en hardware Qualcomm, en concreto el SoC QCS8550.

La relevancia del artefacto es práctica: demuestra un flujo de cuantización INT8 reproducible (calibración con 400 imágenes, comparación contra un baseline W8A8 reconstruido a partir de Qualcomm AI Hub) y publica latencias medidas en placa Linux real con el grafo neuronal ejecutándose en el HTP (Hexagon Tensor Processor). El autor reporta 68,8 % Top-1 y 90,8 % Top-5 sobre 500 imágenes de validación de Imagenette evaluadas contra las 1.000 clases completas, frente a 69,6 % Top-1 y 91,0 % Top-5 del export FP32.

Se trata de un modelo pequeño de clasificación, no de un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso. Su valor está en inferencia de borde de muy baja latencia (p95 de 0,705 ms de JPEG a Top-5 con el delegado QNN de TFLite) y en la licencia AGPL-3.0 heredada de Ultralytics, que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de clasificación (YOLO26n-cls de Ultralytics), exportada y cuantizada a INT8 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 con entradas unsigned byte en ONNX; INT8 con signo en TFLite; contexto QNN compilado |
| Idiomas soportados | no aplica (clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`), TFLite (`tflite/model.tflite`), contexto QNN nativo (`qnn/linux-aarch64-htp/context.bin`) |
| Clases de salida | 1.000 clases de ImageNet |
| Resolución de entrada | 224 × 224 RGB |
| Hardware objetivo | Qualcomm QCS8550, QTI Linux AArch64, QAIRT 2.47.0 |
| Tamaño del repo | 0,0 GB (según Hugging Face) |
| Descargas | 3 |
| Fecha de publicación | 2026-12-02 |

## Arquitectura y entrenamiento

El modelo es una red convolucional de clasificación de la familia YOLO26 de Ultralytics, derivada del checkpoint `yolo26n-cls.pt`. La información disponible no detalla la composición de capas ni el número de parámetros. El entrenamiento original corresponde a Ultralytics; esta publicación no reentrena el modelo, sino que lo exporta y cuantiza.

El trabajo técnico de esta ficha está en el pipeline de cuantización: se generó un ONNX con entradas unsigned byte, un TFLite INT8 con signo y un contexto compilado para el HTP de Qualcomm. La calibración se realizó con 400 imágenes de entrenamiento. El autor reconstruyó además el flujo W8A8 por defecto de Qualcomm AI Hub desde los mismos pesos como baseline, y comparó ambos brazos en la misma placa Linux, con el mismo orden de imágenes y la misma afinidad de CPU. Los fingerprints del checkpoint, las entradas de calibración y los programas de compilación están documentados en `examples/rebuild/README.md`. El preprocesado (reglas de resize y crop, layouts de tensores y codificación de probabilidades) se especifica en `config.json`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Salida de probabilidades por clase; el ejemplo incluido imprime las cinco etiquetas con mayor puntuación.
- Ejecución en tres runtimes: ONNX Runtime (probado con el EP QNN en Linux), LiteRT/TFLite (probado con el delegado QNN) y QNN nativo sobre QCS8550.
- Inferencia de muy baja latencia en el HTP de Qualcomm, con decodificación JPEG, cropping y ranking en el host.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión general (detección, segmentación, OCR) ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con Qualcomm QCS8550: el contexto QNN nativo permite ejecutar el grafo en el HTP con latencias p95 de 2,012 ms de JPEG a Top-5, adecuado para pipelines embebidos donde no hay GPU dedicada.
- Preetiquetado en pipelines de datos: clasificar grandes volúmenes de recortes de 224 × 224 para filtrar o enrutar imágenes antes de un modelo mayor, con 68,8 % Top-1 y 90,8 % Top-5 sobre ImageNet.
- Moderación o triaje visual en cámaras inteligentes: al ser un clasificador de 1.000 clases y ejecutarse en el HTP, puede etiquetar fotogramas en el propio dispositivo sin enviar imágenes a la nube.
- Prototipado rápido con ONNX Runtime en CPU: el ejemplo `examples/classify.py` funciona en CPU sin hardware Qualcomm, útil para validar el preprocesado y las etiquetas antes de portar a placa.
- Benchmarking de flujos de cuantización: el repositorio incluye el baseline W8A8 y el programa de reconstrucción, por lo que sirve como referencia reproducible para comparar delegados QNN frente a QNN nativo en el mismo hardware.
- Aplicaciones de robótica o IoT con restricciones de memoria: al ser un modelo `n` (nano) cuantizado a INT8, encaja en presupuestos de memoria y cómputo reducidos, siempre que la tarea sea clasificación cerrada en las clases de ImageNet.

## Benchmarks y rendimiento

Evaluación sobre 500 imágenes de validación de Imagenette (10 clases) manteniendo la salida completa de 1.000 clases, en Linux:

| Runtime | Top-1 | Top-5 | JPEG a Top-5 p95 | Baseline Qualcomm p95 |
|---|---:|---:|---:|---:|
| TFLite QNN delegate | 68,8 % | 90,8 % | 0,705 ms | 0,790 ms |
| ONNX QNN EP | 68,8 % | 90,8 % | 0,737 ms | 0,902 ms |
| QNN native | 68,8 % | 90,8 % | 2,012 ms | 2,311 ms |
| FP32 (referencia) | 69,6 % | 91,0 % | no disponible | no disponible |

Los tiempos excluyen lecturas de fichero e inicialización del modelo. No se han publicado resultados de MMLU, HumanEval o GSM8K, ya que el modelo no es lingüístico.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está orientado a inferencia en el HTP de Qualcomm, no a GPU de escritorio.
- Hardware objetivo: Qualcomm QCS8550 con QTI Linux AArch64 y QAIRT 2.47.0 para el contexto nativo.
- GPU recomendadas: no aplica; para el export ONNX puede ejecutarse en CPU (el ejemplo lo hace por defecto).
- Cabe en GPU de consumo: no hay datos publicados; el tamaño del repo es de 0,0 GB, lo que sugiere un modelo muy pequeño, pero no se confirma el consumo de memoria.
- Opciones de despliegue: ONNX Runtime (con EP QNN), LiteRT/TFLite (con delegado QNN), QNN nativo (`qnn-net-run`).
- Latencia: p95 de 0,705 ms (TFLite QNN), 0,737 ms (ONNX QNN EP) y 2,012 ms (QNN nativo) de JPEG a Top-5 en la placa medida.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 (ImageNet) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n-cls-int8 (este) | no disponible | 224 × 224 | 68,8 % (Imagenette, 1.000 clases) | AGPL-3.0 | Hugging Face |
| YOLO26n-cls FP32 (Ultralytics) | no disponible | 224 × 224 | 69,6 % (misma evaluación) | AGPL-3.0 | Hugging Face (Ultralytics/YOLO26) |
| Baseline W8A8 Qualcomm AI Hub | no disponible | 224 × 224 | no disponible | no disponible | Qualcomm AI Hub |

No se dispone de datos de otros clasificadores comparables (por ejemplo MobileNet o EfficientNet cuantizados) en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial exige cumplir las obligaciones de copyleft de Ultralytics; conviene revisar la licencia de Ultralytics antes de integrarlo en producto.
- Solo clasifica las 1.000 clases de ImageNet; cualquier objeto fuera de ese vocabulario se asignará a la clase más parecida, con riesgo de error silencioso.
- La evaluación se hizo sobre Imagenette (10 clases), no sobre el conjunto completo de validación de ImageNet, por lo que las cifras no son directamente comparables con las publicadas por otros modelos.
- La cuantización INT8 introduce una pérdida de 0,8 puntos de Top-1 y 0,2 puntos de Top-5 frente al FP32 en la misma evaluación.
- El contexto QNN nativo está atado a QCS8550, QTI Linux AArch64 y QAIRT 2.47.0; no es portable a otro hardware sin recompilar.
- No hay información sobre sesgos del modelo, robustez ante dominios distintos de ImageNet ni comportamiento con imágenes fuera de distribución.
- El repositorio tiene 3 descargas y 0 likes; no hay evidencia de validación por terceros.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier caso de uso que requiera texto queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolo26n-cls-int8
- Checkpoint de origen (Ultralytics YOLO26): https://huggingface.co/Ultralytics/YOLO26/resolve/070ac3c51435984d992ba92eb3f234daf4e4500d/yolo26n-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Detalles de evaluación: `evaluation/results.json` (dentro del repositorio)
- Ejemplo de reconstrucción: `examples/rebuild/README.md` (dentro del repositorio)
- Configuración del modelo: `config.json` (dentro del repositorio)
