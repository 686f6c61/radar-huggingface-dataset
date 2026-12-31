# ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF es la version cuantizada en formato GGUF del modelo Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, un modelo de sintesis de voz (text-to-speech) de la familia Qwen3 con arquitectura `Qwen3TTSForConditionalGeneration` y 1.733.157.888 parametros (1.92B segun la model card). La cuantizacion la realiza el usuario ggufvault mediante conversion estatica K-Quant con llama.cpp, generando ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M listos para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de desplegar localmente un sistema TTS de calidad sobre hardware modesto: el fichero Q4_K_M ocupa 1,20 GB y requiere aproximadamente 1,8 GB de RAM o VRAM, lo que permite ejecutarlo en GPUs de consumo e incluso en equipos sin GPU dedicada. Su relevancia actual radica en que combina una arquitectura de backbone LLM con un modulo de codec de audio a 12 Hz, habilitando voz personalizada ("CustomVoice") con control de prosodia, emociones y pausas sin depender de APIs en la nube.

La informacion disponible no detalla la longitud de contexto, los idiomas soportados ni datos de entrenamiento del modelo base; esta ficha refleja exclusivamente lo que consta en la model card y los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (qwen3_tts) |
| Parametros totales | 1.733.157.888 (metadatos Hub); 1.92B segun model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (static K-Quants via llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3TTSForConditionalGeneration`, identificada en los tags como `qwen3_tts`, que combina un backbone de tipo LLM con un modulo de codec de audio operado a 12 Hz. El pipeline declarado en el Hub es `text-generation`, aunque los tags indican explicitamente `text-to-speech`, lo que refleja que el modelo genera secuencias de tokens de audio a partir de texto y de una representacion de voz de referencia ("CustomVoice").

La cuantizacion se realiza con la herramienta llama.cpp mediante K-Quants estaticos. La calibracion emplea el corpus `audio_speech_probes`, descrito como "Audio-LLM & Neural TTS Prosody Corpus", compuesto por "Speech Prosody + Codec Dialogue + Anchor", con el proposito de calibrar TTS con backbone LLM con puntuacion natural del habla, etiquetas de emocion, pausas y cadencias de dialogo. Los parametros de calibracion indicados son `--chunks 40` y `--chunk 512`, equivalentes a unos 20.480 tokens de calibracion.

Los valores por defecto de muestreo del modelo fuente (`generation_config.json`) son `temperature=0.9`, `top_p=1.0`, `top_k=50` y `repetition_penalty=1.05`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) con voz personalizada, segun el nombre del modelo base (`CustomVoice`).
- Generacion de tokens de audio a 12 Hz mediante codec, con control de prosodia, puntuacion y pausas segun la calibracion del corpus `audio_speech_probes`.
- Soporte de etiquetas de emocion y cadencias de dialogo, segun la descripcion del corpus de calibracion.
- Formato de prompt ChatML con tokens de parada `<|im_end|>` y `<|im_start|>`.
- Soporte de tool calling / function calling en el formato de prompt documentado (bloque `<tools>` con JSON y respuesta `<tool_call>`).
- Compatibilidad con endpoints OpenAI (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingues: no disponible.
- Modo de razonamiento o vision: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede generar respuestas habladas con entonacion controlada gracias a las etiquetas de emocion y pausas del corpus de calibracion, integrándose en un pipeline de voz sobre llama.cpp u Ollama en infraestructura propia.
- Lectura de contenidos y audiolibros: la cuantizacion Q4_K_M (1,20 GB) permite generar narraciones por lotes en una GPU de consumo, con control de prosodia mediante puntuacion y marcas de pausa.
- Asistentes de voz locales en escritorio: al ejecutarse en LM Studio, Jan u Open WebUI con unos 1,8 GB de VRAM, es adecuado para asistentes offline en portatiles sin conexion a la nube.
- Generacion de avisos y locuciones para sistemas embebidos o domoticos: el bajo requisito de memoria (aproximadamente 2 GB en Q5_K_M) permite desplegarlo junto a otros servicios en un mismo equipo.
- Prototipado de agentes conversacionales con tool calling: el formato ChatML documentado incluye bloques `<tools>` y `<tool_call>`, lo que permite encadenar la generacion de voz con llamadas a funciones en un flujo de agente.
- Investigacion en TTS y codecs neuronales: los cuatro niveles de cuantizacion (Q8_0 a Q4_K_M) permiten estudiar la degradacion de calidad frente al modelo BF16 original en un mismo entorno.
- Generacion de dialogos con voces personalizadas: el sufijo `CustomVoice` del modelo base indica soporte para voces personalizadas, util en doblaje y simulacion de conversaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye afirmaciones cualitativas sobre la calidad de cada cuantizacion (por ejemplo, Q8_0 "practicamente indistinguible de BF16" y Q6_K con "retencion casi perfecta de razonamiento y codigo"), sin cifras objetivas.

## Requisitos de hardware

- VRAM/RAM minima por cuantizacion, segun la model card: Q8_0 unos 2,5 GB; Q6_K unos 2,1 GB; Q5_K_M unos 2,0 GB; Q4_K_M unos 1,8 GB.
- Tamano de fichero: Q8_0 1,85 GB; Q6_K 1,51 GB; Q5_K_M 1,35 GB; Q4_K_M 1,20 GB (aproximadamente 4,85 bits por peso en Q4_K_M).
- Cabe en GPU de consumo: si, en cualquier GPU con 3 GB o mas de VRAM (por ejemplo, GTX 1060 6 GB, RTX 3050, RTX 4060); tambien es viable en CPU con 2-3 GB de RAM libre.
- GPU recomendadas: no hay recomendaciones especificas en la informacion disponible; por tamano, cualquier GPU consumer moderna es suficiente y no se requiere A100 ni H100.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`), Ollama (`ollama run hf.co/ggufvault/...`), LM Studio, Jan y Open WebUI. El repo esta marcado como `endpoints_compatible`.
- Parametros de ejecucion sugeridos en la model card: `-ngl 99 -fa auto`, contexto de 8192 en el ejemplo de `llama-cli`, y muestreo `--temp 0.9 --top-p 1.0 --top-k 50 --repeat-penalty 1.05`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La unica comparativa objetiva posible es entre las propias cuantizaciones del repositorio:

| Version | Tamano | RAM/VRAM minima | Notas de la model card |
|---|---|---|---|
| Q8_0 | 1,85 GB | ~2,5 GB | Calidad maxima GGUF, practicamente indistinguible de BF16 |
| Q6_K | 1,51 GB | ~2,1 GB | Calidad muy alta, recomendada |
| Q5_K_M | 1,35 GB | ~2,0 GB | Calidad alta con huella equilibrada, recomendada |
| Q4_K_M | 1,20 GB | ~1,8 GB | Mejor relacion velocidad/calidad, la mas popular |

## Limitaciones y advertencias

- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento en idiomas distintos del que se uso en el entrenamiento; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en TTS el riesgo se traslada a prosodia incorrecta o pronunciacion erronea, no documentada.
- La longitud de contexto no esta especificada; el ejemplo de `llama-cli` usa `-c 8192`, pero no se confirma que sea el maximo del modelo.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice antes deproduccion.
- El pipeline declarado en el Hub es `text-generation`, no `text-to-speech`; las herramientas que seleccionen pipeline automaticamente pueden clasificar el modelo de forma incorrecta.
- Las cuantizaciones K-Quant son estaticas y calibradas con un corpus especifico de prosodia; la degradacion en voces o idiomas fuera de ese dominio no esta cuantificada.
- El repositorio tiene 0 likes y 1943 descargas en el momento de la consulta; es una cuantizacion de terceros (ggufvault), no oficial de Qwen.
- Los pesos pueden estar divididos en shards `00001-of-0000N.gguf`; hay que descargar todos y pasar solo el primer shard al runtime.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero Q4_K_M: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-CustomVoice-Q4_K_M.gguf
- Fichero Q5_K_M: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-CustomVoice-Q5_K_M.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-CustomVoice-Q6_K.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-CustomVoice-Q8_0.gguf
