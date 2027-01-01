# binarychase/tinyasr-sw

## Resumen

Lapkei TinyASR-SW (identificador en Hugging Face: `binarychase/tinyasr-sw`) es un modelo de reconocimiento automático del habla (ASR) en streaming, desarrollado por Lapkei Labs, especializado en suajili y en code-switching entre suajili y inglés keniano. Se distribuye como un checkpoint cuantizado a 4 bits de 34,15 MiB (35,81 MB), lo que permite ejecutar transcripción en tiempo real completamente offline en CPU, móviles y navegadores mediante WebAssembly.

El modelo resuelve el problema del ASR de bajos recursos para lenguas africanas con requisitos de despliegue muy estrictos: con un tamaño tres órdenes de magnitud inferior a los modelos ASR convencionales, obtiene un WER medio del 18,02 % en cuatro benchmarks públicos de suajili (FLEURS `sw_ke`, Common Voice 27, ALFFA y SimbaBench), por debajo del 20 % en todos ellos. En una comparativa de 14 modelos publicada por el autor, queda por delante de sistemas cerrados como GPT-4o Transcribe (37,52 %) y de modelos abiertos como Whisper Large v3 (48,81 %), y es el modelo ASR abierto en streaming con mejor WER en suajili de la comparativa.

Su relevancia actual radica en la combinación de cuantización INT4 con entrenamiento consciente de cuantización (QAT), arquitectura ZapFormer con decodificación TDT, latencia de chunk de 320 ms y 52,2 veces más rápido que tiempo real en CPU de portátil con 4 hilos y `beam=4`. La información sobre el número exacto de parámetros, la longitud de contexto y los idiomas adicionales no está disponible en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZapFormer con decodificacion TDT (token-and-duration transducer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (checkpoint principal, 34,15 MiB); QAT aplicado durante el entrenamiento |
| Idiomas soportados | Suajili (sw), ingles keniano (en) y code-switching suajili-ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en la informacion proporcionada (el tag `wasm` sugiere compilacion a WebAssembly, pero no se detalla el formato de los ficheros) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura denominada por el autor ZapFormer junto con decodificacion TDT (token-and-duration transducer), un esquema de decodificacion que emite simultaneamente tokens y duraciones, lo que permite transcribir en streaming con baja latencia al procesar la entrada por chunks. Se ha entrenado con cuantizacion consciente (QAT) para que el checkpoint INT4 mantenga calidad de reconocimiento sin necesidad de cuantizar en tiempo de inferencia.

Los conjuntos de datos declarados son `google/fleurs`, `mozilla-foundation/common_voice_17_0` y `alffa`. No se dispone de datos sobre el numero de horas de audio, la composicion exacta del dataset, el uso de RLHF/DPO ni detalles del procedimiento de entrenamiento en la informacion proporcionada. El autor destaca una mejora de 30,24 puntos de WER en ingles de Africa Oriental (de 46,31 % a 16,07 %) respecto a la version v1 puramente en suajili, lo que indica que la version actual incorpora datos de ingles keniano y code-switching.

## Capacidades

- Reconocimiento automatico del habla en streaming con latencia de chunk de 320 ms.
- Transcripcion de suajili (kiswahili) estandar a partir de audio de 16 kHz mono.
- Reconocimiento de ingles keniano y de habla con code-switching suajili-ingles.
- Inferencia completamente offline en CPU, telefonos moviles y navegadores vía WebAssembly.
- Rendimiento de 52,2 veces mas rapido que tiempo real en CPU de portatil (4 hilos, `beam=4`).
- Salida con metricas WER y CER normalizadas verificadas en cuatro benchmarks publicos.
- No consta soporte de tool calling, agentes, multi-step reasoning, vision, audio a texto mas alla del ASR ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y llamadas en Kenia o Tanzania: el modelo procesa audio en streaming con 320 ms de latencia, por lo que sirve para subtitulacion en vivo de reuniones donde los participantes alternan suajili e ingles.
- Aplicaciones moviles de dictado offline: con 34,15 MiB de peso cabe en el almacenamiento de cualquier smartphone y funciona sin conexion, adecuado para apps de notas de voz en zonas con cobertura intermitente.
- Subtitulado en navegador sin servidor: la compilacion a WebAssembly permite integrar transcripcion en paginas web sin enviar audio a la nube, relevante para privacidad y cumplimiento normativo.
- Atencion al cliente por voz en call centers de Africa Oriental: el modelo entiende code-switching suajili-ingles, comun en conversaciones reales de soporte, y puede alimentar un sistema de transcripcion y analitica de llamadas.
- Investigacion linguistica y creacion de corpus: un modelo de este tamano y licencia Apache 2.0 facilita la transcripcion masiva de grabaciones de campo en suajili para construir datasets etiquetados.
- Sistemas de megafonia y transcripcion en dispositivos empotrados: la ejecucion en CPU con 4 hilos y 52,2 veces tiempo real permite desplegar ASR en Raspberry Pi o dispositivos similares sin GPU.
- Evaluacion comparativa de ASR de bajos recursos: el modelo sirve como referencia abierta en el leaderboard publico de suajili del autor para comparar nuevos modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Dataset | WER normalizado | CER normalizado |
|---|---:|---:|
| FLEURS `sw_ke` (test) | 16,43 % | 6,91 % |
| Common Voice 27 `sw` (test) | 17,31 % | 7,14 % |
| ALFFA Swahili (test) | 19,86 % | 7,62 % |
| SimbaBench `swa` (test) | 18,49 % | 7,40 % |

Media declarada en los cuatro benchmarks (5.478 clips): 18,02 % de WER y 7,27 % de CER.

Comparativa publicada por el autor con 14 modelos sobre los mismos ficheros WAV de 16 kHz:

| Modelo | Organizacion | Acceso | Tamano en disco | Streaming | WER medio 4 benchmarks |
|---|---|---|---|---:|---:|
| Gemini Helium | Google | API cerrada | Nube | No | 12,64 % |
| Scribe v3 | ElevenLabs | API cerrada | Nube | No | 14,03 % |
| Sauti-ASR | MsingiAI | Pesos abiertos | 1,6 GB | No | 14,83 % |
| Gemini Transcribe 1 | Google | API cerrada | Nube | No | 15,68 % |
| Lapkei TinyASR-SW (INT4) | Lapkei Labs | Pesos abiertos | 34,15 MiB | Si (320 ms) | 18,02 % |
| SeamlessM4T-v2 | Meta | Pesos abiertos | 9,0 GB | No | 18,08 % |
| Scribe v2 | ElevenLabs | API cerrada | Nube | No | 18,39 % |
| SunflowerASR | Sunbird AI | Pesos abiertos | 3,1 GB | No | 20,92 % |
| Addis Scribe SW | Addis AI | Pesos abiertos | 650 MB | Si | 23,50 % |
| MMS-1B | Meta | Pesos abiertos | 4,0 GB | No | 24,70 % |
| W2V-BERT 2.0 | Badr al-Absi | Pesos abiertos | 2,4 GB | No | 24,99 % |
| GPT-4o Transcribe | OpenAI | API cerrada | Nube | No | 37,52 % |
| Whisper v3 Turbo | OpenAI | Pesos abiertos | 1,6 GB | No | 48,11 % |
| Whisper Large v3 | OpenAI | Pesos abiertos | 3,1 GB | No | 48,81 % |

En ingles de Africa Oriental, el autor declara un WER de 16,07 % frente al 46,31 % de la version v1 puramente en suajili.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el checkpoint INT4 ocupa 34,15 MiB en disco y puede ejecutarse integramente en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente segun el autor.
- Cabe en GPU de consumo y en dispositivos moviles por su tamano (34,15 MiB).
- Opciones de despliegue: ejecucion nativa en CPU, compilacion a WebAssembly en navegador, integracion en aplicaciones moviles; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 320 ms de latencia de chunk en streaming y 52,2 veces mas rapido que tiempo real en CPU de portatil con 4 hilos y `beam=4`.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Streaming | WER medio 4 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lapkei TinyASR-SW | 34,15 MiB (INT4) | Si (320 ms) | 18,02 % | Apache 2.0 | Pesos abiertos en Hugging Face |
| Addis Scribe SW | 650 MB | Si | 23,50 % | no disponible | Pesos abiertos |
| SeamlessM4T-v2 | 9,0 GB | No | 18,08 % | no disponible | Pesos abiertos (Meta) |
| Sauti-ASR | 1,6 GB | No | 14,83 % | no disponible | Pesos abiertos (MsingiAI) |

Frente a Addis Scribe SW, el unico competidor abierto en streaming de la comparativa, TinyASR-SW es 19 veces mas pequeno y mejora el WER en 5,48 puntos. Frente a Sauti-ASR (mejor WER pero sin streaming y 47 veces mas grande) y SeamlessM4T-v2 (264 veces mas grande segun el autor), la ventaja es de despliegue y latencia.

## Limitaciones y advertencias

- Todos los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); conviene reproducirlos antes de decisiones de produccion.
- El modelo solo cubre suajili e ingles keniano; no se ha evaluado en otras lenguas ni en variantes dialectales distintas.
- Riesgo de alucinacion y errores en audio ruidoso, acentos no representados o dominios tecnicos: no se han publicado tasas de error por dominio.
- No se dispone de informacion sobre sesgos por genero, edad o region dentro de la comunidad suajili.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datasets de entrenamiento (`google/fleurs`, `common_voice_17_0`, `alffa`); revisar las licencias de cada dataset.
- Las cifras de latencia (320 ms) y velocidad (52,2x) dependen del entorno del autor (CPU de portatil, 4 hilos, `beam=4`); no estan garantizadas en otros dispositivos.
- La mención a Whisper en la comparativa del autor (WER cercano al 48 %) no especifica configuracion ni prompt; los resultados de otros modelos en esa tabla no son independientemente verificables con la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/binarychase/tinyasr-sw
- Repositorio alternativo citado por el autor: https://huggingface.co/lapkeilabs/tinyasr-sw (referencia en la model card; no verificado)
- Anuncio y benchmarks: https://lapkeilabs.com/models/tinyasr-sw
- Studio en navegador (offline, WebAssembly): https://studio.lapkeilabs.com/tinyasr/swahili
- Leaderboard de ASR en suajili: https://huggingface.co/spaces/lapkeilabs/swahili-leaderboard
- Datasets citados: https://huggingface.co/datasets/google/fleurs , https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0 , dataset ALFFA (sin URL directa en la informacion disponible)
