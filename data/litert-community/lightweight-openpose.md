# litert-community/lightweight-openpose

## Resumen

lightweight-OpenPose es una conversión a LiteRT (`.tflite`) del modelo público Lightweight OpenPose, una red de estimación de pose humana basada en MobileNet que predice mapas de calor de puntos clave. Lo publica la comunidad `litert-community` como un paquete listo para ejecutar en dispositivo (on-device), orientado a Android y con soporte completo de aceleración GPU mediante LiteRT `CompiledModel` (ML Drift). La conversión se ha realizado con `litert-torch` sin parches.

El modelo resuelve la estimación de pose 2D de una persona en imágenes de 256×256 píxeles y devuelve 18 puntos clave corporales (más un canal de fondo) sobre una rejilla de 32×32. La decisión de diseño clave es que el grafo contiene únicamente convoluciones y operaciones compatibles con GPU: la decodificación argmax de los puntos clave se delega al código de la aplicación. Así se evita el `GATHER_ND` que lastra a MoveNet en delegados GPU y se consigue residencia total en GPU (158/158 nodos en Pixel 8a).

Es relevante ahora porque permite inferencia de pose 100 % en dispositivo y 100 % en GPU con un peso de apenas 8,3 MB en FP16, sin fallback a CPU, lo que encaja en pipelines de visión por computador para móviles con requisitos estrictos de latencia y privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional basada en MobileNet para estimación de pose (mapas de calor) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 256×256×3) |
| Tipos de cuantizacion | FP16 y FP32 |
| Idiomas soportados | no disponible (tarea de visión, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`pose_256_fp16.tflite` ~8,3 MB; `pose_256.tflite` ~16,4 MB) |

## Arquitectura y entrenamiento

El modelo es una red de mapas de calor de tipo MobileNet, procedente de Lightweight OpenPose, una implementación ligera de OpenPose. Recibe una entrada NHWC de `[1, 256, 256, 3]` en RGB normalizada con `(px - 128) / 256` y produce una salida NHWC de `[1, 32, 32, 19]`: 18 canales de puntos clave corporales más un canal de fondo. El grafo emplea 41 `CONV_2D`, 14 `DEPTHWISE_CONV_2D`, 14 `TRANSPOSE` y activaciones `ELU` que se descomponen en `EXP`, `SUB`, `GREATER_EQUAL`, `SELECT` y `ADD`, todas compatibles con GPU. No hay `GATHER_ND` ni operaciones Flex o custom.

No se ha realizado entrenamiento nuevo: se trata de una conversión exacta de pesos del modelo público Lightweight OpenPose, convertida con `litert-torch` sin parches. El modelo original se entrenó para estimación de pose humana 2D sobre el conjunto COCO 2017 keypoints. No se ha publicado información sobre el número de tokens, composición del dataset ni si hubo RLHF o DPO (no aplica en un modelo de visión supervisado). La innovación técnica destacable es mantener el grafo puro de convoluciones con la decodificación argmax en código de aplicación, lo que permite que el delegado GPU ejecute el 100 % de los nodos.

## Capacidades

- Estimación de pose humana 2D con 18 puntos clave: nariz, cuello, hombros, codos, muñecas, caderas, rodillas, tobillos, ojos y orejas.
- Salida en forma de mapas de calor sobre rejilla 32×32; la decodificación de coordenadas (argmax por canal) se realiza en la aplicación.
- Inferencia completamente en GPU con LiteRT `CompiledModel` (ML Drift), sin fallback a CPU.
- Aceleración en NPU Snapdragon (Hexagon) con mejoras medidas frente a GPU.
- Soporte para Android (Kotlin) y verificación en escritorio con Python (`ai_edge_litert`).
- No dispone de tool calling, razonamiento multi-paso, generación de texto ni capacidades multilingües: es un modelo exclusivamente visual de detección de puntos clave.

## Casos de uso

- Aplicaciones de fitness y entrenamiento guiado: el modelo procesa fotogramas de 256×256 en GPU y permite superponer un esqueleto sobre la cámara en tiempo real en Android, adecuado por su residencia total en GPU y bajo peso.
- Análisis de ergonomía y postura laboral: se integra en apps móviles que capturan imágenes y extraen coordenadas anónimas de 18 puntos clave para evaluar posturas sin enviar datos a la nube.
- Control gestual y corporal en interfaces: el modelo permite detectar la posición de brazos y cuerpo para interacciones sin contacto en aplicaciones Android.
- Vídeo deportivo en el dispositivo: con latencias de ~1,3–3,7 ms por inferencia en Pixel 8a o Snapdragon, es viable procesar secuencias para extraer trayectorias de articulaciones.
- Telemedicina y rehabilitación remota: la salida de puntos clave anónimos sirve para monitorizar ejercicios de pacientes sin identificar a la persona.
- Integración en pipelines de CI/CD de visión: el script Python de verificación permite validar el modelo en escritorio antes de desplegarlo en Android, comprobando entradas y salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Se ofrecen medidas de rendimiento en dispositivo:

| Escenario | Backend | Nodos en GPU | Resultado |
|---|---|---|---|
| `pose_256.tflite` (Pixel 8a, benchmark_model) | GPU (OpenCL) | 103 / 103 | ejecuta |
| `pose_256_fp16.tflite` (Pixel 8a, benchmark_model) | GPU (OpenCL) | 158 / 158 | ejecuta |
| `pose_256.tflite` (Pixel 8a, benchmark_model) | CPU (XNNPACK, 4 hilos) | — | ejecuta |
| `pose_256_fp16.tflite` (Pixel 8a, benchmark_model) | CPU (XNNPACK, 4 hilos) | — | XNNPACK rechaza el grafo |
| `pose_256.tflite` NPU Hexagon | NPU | — | 1,34 ms (2,70× faster que GPU), carga 106 ms |
| `pose_256_fp16.tflite` NPU Hexagon | NPU | — | 1,36 ms (2,69× faster que GPU), carga 105 ms |

La comparativa GPU de referencia: `pose_256.tflite` tarda 3,62 ms y `pose_256_fp16.tflite` 3,66 ms, con tiempos de carga de 508 ms y 525 ms respectivamente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el peso FP16 es de ~8,3 MB y el FP32 de ~16,4 MB, con entrada de 256×256×3 y salida de 32×32×19.
- GPU recomendadas: cualquier GPU compatible con OpenCL en Android; verificado en Pixel 8a (Tensor G3, Android 16). También se menciona NPU Snapdragon Hexagon con rendimiento superior (~1,3 ms).
- Cabe en GPU de móviles consumer; no está pensado para GPU de escritorio de gran formato, pero puede ejecutarse en escritorio con Python para verificación.
- Opciones de despliegue: LiteRT `CompiledModel` (Android, acelerador GPU), TFLite `benchmark_model` con `TfLiteGpuDelegateV2` (OpenCL), intérprete Python `ai_edge_litert.interpreter`, y NPU Hexagon en Snapdragon. No se menciona vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput estimados: inferencia en GPU ~3,6 ms y en NPU ~1,3 ms por fotograma en el hardware medido; carga del modelo ~105–525 ms según backend.
- XNNPACK en CPU rechaza los grafos FP16 (`failed to delegate DEPTHWISE_CONV_2D`), por lo que no hay cifra de CPU representativa para FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lightweight-OpenPose (LiteRT) | no disponible | 256×256×3 | ~3,6 ms GPU, ~1,3 ms NPU (Pixel 8a/Snapdragon) | Apache 2.0 | Hugging Face, on-device Android |
| MoveNet (TFLite oficial) | no disponible | no disponible | Solo desvía parcialmente a GPU por `GATHER_ND` | no disponible | TensorFlow Hub / TFLite |
| Lightweight OpenPose (original PyTorch) | no disponible | 256×256×3 | no disponible en esta información | no disponible | GitHub Daniil-Osokin |
| Posición de comparación adicional | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia principal frente a MoveNet es que este modelo mantiene el grafo limpio de convoluciones y decodifica en la aplicación, lo que permite la ejecución completa en GPU.

## Limitaciones y advertencias

- Sesgos conocidos: al derivarse de un modelo entrenado sobre COCO 2017 keypoints (fotos web de personas), puede heredar sesgos de representación del dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la salida de mapas de calor puede producir puntos clave poco fiables en poses atípicas, oclusiones o imágenes de baja calidad.
- Limitaciones de contexto o idioma: entrada fija de 256×256; no procesa texto ni soporta idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia original del modelo base.
- Privacidad/PII: el modelo procesa imágenes de personas y aunque solo devuelve coordenadas anónimas, la aplicación debe aplicar su propia gestión de contenido y datos personales.
- Caveat de producción: en CPU, XNNPACK rechaza el grafo FP16; para FP16 es necesario GPU o NPU. El rendimiento depende del dispositivo y del backend.
- La decodificación argmax no está incluida en el grafo; el desarrollador debe implementarla y conectar los puntos clave.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/lightweight-openpose
- Repositorio original Lightweight OpenPose: https://github.com/Daniil-Osokin/lightweight-human-pose-estimation.pytorch
- LiteRT (documentación): https://ai.google.dev/edge/litert
- `litert-torch`: https://github.com/google-ai-edge/ai-edge-torch
- Ejemplo Android en LiteRT samples: https://github.com/google-ai-edge/litert-samples
- Herramienta `benchmark_model`: https://ai.google.dev/edge/litert/models/measurement
