# ggufvault/cohere-transcribe-2.0-GGUF

## Resumen

`ggufvault/cohere-transcribe-2.0-GGUF` es una coleccion de pesos cuantizados en formato GGUF del modelo `CohereLabs/cohere-transcribe-2.0`, un sistema de reconocimiento automatico del habla (ASR) desarrollado por Cohere Labs. La cuantizacion la realiza el usuario ggufvault mediante `llama.cpp` con el metodo de K-Quants estaticos, generando variantes Q8_0, Q6_K, Q5_K_M y Q4_K_M listas para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base emplea la arquitectura `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`), con aproximadamente 2,15 mil millones de parametros (151.024.640 segun los metadatos de pesos del Hub), y esta orientado a transcripcion de audio con marcas de tiempo por palabra, alineacion forzada y modo de transcripcion configurable (verbatim o clean). Su relevancia actual reside en que ofrece transcripcion multilingue en ocho idiomas declarados en el Hub (ar, de, el, en, es, fr, it, ja) —con una plantilla de chat que admite catorce idiomas adicionales— bajo licencia Apache 2.0, y en que los GGUF permiten ejecutarlo en hardware de consumo sin GPU dedicada de gran capacidad.

Esta ficha cubre la variante GGUF de ggufvault, no el modelo original de Cohere Labs. Conviene tener presente que la model card de esta cuantizacion esta mayoritariamente centrada en el proceso de conversion y en la plantilla Jinja, y aporta muy poca informacion sobre datos de entrenamiento, benchmarks o requisitos detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CohereAsrV2ForConditionalGeneration (`cohere_asr_v2`) |
| Parametros totales | 2,15B (151.024.640 segun metadatos de pesos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja (Hub); la plantilla admite ademas ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

Datos adicionales: tamano del repositorio 0,5 GB; tamano de fichero Q8_0 0,16 GB; Q4_K_M 0,10 GB; pipeline declarado `text-generation`; libreria `transformers`; etiquetas de pipeline `automatic-speech-recognition`, `speech-recognition`, `transcription`, `word-timestamps`, `forced-alignment`; token EOS `<|endoftext|>`; plantilla Jinja copiada del modelo base (1920 caracteres, compatible con `--jinja`).

## Arquitectura y entrenamiento

La arquitectura declarada es `CohereAsrV2ForConditionalGeneration`, correspondiente al identificador interno `cohere_asr_v2`. Se trata de un modelo de generacion condicional orientada a ASR, con un prompt de decodificador estructurado mediante tokens especiales: `<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>`, seguidos de un token de modo de transcripcion (`<|verbatim|>` o `<|clean|>`) y un token de idioma (`<|en|>`, `<|es|>`, etc.) o `<|unklang|>` para deteccion automatica. La salida del asistente se cierra con `<|endoftext|>`. La plantilla exige exactamente un bloque de texto de usuario por conversacion que contenga los campos `language` y `transcript_mode`; en caso contrario lanza una excepcion.

La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta el proceso de cuantizacion: calibracion con el corpus `bartowski_v6` (mezcla hibrida de chat, tool calling, codigo y cadena de pensamiento), compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). Esta calibracion es generica y no especifica de audio, lo que es un caveat relevante para la fidelidad de la cuantizacion en tareas ASR.

## Capacidades

- Transcripcion automatica del habla (ASR) multilingue en los idiomas declarados.
- Marcas de tiempo a nivel de palabra (`word-timestamps`) y alineacion forzada (`forced-alignment`).
- Dos modos de transcripcion: `verbatim` (transcripcion literal) y `clean` (transcripcion limpia).
- Deteccion automatica de idioma mediante el token `<|unklang|>` cuando no se especifica idioma.
- Control explicito del idioma de salida mediante tokens de idioma en la plantilla.
- Compatibilidad con plantillas Jinja (`--jinja`) en llama.cpp.
- Despliegue en runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Etiquetado del Hub como `conversational` y `endpoints_compatible`.
- No se documentan en la informacion disponible capacidades de vision, audio de salida, tool calling ni agentes multi-paso.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo recibe audio y devuelve texto con marcas de tiempo por palabra, lo que permite generar actas sincronizadas y localizar intervenciones concretas en la grabacion.
- Subtitulado automatico: el modo `clean` produce texto legible y las marcas de tiempo por palabra facilitan la generacion de ficheros de subtitulos alineados con el audio.
- Alineacion forzada de transcripciones existentes: la capacidad de `forced-alignment` permite sincronizar un texto ya transcrito con el audio original, util en doblaje y verificacion de calidad.
- Atencion al cliente con analisis de llamadas: al soportar ocho idiomas declarados (y catorce en la plantilla), se puede transcribir y clasificar conversaciones telefonicas multilingues en un mismo pipeline.
- Despliegue en local sin GPU de datacenter: las variantes Q4_K_M (0,10 GB) y Q8_0 (0,16 GB) caben en equipos de consumo con menos de 1 GB de RAM/VRAM, lo que permite transcripcion en portatiles y estaciones de trabajo modestas.
- Integracion en aplicaciones de escritorio y asistentes locales: al ser GGUF compatible con Ollama, LM Studio y Jan, se puede incrustar en herramientas de notas de voz o dictado sin enviar audio a servicios en la nube.
- Procesamiento por lotes de archivos de audio en servidores: mediante llama.cpp se pueden transcribir carpetas completas de grabaciones con un consumo de memoria muy reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta cuantizacion no incluye metricas de WER, MMLU ni de ningun otro conjunto de evaluacion, pese a estar etiquetada con `hf-asr-leaderboard`. Tampoco se aportan datos de latencia o throughput.

## Requisitos de hardware

- VRAM/RAM minima estimada segun la model card: aproximadamente 0,8 GB para Q8_0; el resto de variantes (Q6_K, Q5_K_M, Q4_K_M) tienen requisitos inferiores, con Q4_K_M en 0,10 GB de fichero.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con al menos 1 GB de VRAM libre, y tambien en CPU.
- GPU recomendadas: no se especifican en la informacion disponible; por el tamano del modelo, cualquier GPU consumer (por ejemplo, serie RTX 30/40) es sobrada, y no se requiere A100 ni H100.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repositorio tambien declara compatibilidad con `transformers` y `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas como Whisper u otros sistemas ASR. Los unicos datos objetivos disponibles son los del propio modelo: 2,15B parametros, licencia Apache 2.0, ocho idiomas declarados en el Hub y cuantizaciones GGUF de 0,10 a 0,16 GB.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| cohere-transcribe-2.0 (GGUF) | 2,15B | no disponible | Apache 2.0 | GGUF |
| Alternativas ASR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card de esta cuantizacion no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de calidad por idioma.
- La calibracion de las cuantizaciones usa un corpus generico de chat, codigo y matematicas, no especifico de audio; esto puede afectar a la fidelidad de los pesos cuantizados en tareas ASR respecto al modelo base en BF16.
- El pipeline declarado en el Hub es `text-generation`, aunque las etiquetas y la arquitectura corresponden a ASR; conviene verificar la integracion real con `transformers` y con llama.cpp antes de usarlo en produccion.
- La plantilla Jinja exige exactamente un bloque de texto de usuario con `language` y `transcript_mode`; un uso incorrecto provoca una excepcion.
- Los idiomas del Hub son ocho (ar, de, el, en, es, fr, it, ja), pero la plantilla admite catorce; no hay informacion sobre la calidad relativa entre ellos.
- No se documenta longitud de contexto, por lo que no se puede garantizar el procesamiento de audios largos sin segmentacion previa.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una cuantizacion de terceros conviene revisar tambien las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/cohere-transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variantes iMatrix iQuants: https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero Q4_K_M: https://huggingface.co/ggufvault/cohere-transcribe-2.0-GGUF/resolve/main/cohere-transcribe-2.0-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/cohere-transcribe-2.0-GGUF/resolve/main/cohere-transcribe-2.0-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
