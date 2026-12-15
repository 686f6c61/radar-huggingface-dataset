# anan19990108/yolo26n-cls-int8-onnx-tflite-qnn

## Resumen

YOLO26n classification INT8 es un clasificador de imágenes derivado del checkpoint `yolo26n-cls.pt` de Ultralytics, exportado y cuantizado a INT8 por el usuario anan19990108. El modelo predice 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224 píxeles y se distribuye en tres formatos: ONNX (2,92 MiB), TFLite (2,88 MiB) y un contexto nativo compilado para Qualcomm Linux (2,89 MiB).

Su relevancia radica en que ofrece un pipeline de clasificación ligero y cuantizado, listo para ejecutarse en hardware Qualcomm (QCS8550) mediante el HTP, con tiempos de extremo a extremo inferiores a 1 ms por imagen en los runtimes con delegado QNN. Es una pieza orientada a despliegue en el borde (edge), no a investigación de frontera.

El repositorio incluye scripts de ejemplo, configuración de preprocesado y resultados de evaluación medidos en Linux, lo que facilita la reproducibilidad del flujo de exportación y cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de clasificación (YOLO26n classification, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (TFLite con entrada con signo; ONNX con entrada unsigned byte) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN nativo (`context.bin`) |

## Arquitectura y entrenamiento

El modelo es un clasificador convolucional de la familia YOLO26n en su variante de clasificación, derivado del checkpoint oficial `yolo26n-cls.pt` de Ultralytics. La entrada es un recorte RGB de 224 × 224 y la salida es un vector de 1.000 puntuaciones correspondientes a las clases de ImageNet. El repositorio no documenta el número de parámetros ni la composición del dataset de entrenamiento original; solo indica que las modificaciones específicas del clasificador y los pesos se distribuyen bajo AGPL-3.0.

La cuantización a INT8 se realizó con 400 imágenes de calibración, según indica la model card, y se compara contra una reconstrucción del flujo W8A8 por defecto de Qualcomm AI Hub. El grafo neuronal se ejecuta en el HTP de Qualcomm, mientras que la decodificación JPEG, el recorte y el ranking de clases se ejecutan en el host. El repositorio incluye los programas de construcción, las huellas del checkpoint y las entradas de calibración en `examples/rebuild/README.md`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia en tres runtimes: ONNX Runtime (con QNN EP), LiteRT/TFLite (con delegado QNN) y QNN nativo sobre QCS8550.
- Ejecución acelerada en el HTP de Qualcomm mediante el contexto compilado `context.bin` (QAIRT 2.47.0, Linux AArch64).
- Pipeline de preprocesado documentado en `config.json` (orden de clases, reglas de resize y crop, layouts de tensores y codificación de probabilidades).
- Scripts de ejemplo para clasificar una imagen y para escribir/leer entradas y salidas nativas.
- No incluye generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación en el borde sobre hardware Qualcomm: el contexto nativo `context.bin` permite ejecutar la inferencia en el HTP de un QCS8550 con latencia p95 de 2,012 ms por imagen (JPEG a Top-5), adecuado para dispositivos embebidos con presupuesto de cómputo reducido.
- Filtrado rápido de imágenes en pipelines de datos: con 2,88 MiB en TFLite y 0,705 ms p95 con el delegado QNN, el modelo sirve para etiquetar o descartar imágenes antes de etapas más costosas.
- Prototipado con ONNX Runtime en CPU: el ejemplo `examples/classify.py` ejecuta ONNX en CPU y devuelve las cinco etiquetas con mayor puntuación, útil para validar el pipeline antes de portar a hardware.
- Integración en aplicaciones LiteRT/Android: el formato TFLite con entrada INT8 con signo encaja en flujos móviles que ya usan LiteRT y el delegado QNN.
- Evaluación comparativa de cuantización: el repositorio incluye el flujo de reconstrucción W8A8 y los resultados medidos, lo que permite reproducir y comparar esquemas de cuantización sobre las mismas 400 imágenes de calibración.
- Clasificación de recortes en sistemas de visión multi-etapa: al operar sobre crops de 224 × 224, puede encadenarse detrás de un detector que localice regiones de interés y clasificar cada recorte.

## Benchmarks y rendimiento

Evaluación sobre 500 imágenes de Imagenette (10 clases, manteniendo la salida completa de 1.000 clases), medidas en Linux:

| Runtime | Top-1 | Top-5 | JPEG a Top-5 p95 | Qualcomm default p95 |
|---|---:|---:|---:|---:|
| TFLite QNN delegate | 68,8% | 90,8% | 0,705 ms | 0,790 ms |
| ONNX QNN EP | 68,8% | 90,8% | 0,737 ms | 0,902 ms |
| QNN native | 68,8% | 90,8% | 2,012 ms | 2,311 ms |

La exportación FP32 obtuvo 69,6% Top-1 y 91,0% Top-5 sobre las mismas entradas. La línea base es una reconstrucción del flujo W8A8 por defecto de Qualcomm AI Hub con los mismos pesos y 400 imágenes de entrenamiento. Los tiempos excluyen lectura de ficheros e inicialización del modelo.

## Requisitos de hardware

- VRAM/memoria: el modelo pesa entre 2,88 y 2,92 MiB en disco; el consumo en ejecución no está documentado, pero por tamaño cabe holgadamente en cualquier dispositivo con unos pocos cientos de MiB libres.
- GPU recomendadas: Qualcomm QCS8550 (HTP) para el contexto nativo; en el resto de plataformas se ejecuta en CPU vía ONNX Runtime o LiteRT.
- GPU de consumo: no se documenta soporte para GPUs NVIDIA o AMD; el flujo está orientado a CPU y a aceleradores Qualcomm.
- Opciones de despliegue: ONNX Runtime (con QNN EP), LiteRT/TFLite (con delegado QNN) y QNN nativo con `qnn-net-run` (QAIRT 2.47.0, Linux AArch64).
- Latencia: p95 de 0,705 ms (TFLite QNN delegate), 0,737 ms (ONNX QNN EP) y 2,012 ms (QNN nativo) de JPEG a Top-5; el throughput no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| YOLO26n-cls INT8 (este) | no disponible | 224 × 224 RGB | ONNX, TFLite, QNN | AGPL-3.0 | 68,8% Top-1 / 90,8% Top-5 (Imagenette, 500 imágenes) |
| YOLO26n-cls FP32 (Ultralytics) | no disponible | 224 × 224 RGB | PyTorch (`.pt`) | AGPL-3.0 | 69,6% Top-1 / 91,0% Top-5 (mismas entradas) |
| Flujo W8A8 por defecto de Qualcomm AI Hub | no disponible | 224 × 224 RGB | QNN | no disponible | p95 de 0,790 ms (TFLite) y 0,902 ms (ONNX) como línea base |

No se dispone de datos de otros clasificadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos distribuidos puede obligar a liberar el código fuente; conviene revisar las condiciones de Ultralytics antes de integrarlo.
- Riesgo de alucinación de etiquetas: al ser un clasificador de 1.000 clases, puede asignar una clase incorrecta con alta confianza en imágenes fuera de dominio; los resultados de Imagenette (68,8% Top-1) reflejan un rendimiento moderado.
- La evaluación se realizó sobre Imagenette (10 clases de las 1.000), por lo que el rendimiento en el conjunto completo de ImageNet no está documentado.
- El contexto nativo está compilado para QCS8550 con QAIRT 2.47.0 y Linux AArch64; no es portable a otras plataformas sin recompilar.
- No hay información sobre sesgos del dataset de entrenamiento original ni sobre el número de parámetros del modelo.
- Los tiempos medidos excluyen lectura de ficheros e inicialización, por lo que la latencia real de extremo a extremo será mayor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/yolo26n-cls-int8-onnx-tflite-qnn
- Descarga ONNX: https://huggingface.co/anan19990108/yolo26n-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/yolo26n-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolo26n-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint original Ultralytics YOLO26n-cls: https://huggingface.co/Ultralytics/YOLO26/resolve/070ac3c51435984d992ba92eb3f234daf4e4500d/yolo26n-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
