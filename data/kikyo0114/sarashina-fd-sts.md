# kikyo0114/Sarashina-FD-STS

## Resumen

Sarashina-FD-STS es un modelo experimental de diálogo de voz a voz en japonés con arquitectura full-duplex, desarrollado por el usuario kikyo0114 sobre el modelo de lenguaje sarashina2.2-1b-instruct-v0.1 de SB Intuitions. A diferencia de los pipelines clásicos de voz (ASR → LM → TTS), este modelo escucha y habla de forma simultánea: cada 80 ms decide si habla, calla o empieza a hablar, sin módulo VAD separado y sin transcripción intermedia. El resultado es un sistema de audio-a-audio que emite voz a 48 kHz y, además, el texto de su propia locución.

El modelo combina un codificador de audio congelado (Nemotron 3.5 ASR Streaming), un LM de 24 capas afinado a fondo (≈1,43 B de parámetros con adaptadores de "oído"), un módulo Voicer (≈66,5 M de parámetros) que genera representaciones latentes de voz a partir de los estados internos de las capas 6 y 24 del LM, y un decodificador Semantic-DACVAE-Japanese-32dim. Todo el entrenamiento usa voz sintética generada con Irodori-TTS, sin referencias a personas reales.

Es relevante porque demuestra que es viable un diálogo hablado full-duplex de baja latencia (≈28 ms de cómputo por trama de 80 ms en una RTX 3090) partiendo de un LM de 1 B de parámetros, con licencia CC BY-SA 4.0 y código de inferencia abierto en Apache-2.0. Se trata de un modelo no oficial, de investigación, no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: codificador de audio congelado + LM transformer de 24 capas (base sarashina2.2-1b-instruct) + Voicer (transformer con cabeza de rectified flow) + decodificador DACVAE |
| Parametros totales | ≈1,43 B (LM + adaptadores de oído) + ≈66,5 M (Voicer) ≈ 1,50 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio con prelectura de 480 ms en el codificador) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY-SA 4.0 (pesos); código de inferencia Apache-2.0 |
| Formato de pesos | safetensors (`lm.safetensors`, `voicer.safetensors`) |
| Tamaño del repositorio | 6,0 GB |
| Frecuencia de salida | 48 kHz (entrada 16 kHz) |
| Paso temporal de decisión | 80 ms |
| Pipeline | audio-to-audio |

## Arquitectura y entrenamiento

La arquitectura encadena cuatro bloques. La voz del interlocutor (16 kHz) entra en el codificador de Nemotron 3.5 ASR Streaming (congelado, con prelectura de 480 ms) y pasa por adaptadores de "oído" textual y acústico hasta el LM, que es sarashina2.2-1b-instruct afinado por completo (24 capas) y produce tres tipos de salida: texto propio, PAD y EPAD. El Voicer toma los estados internos de las capas 6 y 24 del LM y genera una representación latente de voz mediante un transformer con cabeza de rectified flow. Finalmente, Semantic-DACVAE-Japanese-32dim decodifica esa latente a onda de 48 kHz. Los bloques `lm.safetensors` y `voicer.safetensors` se entrenaron conjuntamente y no son intercambiables.

El entrenamiento usa exclusivamente voz sintética (Irodori-TTS-600M-v3-VoiceDesign y similares), sin voces de personas reales. Los datos de texto provienen de RealPersonaChat (13.583 diálogos de charla, CC BY-SA 4.0; 6.000 de ellos convertidos a voz sintética para LM, oído y Voicer), spoken-magpie-ja (1 pregunta / 1 respuesta, Apache 2.0, con respuestas reescritas a habla oral mediante Gemma 4) y guiones propios generados con Gemma 4 26B-A4B (charlas de dos hablantes y discusiones con lenguaje soez). A RealPersonaChat se le añadieron marcas de tiempo, interjecciones de asentimiento generadas con Gemma 4 y locución sintética. La model card no documenta número total de tokens, uso de RLHF/DPO ni detalles de la función de pérdida.

## Capacidades

- Diálogo hablado full-duplex en japonés: escucha y habla simultáneamente sin segmentación VAD externa.
- Decisión autónoma cada 80 ms entre hablar, callar o empezar a hablar.
- Audio-a-audio directo, sin etapa intermedia de ASR ni de texto.
- Emisión simultánea de voz y del texto de su propia locución.
- Funcionamiento en tiempo real: ≈28 ms de cómputo por trama de 80 ms en RTX 3090.
- Interjecciones de asentamiento y solapamiento controlado con el interlocutor (42 de 135 turnos con solapamiento superior a 0,32 s).
- No dispone de tool calling, function calling, razonamiento multi-paso explícito, visión, audio de entrada distinto de voz ni modo de pensamiento.

## Casos de uso

- Prototipos de asistente conversacional japonés en tiempo real: el modelo mantiene una charla de 15 turnos por tema con respuesta mediana de 1,20 s desde que el interlocutor termina, adecuado para demos de interacción natural en local con una RTX 3090.
- Investigación en diálogo full-duplex: sirve como línea base reproducible (código Apache-2.0, pesos CC BY-SA 4.0) para estudiar solapamiento, turn-taking y latencia sin depender de pipelines ASR+LM+TTS.
- Evaluación de modelos de voz sintética y de métricas de naturalidad: al generar voz y texto alineados, permite medir CER (17,0 % en diálogo, 19,8 % en lectura) y comparar con otras arquitecturas.
- Generación de datos de diálogo hablado sintético: el modelo puede producir pares voz-texto en japonés para aumentar corpus de entrenamiento de otros sistemas, siempre que se respete la licencia CC BY-SA 4.0.
- Demos web interactivas: el repositorio de inferencia incluye una aplicación web en el puerto 8031 que permite conversar desde el navegador con micrófono y auriculares, útil para validación cualitativa rápida.
- Estudio de adaptadores de audio sobre LM pequeños: la combinación de adaptadores de oído, Voicer y DACVAE sobre un LM de 1 B es replicable para otros idiomas o dominios con presupuesto de cómputo moderado.
- Análisis de fallos de alineación y solapamiento: los 42 turnos con solapamiento superior a 0,32 s y los errores de coherencia (85,6 % de respuestas coherentes) permiten estudiar estrategias de turn-taking en sistemas hablados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Coherencia de respuesta (0/0,5/1, media por Gemma 4 26B-A4B) | 85,6 % |
| Latencia desde fin de habla del interlocutor hasta inicio de voz | mediana 1,20 s; 90 % de turnos ≤ 1,60 s |
| Turnos con solapamiento > 0,32 s durante el habla del interlocutor | 42 de 135 |
| CER en diálogo (menor es mejor) | 17,0 % (referencia de audio correcto: 12,8 %) |
| CER en lectura (menor es mejor) | 19,8 % (referencia de audio correcto: 13,9 %) |

La evaluación se realizó con voz sintética de Gemma 4 E4B, 9 temas × 15 turnos, una ejecución por tema. La coherencia la puntuó Gemma 4 26B-A4B, no evaluadores humanos. La latencia y el solapamiento se midieron por volumen de la grabación, excluyendo 7 turnos en los que la voz ya estaba activa al terminar el interlocutor. El CER se midió transcribiendo la voz generada con Nemotron. No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar de LM.

## Requisitos de hardware

- GPU NVIDIA obligatoria; probado en RTX 3090 de 24 GB.
- VRAM estimada: no disponible de forma explícita; el repositorio pesa 6,0 GB en safetensors y el modelo completo ronda 1,5 B de parámetros, por lo que cabe holgadamente en 24 GB con margen para el codificador, el decodificador y buffers de audio.
- No se documenta compatibilidad con GPU de consumo de gama inferior (p. ej. RTX 4090, 4080, 3080); el único dato es RTX 3090.
- Despliegue: no se soporta con `transformers` estándar; requiere el repositorio `RyotaroNumata/sarashina-sts` (Apache-2.0), con `uv sync --locked` y descarga de pesos vía `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia de cómputo: ≈28 ms por trama de 80 ms en RTX 3090; latencia fija añadida de ≈0,8 s más el tiempo de cómputo.
- Se recomienda auriculares; con altavoces el modelo se realimenta con su propia voz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sarashina-FD-STS | ≈1,50 B (LM 1,43 B + Voicer 66,5 M) | Audio-a-audio full-duplex, japonés | Coherencia 85,6 %; latencia mediana 1,20 s; CER 17,0 % | CC BY-SA 4.0 | Hugging Face, código Apache-2.0 |
| sarashina2.2-1b-instruct-v0.1 | ≈1 B | Texto, japonés | no disponible en esta ficha | MIT | Hugging Face |
| Nemotron 3.5 ASR Streaming 0.6b | ≈0,6 B | ASR en streaming (componente) | no disponible en esta ficha | OpenMDW-1.1 | Hugging Face |
| Semantic-DACVAE-Japanese-32dim | no disponible | Decodificador de audio (componente) | no disponible en esta ficha | MIT | Hugging Face |

No se dispone de comparativas publicadas frente a otros sistemas full-duplex (p. ej. modelos de diálogo hablado end-to-end de otros autores) en la información proporcionada.

## Limitaciones y advertencias

- Entrenado principalmente con charla entre desconocidos; no es fiable para conocimiento factual, explicaciones largas ni tareas de seguimiento de instrucciones. El conocimiento del LM base queda peor explotado que en el modelo original.
- Errores documentados: malentendidos, respuestas incoherentes, afirmaciones falsas e interrupciones no deseadas del interlocutor.
- Latencia fija de ≈0,8 s más el tiempo de cómputo, lo que limita la sensación de inmediatez.
- Una sola voz sintética, no seleccionable.
- Asume entorno silencioso; no se entrenó con ruido ni con realimentación de altavoces.
- Sin ajuste de seguridad: los guiones de discusión incluyen provocaciones y el modelo puede emitir contenido inapropiado.
- La voz generada no lleva marca de agua.
- Licencia CC BY-SA 4.0 en los pesos: obliga a atribución y a compartir derivados bajo la misma licencia; el código de inferencia es Apache-2.0.
- El autor pide no usar el modelo para suplantar personas reales, difundir desinformación, identificar hablantes de RealPersonaChat ni estimar atributos; son recomendaciones, no condiciones de licencia.
- No es un modelo oficial de SB Intuitions; es un experimento personal de investigación.
- No se documentan cuantizaciones ni despliegue fuera de NVIDIA GPU con el código propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kikyo0114/Sarashina-FD-STS
- Código de inferencia: https://github.com/RyotaroNumata/sarashina-sts
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-1b-instruct-v0.1
- Codificador de audio: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Decodificador de audio: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- TTS para síntesis de datos: https://huggingface.co/Aratako/Irodori-TTS-600M-v3-VoiceDesign
- Repositorio Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- Repositorio DACVAE: https://github.com/facebookresearch/dacvae
- Dataset RealPersonaChat: https://github.com/nu-dialogue/real-persona-chat
- Dataset spoken-magpie-ja: https://huggingface.co/datasets/Atotti/spoken-magpie-ja
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
