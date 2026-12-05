# AnalogVector/voxdicta-models

## Resumen

AnalogVector/voxdicta-models no es un modelo único, sino un repositorio espejo que agrupa los artefactos de inferencia que consume Voxdicta, una aplicación de escritorio de transcripción, alineado y resumen de audio. El repositorio combina componentes de terceros bajo licencias distintas (MIT, Apache 2.0, CC-BY-4.0, OpenMDW 1.1), por lo que la licencia declarada es "per-file" y remite al fichero NOTICE. Los parámetros totales registrados en safetensors ascienden a 979.949.072, cifra que corresponde al componente principal de reconocimiento de voz incluido en el espejo.

El contenido se organiza en tres bloques funcionales: reconocimiento automático del habla (ASR) con Whisper Large v3 Turbo, NVIDIA Canary 1B v2 y Qwen3-ASR-1.7B; alineado temporal y detección de actividad de voz (VAD) con Qwen3-ForcedAligner-0.6B, el modelo CTC de timestamps de Canary y Silero VAD v6.2; y diarización con NVIDIA Nemotron 3 Diarization (99M). Además, incorpora modelos de lenguaje Qwen3.5 (2B, 4B, 9B) y Qwen3.8-27B en cuantización Q4_K_M para generar resúmenes de las transcripciones.

La relevancia de este repositorio es práctica: fija revisiones por SHA-256, conserva revisiones anteriores y ofrece todos los pesos en formato GGUF/GGML listos para `speech.cpp` y `whisper.cpp`. Para un desarrollador que quiera reproducir el pipeline completo de Voxdicta en local, este es el punto de descarga único y versionado de todas las piezas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo: Whisper (encoder-decoder Transformer), FastConformer + decoder Transformer (Canary), Transformer ASR (Qwen3-ASR), Transformer alineador (Qwen3-ForcedAligner), red de diarización (Nemotron 3), VAD (Silero), LLMs Qwen3.5 / Qwen3.8 |
| Parametros totales | 979.949.072 (dato safetensors del repo; suma de componentes, no de un único modelo) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (depende del componente; no se especifica en la model card) |
| Tipos de cuantizacion | Q8_0 (Whisper, Canary, Qwen3-ASR, Qwen3-ForcedAligner, Nemotron Diarization), F32 (Silero VAD), Q4_K_M (Qwen3.5-2B/4B/9B, Qwen3.8-27B) |
| Idiomas soportados | no disponible (no se declara lista; depende de cada componente) |
| Licencia | per-file (MIT, Apache 2.0, CC-BY-4.0, OpenMDW 1.1; ver NOTICE y LICENSES/) |
| Formato de pesos | GGUF y GGML `.bin` |
| Tamano del repo | 35,3 GB |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio: es un espejo de artefactos ya publicados, convertidos y cuantizados por terceros y, en algunos casos, reempaquetados por el propietario del repositorio. Cada fichero conserva su procedencia y su SHA-256. Los componentes ASR siguen arquitecturas distintas: Whisper Large v3 Turbo es un Transformer encoder-decoder con decodificación autorregresiva; Canary 1B v2 es un FastConformer (encoder convolucional + atención) con decoder Transformer y un modelo CTC auxiliar de timestamps incluido en el mismo archivo `.nemo`; Qwen3-ASR-1.7B es un Transformer ASR de Alibaba.

Las conversiones aplicadas se documentan explícitamente. En Canary, las convoluciones, normalizaciones y sesgos se mantienen en F32 mientras las matrices lineales se cuantizan a 8 bits. En el alineador Qwen3-ForcedAligner, el propietario renombró tensores y reescribió metadatos al formato de `speech.cpp` sin alterar ningún peso cuantizado. Los modelos de lenguaje Qwen3.5 y Qwen3.8 se incorporan en Q4_K_M tal como los publica unsloth. No se dispone de información sobre datasets de entrenamiento, número de tokens, ni procesos de RLHF/DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla con tres motores alternativos (Whisper Large v3 Turbo, Canary 1B v2, Qwen3-ASR-1.7B), lo que permite elegir según precisión, velocidad o idioma.
- Alineado a nivel de palabra mediante Qwen3-ForcedAligner-0.6B y el modelo CTC de timestamps de Canary.
- Detección de actividad de voz (VAD) con Silero VAD v6.2 a 16 kHz, usada para localizar regiones con habla antes de transcribir.
- Diarización de hablantes con Nemotron 3 Diarization (99M), que separa quién habla en cada segmento.
- Generación de resúmenes de transcripciones con modelos Qwen3.5-2B, 4B o 9B y Qwen3.8-27B en Q4_K_M.
- Ejecución local en la aplicación de escritorio de Voxdicta, sin depender de servicios en la nube.
- Compatibilidad con los formatos de `speech.cpp` y `whisper.cpp` para los componentes convertidos.
- Soporte de tool calling, agentes o modos de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Transcripción de reuniones en local: el pipeline encadena Silero VAD para recortar silencios, Canary 1B v2 o Whisper para transcribir y Qwen3-ForcedAligner para obtener marcas temporales por palabra, todo sin salir del equipo.
- Subtitulado con timestamps: el modelo CTC de Canary y el alineador Qwen3 permiten generar subtítulos sincronizados a nivel de palabra, adecuados para vídeo o accesibilidad.
- Actas con atribución de hablante: Nemotron 3 Diarization identifica turnos de cada participante y los modelos Qwen3.5 generan un resumen estructurado por hablante.
- Notas de voz y dictado: la combinación VAD + ASR ligero (Whisper Turbo o Qwen3-ASR-1.7B) permite transcribir grabaciones cortas con baja latencia en un portátil.
- Resumen automático de entrevistas: tras la transcripción, Qwen3.5-4B o 9B en Q4_K_M producen resúmenes y puntos clave sin enviar audio a terceros.
- Investigación en ASR comparativo: al reunir tres motores ASR bajo el mismo formato GGUF, el repositorio sirve para evaluar precisión y velocidad entre Whisper, Canary y Qwen3-ASR sobre el mismo corpus.
- Despliegue de un pipeline de audio reproducible: los SHA-256 fijados por revisión permiten reconstruir exactamente el mismo conjunto de pesos en CI o en entornos de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del componente cargado. Los ASR en Q8_0 (Whisper Turbo, Canary 1B, Qwen3-ASR-1.7B) caben en GPUs consumer de 8-12 GB; el alineador de 0.6B y el diarizador de 99M son ligeros (por debajo de 2 GB en Q8_0).
- Los LLM de resumen en Q4_K_M van desde 2B (aprox. 1,5-2 GB) hasta 27B (aprox. 15-17 GB), por lo que el 27B requiere GPU de 24 GB o ejecución en CPU con llama.cpp.
- GPU recomendadas: RTX 3060/4060 para los ASR pequeños; RTX 4090 o A100/H100 para el pipeline completo con Qwen3.8-27B.
- Cabe en GPU consumer: sí para todos los componentes ASR y para los LLM de 2B a 9B; el 27B solo en GPUs de 24 GB o mediante offload.
- Opciones de despliegue: `speech.cpp` (componentes convertidos a su layout), `whisper.cpp` (Whisper Turbo), `llama.cpp`/Ollama para los Qwen en GGUF. vLLM y TGI no aplican a estos formatos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voxdicta-models (este repo) | 979.949.072 (conjunto) | no disponible | GGUF / GGML | per-file (MIT, Apache 2.0, CC-BY-4.0, OpenMDW 1.1) | Hugging Face, 3029 descargas |
| Whisper Large v3 Turbo (OpenAI) | no disponible en la información | no disponible | safetensors, GGML | MIT | Hugging Face, ampliamente extendido |
| NVIDIA Canary 1B v2 | ~1B | no disponible | `.nemo`, GGUF (conversión) | CC-BY-4.0 | Hugging Face (nvidia/canary-1b-v2) |
| Qwen3-ASR-1.7B | 1,7B | no disponible | safetensors, GGUF | Apache 2.0 | Hugging Face (Qwen/Qwen3-ASR-1.7B) |

La ventaja diferencial de este repositorio frente a los modelos individuales es la integración: un único punto de descarga con VAD, ASR, alineado, diarización y resumen, todos en formatos compatibles con `speech.cpp`/`whisper.cpp` y fijados por SHA-256.

## Limitaciones y advertencias

- No es un modelo entrenado por AnalogVector: es un espejo de artefactos de terceros; los méritos y defectos de cada componente corresponden a sus autores originales.
- La licencia es per-file, no única. El uso comercial exige revisar el NOTICE y el directorio LICENSES/ para cada componente (MIT, Apache 2.0, CC-BY-4.0, OpenMDW 1.1).
- La cifra de parámetros totales (979.949.072) corresponde a la suma registrada en safetensors, no a un único modelo; no debe interpretarse como el tamaño de un LLM monolítico.
- No se declaran idiomas soportados en la model card; la cobertura lingüística depende de cada componente y debe verificarse por separado.
- Riesgo de alucinación y errores de transcripción inherentes a los modelos ASR, especialmente en audio con ruido, acentos marcados o solapamiento de hablantes.
- La diarización y el alineado añaden errores acumulativos: un fallo en la segmentación afecta a los timestamps y a la atribución de hablante.
- Los modelos de resumen Qwen3.5 y Qwen3.8 pueden introducir información no presente en la transcripción; conviene revisar las salidas antes de usarlas en producción.
- No hay información sobre latencia, throughput ni benchmarks; no es posible garantizar rendimiento en tiempo real sin medirlo en el hardware objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AnalogVector/voxdicta-models
- Fichero NOTICE (licencias por fichero): https://huggingface.co/AnalogVector/voxdicta-models/blob/main/NOTICE
- whisper.cpp: https://huggingface.co/ggerganov/whisper.cpp
- NVIDIA Canary 1B v2: https://huggingface.co/nvidia/canary-1b-v2
- Tokenizer y vocabulario de timestamps (ysdede): https://huggingface.co/ysdede/nemo-canary-1b-v2-onnx-timestamped
- Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Qwen3-ASR-1.7B GGUF (sakasegawa): https://huggingface.co/sakasegawa/Qwen3-ASR-1.7B-GGUF
- speech.cpp: https://github.com/nyosegawa/speech.cpp
- Silero VAD GGUF (sakasegawa): https://huggingface.co/sakasegawa/silero-vad-GGUF
- Qwen3-ForcedAligner-0.6B: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Qwen3-ForcedAligner-0.6B GGUF (cstr): https://huggingface.co/cstr/qwen3-forced-aligner-0.6b-GGUF
- NVIDIA Nemotron 3 Diarization: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Nemotron 3 Diarization GGUF (sakasegawa): https://huggingface.co/sakasegawa/Nemotron-3-Diarization-GGUF
- Qwen3.5-2B GGUF (unsloth): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Qwen3.5-4B GGUF (unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Qwen3.5-9B GGUF (unsloth): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
