# batiai/Apriel-Voice-27B-GGUF

## Resumen

Apriel Voice 27B es un modelo de comprensión del habla desarrollado por ServiceNow AI que combina un codificador de audio Whisper large-v3 con el modelo de lenguaje Gemma 4 26B-A4B (arquitectura MoE con 4B de parámetros activos). El modelo recibe audio como entrada y produce texto y llamadas a herramientas como salida, lo que permite construir asistentes de voz que no solo transcriben, sino que razonan sobre lo escuchado y ejecutan acciones. Los pesos originales se publican bajo licencia MIT.

Esta ficha cubre la versión GGUF publicada por batiai, una cuantización del modelo original orientada a ejecución local con llama.cpp. Incluye los archivos Q4_K_M (16,0 GiB), IQ4_XS (13,3 GiB) y el proyector multimodal `mmproj` en BF16 (1,3 GiB), necesario para procesar audio. La cuantización se generó con una matriz de importancia (imatrix) de 200 fragmentos a partir de los pesos BF16 oficiales.

La relevancia de esta versión radica en que permite ejecutar un modelo de voz de 26B parámetros en hardware de consumo de 24 GB o más, con una calidad que, según las pruebas del autor de la cuantización, iguala a Q8_0 en reconocimiento de habla coreana. Requiere un parche menor sobre llama.cpp (35 líneas, solo en `tools/mtmd`) para corregir un fallo de padding y adaptar el procesador de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Gemma 4 26B-A4B) con codificador de audio Whisper large-v3 y proyector Ultravox |
| Parametros totales | 25.971.339.550 (aproximadamente 26B) |
| Parametros activos | 4B (aproximadamente, según arquitectura A4B) |
| Longitud de contexto | Hasta 16.384 tokens en la invocación de ejemplo; máximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS (publicadas); IQ3_XXS probada pero no publicada; mmproj en BF16 |
| Idiomas soportados | en, ko, ja, zh, fr, de, es |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), más `mmproj` GGUF para el codificador de audio |
| Tamano del repo | 33,0 GB |
| Pipeline | audio-text-to-text |
| Entrada | Audio (WAV 16 kHz mono) y texto; sin soporte de imagen |

## Arquitectura y entrenamiento

El modelo sigue un diseño modular: un codificador de audio Whisper large-v3 procesa la señal de voz y un proyector tipo Ultravox la alinea con el espacio de embeddings del modelo de lenguaje Gemma 4 26B-A4B, un transformer con mezcla de expertos (MoE) que activa aproximadamente 4B parámetros por token. Esta combinación permite que el modelo "escuche" y razone sobre el contenido hablado usando la misma pila de lenguaje que un LLM de texto.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El autor de la cuantización señala que el procesador de Apriel realiza tres operaciones específicas: codifica solo los fotogramas de audio reales (en lugar de una ventana de 30 segundos rellenada con ceros), añade 3 segundos de silencio ante clips de menos de 2 segundos y envuelve el audio con las etiquetas de audio correspondientes. La versión GGUF incorpora además un modo de razonamiento (thinking) que se puede activar o desactivar mediante `enable_thinking` en el template de chat.

## Capacidades

- Transcripción de voz en el idioma original del audio.
- Traducción de habla entre los siete idiomas soportados.
- Respuesta a preguntas formuladas oralmente.
- Llamadas a funciones y herramientas (function calling / tool use) a partir de audio o texto.
- Razonamiento multi-paso con modo thinking activable.
- Generación de texto y razonamiento general (hereda capacidades de Gemma 4).
- Comprensión de audio de dominio general, incluyendo llamadas telefónicas de 8 kHz.
- Salida exclusivamente de texto: no genera audio; requiere un sistema TTS externo para respuestas habladas.
- Sin capacidad de visión en estos archivos (solo se incluye el codificador de audio).

## Casos de uso

- Asistentes de voz locales: el modelo transcribe la consulta, razona y responde en texto en una sola pasada, lo que permite construir un asistente por voz completamente en local emparejándolo con un motor TTS.
- Automatización de atención al cliente telefónica: con soporte para audio de 8 kHz y buena precisión en dominio de call center (CER de 11,45 % en Q4_K_M), puede transcribir y clasificar llamadas o disparar acciones mediante tool calling.
- Ejecución de comandos por voz con herramientas: el modelo puede interpretar una petición hablada y emitir una llamada estructurada, como `get_weather({"city":"부산"})`, integrándose en pipelines de agentes.
- Transcripción y traducción multilingüe: útil para actas de reuniones o subtitulado en entornos con inglés, coreano, japonés, chino, francés, alemán y español.
- Procesamiento de reuniones y conversaciones: con contexto de hasta 16K tokens y buen rendimiento en dominios de reunión (CER de 16,95 % en Q4_K_M), puede resumir o extraer acciones de grabaciones.
- Despliegue en hardware de consumo: al caber en 24 GB de VRAM o memoria unificada, permite prototipar asistentes de voz en estaciones de trabajo con GPU consumer o Macs de gama alta sin depender de la nube.
- Investigación en interfaces voz-acción: sirve como banco de pruebas para estudiar la cadena audio → razonamiento → tool call de extremo a extremo.

## Benchmarks y rendimiento

El autor de la cuantización publica pruebas propias sobre llama.cpp parcheado en una RTX 6000 Ada. No se dispone de resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

Rendimiento de generación de texto (GPU, no Mac):

| Metrica | Q4_K_M | IQ4_XS |
|---|---|---|
| Velocidad tg128 | 199,9 tok/s | 214,0 tok/s |
| Coreano (greedy / t=0.7) | 100 % / 97,0 % Hangul | 100 % / 97,2 % Hangul |
| Aritmetica 17 × 23 | 391 | 391 |
| Tool call (texto) | correcto | correcto |

Reconocimiento de habla coreano, CER % (500 clips por dominio, 250 para Zeroth):

| Dominio | Q8_0 | Q4_K_M | IQ4_XS |
|---|---:|---:|---:|
| KsponSpeech clean | 14,98 | 15,25 | 16,07 |
| KsponSpeech other | 15,44 | 15,40 | 15,74 |
| Reuniones | 16,77 | 16,95 | 16,08 |
| Conversacion | 4,43 | 4,52 | 4,38 |
| Call center, 8 kHz | 11,51 | 11,45 | 11,80 |
| Zeroth (habla leida) | 3,06 | 3,11 | 3,37 |

Q4_K_M queda dentro del ruido respecto a Q8_0. IQ3_XXS perdió hasta 6 puntos y no se publicó. Un clip de reunión entró en bucle de repetición tanto en Q8_0 como en Q4_K_M, coherente con la advertencia sobre audio largo de la model card original.

## Requisitos de hardware

- VRAM estimada: 16,0 GiB para Q4_K_M y 13,3 GiB para IQ4_XS, más 1,3 GiB del `mmproj` en BF16.
- GPU recomendadas: RTX 6000 Ada (mediciones del autor), A100, H100 para mayor throughput; RTX 4090 (24 GB) suficiente para Q4_K_M.
- Consumer GPU: cabe en GPUs de 24 GB o más. El autor advierte que 16 GB es insuficiente para IQ4_XS al sumar el codificador de audio.
- Apple Silicon: 24 GB o más de memoria unificada para Q4_K_M; la velocidad en Apple Silicon no se ha medido.
- Despliegue: llama.cpp (requiere parche de 35 líneas sobre la versión `aace1f59` del 2026-12-07), servidor compatible con la API de OpenAI (`llama-server`). No se mencionan vLLM, TGI ni Ollama.
- Throughput medido: 199,9 tok/s (Q4_K_M) y 214,0 tok/s (IQ4_XS) en generación de texto sobre RTX 6000 Ada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Notas |
|---|---|---|---|---|---|
| Apriel Voice 27B (esta ficha) | 26B (4B activos) | hasta 16K en ejemplo | Audio + texto | MIT | Tool calling desde voz |
| Whisper large-v3 | ~1,55B | 30 s por ventana | Audio | MIT | Solo transcripción, sin razonamiento ni tool use |
| batiai/batisay-ko-large | no disponible | no disponible | Audio | no disponible | ASR coreano especializado; CER 5-8 % frente a 15 % de Apriel en los mismos dominios |

La comparación con batisay-ko-large procede de las propias notas del autor de la cuantización: para transcripción pura de coreano, un ASR especializado es más preciso; la ventaja de Apriel es comprender el habla y actuar sobre ella. No se dispone de comparativas con otros modelos voz-texto de gran tamaño en la información proporcionada.

## Limitaciones y advertencias

- No funciona con llama.cpp sin parche: la versión sin modificar aborta toda entrada de audio tipo Ultravox por un fallo de padding y no replica el procesamiento de audio del modelo original.
- Sin soporte de imágenes en estos archivos: solo se incluye el codificador de audio.
- No genera audio: la salida es texto, por lo que un asistente por voz necesita un TTS externo.
- Riesgo de bucles de repetición en audio largo, observado en al menos un clip de reunión tanto en Q8_0 como en Q4_K_M.
- La cuantización IQ3_XXS degrada la precisión hasta 6 puntos de CER y no se publicó.
- No se han probado de extremo a extremo la cadena voz → tool call, las grabaciones largas ni la velocidad en Apple Silicon.
- Para transcripción pura de coreano, modelos ASR especializados superan su precisión en varios dominios.
- Riesgo de alucinación inherente a los modelos de lenguaje; conviene validar las llamadas a herramientas antes de ejecutarlas en producción.
- Sesgos específicos no documentados en la información disponible.
- La licencia MIT del modelo base permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los componentes (Whisper, Gemma) en el despliegue final.

## Enlaces

- Repositorio GGUF: https://huggingface.co/batiai/Apriel-Voice-27B-GGUF
- Modelo original: https://huggingface.co/ServiceNow-AI/Apriel-Voice-27B-preview
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BatiFlow: https://flow.bati.ai
- Modelo ASR coreano de referencia: https://huggingface.co/batiai/batisay-ko-large
- Script de conversión: `scripts/runtime/apriel-voice-convert.p` (referenciado en la model card, ruta incompleta en la información disponible)
