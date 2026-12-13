# anusoft/x-asr-zh-en-480ms-int8-mlx

## Resumen

X-ASR English and Mandarin 480 ms es un checkpoint de reconocimiento automatico del habla (ASR) en streaming, exportado en formato MLX para su uso en Swift dentro del ecosistema de Konjac. Lo publica el usuario anusoft a partir del modelo original X-ASR de GilgameshWind, y esta pensado especificamente para transcripcion en tiempo real de audio en ingles y mandarin con un paso de modelo de 480 ms. No es un checkpoint generico de Transformers: esta empaquetado para el cargador XASR de Konjac (EnglishMandarin.swift) y requiere audio mono a 16 kHz en coma flotante.

Tecnicamente se trata de un transducer Zipformer en modo streaming, derivado de la distribucion INT8 con puntuacion de sherpa-onnx. La conversion fija el tamano de lote a uno, pliega operaciones constantes mediante ONNX Runtime y almacena los tensores en safetensors con indices y formas fijados en layout.json. Los pesos lineales conservan la cuantizacion INT8 con signo, mientras que el resto de parametros mantienen su precision original. El repositorio ocupa 0,2 GB.

Su relevancia es acotada pero concreta: ofrece un artefacto listo para desplegar ASR en streaming de dos idiomas en hardware Apple mediante MLX, con licencia Apache 2.0. La validacion es experimental y solo en Mac, y no incluye traduccion ni separacion de hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer en streaming |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa por turnos con estado de encoder; 61 tramas de caracteristicas con paso de 48 tramas) |
| Tipos de cuantizacion | INT8 en pesos lineales; resto de parametros en precision original |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con layout.json (export MLX para Swift) |

## Arquitectura y entrenamiento

El modelo es un transducer Zipformer orientado a streaming, la misma familia que emplea la distribucion sherpa-onnx de la que deriva. El reconocedor consume 61 tramas de caracteristicas con un paso de 48 tramas, mantiene el estado del encoder dentro de cada turno y emplea decodificacion greedy de transducer. El paso de modelo es de 480 ms, aunque la latencia real depende del runtime, la deteccion de fin de turno y el dispositivo.

No se ha realizado entrenamiento ni poda en esta exportacion: es una conversion del checkpoint original X-ASR de GilgameshWind, tomando la distribucion INT8 con puntuacion de sherpa-onnx (archivo con SHA-256 fa5f63d618e5a01526e275a358bb7772e403f84808a4769fba52cffd8160bf74). La conversion, fechada el 13 de diciembre de 2026, fija el lote a uno, pliega operaciones constantes con ONNX Runtime y fija indices y formas de tensor en layout.json. El tokenizer incluido no se modifica. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en streaming para ingles y mandarin.
- Transcripcion con puntuacion, heredada de la distribucion sherpa-onnx con puntuacion.
- Decodificacion greedy de transducer con estado de encoder persistente por turno.
- Entrada de audio mono a 16 kHz en coma flotante.
- Ejecucion en hardware Apple mediante MLX y Swift.
- No incluye traduccion entre idiomas.
- No incluye separacion de hablantes (diarizacion).
- No se documentan tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Transcripcion en tiempo real en aplicaciones macOS e iOS: el checkpoint esta empaquetado para el cargador XASR de Konjac en Swift, de modo que puede integrarse en apps nativas de Apple para dictado y subtitulado en vivo con audio de 16 kHz.
- Subtitulado de reuniones bilingues chino-ingles: al cubrir ambos idiomas y operar en streaming con estado por turno, es adecuado para generar subtitulos incrementales en videoconferencias.
- Dictado por voz en editores de texto: el paso de modelo de 480 ms y la decodificacion greedy permiten transcripcion cuasi inmediata de frases cortas en entornos de escritorio.
- Asistentes de voz locales con privacidad: al ejecutarse en el dispositivo con MLX, el audio no necesita salir del equipo, lo que encaja en escenarios con requisitos de confidencialidad.
- Indexacion de audio y busqueda por contenido: la transcripcion con puntuacion facilita generar transcripciones legibles de grabaciones para su posterior busqueda y analisis.
- Prototipado de interfaces de voz en investigacion: su licencia Apache 2.0 y su tamano reducido (0,2 GB) permiten experimentar con ASR en streaming en equipos Apple sin infraestructura dedicada.
- Notas de voz transcritas en apps de productividad: integrable en flujos que convierten grabaciones breves en texto con puntuacion para su almacenamiento o envio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,2 GB, por lo que el peso en memoria es reducido.
- Hardware objetivo: Apple Silicon mediante MLX; la validacion documentada es experimental y solo en Mac.
- GPU recomendadas: no aplica para CUDA; el artefacto esta pensado para GPUs integradas de Apple (serie M).
- Cabe en GPU de consumo: si, en equipos Apple con MLX; no se documenta soporte para GPUs NVIDIA o AMD.
- Opciones de despliegue: cargador XASR de Konjac en Swift (EnglishMandarin.swift); no es un checkpoint generico de Transformers y no se documenta uso con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: paso de modelo de 480 ms; la latencia real depende del runtime, la deteccion de fin de turno y el dispositivo. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| anusoft/x-asr-zh-en-480ms-int8-mlx | Zipformer transducer streaming | zh, en | safetensors MLX | Apache 2.0 | Export para Konjac/Swift, lote uno |
| GilgameshWind/X-ASR-zh-en | Zipformer transducer streaming | zh, en | no disponible | no disponible | Modelo base del que deriva este checkpoint |
| sherpa-onnx x-asr-480ms streaming zipformer transducer zh-en punct int8 | Zipformer transducer streaming | zh, en | ONNX INT8 | no disponible | Distribucion de origen con puntuacion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre chino e ingles; no soporta otros idiomas.
- No realiza traduccion ni separacion de hablantes.
- Validacion experimental y unicamente en Mac; no hay garantias para otros entornos.
- No es un checkpoint generico de Transformers: requiere el cargador XASR de Konjac y audio mono a 16 kHz en coma flotante.
- La latencia real no equivale al paso de modelo de 480 ms y depende del runtime, la deteccion de fin de turno y el dispositivo.
- Al derivar de una cuantizacion INT8, puede existir una perdida de precision frente al modelo en coma flotante original, aunque no se cuantifica en la informacion disponible.
- No se documentan sesgos conocidos ni tasas de error; riesgo de alucinacion no evaluado en la informacion disponible.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribucion y aviso.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/anusoft/x-asr-zh-en-480ms-int8-mlx
- Modelo base: https://huggingface.co/GilgameshWind/X-ASR-zh-en
- Repositorio X-ASR: https://github.com/Gilgamesh-J/X-ASR
- Distribucion sherpa-onnx INT8 con puntuacion: https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-x-asr-480ms-streaming-zipformer-transducer-zh-en-punct-int8-2026-06-05.tar.bz2
