# Glimpse-Dictation/Parakeet-TDT-0.6B-V3-coreml

## Resumen

Parakeet TDT 0.6B V3 (Core ML) es una conversión del modelo de reconocimiento automático del habla (ASR) Parakeet TDT 0.6B V3 de NVIDIA, publicada por Glimpse-Dictation para su uso en la aplicación de dictado Glimpse. El repositorio no contiene un modelo nuevo: empaqueta el mismo checkpoint en dos formatos optimizados para despliegue local, un GGUF completo Q8_0 para CPU/GPU y un paquete específico para Apple Silicon que separa el encoder (Core ML, int8) del decoder (GGUF Q8_0).

La relevancia práctica está en el despliegue: permite ejecutar ASR de calidad en el propio dispositivo, sin enviar audio a un servidor, con un encoder de 529 MB que aprovecha la Neural Engine y un decoder de 19,5 MB que corre en CPU. Es la vía que usa Glimpse para dictado en Mac y Windows.

El modelo base es un transformer con arquitectura TDT (Token-and-Duration Transducer) de NVIDIA, orientado a transcripción offline. Esta conversión no añade streaming, sesgo de vocabulario personalizado ni diarización de hablantes, y no reclama equivalencia de precisión con la versión ggml en FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) de NVIDIA; encoder Core ML + predictor/joint en GGUF |
| Parametros totales | 18.123.398 (según safetensors del repo); el modelo base se denomina 0.6B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | encoder: hasta 1501 frames de 128 bins mel (aprox. 15 s por función; funciones de 15 s, 10,24 s y 5,12 s en la build v3) |
| Tipos de cuantizacion | Q8_0 (GGUF completo y decoder); int8 en el encoder Core ML; computación FP16 en Core ML |
| Idiomas soportados | no disponible en esta ficha (la model card remite a NVIDIA para el detalle) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (completo y decoder-only), Core ML `.mlmodelc` (ZIP), safetensors en el repo |

## Arquitectura y entrenamiento

El modelo base es un transducer TDT de NVIDIA: un encoder acústico que procesa espectrogramas mel (128 bins) y un decoder compuesto por predictor y red conjunta que emite tokens junto con predicciones de duración, lo que permite saltos de tiempo variables y reduce el coste de decodificación frente a transducers clásicos. Esta publicación no reentrena nada: convierte el checkpoint original con las herramientas de transcribe.cpp (`convert-parakeet-gguf-to-coreml.py` y `extract-parakeet-decoder.py`) y preserva los pesos de predictor y red conjunta, marcando `stt.parakeet.decoder_only=true`.

La separación encoder/decoder es la innovación de despliegue: el encoder se exporta a Core ML con cuantización int8, cómputo FP16, CPU y Neural Engine habilitados y GPU excluida, mientras el decoder corre en CPU. El GGUF completo es una copia sin modificar de handy-computer/parakeet-tdt-0.6b-v3-gguf (commit `d8d8c32c`). No hay datos en esta ficha sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO; la model card remite a la ficha de NVIDIA.

## Capacidades

- Transcripción de voz a texto offline (ASR) con el pipeline `automatic-speech-recognition`.
- Ejecución en Apple Silicon con reparto encoder (Neural Engine/CPU) y decoder (CPU); en el resto de plataformas, GGUF completo con fallback CPU/GPU normal.
- Procesamiento de audio en fragmentos: la app divide grabaciones largas en trozos dentro de la capacidad del encoder (1501 frames).
- Multilingüismo: el modelo base V3 lo declara, pero esta ficha no aporta la lista de idiomas ni garantiza equivalencia de precisión con la versión ggml.
- No soporta streaming, ni sesgo de palabras personalizadas, ni diarización de hablantes.
- No soporta las variantes Unified ni Nemotron en streaming: solo TDT V3 offline.

## Casos de uso

- Dictado en escritorio: integrado en Glimpse para Mac y Windows, transcribe la voz del usuario en local sin enviar audio a la nube, lo que encaja en entornos con requisitos de privacidad.
- Transcripción de reuniones y notas de voz: se trocea el audio en ventanas de hasta 15 s y se encadenan las salidas; el coste de decoder es bajo (19,5 MB en Apple Silicon).
- Subtitulado de grabaciones cortas: la función de 10,24 s o 5,12 s del encoder permite lotes pequeños con menor latencia por fragmento.
- Aplicaciones macOS nativas: el paquete Core ML se integra directamente en apps Swift con Core ML y Neural Engine, sin dependencias de Python.
- Procesamiento por lotes en servidores sin GPU: el GGUF completo Q8_0 (740 MB) funciona en CPU para pipelines de transcripción masiva de bajo coste.
- Herramientas de accesibilidad: dictado continuo en el dispositivo para usuarios con movilidad reducida, con el modelo residente en memoria y sin cuota de API.
- Preprocesado de datasets de audio: transcripción automática de corpus para etiquetado previo a entrenamiento de otros modelos, ejecutable en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER, latencia ni throughput, y advierte que la salida FP16 puede diferir de ggml sin reclamar equivalencia de precisión.

## Requisitos de hardware

- Apple Silicon (macOS 15 o posterior): decoder GGUF de 19,5 MB + encoder int8 de 529 MB; se recomienda al menos 8 GB de RAM unificada. En macOS 14 solo está disponible la build de encoder con una función de 15 s (524 MB).
- Otras plataformas: GGUF completo Q8_0 de 740 MB; cabe en cualquier equipo con 2-4 GB de RAM libre, incluidos portátiles modestos.
- GPU: no se requiere. El encoder Core ML excluye la GPU explícitamente; el GGUF completo admite fallback CPU/GPU estándar de ggml.
- Consumer GPU: irrelevante para la ruta Apple; en la ruta GGUF cualquier GPU compatible con ggml sirve, aunque el modelo está pensado para CPU.
- Despliegue: Core ML (encoder) + runtime GGUF compatible (decoder) en Apple; llama.cpp/transcribe.cpp para el GGUF completo; integración nativa vía Glimpse-Speech.
- Latencia y throughput: no disponibles. La ventana de 15 s por función del encoder acota la latencia por fragmento, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B V3 Core ML (este) | 18,1 M (repo); base 0.6B | 1501 frames (~15 s) | GGUF + Core ML | CC BY 4.0 | Optimizado para Apple Silicon, offline |
| nvidia/parakeet-tdt-0.6b-v3 | 0.6B | no disponible | NeMo / safetensors | CC BY 4.0 | Checkpoint original, requiere NeMo |
| handy-computer/parakeet-tdt-0.6b-v3-gguf | 0.6B | no disponible | GGUF | CC BY 4.0 | Conversión para transcribe.cpp; origen del GGUF de este repo |
| Whisper (p. ej. large-v3) | ~1.55B | 30 s por ventana | múltiples | MIT | Referencia ASR multilingüe; no comparable en tamaño ni en ruta Apple |

## Limitaciones y advertencias

- No es una release oficial de NVIDIA; cualquier incidencia debe contrastarse con la ficha del modelo base.
- Solo TDT V3 offline: sin streaming, sin sesgo de palabras personalizadas y sin diarización.
- Llamadas nativas al decoder-only que excedan la capacidad del encoder devuelven error; no hay encoder ggml embebido de respaldo. La app debe trocear el audio.
- El encoder Core ML permite CPU además de Neural Engine: no hay garantía de ejecución exclusiva en la Neural Engine.
- La salida FP16 puede diferir de ggml; no se reclama equivalencia de precisión, tampoco multilingüe.
- Riesgo de alucinación y errores en audio con ruido, acentos o solapamiento de hablantes: no se documentan evaluaciones al respecto.
- Sesgos: no disponibles en esta ficha; deben consultarse en la model card de NVIDIA.
- Licencia CC BY 4.0: permite uso comercial con atribución a NVIDIA; hay que conservar el aviso de licencia y el NOTICE del repositorio.
- El dato de 18,1 M de parámetros en safetensors no coincide con la denominación 0.6B del modelo base; conviene verificar el contenido real del repo antes de dimensionar despliegues.

## Enlaces

- Repositorio: https://huggingface.co/Glimpse-Dictation/Parakeet-TDT-0.6B-V3-coreml
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- GGUF de origen: https://huggingface.co/handy-computer/parakeet-tdt-0.6b-v3-gguf
- Aplicación Glimpse: https://tryglimpse.cc
- Código fuente: https://github.com/glimpse-hq/Glimpse
