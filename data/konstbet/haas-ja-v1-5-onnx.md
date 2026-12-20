# konstbet/Haas-ja-v1.5-ONNX

## Resumen

Haas-ja-v1.5-ONNX es la distribucion en formato ONNX del modelo de reconocimiento automatico del habla (ASR) en japones Haas-ja-v1.5, desarrollado originalmente por third-intelligence y convertido a ONNX por el usuario konstbet. El objetivo de esta version es ejecutar inferencia de voz a texto en ONNX Runtime sobre Windows, Linux, macOS y Android sin depender de PyTorch ni de NVIDIA NeMo, lo que facilita el despliegue en dispositivos y entornos de produccion ligeros.

El repositorio incluye dos precisiones: una variante INT8 de 733 MB recomendada para CPU, con un CER estricto del 5,13 % y un RTFx de 76 en la CPU de un Apple M5 Max, y una variante FP16 de 1,29 GB con CER del 5,12 % y RTFx de 59. Ambas mantienen practicamente el mismo rendimiento que el modelo original (CER 5,11 %) con una reduccion notable de tamano y sin necesidad de GPU.

Es relevante porque demuestra que un modelo ASR japones de calidad puede ejecutarse en local con un runtime minimo (solo onnxruntime, numpy y soundfile), soportando modos offline y streaming con latencia de 0,8 s, ademas de inscripcion de hablante en dispositivo y vocabulario personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR base Haas-ja-v1.5; grafo ONNX con encoder offline y streaming, decoder y red de hablante) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | INT8 y FP16 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder_weights.bin, decoder_step.onnx, speaker.onnx) y copias precomprimidas .zst |
| Tamano del repo | 3,6 GB |
| Tamano por variante | INT8: 733 MB; FP16: 1,29 GB |
| Runtime | ONNX Runtime (sin PyTorch ni NeMo) |
| Plataformas | Windows, Linux, macOS, Android |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Haas-ja-v1.5 (tipo de encoder, numero de capas o datos de entrenamiento). Lo que si se especifica es la estructura del paquete ONNX: cada carpeta de precision contiene grafos de encoder offline y streaming que comparten el fichero `encoder_weights.bin`, un decoder (`decoder_step.onnx`), una red de hablante para inscripcion en dispositivo (`speaker.onnx`) y el tokenizer.

La conversion se realizo desde Haas-ja-v1.5 mediante la herramienta `ondevice.onnx.convert` del repositorio Haas-ASR. El modelo original emplea un pipeline de reconocimiento de voz en japones; no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla en japones en modo offline y en modo streaming (latencia de 0,8 s en streaming).
- Estilos de salida configurables (`--mode intended` para un estilo de transcripcion concreto).
- Modo focus y soporte de vocabulario personalizado.
- Inscripcion de hablante en dispositivo mediante la red `speaker.onnx`.
- Ejecucion en CPU sin GPU, con soporte de execution providers de ONNX Runtime.
- Compatibilidad multiplataforma: Windows, Linux, macOS y Android.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas en japones en local: el modelo puede procesar audio offline con la variante INT8 en CPU, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado en tiempo real: el modo streaming con latencia de 0,8 s permite generar subtitulos en directo para videos o retransmisiones en japones.
- Asistentes de voz en aplicaciones de escritorio: al ejecutarse sobre ONNX Runtime en Windows, Linux y macOS con solo tres dependencias, se integra facilmente en aplicaciones nativas sin empaquetar PyTorch.
- Aplicaciones moviles Android: la variante INT8 de 733 MB y la ausencia de dependencias pesadas permiten desplegar ASR en dispositivo en Android con ONNX Runtime.
- Verificacion de hablante en dispositivo: la red `speaker.onnx` permite inscribir y reconocer hablantes localmente, util en control de acceso o personalizacion de experiencias.
- Transcripcion con vocabulario especializado: el soporte de vocabulario personalizado y modo focus ayuda en dominios con terminologia concreta (medico, legal, tecnico) donde el reconocimiento generico falla.
- Procesamiento por lotes en servidores CPU: con un RTFx de 76 en INT8, un servidor sin GPU puede transcribir grandes volumenes de audio japones de forma eficiente.

## Benchmarks y rendimiento

| Variante | Precision | Tamano | CER estricto | RTFx (CPU Apple M5 Max) |
|---|---|---:|---:|---:|
| Haas-ja-v1.5-int8 | INT8 | 733 MB | 5,13 % | 76 |
| Haas-ja-v1.5-fp16 | FP16 | 1,29 GB | 5,12 % | 59 |
| Haas-ja-v1.5 (original) | no disponible | no disponible | 5,11 % | no disponible |

El CER estricto se evalua sobre el dataset `asr-ja-bench` v2.0 de third-intelligence. El RTFx se mide en la CPU de un Apple M5 Max procesando una locucion cada vez. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU no se especifica. El modelo esta pensado para ejecucion en CPU con ONNX Runtime.
- GPU recomendadas: no se documentan; el diseno prioriza CPU y dispositivos.
- Cabe en consumer GPU: si, aunque el caso de uso principal es CPU; con 733 MB (INT8) o 1,29 GB (FP16) cabe en cualquier GPU con al menos 2 GB de memoria.
- Opciones de despliegue: ONNX Runtime con el runner del repositorio Haas-ASR (`ondevice.onnx.run`), que solo requiere `onnxruntime`, `numpy` y `soundfile`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput: RTFx de 76 (INT8) y 59 (FP16) en CPU Apple M5 Max; latencia de streaming de 0,8 s.
- Almacenamiento: 733 MB (INT8) o 1,29 GB (FP16) por variante; el repo completo ocupa 3,6 GB, incluyendo copias `.zst` precomprimidas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Haas-ja-v1.5-ONNX (INT8) | ASR japones ONNX | 733 MB | no disponible | CER 5,13 %, RTFx 76 | Apache 2.0 | Hugging Face |
| Haas-ja-v1.5 (original) | ASR japones | no disponible | no disponible | CER 5,11 % | Apache 2.0 | Hugging Face |
| Otros ASR japoneses (p. ej. Whisper) | ASR multilingue | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos ASR japoneses en la informacion proporcionada; la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Solo soporta japones; no se documenta multilingue.
- No se dispone de informacion sobre sesgos, dominios de entrenamiento ni robustez ante ruido o acentos.
- Riesgo de alucinacion en ASR: no se documenta tasa de errores de sustitucion o insercion, solo CER.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Haas-ja-v1.5.
- El repositorio es un mirror byte a byte del repositorio upstream `third-intelligence/Haas-ja-v1.5-ONNX`; las actualizaciones dependen del upstream.
- El runner requiere clonar el repositorio Haas-ASR; no se distribuye como paquete pip independiente en la informacion disponible.
- El rendimiento RTFx se ha medido en una CPU concreta (Apple M5 Max); en otras CPUs puede variar.
- No se documentan requisitos de memoria RAM ni latencia en GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/konstbet/Haas-ja-v1.5-ONNX
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Repositorio ONNX upstream: https://huggingface.co/third-intelligence/Haas-ja-v1.5-ONNX
- Dataset de evaluacion: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Repositorio Haas-ASR (runner ONNX): https://github.com/third-intelligence/Haas-ASR/tree/main/ondevice/onnx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
