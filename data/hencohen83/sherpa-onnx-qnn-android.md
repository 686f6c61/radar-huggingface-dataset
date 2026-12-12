# hencohen83/sherpa-onnx-qnn-android

## Resumen

Este repositorio no contiene un modelo de IA en el sentido habitual, sino un artefacto de software: la biblioteca Android (AAR) de sherpa-onnx v2.0.1 compilada con soporte para el backend QNN de Qualcomm, es decir, con aceleracion por NPU en dispositivos Snapdragon. Lo publica el usuario hencohen83 junto con un parche propio (`sherpa-onnx-v2.0.1-qnn.patch`) desarrollado en el contexto del proyecto Transcriptor. El paquete incluye la libreria nativa de 64 bits `libsherpa-onnx-jni.so` para arm64-v8a y las librerias del release oficial para el resto de ABIs.

El problema que resuelve es la ausencia de soporte NPU en la distribucion oficial de sherpa-onnx para Android: el parche anade ejecucion en la NPU de modelos Whisper (turbo y large-v1 a v3), extraccion de embeddings de hablante, segmentacion pyannote y un encoder Whisper exportado a QNN que puede alimentar a un decoder externo de whisper.cpp. Tambien reduce el pico de memoria durante la carga mapeando los binarios de contexto en lugar de copiarlos.

Es relevante para desarrolladores que despliegan reconocimiento de voz, diarizacion o embeddings de hablante en moviles Android con hardware Qualcomm, porque permite aprovechar la HTP (Hexagon Tensor Processor) sin recompilar la cadena completa. El artefacto ocupa 0,1 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (artefacto de software: AAR de sherpa-onnx v2.0.1 con backend QNN) |
| Parametros totales | No disponible (no es un modelo de pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible (los modelos Whisper QNN se exportan aparte, p. ej. w8a16) |
| Idiomas soportados | No disponibles (depende del modelo ASR cargado en tiempo de ejecucion) |
| Licencia | Apache-2.0 (sherpa-onnx y parche); ONNX Runtime MIT |
| Formato de pesos | AAR con `libsherpa-onnx-jni.so` (arm64-v8a) y librerias v2.0.1 para otras ABIs; parche `.patch` |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, por lo que no hay dataset, tokens ni proceso de RLHF/DPO. El contenido tecnico es una compilacion nativa: `libsherpa-onnx-jni.so` construido desde la etiqueta v2.0.1 de sherpa-onnx mas el parche, enlazado contra las cabeceras de QAIRT 2.40.0.251030 y con el backend QNN habilitado. Se incluye tambien `libonnxruntime.so` tal y como lo distribuye sherpa-onnx.

Las innovaciones del parche son de integracion: configuracion `qnnConfig` expuesta en Kotlin y en la capa JNI para Whisper (issue upstream #4126), soporte de tipos de modelo Whisper turbo y large-v1 a v3 con sus task tokens, gestion de caches del decoder escritas in situ, `SpeakerEmbeddingExtractorConfig.qnnConfig` con binarios de contexto de longitud fija para cubrir cualquier duracion, segmentacion pyannote en CPU o NPU ventana a ventana, y una API C (`SherpaOnnxQnnWhisperEncoderCreate`, `Run`, `Cross`, `Destroy`) que ejecuta un `encoder.bin` exportado a QNN y entrega las K/V de cross-attention de cada capa del decoder para que whisper.cpp decodifique. Ademas, los binarios de contexto se mapean en memoria en lugar de leerse y copiarse, y los errores QNN se propagan como excepciones Java con log en logcat bajo la etiqueta `sherpa-onnx-qnn`.

## Capacidades

- Ejecucion de modelos Whisper (turbo y large-v1 a v3) sobre la NPU Qualcomm via backend QNN.
- Extraccion de embeddings de hablante en NPU con contexto de longitud fija.
- Diarizacion de hablantes apoyada en el extractor de embeddings anterior.
- Segmentacion pyannote ejecutable en CPU o NPU, procesando una ventana cada vez.
- Encoder Whisper en NPU desacoplado del decoder: exporta K/V de cross-attention para decodificar con whisper.cpp.
- Reduccion del pico de memoria en carga mediante mapeo de binarios de contexto (aprox. 2,5 veces el tamano del fichero en la version anterior).
- Gestion de errores QNN como excepciones Java y logging a logcat.
- No incluye capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: es una capa de inferencia para modelos ASR y de audio.

## Casos de uso

- Transcripcion de voz en tiempo real en apps Android: integrando el AAR y cargando un Whisper turbo exportado a QNN, la inferencia se descarga en la HTP y libera CPU y GPU del dispositivo.
- Notas de voz y dictado offline: el paquete permite ejecutar ASR sin conexion en moviles Snapdragon, util para apps de productividad con requisitos de privacidad.
- Diarizacion de reuniones en el dispositivo: combinando embeddings de hablante en NPU y segmentacion pyannote, se pueden etiquetar intervenciones sin enviar audio a la nube.
- Identificacion de locutor en llamadas o grabaciones: el extractor de embeddings con contexto de longitud fija permite comparar voces contra un registro local.
- Pipeline hibrido NPU/CPU con whisper.cpp: usando la API C del encoder QNN, se ejecuta la parte pesada en NPU y se decodifica con whisper.cpp, lo que facilita reutilizar infraestructura existente.
- Prototipado de ASR embebido en dispositivos de borde con Qualcomm: el parche y el AAR sirven como base reproducible para validar latencia y consumo en hardware real antes de industrializar.
- Integracion en apps Kotlin Multiplatform: el proyecto Transcriptor, del que proviene el parche, demuestra el uso del AAR en una aplicacion KMP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivo Android con SoC Qualcomm Snapdragon y NPU HTP compatible con QAIRT 2.40.0.251030.
- En tiempo de ejecucion la app debe aportar `libQnnHtp.so`, `libQnnSystem.so` y el Stub y Skel del chip; sherpa-onnx los publica como `qnn-libs-2.40.0.251030`. El AAR no los incluye.
- ABI principal con QNN: arm64-v8a. El resto de ABIs usa las librerias oficiales v2.0.1 sin aceleracion NPU.
- VRAM: no aplica; el consumo relevante es memoria del dispositivo. El parche reduce el pico de carga a aproximadamente 2,5 veces el tamano del fichero de contexto.
- GPU de escritorio: no aplica, es un artefacto para Android.
- Opciones de despliegue: integracion del AAR en una app Android; no esta pensado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Alternativa | Tipo | Soporte NPU Qualcomm | Licencia | Observaciones |
|---|---|---|---|---|
| sherpa-onnx v2.0.1 oficial (Android) | AAR oficial | No | Apache-2.0 | Base upstream; sin Whisper ni embeddings de hablante en NPU |
| whisper.cpp | Runtime C/C++ | No nativo | MIT | Decodificacion en CPU/GPU; puede combinarse con el encoder QNN de este paquete |
| ONNX Runtime Mobile con EP QNN | Runtime generico | Si | MIT | Requiere exportar y orquestar los modelos por separado; no aporta la capa de alto nivel de sherpa-onnx |

## Limitaciones y advertencias

- No es un modelo: no caben evaluaciones de sesgo, alucinacion o calidad linguistica sobre este repositorio; dependen del modelo ASR o de audio que se cargue.
- Dependencia estricta de la version de QAIRT (2.40.0.251030) y del chip: incompatibilidades de Stub/Skel o de version pueden impedir la ejecucion en NPU.
- El AAR no incluye las librerias de runtime de Qualcomm; un despliegue incompleto falla en tiempo de ejecucion.
- La aceleracion NPU solo esta compilada para arm64-v8a; otras ABIs caen en las librerias oficiales sin QNN.
- El parche se aplica sobre la etiqueta v2.0.1; cambios upstream posteriores pueden romperlo.
- El repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria publica; conviene auditar el binario y el parche antes de usarlo en produccion.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de QAIRT y de los modelos Whisper cargados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hencohen83/sherpa-onnx-qnn-android
- sherpa-onnx (upstream): https://github.com/k2-fsa/sherpa-onnx
- Transcriptor (KMP): https://github.com/chencohensolutions/transcriptor-kmp
- Encoder Whisper large-v3 w8a16 para QNN sm8750: https://huggingface.co/hencohen83/ivrit-whisper-large-v3-w8a16-encoder-qnn-sm8750
