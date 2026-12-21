# Natehuby76/starpilot-render-detector

## Resumen

StarPilot render-detector es un detector de objetos ligero basado en la arquitectura RTMDet-tiny, publicado por el usuario Natehuby76 en Hugging Face. Su proposito es alimentar la vista 3D de conduccion de StarPilot (un proyecto de asistente de conduccion open source) identificando personas, vehiculos, luces de trafico y senales. El modelo es exclusivamente de visualizacion: no interactua con los controles del vehiculo.

El repositorio incluye tres variantes: un modelo fp16 en formato ONNX (`light1215ft.onnx`) con 6 clases, y dos variantes cuantizadas en int8 con 12 clases (`qat1215_qdq.onnx` y `light1215q_qdq.onnx`). La variante fp16 tambien se distribuye troceada en cinco ficheros pickle compilados con tinygrad para la GPU del Snapdragon 845. El modelo int8 `light1215q_qdq` esta disenado para el DSP de Qualcomm con entrada NV12 empaquetada.

El modelo es relevante por su enfoque de despliegue en hardware embebido de automocion, con cuantizacion consciente de cuantizacion (QAT) y compilacion para aceleradores especificos. Sin embargo, presenta limitaciones importantes: no se ha ejecutado en un coche real, la ruta SNPE no esta validada y el rendimiento medido es bajo (mAP de 0,27-0,44 segun variante).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMDet-tiny (detector de objetos) |
| Parametros totales | no disponible (red de clase 1,8 MB en la variante int8 pequena) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp16, int8 (QDQ, pesos int8 por canal, activaciones uint8 por tensor) |
| Idiomas soportados | no aplica (modelo de deteccion de objetos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 13), pickle compilado con tinygrad (rev 9d0446a4) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura RTMDet-tiny, un detector de objetos de una etapa. La variante fp16 se entreno con etiquetado por profesor (teacher-labelled) sobre fotogramas de conduccion, se destilo a un estudiante y se ajusto finamente en diciembre de 2026. La entrada es un fotograma RGB de 384x640 (tensor `images`) y la salida es un tensor empaquetado de forma 1x5040x16.

Las variantes int8 se obtuvieron mediante entrenamiento con cuantizacion consciente (QAT). La variante `qat1215_qdq` parte de `light1214` con pesos int8, activaciones uint8 y rangos aprendidos, exportada como ONNX QDQ. La variante `light1215q_qdq` es un estudiante pequeno de `light1215ft` reentrenado con activacion ReLU en lugar de SiLU, con entrada NV12 empaquetada uint8 de forma (1,6,192,320) y normalizacion plegada en la primera convolucion. El grafo ONNX usa unicamente operaciones QuantizeLinear, DequantizeLinear, Conv, Relu, Add, Concat y Resize, sin Cast.

## Capacidades

- Deteccion de objetos en fotogramas de conduccion: vehiculos, personas, ciclistas, luces de trafico, senales de stop e hidrantes (6 clases en la variante fp16); 12 clases en las variantes int8.
- Salida de detecciones en formato de cajas (distancias left/top/right/bottom en unidades de stride) y logits de clase por nivel de stride (8, 16 y 32).
- Inferencia en hardware embebido: GPU Snapdragon 845 via tinygrad y DSP Qualcomm via formatos QDQ (esta ultima ruta no validada).
- No soporta tool calling, agentes, razonamiento multilingue ni generacion de texto: es un modelo puramente de vision por computador.
- Capacidad de visualizacion en la vista 3D de StarPilot; no controla el vehiculo.

## Casos de uso

- Visualizacion de entorno en asistente de conduccion: el modelo detecta vehiculos, peatones y senales en fotogramas de camara para dibujarlos en una vista 3D informativa dentro de StarPilot, aprovechando su bajo coste computacional (red de 1,8 MB en la variante int8 pequena).
- Prototipado de deteccion en dispositivos moviles: la variante `light1215q_qdq` con entrada NV12 y salidas QDQ permite integrar deteccion en pipelines de camara Android sin normalizacion adicional, al plegarse esta en la primera convolucion.
- Investigacion sobre cuantizacion QAT en deteccion de objetos: el repositorio documenta comparativas de mAP entre fp32, SiLU float, ReLU float e int8, util para estudiar el impacto de la cuantizacion en detectores ligeros.
- Benchmarking de compiladores para aceleradores: los ficheros pickle compilados con tinygrad para Snapdragon 845 sirven como caso de prueba de compilacion de redes a GPU movil con receta fija.
- Deteccion de senales de trafico en aplicaciones de navegacion: las clases traffic_light y stop_sign permiten alertas visuales en aplicaciones de asistencia basica, siempre con caracter informativo.
- Educacion y demostracion de despliegue ONNX en edge: el modelo ilustra un flujo completo de entrenamiento, destilacion, QAT y exportacion ONNX con operaciones cuantizadas estandar.

## Benchmarks y rendimiento

| Variante | Conjunto propio (mAP 12 clases) | comma5k (mAP 12 clases) |
|---|---|---|
| fp32 (referencia qat1215) | 0,438 / 0,309 (dos conjuntos) | — |
| qat1215_qdq int8 | 0,423 / 0,304 (dos conjuntos) | — |
| SiLU float (light1215q) | 0,271 | 0,139 |
| ReLU float (light1215q) | 0,260 | 0,138 |
| light1215q_qdq int8 | 0,271 | 0,142 |

Notas: la recalibracion con MinMax simple degrada `qat1215_qdq` a 0,346 de mAP, por lo que deben mantenerse los rangos aprendidos. La tabla por clase y F1 frente a float esta en `int8/light1215q_RESULTS.md`.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es muy pequeno (red de clase 1,8 MB en int8, repositorio de 0,1 GB), por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el despliegue objetivo es la GPU del Snapdragon 845 (tinygrad, fp16) y el DSP de Qualcomm (SNPE, no validado).
- Cabe en GPU consumer: si, dado el tamano reducido del modelo.
- Opciones de despliegue: ONNX Runtime (con optimizacion de grafo desactivada en x86 para la variante QDQ), tinygrad con revision fijada 9d0446a4 para los pickles, SNPE (ruta no validada).
- Latencia y throughput: no disponibles.
- Advertencia de despliegue: la ruta fusionada QLinearConv de onnxruntime en x86 satura y produce errores grandes; la precision reportada se midio con la optimizacion de grafo desactivada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Licencia | Despliegue edge | Rendimiento |
|---|---|---|---|---|---|
| StarPilot render-detector | RTMDet-tiny | 6 / 12 | Apache 2.0 | Snapdragon 845 (tinygrad), DSP (no validado) | mAP 0,27-0,44 |
| RTMDet-tiny original (MMDetection) | RTMDet-tiny | 80 (COCO) | Apache 2.0 | ONNX, TensorRT | no disponible en esta ficha |
| YOLOv8n | YOLO | 80 (COCO) | AGPL-3.0 | ONNX, TensorRT, NCNN | no disponible en esta ficha |
| YOLO11n | YOLO | 80 (COCO) | AGPL-3.0 | ONNX, TensorRT, NCNN | no disponible en esta ficha |

La comparativa se limita a arquitecturas y licencias conocidas; no se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no se ha ejecutado en un coche real; la ruta SNPE para el DSP de Qualcomm no esta validada y requiere herramientas Qualcomm no disponibles para el autor.
- Rendimiento bajo: mAP de 0,271 en el conjunto propio y 0,142 en comma5k para la variante int8 pequena; insuficiente para aplicaciones criticas de seguridad.
- La variante QDQ en x86 con onnxruntime presenta saturacion en la ruta QLinearConv fusionada; requiere desactivar optimizaciones de grafo.
- Los pickles de tinygrad solo cargan con la revision fijada 9d0446a4 y la receta de compilacion exacta; no son portables.
- La variante `light1215q_qdq` espera entrada NV12 sin normalizar; aplicar normalizacion externa produce resultados incorrectos.
- El modelo es solo de visualizacion; no debe usarse para control del vehiculo ni como sistema de seguridad.
- Sesgos conocidos: no disponibles; el entrenamiento se realizo sobre fotogramas de conduccion propios y comma5k, lo que puede limitar la generalizacion a otras condiciones de iluminacion, geografia o tipos de via.
- No hay informacion sobre el dataset de entrenamiento, su composicion ni su tamano.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el autor no ofrece garantias.

## Enlaces

- Hugging Face: https://huggingface.co/Natehuby76/starpilot-render-detector
- Repositorio StarPilot (referenciado en la model card): commit 86cf2ec6c y posteriores, ruta `starpilot/assets/render_objects`
- Resultados int8: `int8/light1215q_RESULTS.md` dentro del repositorio
- tinygrad (revision fijada 9d0446a4): https://github.com/tinygrad/tinygrad
