# mochiexists528/pocket-tts-dutch-coreml

## Resumen
Pocket TTS Dutch Core ML es un paquete de sintesis de voz (text-to-speech) en neerlandes derivado de Pocket TTS de Kyutai, convertido al formato Core ML para su ejecucion en el ecosistema Apple (Neural Engine y GPU). Lo publica el equipo Local AI Cat bajo el identificador mochiexists528, no Kyutai: los pesos son los originales de Kyutai sin modificar salvo la conversion de formato. El modelo base es kyutai/pocket-tts, en concreto su paquete de idioma `languages/dutch`, con 6 capas y salida de audio a 24 kHz.

La relevancia de esta ficha es practica: permite ejecutar TTS en neerlandes de forma nativa en dispositivos Apple mediante la libreria FluidAudio, sin depender de Python ni de PyTorch en tiempo de inferencia. El repositorio ocupa 0,8 GB e incluye grafos Core ML compilados, un decodificador de audio Mimi y los ficheros de constantes (tokenizador, tabla de embeddings de texto y 27 voces, entre ellas la voz `daan`).

Se trata de un modelo pequeno y especializado: no es un LLM ni un modelo multimodal general, sino un sintetizador con arquitectura FlowLM y decodificador de flujo LSD, pensado para baja latencia en dispositivo. La licencia es CC-BY-4.0 y exige atribucion a Kyutai por los pesos y las voces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlowLM (transformer de 6 capas) con decodificador de flujo LSD de 8 pasos y decodificador de audio Mimi |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo opera por frames de 80 ms; el prefill combina voz y texto) |
| Tipos de cuantizacion | fp16 (grafos principales); int8 no incluido en este paquete |
| Idiomas soportados | neerlandes (nl) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Core ML (`.mlmodelc`), safetensors para las voces, binarios para constantes |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura de Pocket TTS de Kyutai: un transformer FlowLM de 6 capas que genera un frame de audio cada 80 ms, un decodificador de flujo LSD de 8 pasos fusionado y un decodificador de audio Mimi. La salida es audio a 24 kHz. El paquete Core ML reorganiza estos componentes en grafos separados: `cond_prefill` (prefill de voz y texto en una llamada, en GPU), `flowlm_step` (un paso por frame, fp16), `flow_decoder_fused` (decodificador LSD fusionado, en Neural Engine) y `mimi_decoder` (decodificador de audio, en CPU), ademas de variantes `_ane` en rango 4 para el Neural Engine.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus neerlandes ni si hubo RLHF o DPO; la model card no lo detalla. La innovacion tecnica destacable es el propio proceso de conversion: los grafos v2.1 de FluidInference son identicos entre los paquetes de 6 capas (aleman, italiano, ingles), de modo que el paquete neerlandes se genera sustituyendo cada peso del paquete aleman por el tensor correspondiente del checkpoint neerlandes de Kyutai, con mapeo identidad, transposicion o corte de filas. La verificacion se hizo reproduciendo el paquete italiano publicado por FluidInference byte a byte.

## Capacidades
- Sintesis de voz en neerlandes a partir de texto, con salida de audio a 24 kHz.
- Seleccion de voz entre 27 voces compartidas, incluida la voz `daan`.
- Prefill combinado de voz y texto en una sola llamada, lo que reduce el numero de invocaciones por sintesis.
- Ejecucion en dispositivo Apple con reparto entre GPU (prefill), Neural Engine (decodificador de flujo) y CPU (decodificador Mimi).
- Integracion con FluidAudio mediante `PocketTtsLanguage.dutch` y la API `PocketTtsManager`.
- No incluye clonacion de voz en vivo: el paquete omite `mimi_encoderv3`, necesario para esa funcion.
- No incluye la variante int8 de FlowLM (`flowlm_stepv2`) ni el paquete `pocket_state` (`.aneState`).
- No es un modelo de texto, razonamiento, codigo ni vision; no soporta tool calling ni agentes.

## Casos de uso
- Lectura por voz de interfaces iOS y macOS: el modelo sintetiza cadenas en neerlandes en dispositivo con latencia de frame de 80 ms, adecuado para avisos y navegacion por menus sin conexion a red.
- Accesibilidad para usuarios neerlandeses: conversion de texto a voz para lectores de pantalla y sistemas de asistencia, con 27 voces disponibles para elegir timbre.
- Asistentes de voz locales: integracion en apps Swift mediante FluidAudio para respuestas habladas en conversaciones de corta duracion, sin enviar texto a servidores externos.
- Aprendizaje de idiomas: generacion de pronunciacion neerlandesa de frases y vocabulario con la voz `daan`, util en apps de practica de idiomas.
- Audiolibros y contenido breve: sintesis de parrafos en neerlandes para podcasts o notas de voz, dado el tamano reducido del paquete (0,8 GB) y su ejecucion en dispositivo.
- Sistemas de navegacion y automocion con Apple CarPlay: instrucciones de voz en neerlandes generadas localmente, con independencia de la conectividad.
- Prototipado de TTS multilingue en Apple: el paquete sirve como referencia para anadir otros idiomas de Pocket TTS al pipeline de FluidAudio.

## Benchmarks y rendimiento
La model card incluye una prueba de paridad de lectura (read-back) sobre seis frases en neerlandes con la voz `daan`, comparando este paquete con el `pocket-tts` de PyTorch de Kyutai (temperatura 0,3) y transcribiendo ambos con Whisper large-v3-turbo en modo `nl`:

| Metrica | Core ML (este paquete) | PyTorch (Kyutai) |
|---|---|---|
| WER en seis frases | 0,0 | 0,0 |
| Duracion de audio generada | 22,3 s | 23,4 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a un modelo TTS.

## Requisitos de hardware
- VRAM estimada: no disponible; el modelo se ejecuta en dispositivo Apple y no usa VRAM de GPU dedicada.
- GPU y aceleradores recomendados: GPU integrada de Apple para `cond_prefill`, Neural Engine para `flow_decoder_fused` y variantes `_ane`, y CPU para `mimi_decoder`. La conversion se comprobo contra iOS 18 y macOS 15.
- Cabe en hardware de consumo Apple (iPhone, iPad, Mac con Apple Silicon); no requiere GPU NVIDIA ni CUDA.
- Despliegue: Core ML mediante FluidAudio (rama `claude/pocket-dutch-20261209` del fork `atlas-open-sources/FluidAudio`). No esta pensado para vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: no se publican cifras de latencia por frame ni de RTF; la unica medida disponible es la duracion total de audio en la prueba de paridad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket TTS Dutch Core ML (este) | no disponible (6 capas) | no disponible | nl | CC-BY-4.0 | Core ML, via FluidAudio |
| FluidInference/pocket-tts-coreml | no disponible (6 capas) | no disponible | aleman, italiano, ingles | no disponible en la informacion | Core ML, via FluidAudio |
| kyutai/pocket-tts (original) | no disponible (6 capas) | no disponible | varios, incluido nl | CC-BY-4.0 | PyTorch, Hugging Face |

La diferencia principal frente a las alternativas es el idioma: FluidInference no publica paquete neerlandes y el original de Kyutai requiere PyTorch. No se dispone de datos de rendimiento comparativo entre estos tres paquetes mas alla de la paridad descrita.

## Limitaciones y advertencias
- Solo soporta neerlandes; no hay capacidades multilingues en este paquete.
- No incluye clonacion de voz en vivo (`mimi_encoderv3` omitido) ni la variante int8 de FlowLM; debe usarse fp16 con colocacion `.gpu` o `.ane`.
- Requiere una version modificada de FluidAudio (`PocketTtsLanguage.dutch` no existe en la version principal); sin ese fork la integracion no funciona directamente.
- Riesgo de alucinacion acustica y de errores de pronunciacion en textos con nombres propios, siglas o prestamos; no hay evaluacion publicada fuera de las seis frases de paridad.
- La licencia CC-BY-4.0 permite uso comercial pero exige atribucion a Kyutai por los pesos y las voces; el autor de la conversion es Local AI Cat.
- El modelo no fue entrenado por el publicador: cualquier problema de calidad en neerlandes procede del checkpoint original de Kyutai.
- No apto para tareas de texto, razonamiento o codigo; es exclusivamente un sintetizador de voz.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/mochiexists528/pocket-tts-dutch-coreml
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Espejo sin clonacion de voz: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Repositorio de Pocket TTS: https://github.com/kyutai-labs/pocket-tts
- Pull request de idioma neerlandes: https://github.com/kyutai-labs/pocket-tts/pull/326
- FluidAudio: https://github.com/FluidInference/FluidAudio
- Paquete Core ML de referencia: https://huggingface.co/FluidInference/pocket-tts-coreml
- Fork con soporte neerlandes: https://github.com/atlas-open-sources/FluidAudio (rama `claude/pocket-dutch-20261209`)
