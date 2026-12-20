# anan19990108/yolo11n-cls-int8

## Resumen

`yolo11n-cls-int8` es un clasificador de imagenes YOLO11n cuantizado a INT8, derivado del checkpoint de clasificacion de Ultralytics (`yolo11n-cls.pt`). Lo publica el usuario `anan19990108` en Hugging Face y su proposito es ofrecer una version ligera y acelerada del clasificador para despliegue en dispositivos con aceleradores Qualcomm (HTP), ademas de formatos portables ONNX y TFLite.

El modelo predice las 1.000 clases de ImageNet a partir de un recorte RGB de 224 x 224. Se distribuye en tres artefactos: un grafo ONNX de 2,92 MiB con entradas de byte sin signo, un modelo TFLite INT8 con signo de 2,88 MiB y un contexto compilado de 2,89 MiB para Qualcomm Linux (QCS8550, AArch64, QAIRT 2.47.0).

Su relevancia radica en que demuestra un flujo completo de cuantizacion W8A8 con inferencia sobre HTP de Qualcomm, con latencias por debajo del milisegundo en el delegado QNN de TFLite y con metricas medidas frente a un baseline reconstruido del flujo por defecto de Qualcomm AI Hub. El repositorio esta vacio en cuanto a peso de ficheros (0,0 GB reportados) porque los artefactos se alojan en un repositorio hermano (`yolo11n-cls-int8-onnx-tflite-qnn`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (variante de clasificacion, red convolucional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224 x 224 RGB) |
| Tipos de cuantizacion | INT8 (W8A8); se menciona tambien un export FP32 de referencia |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite (LiteRT), contexto nativo QNN (`context.bin`) |

## Arquitectura y entrenamiento

Se trata de la variante de clasificacion de YOLO11n de Ultralytics, una red convolucional de la familia YOLO adaptada a clasificacion de imagen en lugar de deteccion. La entrada es un recorte RGB de 224 x 224 y la salida es un vector de 1.000 clases de ImageNet. El autor no documenta la arquitectura interna en detalle ni el numero de parametros; la informacion disponible se limita al checkpoint de origen (`yolo11n-cls.pt`, release v8.4.0 de Ultralytics) y a los artefactos exportados.

El proceso de cuantizacion es W8A8 (pesos y activaciones en INT8) con 400 imagenes de calibracion, segun se indica en la seccion de evaluacion. El ONNX usa entradas de byte sin signo y el TFLite usa enteros con signo. El contexto nativo QNN esta compilado para `linux-aarch64-htp` y requiere QAIRT 2.47.0. No se reporta entrenamiento adicional, RLHF, DPO ni fine-tuning sobre el checkpoint original; las modificaciones se limitan al pipeline de exportacion y cuantizacion.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 x 224.
- Inferencia en tres runtimes: ONNX Runtime (con EP de QNN), LiteRT/TFLite (con delegado QNN) y QNN nativo sobre HTP.
- Salida de probabilidades con codificacion documentada en `config.json` (orden de clases, reglas de redimensionado y recorte, layouts de tensores).
- Ejecucion en CPU mediante el ejemplo ONNX y en acelerador HTP de Qualcomm en Linux AArch64.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision multimodal ni soporte multilingue: es exclusivamente un clasificador de imagen.

## Casos de uso

- Clasificacion en el borde en dispositivos Qualcomm: el contexto QNN nativo permite ejecutar la inferencia sobre el HTP de un QCS8550 con latencia p95 de 2,012 ms (JPEG a Top-5), adecuado para pipelines de camara en tiempo real.
- Filtrado previo en sistemas de vision: usar el clasificador como etapa rapida para etiquetar recortes antes de un modelo mayor, aprovechando el bajo coste de inferencia (0,7 ms p95 con delegado QNN de TFLite).
- Aplicaciones moviles con LiteRT: el modelo TFLite INT8 de 2,88 MiB cabe en aplicaciones Android/embebidas y se integra con el delegado QNN para aceleracion.
- Prototipado con ONNX Runtime: el grafo ONNX de 2,92 MiB permite validar el pipeline en CPU antes de portar a HTP, con el mismo preprocesado documentado en `config.json`.
- Clasificacion de imagenes en entornos con recursos muy limitados: el tamano inferior a 3 MiB por artefacto facilita el despliegue en dispositivos con almacenamiento y memoria restringidos.
- Evaluacion de pipelines de cuantizacion: el repositorio incluye programas de reconstruccion y datos de calibracion, util para reproducir el flujo W8A8 y comparar con el baseline de Qualcomm AI Hub.

## Benchmarks y rendimiento

Evaluacion sobre 500 imagenes de Imagenette reservadas (10 clases, manteniendo la salida completa de 1.000 clases):

| Runtime | Top-1 | Top-5 | JPEG a Top-5 p95 | Baseline Qualcomm p95 |
|---|---:|---:|---:|---:|
| TFLite QNN delegate | 64,2% | 89,2% | 0,706 ms | 0,789 ms |
| ONNX QNN EP | 64,0% | 87,6% | 0,744 ms | 0,914 ms |
| QNN native | 64,0% | 87,6% | 2,012 ms | 2,327 ms |
| Export FP32 (referencia) | 62,6% | 87,6% | no disponible | no disponible |

El baseline es una reconstruccion del flujo W8A8 por defecto de Qualcomm AI Hub desde los mismos pesos y 400 imagenes de entrenamiento. Ambas ramas usaron la misma placa Linux, el mismo orden de imagenes y la misma afinidad de CPU. El grafo neuronal se ejecuto en HTP; la decodificacion JPEG, el recorte y el ranking se ejecutaron en el host. Los tiempos excluyen lectura de ficheros e inicializacion del modelo.

## Requisitos de hardware

- Huella de almacenamiento: 2,92 MiB (ONNX), 2,88 MiB (TFLite) y 2,89 MiB (contexto QNN).
- VRAM/RAM estimada para inferencia: no disponible de forma explicita; por el tamano de los artefactos es del orden de pocos MiB, apta para dispositivos embebidos.
- GPU recomendadas: no aplica para GPU de escritorio; el modelo esta orientado a aceleradores Qualcomm HTP (QCS8550) y a CPU mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: no se documenta; el ejemplo publico usa CPU (ONNX) y el contexto nativo requiere un dispositivo Linux AArch64 compatible con QNN.
- Opciones de despliegue: ONNX Runtime (CPU o EP de QNN), LiteRT/TFLite con delegado QNN, y QNN nativo (`qnn-net-run` con runtime QAIRT 2.47.0).
- Latencia: p95 de 0,706 ms (TFLite QNN), 0,744 ms (ONNX QNN EP) y 2,012 ms (QNN nativo) en el entorno medido; throughput no reportado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| yolo11n-cls-int8 (este) | no disponible | 224 x 224 RGB | ONNX, TFLite, QNN | AGPL-3.0 | Cuantizado INT8 W8A8; 64,2% Top-1 en Imagenette |
| yolo11n-cls (Ultralytics, FP32) | no disponible | 224 x 224 RGB | PyTorch `.pt` | AGPL-3.0 | Checkpoint de origen; export FP32 logra 62,6% Top-1 en la misma evaluacion |
| Flujo W8A8 por defecto de Qualcomm AI Hub | no disponible | 224 x 224 RGB | QNN | no disponible | Baseline reconstruido; p95 de 0,789 ms en TFLite QNN |

No se dispone de datos publicados de otros clasificadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft en caso de distribucion o servicio en red; revisar la licencia de Ultralytics antes de uso comercial.
- Rendimiento limitado a 64,2% Top-1 en Imagenette (10 clases de las 1.000); no hay evaluacion completa sobre ImageNet-1k.
- La evaluacion se realizo sobre un subconjunto de 10 clases, por lo que las metricas pueden no representar el rendimiento en el espacio completo de 1.000 clases.
- El contexto QNN nativo esta compilado para una plataforma concreta (QCS8550, Linux AArch64, QAIRT 2.47.0); no es portable a otras plataformas sin recompilacion.
- El repositorio principal reporta 0,0 GB y los artefactos residen en un repositorio hermano; hay que descargar el paquete completo para ejecutar los ejemplos.
- No se documentan sesgos, riesgos de alucinacion (no aplica a un clasificador) ni limitaciones de idioma; al ser un modelo de vision, no procesa texto.
- El preprocesado (redimensionado, recorte, layout de tensores y codificacion de probabilidades) debe seguirse segun `config.json` para obtener resultados comparables.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolo11n-cls-int8
- Repositorio de artefactos: https://huggingface.co/anan19990108/yolo11n-cls-int8-onnx-tflite-qnn
- Checkpoint de origen: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo11n-cls.pt
- Licencia de Ultralytics: https://www.ultralytics.com/license
