# baker76/avatar-models

## Resumen

`baker76/avatar-models` es un repositorio de modelos ONNX que agrupa los componentes necesarios para construir un sistema de avatar parlante ("talking head") y siguen una aproximacion de inferencia sin Python, ejecutandose directamente sobre ONNX Runtime. El repositorio no contiene modelos entrenados por el autor: recopila y, en un caso, convierte artefactos de terceros bajo licencia Apache-2.0, incluyendo deteccion de caras y malla facial (MediaPipe Face Landmarker), estimacion de pose corporal completa (DWPose), reconocimiento de fonemas (wav2vec2-xlsr-53-espeak-cv-ft, cuantizado a 8 bits) y redes de animacion facial (LivePortrait, destiladas y exportadas para onnxruntime-web por Ampixa).

Su relevancia es practica: ofrece en un unico paquete de 0.6 GB todos los modelos necesarios para aplicaciones que combinan audio, gesto y animacion facial, con formatos ONNX listos para usar en navegador o en entornos sin dependencias de Python. La unica transformacion propia documentada es la conversion de los tres modelos TFLite de MediaPipe a ONNX opset 17 con tf2onnx 1.17, con una diferencia maxima de 2e-4 respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convergencia de modelos heterogeneos: red de malla facial (MediaPipe Face Landmarker), estimador de pose (DWPose, `dw-ll_ucoco_384.onnx`), wav2vec2 cuantizado para fonemas y redes de LivePortrait (extractor de movimiento, extractor de apariencia, warp, decoder y stitching) |
| Parametros totales | No disponible (no se publica el recuento por componente) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible (modelos de vision y reconocimiento de fonemas, no de texto) |
| Tipos de cuantizacion | El componente de fonemas esta en 8 bits (int8); MediaPipe Face Landmarker procede de un artefacto float16; el resto no especifica cuantizacion |
| Idiomas soportados | No disponibles para el paquete; el reconocimiento de fonemas hereda el multilingue de `facebook/wav2vec2-xlsr-53-espeak-cv-ft` (53 idiomas de XLSR, segun el modelo base de Meta) |
| Licencia | Apache-2.0 (cada carpeta conserva su propia licencia y se anaden `LICENSE` y `NOTICE`) |
| Formato de pesos | ONNX (MediaPipe convertido a opset 17; el resto exportado a ONNX); repo de 0.6 GB |

Desglose por carpeta del repositorio:

| Carpeta | Tamano | Modelo | Origen | Licencia |
|---|---|---|---|---|
| `mediapipe-face/` | 7 MB | Face Landmarker: detector de cara, malla de 478 puntos y 52 blendshapes | Google MediaPipe, convertido a ONNX por el autor | Apache-2.0 |
| `dwpose/` | 134 MB | DWPose whole-body pose (`dw-ll_ucoco_384.onnx`) | yzd-v/DWPose, sin cambios | Apache-2.0 |
| `phoneme-xlsr/` | 355 MB | wav2vec2-xlsr-53-espeak-cv-ft int8 | KraZho (export de Meta), sin cambios | Apache-2.0, (c) Meta Platforms |
| `liveportrait/` | 93 MB | Redes de LivePortrait destiladas para onnxruntime-web | Ampixa (talkinghead, desde Ditto), sin cambios | Apache-2.0 / LivePortrait MIT, (c) Kuaishou |

## Arquitectura y entrenamiento

El repositorio no entrena ni afina ningun modelo. Los componentes son:

- **MediaPipe Face Landmarker**: un conjunto de tres modelos TFLite (float16) empaquetados en el `.task` oficial de Google, reescritos a ONNX opset 17 con tf2onnx 1.17. Proporciona deteccion de cara, malla facial de 478 puntos y 52 blendshapes.
- **DWPose**: estimador de pose corporal completa, `dw-ll_ucoco_384.onnx`, tomado tal cual del repositorio de yzd-v con el mismo SHA-256.
- **Phoneme XLSR**: `wav2vec2-xlsr-53-espeak-cv-ft` de Meta, reconocimiento de fonemas, exportado a ONNX en 8 bits por KraZho (revision `65a4450`, mismo SHA-256); los ficheros ONNX se colocan junto a los de configuracion en lugar de en `onnx/`.
- **LivePortrait**: cinco redes (extractor de movimiento, extractor de apariencia, warp, decoder y stitching), destiladas y exportadas para onnxruntime-web por Ampixa a partir de Ditto (`antgroup/ditto-talkinghead`), tomadas de su carpeta `web/` (revision `4b65dd2`, mismo SHA-256); los ficheros se reubican en `liveportrait/`.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF/DPO, dado que el autor no entreno estos modelos y la model card no detalla esos aspectos de los componentes de terceros.

## Capacidades

- Deteccion de caras y extraccion de malla facial de 478 puntos con 52 blendshapes (MediaPipe Face Landmarker).
- Estimacion de pose corporal completa (cuerpo, manos y cara) a partir de imagen (DWPose).
- Reconocimiento de fonemas a partir de audio mediante wav2vec2 cuantizado a int8, con soporte multilingue heredado de XLSR.
- Animacion de retratos: extraccion de movimiento, transferencia de apariencia, warp y decodificacion para generar cabezas parlantes (LivePortrait).
- Inferencia sin Python: todos los modelos corren sobre ONNX Runtime, lo que facilita su uso en aplicaciones nativas y en entornos web (los modelos LivePortrait estan preparados para onnxruntime-web).
- Soporte de tool calling, agentes, razonamiento multi-paso o generacion de texto: no aplica (no es un modelo de lenguaje).

## Casos de uso

- **Generacion de avatares parlantes en navegador**: combinando los fonemas extraidos del audio (wav2vec2) con las redes LivePortrait preparadas para onnxruntime-web, se puede animar un retrato fotografico en tiempo real sin backend Python, lo que reduce la infraestructura a un servidor o incluso cliente con ONNX Runtime Web.
- **Edicion y reanimacion de retratos (foto que cobra vida)**: LivePortrait permite transferir expresiones y movimiento de un video fuente a una foto fija; util en edicion de video, publicidad y creacion de contenido, con las cinco redes (motion, appearance, warp, decoder, stitching) ya empaquetadas y verificadas por SHA-256.
- **Control de gestos y expresiones en aplicaciones de captura facial**: la malla de 478 puntos y los 52 blendshapes de MediaPipe permiten mapear expresiones faciales del usuario a un avatar 3D o a rigs de animacion, por ejemplo en filtros de realidad aumentada o en reuniones virtuales.
- **Analisis de lenguaje de senas o movimiento corporal**: DWPose extrae la pose completa del cuerpo y las manos, lo que habilita pipelines de seguimiento de gestos, deteccion de posturas o resenas automaticas de ergonomia y ejercicio fisico en video.
- **Subtitulacion fonetica y pronunciacion en aplicaciones de idiomas**: el modelo de fonemas proporciona unidades foneticas alineables con audio; encaja en herramientas de evaluacion de pronunciacion o en la sincronizacion labial de un avatar.
- **Pipeline de indumentaria virtual o motion capture de bajo coste**: DWPose y MediaPipe combinados ofrecen pose corporal y facial desde una sola camara, suficiente para probadores virtuales o prototipos de captura de movimiento en movil.
- **Distribucion offline de un paquete de avatar**: el repositorio agrupa en 0.6 GB todos los ficheros necesarios con un unico comando `hf download`, lo que simplifica el empaquetado de aplicaciones de escritorio con inferencia local y sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento documentada es la fidelidad de la conversion de MediaPipe TFLite a ONNX opset 17: diferencia maxima de 2e-4 en cualquier salida.

## Requisitos de hardware

- Tamanos y VRAM estimada (solo por tamano de ficheros, no se publican requisitos oficiales): MediaPipe Face Landmarker 7 MB (cabe en CPU o cualquier GPU), DWPose 134 MB (inferencia en GPU consumer sin problema), wav2vec2 int8 355 MB (apto para CPU y GPU), LivePortrait 93 MB (apto para consumo, y pensado para onnxruntime-web en navegador).
- GPU recomendadas: no se indica una lista oficial; por tamano y formato ONNX, cualquier GPU con soporte CUDA (por ejemplo, GTX 1650 o superior, RTX 3060/4090) y las iGPU modernas pueden ejecutar los componentes. Para inferencia de LivePortrait en tiempo real se recomiendan GPU dedicadas, aunque no hay cifras publicadas.
- Uso en navegador: los modelos LivePortrait estan exportados especificamente para onnxruntime-web, por lo que pueden ejecutarse en hardware cliente con WebGPU/WASM.
- Opciones de despliegue: ONNX Runtime (nativo), onnxruntime-web, y ejecucion directa sobre TFLite si se usa el `.task` original en lugar de la conversion. Frameworkes como vLLM, llama.cpp o Ollama no son aplicables (modelos no generativos de texto).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas del paquete como conjunto. Por componente, las alternativas mas directas son:

| Componente | Alternativa directa | Notas |
|---|---|---|
| MediaPipe Face Landmarker (ONNX) | `mediapipe-face` original en `.task` (TFLite) | Diferencia maxima documentada de 2e-4 frente al original; aqui se ofrece en ONNX opset 17 |
| Phoneme XLSR int8 | `facebook/wav2vec2-xlsr-53-espeak-cv-ft` en PyTorch | El paquete usa la exportacion int8 de KraZho (mismo SHA-256), sin cambios |
| DWPose | `yzd-v/DWPose` | Identico (mismo SHA-256) |
| LivePortrait | `ampixa/talkinghead` y `antgroup/ditto-talkinghead` | Identico, reubicado en `liveportrait/` |

## Limitaciones y advertencias

- **No es un modelo de lenguaje**: no soporta generacion de texto, razonamiento, tool calling ni agentes; quien busque eso debe descartar el repositorio.
- **Revisiones sin cuantificar**: el autor declara que el paquete no entrena nada; la calidad depende por completo de los modelos originales y de los exports de terceros.
- **Licencias encadenadas**: aunque todas las licencias son permisivas (Apache-2.0 y MIT para LivePortrait), cada carpeta conserva su `LICENSE` y existe un `NOTICE` de Ampixa con los cambios respecto a Ditto y LivePortrait; conviene revisarlo antes de redistribuir en produccion.
- **Sesgos y sesgo de los modelos base**: no se documentan; al tratarse de modelos de vision y audio de terceros, heredan los sesgos de sus datasets de origen (Face Landmarker, DWPose, XLSR y LivePortrait).
- **Riesgo de fallos en casos extremos**: sin datos publicados sobre precision por escenario; la conversion de MediaPipe a ONNX tiene una tolerancia documentada de 2e-4.
- **Idiomas**: no se especifican para el paquete; el modelo de fonemas se apoya en la cobertura multilingue del base XLSR-53, pero no hay una lista concreta validada en el README.
- **Adopcion nula**: 0 descargas y 0 likes en Hugging Face; no existe comunidad ni soporte documentado, por lo que cualquier uso en produccion requiere validacion propia.
- **Repositorio de terceros**: varias dependencias (KraZho, Ampixa, yzd-v) son fuentes externas; si se retiran, la trazabilidad de las versiones fijadas (revision `65a4450`, `4b65dd2`, SHA-256) queda en riesgo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/baker76/avatar-models
- Modelo base (Meta): https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
- Export quantizado int8 de fonemas: https://huggingface.co/KraZho/wav2vec2-xlsr-53-espeak-cv-ft-ONNX-int8
- MediaPipe Face Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker
- DWPose (repositorio): https://github.com/IDEA-Research/DWPose
- DWPose (pesos): https://huggingface.co/yzd-v/DWPose
- LivePortrait (repositorio): https://github.com/KwaiVGI/LivePortrait
- Ampixa talkinghead (export onnxruntime-web): https://huggingface.co/ampixa/talkinghead
- Ditto talking-head (antgroup): https://github.com/antgroup/ditto-talkinghead
