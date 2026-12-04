# baker76/avatar-models

## Resumen

`baker76/avatar-models` es un repositorio de modelos ONNX empaquetados para su uso en Avatar Maker y otras aplicaciones de Baker76, pensado para ejecutarse sobre ONNX Runtime sin dependencias de Python. No es un modelo entrenado por el autor: es una coleccion de tres componentes de terceros redistribuidos en formato ONNX, cada uno con su licencia Apache-2.0 conservada en su carpeta correspondiente.

El repositorio agrupa tres piezas con funciones distintas: deteccion de rostro y malla facial de 478 puntos con 52 blendshapes (MediaPipe Face Landmarker de Google), estimacion de pose corporal completa (DWPose de IDEA-Research) y reconocimiento de fonemas a partir de audio (wav2vec2-xlsr-53-espeak-cv-ft de Meta, cuantizado a 8 bits). El conjunto ocupa aproximadamente 0,5 GB en total.

Su relevancia practica esta en que ofrece estos tres modelos ya convertidos y verificados por SHA-256 en formato ONNX, lo que simplifica su integracion en pipelines de animacion de avatares, captura de movimiento o sincronizacion labial sin necesidad de toolchains de TFLite o PyTorch. El unico componente realmente convertido por el autor es el de MediaPipe Face, reescrito de TFLite a ONNX con tf2onnx 1.17.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres modelos independientes: MediaPipe Face Landmarker (redes TFLite convertidas a ONNX, opset 17), DWPose (`dw-ll_ucoco_384.onnx`), wav2vec2-xlsr-53 (transformer convolucional/atencion, exportado a ONNX int8) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision y reconocimiento fonetico, no generativos de texto) |
| Tipos de cuantizacion | float16 (MediaPipe Face), sin cuantizar (DWPose), int8 de 8 bits (phoneme-xlsr) |
| Idiomas soportados | no disponible (el componente fonetico usa fonemas eSpeak, no texto en un idioma concreto) |
| Licencia | Apache-2.0 (cada carpeta conserva su propia licencia) |
| Formato de pesos | ONNX (opset 17 en el componente convertido por el autor) |

## Arquitectura y entrenamiento

El repositorio no entrena ni afina ningun modelo. El componente `mediapipe-face/` (7 MB) procede de la tarea oficial `face_landmarker.task` de Google en float16; el autor extrajo las tres redes TFLite internas y las reescribio como ONNX con tf2onnx 1.17, con una diferencia maxima de 2e-4 en cualquier salida respecto a TFLite. El componente `dwpose/` (134 MB) es el modelo `dw-ll_ucoco_384.onnx` de DWPose tal cual se publica en `yzd-v/DWPose`, con el mismo SHA-256. El componente `phoneme-xlsr/` (355 MB) es el export ONNX int8 de `facebook/wav2vec2-xlsr-53-espeak-cv-ft` de Meta, tomado de `KraZho/wav2vec2-xlsr-53-espeak-cv-ft-ONNX-int8` en la revision `65a4450`, tambien con SHA-256 identico; el unico cambio es que el archivo ONNX se situa junto a los ficheros de configuracion en lugar de dentro de `onnx/`.

No se dispone de informacion sobre los datos de entrenamiento originales de cada componente en la informacion proporcionada; wav2vec2-xlsr-53-espeak-cv-ft es un modelo de Meta para reconocimiento de fonemas basado en eSpeak, y DWPose es un estimador de pose de cuerpo completo de IDEA-Research. Cualquier detalle sobre regimen de entrenamiento, dataset o tecnicas de RLHF debe consultarse en las model cards originales de cada proyecto.

## Capacidades

- Deteccion de rostro y malla facial de 478 puntos con 52 blendshapes (componente MediaPipe Face).
- Estimacion de pose corporal completa (whole-body pose) con DWPose.
- Reconocimiento de fonemas a partir de audio con wav2vec2-xlsr-53-espeak-cv-ft en 8 bits.
- Ejecucion sobre ONNX Runtime sin Python, apto para integracion en aplicaciones nativas o moviles.
- Componentes verificables por SHA-256 frente a las fuentes originales.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling ni capacidades de agente.

## Casos de uso

- Animacion de avatares en tiempo real: la malla facial de 478 puntos y los 52 blendshapes de MediaPipe Face permiten mapear expresiones faciales a un rig de avatar sin depender de Python, ejecutando el ONNX sobre ONNX Runtime en la propia aplicacion.
- Captura de movimiento corporal: DWPose estima la pose de cuerpo completo y se puede usar para driving de avatares o para analisis biomecanico ligero en aplicaciones de escritorio.
- Sincronizacion labial: el componente de fonemas convierte audio en una secuencia de fonemas eSpeak que puede mapearse a visemas para lip-sync en produccion de video o en avatares hablantes.
- Aplicaciones moviles o de escritorio sin Python: al estar todo en ONNX, se puede integrar en apps nativas (C++, C#, Rust, Java) usando ONNX Runtime sin arrastrar un entorno Python.
- Pipelines de creacion de contenido: combinacion de los tres componentes para generar animaciones de avatar a partir de video y audio de entrada en una sola aplicacion.
- Prototipado rapido de efectos de realidad aumentada: el modelo facial de 7 MB es lo bastante pequeno para cargarse en memoria en dispositivos con recursos limitados y procesar frames en tiempo real.
- Verificacion de integridad en produccion: los SHA-256 publicados permiten validar que los binarios desplegados coinciden con las fuentes originales antes de ejecutarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la diferencia maxima de 2e-4 entre las salidas del componente MediaPipe Face convertido a ONNX y las del TFLite original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; por componente, MediaPipe Face ocupa 7 MB de pesos, DWPose 134 MB y phoneme-xlsr 355 MB, por lo que el conjunto cabe holgadamente en cualquier GPU consumer actual.
- GPU recomendadas: no disponible; al ejecutarse sobre ONNX Runtime, puede usar CPU, GPU via CUDA o DirectML, o aceleradores como CoreML o NNAPI segun la plataforma.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna; los tres componentes suman menos de 0,5 GB de pesos.
- Opciones de despliegue: ONNX Runtime (C++, C#, Java, Rust, Python, JavaScript), con soporte de ejecucion en CPU, CUDA, DirectML, CoreML y NNAPI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| baker76/avatar-models | Paquete ONNX (face mesh, pose, fonemas) | no disponible | no aplica | Apache-2.0 | Hugging Face |
| MediaPipe Face Landmarker (Google) | Malla facial | no disponible | no aplica | Apache-2.0 | Distribucion oficial Google |
| DWPose (IDEA-Research) | Pose corporal | no disponible | no aplica | Apache-2.0 | GitHub / Hugging Face |
| wav2vec2-xlsr-53-espeak-cv-ft (Meta) | Reconocimiento de fonemas | no disponible | no aplica | Apache-2.0 | Hugging Face |

La comparativa relevante es frente a los originales: este repositorio no aporta mejoras de precision, solo el empaquetado en ONNX y la verificacion por SHA-256. Para el componente facial, la version de Google en TFLite es la referencia; para pose y fonemas, los repositorios originales son equivalentes en pesos.

## Limitaciones y advertencias

- No es un modelo propio: el autor no entrena ni afina nada, solo redistribuye y en un caso convierte. Cualquier limitacion de los originales aplica integramente.
- El componente facial tiene una diferencia de hasta 2e-4 frente al TFLite de Google; puede ser irrelevante en la mayoria de casos, pero conviene validarlo si se requiere paridad exacta.
- El componente de fonemas esta cuantizado a 8 bits, lo que puede introducir una perdida de precision frente al modelo float original de Meta.
- No hay informacion sobre sesgos de los modelos subyacentes en la informacion proporcionada; los modelos de vision facial pueden tener sesgos de representacion segun demografia, y conviene evaluarlos en el dominio de uso.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la estimacion de pose y fonemas puede producir salidas incorrectas en condiciones de baja calidad de imagen o audio.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero cada carpeta conserva su propia licencia y atribucion; es necesario mantener los avisos de copyright de Google, IDEA-Research y Meta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de mantenimiento continuado.
- El campo de pipeline no esta disponible, por lo que no se puede asumir compatibilidad directa con `transformers` ni con `optimum`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/baker76/avatar-models
- MediaPipe Face Landmarker (Google): https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker
- DWPose (IDEA-Research): https://github.com/IDEA-Research/DWPose
- DWPose en Hugging Face: https://huggingface.co/yzd-v/DWPose
- wav2vec2-xlsr-53-espeak-cv-ft (Meta): https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
- Export ONNX int8 de referencia: https://huggingface.co/KraZho/wav2vec2-xlsr-53-espeak-cv-ft-ONNX-int8
