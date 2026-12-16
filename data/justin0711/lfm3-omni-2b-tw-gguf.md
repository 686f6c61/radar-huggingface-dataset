# justin0711/LFM3-Omni-2B-TW-GGUF

## Resumen

LFM3-Omni-2B-TW-GGUF es la distribucion cuantizada en formato GGUF del modelo LFM3-Omni-2B-TW, un modelo multimodal any-to-any de 1.728 millones de parametros derivado de LiquidAI/LFM3-Omni-2B y ajustado por el usuario justin0711 para chino tradicional de Taiwan, con ASR de acento taiwanes y TTS de doble voz (femenina y masculina). El modelo procesa y genera texto, imagen y audio (entrada y salida de voz a 24 kHz), lo que lo convierte en una solucion completa para interacciones habladas en local.

El repositorio publica 19 archivos GGUF: 12 cuantizaciones del modelo principal (desde BF16 hasta Q2_K) y 7 del proyector multimodal (`mmproj`), que empaqueta el codificador visual, el codificador de audio, el Depthformer y el vocoder de 24 kHz. Esta orientado a inferencia local en CPU o GPU mediante `llama.cpp` a partir de la version b11960 (v0.8.0), lo que permite desplegar un asistente conversacional multimodal en equipos de consumo sin depender de la nube.

Su relevancia actual radica en que combina un modelo omni de 2B con cuantizacion de bajo peso (la pareja recomendada Q4_K_M + mmproj Q8_0 ocupa unos 1,5 GB) y soporte nativo de tool calling y conversacion por voz en tiempo real via `llama-server` (`/tts` y `/v1/realtime`). La licencia es lfm1.0, con restricciones que deben revisarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any con Depthformer y codec de audio de 24 kHz (arquitectura interna no detallada en la model card) |
| Parametros totales | 1.728.801.600 (1,73 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_M, Q2_K (modelo principal); BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 (mmproj) |
| Idiomas soportados | zh (chino tradicional de Taiwan) y en |
| Licencia | lfm1.0 (`license: other`) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-Omni-2B, un modelo omni de 2B parametros con capacidad any-to-any (procesa y genera texto, imagen y audio). Sobre esa base, justin0711 realizo un ajuste fino orientado a chino tradicional de Taiwan, con ASR de acento taiwanes y TTS de dos voces (femenina y masculina). El repositorio GGUF no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos figuran como no disponibles.

La innovacion tecnica destacable es el empaquetado multimodal en archivos `mmproj` separados que incluyen el codificador visual, el codificador de audio, el Depthformer y el vocoder de 24 kHz. Esto permite cargar el modelo principal y el proyector de forma independiente, ajustando el peso de cada componente segun la precision deseada. Ademas, los parametros de muestreo especificos de TTS (`audio_temperature=0.4`, `audio_repetition_penalty=1.2`) estan escritos en los metadatos del GGUF. El modelo es de tipo no razonador: la model card recomienda ejecutarlo con `--reasoning off` y `--temp 0` para texto y modo servidor.

## Capacidades

- Generacion de texto conversacional en chino tradicional y en ingles.
- Reconocimiento automatico de voz (ASR) con acento taiwanes mediante el proyector multimodal.
- Sintesis de voz (TTS) a 24 kHz con dos voces seleccionables: femenina y masculina.
- Comprension de imagenes (vision) con preguntas y respuestas sobre el contenido visual.
- Interaccion any-to-any: entrada de audio, imagen o texto y salida de texto o audio.
- Soporte de tool calling y function calling a traves de `llama-server`.
- Conversacion por voz en tiempo real mediante el endpoint WebSocket `/v1/realtime` de `llama-server`.
- Conversacion multi-turno con modo de chat (tag `conversational`).
- Capacidad multilingue limitada a chino tradicional de Taiwan e ingles.
- No dispone de modo de razonamiento explicito (modelo no razonador).

## Casos de uso

- Atencion al cliente en chino tradicional de Taiwan: el modelo gestiona conversaciones multi-turno por texto y voz mediante `llama-server` y el endpoint `/v1/realtime`, con ASR y TTS integrados en un unico modelo de 1,5 GB.
- Asistentes de voz en movil o dispositivos de bajo consumo: la combinacion Q4_0 + mmproj Q4_0 (unos 1,2 GB) cabe en telefonos y equipos ARM, permitiendo ASR, respuesta y TTS completamente en local.
- Accesibilidad para personas con discapacidad visual: el modelo describe imagenes (vision) y responde por voz (TTS), lo que permite construir un lector de entorno en tiempo real sobre hardware de consumo.
- Transcripcion de audio en taiwanes: el ASR ajustado al acento de Taiwan puede integrarse en flujos de transcripcion de reuniones o llamadas usando `llama-cli --audio` con el prompt de sistema `Perform ASR in Chinese.`
- Generacion de audiolibros o locuciones: `llama-tts` permite sintetizar texto en chino tradicional con voz femenina o masculina a 24 kHz, util para contenidos en taiwanes.
- Automatizacion con agentes y tool calling: `llama-server` expone una API compatible con OpenAI, de modo que el modelo puede invocar funciones externas en pipelines de automatizacion con respuestas de texto o voz.
- Prototipado de interfaces conversacionales multimodales: investigadores pueden evaluar el comportamiento any-to-any (audio, imagen, texto) en un modelo pequeno y cuantizado antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card menciona una comparativa de muestras de audio entre `LiquidAI/LFM3-Omni-2B` (base) y `LFM3-Omni-2B-TW` evaluadas con `faster-whisper large-v3`, pero la tabla se corta en la informacion disponible y no se publican resultados numericos completos de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,7 GB (Q2_K solo) y 3,2 GB (BF16 solo) para el modelo principal; el proyector multimodal anade entre 0,25 GB (Q4_0) y 0,88 GB (BF16/F16). La pareja recomendada Q4_K_M + mmproj Q8_0 suma aproximadamente 1,5 GB.
- GPU recomendadas: no se especifican modelos concretos en la documentacion; por tamano, el modelo cabe en cualquier GPU consumer con 2 GB o mas de VRAM libre.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con memoria compartida suficiente.
- Opciones de despliegue: `llama.cpp` b11960 (v0.8.0) o superior con `llama-server`, `llama-cli` y `llama-tts`. La model card indica que LM Studio, Ollama y versiones antiguas de `llama.cpp` (< b11960) no soportan la salida de voz end-to-end, aunque pueden ejecutar texto y comprension multimodal.
- Latencia y throughput estimados: no disponibles. La model card indica que se realizo una prueba completa en CPU con la build b13358, pero no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-TW-GGUF | 1,73 mil millones | No disponible | Texto, vision, ASR, TTS, tool calling | lfm1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-Omni-2B | No disponible | No disponible | Texto, vision, audio (base sin ajuste a Taiwan) | No disponible | Hugging Face |
| LFM3-Omni-2B-TW (no GGUF) | 1,73 mil millones | No disponible | Texto, vision, ASR, TTS (pesos originales) | lfm1.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base para una comparativa cuantitativa mas amplia.

## Limitaciones y advertencias

- Modelo no razonador: la model card recomienda ejecutarlo con `--reasoning off` y `--temp 0`; no debe esperarse razonamiento multi-paso complejo.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como modelo de 2B, la fiabilidad factica es limitada.
- Cobertura de idiomas restringida a chino tradicional de Taiwan e ingles; no se garantiza un buen rendimiento en otros idiomas.
- Las cuantizaciones Q3_K_M y Q2_K degradan la calidad del chino tradicional; Q2_K se describe como solo para experimentacion.
- La salida de voz end-to-end requiere `llama.cpp` b11960 o superior y un frontend compatible (`llama-server` o `llama-tts`); `llama-cli` no genera audio directamente.
- Es obligatorio cargar el archivo `mmproj` correspondiente para ASR, TTS o vision; sin el, solo funciona el texto.
- En `llama-cli`, la opcion `--image` separa rutas por comas, por lo que las rutas de imagen no deben contener comas.
- Licencia lfm1.0 (`license: other`): deben revisarse las restricciones de uso comercial antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion de la comunidad es inexistente.
- La longitud de contexto no esta documentada, lo que impide planificar conversaciones largas con garantias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/justin0711/LFM3-Omni-2B-TW-GGUF
- Modelo base ajustado: https://huggingface.co/justin0711/LFM3-Omni-2B-TW
- Modelo original: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Sumas de verificacion SHA256: https://huggingface.co/justin0711/LFM3-Omni-2B-TW-GGUF/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/justin0711/LFM3-Omni-2B-TW-GGUF/blob/main/LICENSE
