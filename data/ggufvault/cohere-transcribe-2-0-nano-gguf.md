# ggufvault/cohere-transcribe-2.0-nano-GGUF

## Resumen
`ggufvault/cohere-transcribe-2.0-nano-GGUF` es una colección de cuantizaciones GGUF del modelo base CohereLabs/cohere-transcribe-2.0-nano, publicado por el usuario ggufvault. El modelo original es un sistema de reconocimiento automático del habla (ASR) y transcripción de audio de CohereLabs, empaquetado para su ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repositorio ofrece versiones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) con un tamaño de archivo que va desde los 0,06 GB de Q4_K_M hasta los 0,09 GB de Q8_0, lo que lo hace apto para equipos de consumo sin GPU dedicada.

El modelo destaca por combinar transcripción multilingüe (árabe, alemán, griego, inglés, español, francés, italiano y japonés, con plantilla Jinja2 que lista además coreano, neerlandés, polaco, portugués, vietnamita y chino) con generación de marcas de tiempo a nivel de palabra y alineación forzada. Su arquitectura `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`) y su tamaño de 456 millones de parámetros lo sitúan en el segmento nano, donde la latencia y la huella de memoria son prioritarias frente a la precisión máxima.

La relevancia actual reside en que permite desplegar un sistema de transcripción con marcas de tiempo y modo de transcripción configurable (verbatim o clean) completamente en local, sin depender de APIs en la nube, con licencia Apache 2.0 y compatibilidad con los principales runtimes de inferencia en CPU/GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CohereAsrV2ForConditionalGeneration (`cohere_asr_v2`) |
| Parametros totales | 456 M (83.901.440 segun metadatos de pesos completos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos); versiones iQuant IQ4_NL, IQ4_XS, IQ3_M en el repo hermano i1-GGUF |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja (segun ficha); la plantilla admite tambien ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); tamano del repo 0,3 GB |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura `cohere_asr_v2` (`CohereAsrV2ForConditionalGeneration`), un modelo de transcripción condicional autocodificador con plantilla de chat Jinja2 que condiciona la generación mediante tokens especiales como `<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>` (puntuación y mayúsculas), `<|verbatim|>`/`<|clean|>` (modo de transcripción) y `<|lang|>`/`<|unklang|>` (idioma o detección automática). El prompt exige exactamente un bloque de texto de usuario en cada conversación con los campos `language` y `transcript_mode`, lo que restringe la interacción a una petición de transcripción por turno.

Las cuantizaciones se generaron con llama.cpp mediante un corpus de calibración híbrido llamado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). Conviene señalar que dicho corpus está orientado a chat, tool calling, matemáticas y código, no a audio, por lo que la calibración no es específica para la tarea de ASR. No se han publicado datos sobre el dataset de entrenamiento del modelo base, el número de horas de audio utilizadas ni si hubo etapas de refinamiento con RLHF o DPO.

## Capacidades
- Transcripción de audio a texto (`automatic-speech-recognition`, `speech-recognition`, `transcription`).
- Generación de marcas de tiempo a nivel de palabra (`word-timestamps`).
- Alineación forzada (`forced-alignment`).
- Detección automática de idioma cuando el campo `language` es `None` (`unklang`), o selección explícita entre los idiomas admitidos.
- Dos modos de transcripción: `verbatim` (literal, manteniendo disfluencias y puntuación original) y `clean` (texto limpio y normalizado).
- Control de puntuación y mayúsculas mediante el token `<|pnc|>`.
- Soporte teórico de 14 idiomas en la plantilla Jinja2 (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh), con ocho documentados como soportados en la ficha.
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio generativo más allá de la transcripción.

## Casos de uso
- **Transcripción local de reuniones**: usar el modelo con Q4_K_M o Q8_0 en Ollama o llama.cpp para grabar reuniones y obtener texto con marcas de tiempo por palabra, sin enviar audio a servicios en la nube, con lo que se evitan problemas de privacidad y coste por minuto.
- **Subtitulado y accesibilidad**: emplear las marcas de tiempo a nivel de palabra y la alineación forzada para generar ficheros SRT/VTT sincronizados en vídeos corporativos o contenidos educativos; los 456 M de parámetros permiten procesar colas largas en CPU en batch.
- **Procesamiento por lotes de archivos de audio**: integrar el modelo en un pipeline con `llama.cpp` para transcribir grandes volúmenes de llamadas de atención al cliente en modo `clean` y alimentar un buscador o sistema de análisis de sentimiento.
- **Aplicaciones de escritorio offline**: empaquetar el GGUF con LM Studio o Jan en herramientas de notas de voz para periodistas o investigadores que trabajan sin conexión y necesitan transcripción multilingüe con detección automática de idioma.
- **Asistentes de voz con control local**: usar la salida de transcripción limpia como entrada de un LLM local posterior para flujos de voz-a-texto-a-acción en asistentes domésticos o entornos embebidos, aprovechando la baja huella de memoria (menos de 1 GB).
- **Alineación forzada para investigación lingüística**: utilizar la capacidad de forced-alignment para alinear transcripciones ya existentes con el audio y obtener tiempos por palabra, útil en estudios de fonética o evaluación de modelos ASR.
- **Transcripción multilingüe en soporte internacional**: atender grabaciones en árabe, alemán, griego, inglés, español, francés, italiano o japonés con una sola instancia del modelo y detección automática de idioma (`<|unklang|>`).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio cita la etiqueta `hf-asr-leaderboard` en sus metadatos, pero no incluye tablas con resultados (WER, BLEU, MMLU u otros) ni comparativas numéricas con modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia: entre aproximadamente 0,4 y 0,7 GB segun cuantizacion (la model card cita ~0,7 GB de RAM/VRAM minima para Q8_0 de 0,09 GB de archivo; Q4_K_M de 0,06 GB requiere menos).
- Memoria recomendada para ejecucion holgada: 1 GB de RAM/VRAM en todos los casos.
- GPU recomendadas: cualquier GPU consumer moderna sirve por exceso; RTX 3060, RTX 4060, Apple Silicon M1 o superiores ejecutan el modelo sin problemas. En GPU de datacenter (A100, H100) el modelo no aprovecha la capacidad, por lo que no se recomienda para ese hardware.
- Cabe en cualquier GPU consumer y en CPU sin GPU dedicada; el cuello de botella sera el procesamiento de audio y no el modelo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; los tags incluyen `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/cohere-transcribe-2.0-nano-GGUF | 456 M | no disponible | 8-14 (segun plantilla) | Apache 2.0 | GGUF, llama.cpp, Ollama, LM Studio |
| CohereLabs/cohere-transcribe-2.0-nano (base) | 456 M | no disponible | 8-14 (segun plantilla) | Apache 2.0 | Transformers, safetensors (no confirmado) |
| ggufvault/cohere-transcribe-2.0-nano-i1-GGUF | 456 M | no disponible | 8-14 (segun plantilla) | Apache 2.0 | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con otros modelos ASR como Whisper en la informacion proporcionada.

## Limitaciones y advertencias
- La model card del repositorio esta truncada en la seccion "Available Files" (solo se describen Q8_0 y Q4_K_M; Q6_K y Q5_K_M aparecen en el titulo pero sin tabla completa). Conviene verificar los tamanos exactos de los ficheros restantes antes de elegir una cuantizacion.
- Los tamanos de archivo (0,06-0,09 GB) son coherentes con un modelo de 456 M en cuantizaciones bajas, pero resultan pequenos para Q8_0 en un modelo de 456 M, lo que sugiere que el modelo base podria emplear pesos mayoritariamente int8 o una arquitectura compacta; no obstante, no se detalla en la informacion.
- La plantilla de chat impone exactamente un bloque de texto de usuario por conversacion; no admite historial multiturno real, solo una peticion de transcripcion seguida de la respuesta del asistente.
- El corpus de calibracion (chat, codigo, matematicas) no es especifico de audio, por lo que el efecto de la cuantizacion sobre el WER no esta validado; se recomienda medir el impacto real en el idioma y acento de destino.
- Riesgo de alucinacion en fragmentos de audio con ruido extremo, silencios prolongados o habla solapada, comportamiento tipico en modelos ASR de este tamano.
- El modelo no es un modelo de generacion de texto generico pese a que el pipeline declarado sea `text-generation`; su uso fuera de tareas de transcripcion puede producir salidas incoherentes.
- Licencia Apache 2.0: uso comercial permitido, pero conviene revisar la model card del modelo base para terminos adicionales que CohereLabs pudiera especificar.
- Los tags listan 8 idiomas, pero la plantilla Jinja2 valida contra 14; no se aclara si los idiomas adicionales tienen calidad similar.
- No se han publicado datos de latencia ni throughput; en produccion habra que medir con el hardware objetivo.

## Enlaces
- [Repositorio GGUF en Hugging Face](https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-GGUF)
- [Modelo base CohereLabs/cohere-transcribe-2.0-nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)
- [Repositorio iQuant hermano ggufvault/cohere-transcribe-2.0-nano-i1-GGUF](https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-i1-GGUF)
- [Perfil del autor ggufvault](https://huggingface.co/ggufvault)
- [Descarga Q8_0](https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-GGUF/blob/main/cohere-transcribe-2.0-nano-Q8_0.gguf)
- [Descarga Q4_K_M](https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-GGUF/resolve/main/cohere-transcribe-2.0-nano-Q4_K_M.gguf)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
