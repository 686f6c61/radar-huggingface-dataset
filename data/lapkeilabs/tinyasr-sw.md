# lapkeilabs/tinyasr-sw

## Resumen

Lapkei TinyASR-SW (`lapkeilabs/tinyasr-sw`) es un modelo de reconocimiento automático del habla (ASR) en streaming para suajili y code-switching suajili-ingles de Kenia, desarrollado por Lapkei Labs. Ocupa 34,15 MiB (35,81 MB) en cuantizacion de 4 bits con entrenamiento con cuantizacion (QAT), y funciona completamente offline en CPU, moviles y navegadores mediante WebAssembly. Con una latencia de chunk de 320 ms y un rendimiento de 52,2 veces mas rapido que el tiempo real en CPU de portatil (4 hilos, beam=4), esta disenado para inferencia en el borde sin llamadas a API en la nube.

Su relevancia actual radica en la relacion tamano-rendimiento: con apenas 34 MiB obtiene un WER medio del 18,02% en cuatro benchmarks publicos de suajili (5.478 clips), superando a modelos abiertos mucho mayores como SeamlessM4T-v2 de Meta (9 GB, 18,08%) y a APIs comerciales como ElevenLabs Scribe v2 (18,39%) y OpenAI GPT-4o Transcribe (37,52%). Es el primer modelo abierto de streaming en suajili con rendimiento competitivo, con licencia Apache 2.0 y soporte declarado de Rust y WebAssembly.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZapFormer con decodificador TDT (Token-and-Duration Transducer), arquitectura de streaming para ASR |
| Parametros totales | no disponible (el repositorio ocupa 0,0 GB y el modelo pesa 34,15 MiB en INT4) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (cuantizacion en 4 bits con QAT, entrenamiento con cuantizacion) |
| Idiomas soportados | Suajili (sw, kiswahili) e ingles de Kenia (en), con soporte de code-switching |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,0 GB; etiquetas indican soporte WASM y Rust) |
| Latencia de streaming | 320 ms por chunk |
| Rendimiento | 52,2x tiempo real en CPU de portatil (4 hilos, beam=4) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ZapFormer con decodificador TDT (Token-and-Duration Transducer), disenada especificamente para reconocimiento del habla en streaming con chunks de 320 ms. El decodificador TDT emite simultaneamente tokens de texto y duraciones, lo que permite alineacion variable en el tiempo sin necesidad de ventanas fijas de atencion completa. La cuantizacion INT4 con QAT (Quantization-Aware Training) permite los 34 MiB de peso final sin degradacion apreciable, habilitando despliegue en WASM y Rust para entornos de borde.

Los datos de entrenamiento provienen de `google/fleurs` (configuracion `sw_ke`), `mozilla-foundation/common_voice_17_0` y el corpus `alffa` de suajili. La model card menciona explicitamente que la version v1 pura en suajili tenia un WER del 46,31% en ingles de Africa Oriental sellado, que se redujo a 16,07% en esta version (-30,24 puntos), mejorando al mismo tiempo el WER medio de suajili en -2,19 puntos (de 20,21% a 18,02%). No se proporcionan el numero total de horas de audio ni el detalle de etapas de RLHF o DPO; los datos disponibles solo indican los tres datasets de origen.

## Capacidades

- Reconocimiento automatico del habla en suajili (kiswahili) con variante de Kenia (`sw_ke`).
- Reconocimiento de ingles de Kenia y code-switching suajili-ingles dentro de la misma emision.
- Streaming en tiempo real con latencia de chunk de 320 ms, apto para transcripcion en directo.
- Inferencia completamente offline en CPU, moviles y navegadores via WebAssembly.
- Despliegue nativo en Rust (etiqueta `rust`) y WASM (etiqueta `wasm`).
- Decodificacion con beam search configurable (`beam=4` en las mediciones de rendimiento publicadas).
- Salida de transcripcion en texto normalizado (segun el protocolo de evaluacion: NFC Unicode, minusculas, puntuacion eliminada y espacios normalizados).
- No se declaran capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de voz a texto en moviles sin conectividad: el modelo cabe en 34,15 MiB en INT4 y corre en CPU, por lo que puede integrarse en aplicaciones Android o iOS para dictado, notas de voz o accesibilidad en zonas con cobertura intermitente, como areas rurales de Kenia.
- Atencion al cliente en suajili en centros de llamadas: con streaming de 320 ms por chunk y soporte de code-switching, el modelo transcribe en tiempo real conversaciones donde el agente alterna suajili e ingles, permitiendo generacion de transcripciones para control de calidad o resumen posterior.
- Subtitulado en directo para medios locales: la baja latencia de chunk y la ejecucion offline permiten alimentar un pipeline de subtitulado en television o radio regional sin depender de APIs en la nube ni incurrir en costes por minuto.
- Procesamiento de audio en el borde para dispositivos IoT: con ejecucion en Rust y WASM, el modelo puede desplegarse en gateways o dispositivos con CPU limitada para transcribir comandos o notas de campo sin GPU.
- Investigacion linguistica y creacion de corpus en suajili: el modelo permite transcribir grabaciones de campo de forma masiva en un portatil, con un WER declarado por debajo del 20% en los cuatro benchmarks publicos, reduciendo el coste de anotacion manual.
- Automatizacion de actas en reuniones bilingues suajili-ingles: la combinacion de streaming y code-switching permite transcribir reuniones donde los participantes alternan ambos idiomas, generando texto base para actas o busqueda posterior.
- Demo en navegador sin backend: la demo oficial en WebAssembly demuestra que puede embeberse en una pagina web para transcripcion local, util para formularios de voz, accesibilidad web o herramientas de aprendizaje de idiomas en escuelas con equipos modestos.
- Evaluacion comparativa de ASR en bajo recurso: sirve como referencia abierta y reproducible para investigadores que necesiten un baseline rapido en suajili sin infraestructura de GPU, dado que el repositorio y los benchmarks son publicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (todos con `"verified": false`). Evaluacion con normalizacion identica (Unicode NFC, minusculas, puntuacion eliminada, espacios normalizados) y `jiwer` para WER/CER.

| Benchmark (test) | Clips | WER normalizado | CER normalizado |
|---|---:|---:|---:|
| FLEURS `sw_ke` | 487 | 16,43% | 6,91% |
| Common Voice 27 `sw` | 2.000 | 17,31% | 7,14% |
| ALFFA swahili | 1.991 | 19,86% | 7,62% |
| SimbaBench `swa` | 1.000 | 18,49% | 7,40% |
| Media de 4 benchmarks | 5.478 | 18,02% | 7,27% |

Comparativa de 14 modelos publicada en la model card (mismo conjunto de WAV de 16 kHz mono, misma normalizacion; datos declarados por el autor):

| Rank | Modelo | Organizacion | Acceso | Tamano en disco | Streaming | WER medio 4 benchmarks |
|---:|---|---|---|---:|---|---:|
| 1 | Gemini Helium | Google | API cerrada | Nube | No | 12,64% |
| 2 | Scribe v3 | ElevenLabs | API cerrada | Nube | No | 14,03% |
| 3 | Sauti-ASR | MsingiAI | Pesos abiertos | 1,6 GB | No | 14,83% |
| 4 | Gemini Transcribe 1 | Google | API cerrada | Nube | No | 15,68% |
| **5** | **Lapkei TinyASR-SW (INT4)** | **Lapkei Labs** | **Pesos abiertos** | **34,15 MiB** | **Si (320 ms)** | **18,02%** |
| 6 | SeamlessM4T-v2 | Meta | Pesos abiertos | 9,0 GB | No | 18,08% |
| 7 | Scribe v2 | ElevenLabs | API cerrada | Nube | No | 18,39% |
| 8 | SunflowerASR | Sunbird AI | Pesos abiertos | 3,1 GB | No | 20,92% |
| 9 | Addis Scribe SW | Addis AI | Pesos abiertos | 650 MB | Si | 23,50% |
| 10 | MMS-1B | Meta | Pesos abiertos | 4,0 GB | No | 24,70% |
| 11 | W2V-BERT 2.0 | Badr al-Absi | Pesos abiertos | 2,4 GB | No | 24,99% |
| 12 | GPT-4o Transcribe | OpenAI | API cerrada | Nube | No | 37,52% |
| 13 | Whisper v3 Turbo | OpenAI | Pesos abiertos | 1,6 GB | No | 48,11% |
| 14 | Whisper Large v3 | OpenAI | Pesos abiertos | 3,1 GB | No | 48,81% |

Otros datos declarados en la model card: reduccion del WER en ingles de Africa Oriental de 46,31% (v1 pura en suajili) a 16,07% (-30,24 puntos), con mejora simultanea del WER medio de suajili de 20,21% a 18,02% (-2,19 puntos).

## Requisitos de hardware

- VRAM/espacio: 34,15 MiB (35,81 MB) en INT4. Al ser un modelo para CPU, no requiere VRAM dedicada; la estimacion de memoria en ejecucion no esta publicada.
- GPU recomendadas: no disponible; el modelo esta orientado a CPU, moviles y WebAssembly. No se han publicado requisitos de GPU.
- Cabe en GPU de consumo: no disponible de forma explicita, pero por tamano (34,15 MiB) cabria en cualquier GPU consumer; el despliegue declarado es en CPU.
- CPU de referencia: portatil con 4 hilos y decodificacion `beam=4`, con 52,2x tiempo real.
- Opciones de despliegue: WebAssembly (demo oficial en navegador), Rust (etiqueta `rust`), libreria `tinyasr`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 320 ms de latencia por chunk en streaming; 52,2x tiempo real en CPU de portatil (4 hilos, `beam=4`); 100% offline sin llamadas a API en la nube.

## Comparativa con modelos similares

| Modelo | Organizacion | Tamano en disco | Streaming | WER medio (4 benchmarks) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Lapkei TinyASR-SW | Lapkei Labs | 34,15 MiB | Si (320 ms) | 18,02% | Apache 2.0 | Pesos abiertos |
| Addis Scribe SW | Addis AI | 650 MB | Si | 23,50% | no disponible | Pesos abiertos |
| SeamlessM4T-v2 | Meta | 9,0 GB | No | 18,08% | no disponible | Pesos abiertos |
| Sauti-ASR | MsingiAI | 1,6 GB | No | 14,83% | no disponible | Pesos abiertos |
| SunflowerASR | Sunbird AI | 3,1 GB | No | 20,92% | no disponible | Pesos abiertos |
| Whisper Large v3 | OpenAI | 3,1 GB | No | 48,81% | no disponible | Pesos abiertos |

Nota: los datos de WER y tamano provienen de la comparativa publicada por el autor (14 modelos, 5.478 clips); la verificacion independiente no esta disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks estan marcados como `verified: false`: son datos declarados por el autor y no verificados por un tercero.
- No se detallan sesgos conocidos, composicion exacta del dataset ni calidad de las grabaciones de entrenamiento; el rendimiento puede degradarse con acentos no representados en FLEURS `sw_ke`, Common Voice 27, ALFFA y SimbaBench.
- El WER en el conjunto sellado de ingles de Africa Oriental es del 16,07%, notablemente peor que en suajili (18,02% medio en suajili, aunque la metrica de ingles es de una evaluacion distinta); el rendimiento en ingles general y en otros acentos no esta caracterizado.
- La evaluacion se limita a audio WAV de 16 kHz mono; el comportamiento con otros formatos, codecs de telefonia o ruido de fondo no esta publicado.
- No hay informacion sobre el numero de parametros, contexto, dataset de tokens ni tecnicas de RLHF/DPO; la arquitectura se declara como ZapFormer + TDT pero sin detalle de capas o atencion.
- La licencia es Apache 2.0, que permite uso comercial, pero los datasets de terceros (FLEURS, Common Voice, ALFFA) pueden tener sus propias condiciones que conviene revisar antes de redistribuir derivados.
- La libreria `tinyasr` no es un estandar de la industria: el despliegue en produccion depende del soporte de esa libreria o de la exportacion a WASM/Rust, no de vLLM, llama.cpp u otras herramientas populares.
- El repositorio aparece con tamano 0,0 GB y 0 descargas en el momento de la consulta, lo que puede indicar un lanzamiento muy reciente o artefactos aun no subidos en su totalidad; conviene verificar la integridad de los pesos antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/lapkeilabs/tinyasr-sw
- Anuncio de lanzamiento y benchmarks: https://lapkeilabs.com/models/tinyasr-sw
- Demo en navegador (WebAssembly, offline): https://lapkei-tinyasr-sw.vercel.app
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Datasets ALFFA: no disponible (enlace no proporcionado en la informacion disponible)
