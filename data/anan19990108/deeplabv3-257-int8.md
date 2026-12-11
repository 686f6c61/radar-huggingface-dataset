# anan19990108/deeplabv3-257-int8

## Resumen

DeepLabv3 257 INT8 es una exportación cuantizada a INT8 del modelo TensorFlow DeepLabv3 default-v1 para segmentación semántica de 21 clases sobre PASCAL VOC. Lo publica el usuario anan19990108 en Hugging Face y su interés no reside en la arquitectura (un DeepLabv3 estándar con backbone MobileNetV2, ya conocido desde 2017), sino en el empaquetado: ofrece los mismos pesos en tres formatos listos para despliegue en el borde (ONNX, TFLite y un contexto nativo de Qualcomm QNN), con calibración reproducible y mediciones de latencia y calidad publicadas.

El modelo resuelve un problema muy concreto: llevar segmentación semántica de 21 clases a dispositivos con acelerador Qualcomm Hexagon (HTP v73, plataforma QCS8550) manteniendo una precisión casi idéntica a la del modelo FP32 original. Según la model card, la mIoU en la validación oficial de VOC2012 (1.449 imágenes) pasa de 64,294% en FP32 a 63,733% en INT8, una pérdida de menos de 0,6 puntos, y la latencia p95 baja entre un 2,1% y un 7,7% según el runtime comparado con una referencia reconstruida del flujo W8A8 de Qualcomm AI Hub.

Es relevante ahora porque los formatos INT8 para NPU siguen siendo un cuello de botella práctico en visión embebida: no basta con cuantizar, hay que demostrar que la calibración, el empaquetado y el runtime funcionan juntos. Este repositorio incluye los artefactos, los scripts de inferencia y los resultados con hashes, lo que lo convierte en una referencia útil para quien necesite replicar un pipeline similar, aunque con el alcance limitado de un modelo pequeño y de una única tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabv3 (TensorFlow, default-v1) con backbone MobileNetV2 y cabecera de segmentación semántica |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 257×257 RGB) |
| Tipos de cuantizacion | INT8 W8A8 en HTP, con sesgos y acumulación en INT32; exportaciones ONNX y TFLite cuantizadas |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; las etiquetas de clase están en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`), TFLite (`tflite/model.tflite`), contexto nativo QNN (`qnn/linux-aarch64-htp-v73-qairt2.47/context_qnn.bin`) y wrapper ORT opcional (`context.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es DeepLabv3, un encoder-decoder con convoluciones dilatadas (atrous) y pooling espacial piramidal (ASPP) para capturar contexto multi-escala. El backbone es MobileNetV2, lo que explica el reducido coste computacional y su idoneidad para dispositivos móviles. La entrada se deforma (warp) a 257×257 píxeles RGB y la salida es un mapa de clases con los IDs de las 21 categorías de PASCAL VOC, que el script de ejemplo convierte en un PNG con paleta al tamaño original.

No hay entrenamiento propio en este repositorio: los pesos provienen de TensorFlow DeepLabv3 `tfLite/default/1` publicado en Kaggle, cuyo modelo preentrenado declara Apache-2.0. Lo que sí aporta el autor es el proceso de cuantización: calibración con 128 imágenes de entrenamiento y selección con otras 64, sin usar las etiquetas de validación para el ajuste. La innovación técnica destacable es el empaquetado del contexto QNN nativo para HTP v73 (aarch64, QAIRT 2.47.0.260601114230), junto con un runner que permite ejecutar la inferencia vía ADB sobre el dispositivo y comparar tres rutas de ejecución (ONNX QNN EP, TFLite QNN delegate y QNN nativo) bajo idénticas condiciones de calibración.

## Capacidades

- Segmentación semántica densa de 21 clases sobre PASCAL VOC (fondo, aeroplano, bicicleta, pájaro, barco, botella, autobús, coche, gato, silla, vaca, mesa, perro, caballo, moto, persona, planta en maceta, oveja, sofá, tren y televisor).
- Inferencia sobre imagen RGB redimensionada a 257×257 y salida de máscara al tamaño original con paleta de colores.
- Ejecución en CPU mediante ONNX Runtime y TFLite, y en acelerador Qualcomm Hexagon (HTP v73) mediante QNN EP, delegado TFLite o contexto nativo.
- Pipeline de evaluación reproducible incluido: `evaluation/results.json` con precisión, calidad, tiempos y hashes de artefactos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Segmentación en dispositivos móviles con acelerador Qualcomm: desplegar el contexto nativo en una placa QCS8550 con Linux aarch64 permite obtener máscaras de 21 clases con latencias p95 en torno a 9,4 ms, adecuado para aplicaciones de cámara en tiempo real.
- Preprocesado para pipelines de visión en el borde: usar la máscara semántica como entrada de etapas posteriores (detección, seguimiento, recorte) en sistemas con presupuesto térmico y energético limitado, donde un modelo de 257×257 INT8 es más viable que uno de mayor resolución.
- Prototipado rápido en CPU: el script `examples/infer.py` con `--runtime onnx` o `--runtime tflite` permite validar la segmentación en un portátil sin acelerador, útil para desarrollo y depuración antes de pasar al dispositivo.
- Automoción y robótica de bajo coste: segmentación de escenas con clases relevantes (persona, coche, autobús, bicicleta, moto) para sistemas de asistencia o navegación simple donde no se requiere precisión de estado del arte.
- Investigación en cuantización: el repositorio sirve como caso de estudio reproducible de un flujo W8A8 con calibración fija (128 imágenes), comparación de tres runtimes y medición de la degradación de mIoU (64,294% a 63,733%), útil para quienes diseñen sus propios pipelines de cuantización.
- Aplicaciones de recorte y edición de imagen: generar máscaras de clase para separar sujetos (persona, animal, vehículo) del fondo en herramientas de edición ligera que corren en el dispositivo sin enviar imágenes a la nube.
- Evaluación comparativa de runtimes QNN: usar los scripts `run_device.sh` y las condiciones documentadas (4 ejecuciones por brazo en orden ABBABAAB, 10 warmups, CPU 7 fijada) para medir el rendimiento de un runtime propio frente a las cifras publicadas.

## Benchmarks y rendimiento

Resultados en la partición oficial de validación de PASCAL VOC2012 (1.449 imágenes), según la model card:

| Modelo/runtime | mIoU | Precisión por píxel |
|---|---:|---:|
| Fuente FP32 | 64,294% | 91,405% |
| INT8 TFLite HTP | 63,733% | 91,308% |
| INT8 ONNX / nativo HTP | 63,730% | 91,308% |

Latencia p95 (ms), de JPEG codificado en memoria a máscara de clases al tamaño original, excluyendo E/S de disco, carga de modelo y compilación:

| Runtime | Referencia p95 (ms) | Esta exportación p95 (ms) | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 9,686 | 9,481 | 2,11% |
| TFLite QNN delegate | 10,349 | 9,547 | 7,74% |
| QNN nativo | 9,671 | 9,422 | 2,57% |

La referencia es una reconstrucción propia del flujo W8A8 por defecto de Qualcomm AI Hub con el mismo checkpoint y las mismas 128 imágenes de calibración; no es un modelo oficial publicado por Qualcomm. No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos de segmentación) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño típico de DeepLabv3 con MobileNetV2 y la entrada de 257×257, el modelo INT8 es muy pequeño y cabe holgadamente en cualquier GPU de consumo, aunque no se publican cifras exactas.
- GPU recomendadas: no se especifican; el foco del repositorio es CPU y el acelerador Qualcomm Hexagon HTP v73 (QCS8550). Para ejecución en GPU convencional habría que usar el ONNX con un execution provider adecuado, sin datos de rendimiento publicados.
- Cabe en GPU de consumo: sí, previsiblemente, dado el reducido tamaño del modelo, pero no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), TFLite (CPU y delegado QNN), QNN nativo con `qnn-net-run` del SDK, y ejecución remota vía ADB con `examples/run_device.sh`. Requiere Python 3.12 y, para HTP, ORT 1.24.4, TFLite C 2.11.1, QAIRT 2.47.0.260601114230 y las librerías del runtime QNN del dispositivo (no incluidas).
- Latencia y throughput estimados: p95 de 9,4-9,5 ms en HTP v73 para las tres rutas, con las condiciones de medición documentadas; no se publica throughput en imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto/entrada | Precisión publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepLabv3 257 INT8 (este) | Segmentación semántica 21 clases | no disponible | Imagen 257×257 | mIoU 63,73% en VOC2012 val | Apache-2.0 | Hugging Face, ONNX/TFLite/QNN |
| DeepLabv3 FP32 original (TensorFlow) | Segmentación semántica 21 clases | no disponible | Imagen 257×257 | mIoU 64,29% en VOC2012 val | Apache-2.0 | Kaggle Models |
| Otras alternativas (DeepLabv3+ con MobileNetV2, segmentadores ligeros tipo BiSeNet) | Segmentación semántica | no disponible | Variable | no disponible en la información proporcionada | variable | variable |

No se dispone de datos de benchmarks de terceros en la información proporcionada para establecer una comparativa cuantitativa con otros segmentadores; la única comparación fiable es la del propio autor entre FP32 e INT8.

## Limitaciones y advertencias

- Modelo fijo de 21 clases de PASCAL VOC: no cubre categorías fuera de ese conjunto y no es extensible sin reentrenamiento.
- Resolución de entrada baja (257×257) y deformación de la imagen original, lo que degrada la segmentación de objetos pequeños o de relaciones de aspecto extremas.
- La pérdida de precisión por cuantización es pequeña pero real (unos 0,56 puntos de mIoU frente a FP32); en dominios distintos al de VOC puede ampliarse.
- El contexto QNN nativo está compilado específicamente para QCS8550/HTP v73, aarch64 QTI Linux y QAIRT 2.47.0.260601114230: no es un binario universal y no funcionará en otros aceleradores o versiones de SDK sin recompilación.
- El repositorio no incluye las cabeceras ni los binarios del fabricante (QNN, ORT, TFLite C); el usuario debe aportarlos y configurar `SERIAL` y `BOARD_RUNTIME` para la ejecución en dispositivo.
- No se ha auditado de forma independiente el solapamiento del conjunto de entrenamiento original con VOC2012; las cifras de validación deben tomarse con esa cautela.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio y la licencia del modelo fuente en Kaggle.
- Riesgo de alucinación no aplica (no genera texto); el riesgo principal es la clasificación errónea de píxeles en escenas ambiguas o con clases poco representadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB reportado, lo que sugiere que los artefactos pueden no estar completamente subidos o que la métrica no refleja el contenido real; conviene verificar la integridad de los ficheros antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/deeplabv3-257-int8
- Modelo fuente en Kaggle: https://www.kaggle.com/models/tensorflow/deeplabv3/tfLite/default/1
- Resultados de evaluación: `evaluation/results.json` (dentro del repositorio)
- Script de inferencia: `examples/infer.py` (dentro del repositorio)
- Script de ejecución en dispositivo: `examples/run_device.sh` (dentro del repositorio)
- Configuración del modelo: `config.json` (dentro del repositorio)
- Licencia y avisos: `LICENSE` y `NOTICE` (dentro del repositorio)
