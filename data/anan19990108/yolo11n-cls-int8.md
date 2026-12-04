# anan19990108/yolo11n-cls-int8

## Resumen

YOLO11n-cls-int8 es una exportación cuantizada a INT8 del checkpoint de clasificación YOLO11n de Ultralytics, publicada por el usuario anan19990108 en Hugging Face. El modelo resuelve clasificación de imágenes sobre las 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224 píxeles, y se distribuye en tres formatos: un modelo ONNX con entradas de bytes sin signo, un modelo TFLite INT8 con signo y un contexto compilado para Qualcomm Linux (HTP). No es un modelo de lenguaje: es un clasificador convolucional ligero orientado a inferencia en el borde.

La relevancia del artefacto está en su enfoque de despliegue: incluye rutas probadas para el EP QNN de ONNX Runtime, el delegado QNN de LiteRT y la ejecución nativa QNN sobre el SoC QCS8550, con latencias p95 de JPEG a Top-5 por debajo de 1 ms en los dos primeros casos. El autor documenta además una comparación contra su propia reconstrucción del flujo W8A8 por defecto de Qualcomm AI Hub, con métricas de precisión y latencia medidas sobre 500 imágenes de Imagenette.

El repositorio es de tamaño mínimo (0,0 GB reportados) y tiene un uso muy bajo (3 descargas, 0 likes en el momento de la consulta), lo que conviene tener en cuenta: se trata de un artefacto de nicho, con documentación técnica detallada pero sin validación comunitaria amplia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (YOLO11n, variante de clasificación de Ultralytics) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 RGB) |
| Tipos de cuantización | INT8 (TFLite con signo; ONNX con entradas uint8) |
| Idiomas soportados | no aplica (clasificación de imágenes, etiquetas ImageNet en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN nativo (`context.bin`) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `yolo11n-cls.pt` de Ultralytics (release v8.4.0), una red convolucional de la familia YOLO11 en su variante "n" (nano) configurada para clasificación en lugar de detección. La entrada es un recorte RGB de 224 × 224 y la salida es un vector de probabilidades sobre 1.000 clases de ImageNet; el archivo `config.json` del repositorio documenta el orden de clases, las reglas de redimensionado y recorte, los layouts de tensores y la codificación de probabilidades.

La cuantización a INT8 se realizó con un conjunto de calibración de 400 imágenes de entrenamiento, según se indica en la sección de evaluación. El autor menciona que los programas de compilación, las huellas del checkpoint y las entradas de calibración están en el ejemplo de reconstrucción (`examples/rebuild/README.md`), lo que permite reproducir el proceso. No se detallan en la información disponible el número de tokens de entrenamiento original ni la composición completa del dataset más allá de ImageNet; tampoco se documenta si hubo ajuste fino adicional tras la cuantización.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Salida de probabilidades por clase, con las cinco etiquetas de mayor puntuación accesibles mediante el script de ejemplo.
- Inferencia en CPU vía ONNX Runtime (ejemplo incluido) y vía LiteRT/TFLite.
- Aceleración en hardware Qualcomm: EP QNN de ONNX Runtime, delegado QNN de LiteRT y ejecución nativa QNN sobre HTP (QCS8550).
- Entrada nativa en formato `rgb.raw` para pipelines sin decodificación de imagen en el dispositivo.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador visual.
- Capacidades multilingües: no aplica; las etiquetas de clase son las de ImageNet.

## Casos de uso

- Clasificación en el borde sobre dispositivos Qualcomm: el contexto QNN compilado permite ejecutar el clasificador en el HTP de un QCS8550 sin necesidad de toolchain de compilación en el dispositivo, con latencias p95 de JPEG a Top-5 de aproximadamente 2 ms en ejecución nativa.
- Filtrado previo en pipelines de cámara: clasificar recortes de 224 × 224 antes de enviar imágenes a modelos más pesados, reduciendo el coste computacional en el dispositivo.
- Moderación o etiquetado automático de imágenes en aplicaciones móviles: el tamaño nano del modelo y su formato TFLite INT8 permiten integrarlo en apps Android mediante LiteRT.
- Prototipado rápido con ONNX Runtime en CPU: el ejemplo `examples/classify.py` imprime las cinco etiquetas más probables, útil para validar la integración antes de pasar a hardware acelerado.
- Benchmarking de flujos de cuantización: el repositorio incluye una comparación contra el flujo W8A8 por defecto de Qualcomm AI Hub, por lo que sirve como referencia para evaluar pérdidas de precisión y latencia de distintas rutas de compilación.
- Sistemas de visión embebida de bajo consumo: al ser una variante nano con pesos INT8, encaja en dispositivos con presupuesto de memoria y energía limitado donde no cabe un clasificador de mayor tamaño.
- Docencia y experimentación con despliegue en el borde: la documentación de reconstrucción y los scripts de ejemplo facilitan reproducir el pipeline completo desde el checkpoint original.

## Benchmarks y rendimiento

Evaluación sobre 500 imágenes de Imagenette retenidas (diez clases), manteniendo la salida completa de 1.000 clases del modelo. El baseline es la reconstrucción del flujo W8A8 por defecto de Qualcomm AI Hub a partir de los mismos pesos y 400 imágenes de entrenamiento. Ambas ramas usaron la misma placa Linux, el mismo orden de imágenes y la misma afinidad de CPU; el grafo neuronal se ejecutó en HTP y la decodificación JPEG, el recorte y el ranking en el host. Los tiempos excluyen lecturas de fichero e inicialización del modelo.

| Runtime | Top-1 | Top-5 | JPEG a Top-5 p95 | p95 por defecto de Qualcomm |
|---|---:|---:|---:|---:|
| TFLite QNN delegate | 64,2 % | 89,2 % | 0,706 ms | 0,789 ms |
| ONNX QNN EP | 64,0 % | 87,6 % | 0,744 ms | 0,914 ms |
| QNN native | 64,0 % | 87,6 % | 2,012 ms | 2,327 ms |

Como referencia, la exportación FP32 obtuvo 62,6 % Top-1 y 87,6 % Top-5 sobre las mismas entradas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un clasificador de imágenes.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo nano cuantizado a INT8, el peso de los ficheros es reducido, pero no se publica el tamaño exacto de los artefactos.
- GPU recomendadas: no se documentan requisitos de GPU de escritorio; el foco del repositorio es la inferencia en el borde.
- Hardware validado: SoC Qualcomm QCS8550 con QTI Linux AArch64 y QAIRT 2.47.0 para el contexto nativo.
- CPU: el ejemplo de ONNX Runtime se ejecuta en CPU sin requisitos especiales.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: ONNX Runtime (CPU o EP QNN), LiteRT con delegado QNN, QNN nativo (`qnn-net-run`).
- Latencia: p95 de JPEG a Top-5 de 0,706 ms (TFLite QNN delegate), 0,744 ms (ONNX QNN EP) y 2,012 ms (QNN native) en la placa Linux medida.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Cuantización | Top-1 (Imagenette, 1.000 clases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO11n-cls-int8 (este) | CNN YOLO11n | 224 × 224 | INT8 | 64,0–64,2 % | AGPL-3.0 | Hugging Face |
| Flujo W8A8 por defecto de Qualcomm AI Hub | CNN YOLO11n | 224 × 224 | W8A8 | no disponible en la información | según Ultralytics | Qualcomm AI Hub |
| YOLO11n-cls FP32 (checkpoint original) | CNN YOLO11n | 224 × 224 | FP32 | 62,6 % | AGPL-3.0 | Ultralytics |

La comparación se limita a las variantes derivadas del mismo checkpoint, ya que la información proporcionada no incluye datos de otros clasificadores ligeros (MobileNet, EfficientNet, etc.) que permitan una comparativa cruzada con cifras verificables.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos distribuidos o en servicios en red exige cumplir las obligaciones de la AGPL; Ultralytics ofrece licencias comerciales alternativas.
- Ámbito restringido a las 1.000 clases de ImageNet; no reconoce categorías fuera de ese vocabulario.
- Resolución de entrada fija de 224 × 224: objetos pequeños o muy recortados pueden clasificarse mal.
- Precisión moderada: en torno al 64 % Top-1 en la evaluación publicada, insuficiente para tareas de alta criticidad sin verificación adicional.
- Riesgo de sesgo heredado del dataset ImageNet y del checkpoint original; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación en sentido estricto no aplica, pero sí de falsos positivos con alta confianza en clases visualmente próximas.
- Validación comunitaria mínima (3 descargas, 0 likes): no hay evidencia de uso en producción por terceros.
- Los tiempos publicados corresponden a una placa concreta (QCS8550) y a una versión específica de QAIRT (2.47.0); no son extrapolables sin medición propia.
- El contexto QNN nativo solo funciona en hardware Qualcomm compatible y con el runtime adecuado instalado.
- No se documentan requisitos de memoria ni tamaño exacto de los artefactos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolo11n-cls-int8
- Checkpoint original YOLO11n-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo11n-cls.pt
- Licencia AGPL-3.0 del repositorio: https://huggingface.co/anan19990108/yolo11n-cls-int8/blob/main/LICENSE
- Ejemplo de reconstrucción: https://huggingface.co/anan19990108/yolo11n-cls-int8/blob/main/examples/rebuild/README.md
- Detalles de evaluación: https://huggingface.co/anan19990108/yolo11n-cls-int8/blob/main/evaluation/results.json
- Licencias de Ultralytics: https://www.ultralytics.com/license
