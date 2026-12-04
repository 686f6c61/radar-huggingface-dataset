# anan19990108/yolov8n-cls-int8

## Resumen

YOLOv8n-cls-int8 es una exportación cuantizada a INT8 del checkpoint de clasificación YOLOv8n de Ultralytics, publicada por el usuario anan19990108. El modelo resuelve clasificación de imágenes sobre las 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224 píxeles, y se distribuye en tres formatos: ONNX con entradas de byte sin signo, TFLite con INT8 con signo y un contexto nativo compilado para Qualcomm Linux (QNN/HTP). No es un modelo de lenguaje: no genera texto ni razona, es un clasificador convolucional de visión.

Su relevancia es práctica: ofrece un artefacto listo para desplegar en dispositivos con aceleración Qualcomm (plataforma QCS8550), con latencias medidas en el rango de milisegundos y una comparación explícita contra el flujo W8A8 por defecto de Qualcomm AI Hub. El repositorio incluye scripts de ejemplo, reglas de preprocesado en `config.json` y programas de reconstrucción, lo que facilita auditar la cuantización.

El tamaño del modelo es el de la variante "n" (nano) de YOLOv8 en su cabeza de clasificación: un backbone convolucional compacto pensado para edge. El repo ocupa 0,0 GB según Hugging Face y acumula 3 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (YOLOv8n, variante de clasificación de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (TFLite con signo), ONNX con entradas uint8, FP32 de referencia |
| Idiomas soportados | no aplica (clasificación de imágenes, sin salida textual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`), TFLite (`tflite/model.tflite`), contexto QNN (`qnn/linux-aarch64-htp/context.bin`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al checkpoint `yolov8n-cls.pt` de Ultralytics (release v8.4.0), es decir, la red YOLOv8 en configuración nano adaptada a clasificación de 1.000 clases. La entrada es un recorte RGB de 224 × 224; las reglas de redimensionado, recorte y codificación de probabilidades están documentadas en `config.json`. No se detallan en la información disponible el número de parámetros, la composición exacta del dataset de entrenamiento ni si hubo fases de ajuste fino adicionales.

La innovación principal de esta publicación no está en el entrenamiento sino en el pipeline de cuantización y despliegue: exportación a ONNX y TFLite en INT8, calibración con 400 imágenes de entrenamiento, y generación de un contexto nativo para el HTP de Qualcomm (QAIRT 2.47.0, AArch64 Linux). El autor incluye huellas del checkpoint, entradas de calibración y los programas de build en `examples/rebuild/`, lo que permite reproducir la cuantización. Los tiempos reportados comparan tres runtimes (delegado QNN de TFLite, EP QNN de ONNX Runtime y QNN nativo) contra una reconstrucción propia del flujo W8A8 por defecto de Qualcomm AI Hub.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet a partir de recortes de 224 × 224.
- Salida de probabilidades por clase; el ejemplo imprime las cinco etiquetas con mayor puntuación.
- Inferencia en tres runtimes: ONNX Runtime (CPU y EP QNN), LiteRT/TFLite (delegado QNN) y QNN nativo sobre HTP.
- Ejecución en dispositivos Linux AArch64 con aceleración Qualcomm (probado en QCS8550).
- Utilidades incluidas para escribir la entrada nativa (`rgb.raw`) y leer los ficheros de puntuaciones del runtime nativo.
- No soporta tool calling, agentes, generación de texto, visión generativa, audio ni modo de razonamiento.

## Casos de uso

- Clasificación en tiempo real en cámaras edge: el modelo procesa recortes de 224 × 224 con latencias p95 de 0,664 ms (TFLite QNN) a 1,921 ms (QNN nativo), adecuado para pipelines de vídeo a decenas de FPS en hardware Qualcomm.
- Prefiltrado en sistemas de visión industrial: usar la clasificación ImageNet como etapa barata para descartar o enrutar imágenes antes de modelos más pesados.
- Etiquetado automático de datasets: clasificar lotes de imágenes y generar etiquetas preliminares de las 1.000 clases para revisión humana.
- Prototipado en dispositivos IoT con QCS8550: el contexto `context.bin` permite desplegar sin recompilar en QAIRT 2.47.0 sobre Linux AArch64.
- Aplicaciones móviles o embebidas con TFLite: el artefacto INT8 con signo se integra en LiteRT y se ejecuta con el delegado QNN en hardware compatible.
- Benchmarking de cadenas de cuantización: el repo sirve como referencia reproducible para comparar ONNX QNN EP, TFLite QNN delegate y QNN nativo frente al flujo W8A8 de Qualcomm AI Hub.
- Moderación o filtrado de contenido por categoría visual: clasificación rápida de imágenes subidas por usuarios para enrutarlas a revisión según la clase detectada.

## Benchmarks y rendimiento

Evaluación sobre 500 JPEG de validación de Imagenette no usados previamente (50 por clase, 10 clases):

| Modelo / runtime | Top-1 | Top-5 |
|---|---:|---:|
| FP32 (export ONNX) | 66,4 % | 87,4 % |
| Los tres runtimes cuantizados | 67,8 % | 87,0 % |

Evaluación end-to-end sobre el conjunto original de 500 imágenes:

| Modelo / runtime | Top-1 | Top-5 |
|---|---:|---:|
| FP32 | 63,0 % | 87,8 % |
| Cada runtime cuantizado | 66,2 % | 86,8 % |

Latencias (JPEG a Top-5, p95; se excluyen lectura de ficheros e inicialización del modelo):

| Runtime | p95 (ms) | Baseline Qualcomm por defecto p95 (ms) |
|---|---:|---:|
| TFLite QNN delegate | 0,664 | 0,748 |
| ONNX QNN EP | 0,693 | 0,854 |
| QNN nativo | 1,921 | 2,250 |

Las mediciones cubren solo las diez clases de Imagenette, aunque las predicciones abarcan las 1.000 etiquetas de ImageNet. El grafo neuronal se ejecutó en HTP; decodificación JPEG, recorte y ranking en el host. No se han publicado resultados en MMLU, HumanEval ni GSM8K porque el modelo no realiza esas tareas.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo es para inferencia en CPU/NPU. El tamaño exacto de memoria no está disponible en la información proporcionada.
- Hardware objetivo: Qualcomm QCS8550 con Linux AArch64 y QAIRT 2.47.0 para el contexto nativo; delegado QNN para TFLite y EP QNN para ONNX Runtime.
- GPU de escritorio: no se documentan requisitos; el ejemplo por defecto ejecuta ONNX en CPU.
- Cabe en hardware embebido de gama alta (SoC con HTP), no se documenta su comportamiento en GPUs de consumo como RTX 4090.
- Despliegue: ONNX Runtime (CPU o EP QNN), LiteRT/TFLite con delegado QNN, QNN nativo con `qnn-net-run`.
- Latencia: p95 de 0,664 ms a 1,921 ms según runtime en el hardware de prueba; el throughput no se reporta explícitamente.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 (referencia) | Licencia | Formatos |
|---|---|---|---|---|---|
| YOLOv8n-cls-int8 (este) | no disponible | 224 × 224 | 67,8 % en Imagenette (10 clases) | AGPL-3.0 | ONNX, TFLite, QNN |
| YOLOv8n-cls FP32 (Ultralytics) | no disponible | 224 × 224 | 66,4 % en Imagenette (10 clases) | AGPL-3.0 | PyTorch, exportables |
| Flujo W8A8 por defecto de Qualcomm AI Hub (reconstruido por el autor) | no disponible | 224 × 224 | no disponible como porcentaje en la ficha | según Qualcomm AI Hub | QNN |
| MobileNetV3 / EfficientNet-B0 (alternativas típicas de clasificación edge) | no disponible en esta ficha | 224 × 224 | no disponible | variable | ONNX, TFLite |

La comparación cuantitativa solo es posible contra el FP32 del mismo checkpoint y contra el baseline W8A8 de Qualcomm, ambos reportados por el autor. No hay datos de benchmarks cruzados con otras familias en la información disponible.

## Limitaciones y advertencias

- Solo clasifica 1.000 clases de ImageNet; no detecta objetos ni segmenta, pese a la marca YOLO.
- Las métricas publicadas se calculan sobre diez clases de Imagenette, no sobre el conjunto completo de ImageNet; la generalización al resto de clases no está medida.
- No hay información sobre sesgos del checkpoint original de Ultralytics ni sobre el impacto de la cuantización INT8 en clases poco representadas.
- Riesgo de error en clases visualmente próximas inherente a un modelo nano; la cuantización puede agravar la confusión en categorías finas.
- Licencia AGPL-3.0: el uso comercial en servicios en red exige cumplir las obligaciones de la AGPL; además, los pesos derivan del checkpoint de Ultralytics, cuyas condiciones de licencia comercial deben revisarse.
- El contexto nativo está atado a QAIRT 2.47.0 y a QCS8550/Linux AArch64; no es portable a otros runtimes sin recompilar.
- El repositorio tiene 3 descargas y 0 likes, por lo que no hay validación comunitaria independiente.
- No se documentan idiomas ni capacidades textuales porque el modelo no las tiene.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov8n-cls-int8
- Checkpoint de origen: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8n-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Programas de reconstrucción: `examples/rebuild/README.md` dentro del repositorio
- Detalles de evaluación: `evaluation/results.json` dentro del repositorio
