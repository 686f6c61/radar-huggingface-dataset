# michele-xilo/blazepose-rs

## Resumen

`michele-xilo/blazepose-rs` es un repositorio de conversiones a ONNX de los modelos BlazePose de Google MediaPipe, tanto para estimacion de pose corporal como para seguimiento de manos. No es un modelo de lenguaje ni una red neuronal entrenada por el autor: se trata de un empaquetado de pesos ya existentes en MediaPipe, redistribuidos en formato ONNX para su uso en entornos fuera del ecosistema TensorFlow Lite de Google. El repositorio incluye ocho ficheros: detector de persona, tres variantes del estimador de landmarks corporales (lite, full, heavy), detector de palma, dos variantes de landmarks de mano (lite, full) y un modelo de re-crop de mano.

La relevancia de este paquete es practica: permite ejecutar el pipeline completo de BlazePose (deteccion, estimacion y refinamiento) en runtimes ONNX como ONNX Runtime, sin depender de MediaPipe ni de TFLite. El tamano total del repositorio es de aproximadamente 0,1 GB, lo que indica modelos ligeros orientados a inferencia en tiempo real. La licencia declarada es Apache 2.0, heredada de los modelos originales de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales especificas de MediaPipe BlazePose (detector, estimador de landmarks, re-crop); arquitectura exacta no disponible en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (ficheros ONNX; el autor no detalla precisiones) |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (8 ficheros `.onnx`) |

## Arquitectura y entrenamiento

El repositorio agrupa los componentes del pipeline BlazePose de MediaPipe: un detector de persona (`blazepose_detector.onnx`), tres estimadores de landmarks corporales con distintos compromisos de precision y coste computacional (`lite`, `full`, `heavy`), un detector de palma (`palm_detection.onnx`), dos estimadores de landmarks de mano (`hand_landmark_lite.onnx`, `hand_landmark_full.onnx`) y un modelo de re-crop (`hand_recrop.onnx`) que refina la region de interes de la mano antes de la estimacion final.

No se dispone de informacion sobre el entrenamiento, el numero de tokens o muestras, la composicion del dataset ni el uso de tecnicas de ajuste como RLHF o DPO, ya que no aplica a este tipo de modelos y el autor no la documenta. La innovacion relevante es la conversion a ONNX de pesos originalmente distribuidos en TFLite por Google, lo que facilita su integracion en aplicaciones Rust, Python u otros lenguajes con soporte de ONNX Runtime.

## Capacidades

- Estimacion de pose corporal: deteccion de persona y prediccion de landmarks corporales en tres variantes de coste y precision.
- Seguimiento de manos: deteccion de palma, estimacion de landmarks de mano y re-crop para refinamiento.
- Inferencia en tiempo real: modelos ligeros (lite, full, heavy) pensados para ejecucion en CPU o GPU de consumo.
- Independencia de framework: ejecutable con ONNX Runtime en multiples plataformas.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes.
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Analisis de movimiento deportivo: el estimador de landmarks corporales `full` o `heavy` permite extraer articulaciones en video de entrenamiento para calcular angulos y posturas, con la variante `lite` como opcion para dispositivos con recursos limitados.
- Control por gestos en interfaces: el pipeline de mano (deteccion de palma, landmarks y re-crop) permite reconocer gestos en tiempo real para aplicaciones de escritorio o web sin depender de MediaPipe.
- Rehabilitacion y fisioterapia: el seguimiento de pose corporal en video permite monitorizar rangos de movimiento y comparar sesiones, usando ONNX Runtime para desplegar en hardware variado.
- Realidad aumentada ligera: los landmarks de mano y cuerpo sirven para superponer elementos virtuales sobre el usuario en aplicaciones moviles o de escritorio.
- Analisis ergonomico en entornos industriales: la variante `heavy` puede emplearse en estaciones de trabajo para estimar posturas y detectar riesgos ergonomicos en video.
- Integracion en aplicaciones Rust: el nombre del repositorio (`blazepose-rs`) sugiere uso con el crate `ort` de ONNX Runtime para Rust, permitiendo pipelines de vision sin dependencias de Python.
- Prototipado de investigacion en vision por computador: los ocho ficheros ONNX permiten reproducir el pipeline BlazePose en entornos de investigacion con control total sobre el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano total del repositorio es de aproximadamente 0,1 GB, lo que sugiere huella de memoria muy reducida.
- GPU recomendadas: no disponible; por el tamano de los modelos, cualquier GPU moderna (incluidas integradas) deberia ser suficiente.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (Python, Rust via `ort`, C++, etc.); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| `michele-xilo/blazepose-rs` | BlazePose (cuerpo y mano) | ONNX | Apache 2.0 | Hugging Face |
| MediaPipe BlazePose (Google) | BlazePose (cuerpo y mano) | TFLite | Apache 2.0 | GitHub MediaPipe |
| YOLO-Pose (Ultralytics) | Estimacion de pose | PyTorch / ONNX | AGPL-3.0 (Ultralytics) | GitHub / Hugging Face |
| OpenPose | Estimacion de pose multi-persona | Caffe / PyTorch | Licencia propia (uso no comercial) | GitHub |

La comparativa se limita a caracteristicas generales: el paquete de `michele-xilo/blazepose-rs` se distingue por ofrecer BlazePose en ONNX con licencia Apache 2.0, mientras que MediaPipe lo distribuye en TFLite y otras alternativas como YOLO-Pose u OpenPose tienen licencias mas restrictivas o arquitecturas distintas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; el autor remite a las model cards de Google para evaluaciones de equidad.
- Riesgo de alucinacion: no aplica (modelo de vision, no generativo).
- Limitaciones de contexto o idioma: no aplica; el rendimiento puede degradarse en condiciones de oclusion, iluminacion pobre o poses atipicas, segun el comportamiento habitual de BlazePose.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor recomienda leer las model cards de Google antes de desplegar.
- Caveat importante: el repositorio no documenta precisiones de los ficheros ONNX ni resultados de validacion; el uso en produccion deberia acompanarse de pruebas propias.
- El nombre del repositorio en la URL de Hugging Face (`blazepose-rs`) difiere del comando de descarga de la model card (`blazepose-onnx`), lo que puede causar confusion.

## Enlaces

- Hugging Face: https://huggingface.co/michele-xilo/blazepose-rs
- MediaPipe (GitHub): https://github.com/google-ai-edge/mediapipe
- Licencia Apache 2.0 de MediaPipe: https://github.com/google-ai-edge/mediapipe/blob/master/LICENSE
