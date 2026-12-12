# ArifiLabs/Srota-Turn-GGUF

## Resumen

Srota-Turn es un modelo de clasificación de audio disenado especificamente para la deteccion de turnos de palabra (turn-taking) en conversaciones de voz full-duplex. Desarrollado originalmente por Suraj527 y distribuido en formato GGUF por ArifiLabs, el modelo aborda un problema concreto de los asistentes de voz: los temporizadores de silencio estaticos (de 300 a 500 ms) cortan al usuario a mitad de frase cuando este hace una pausa para pensar, mientras que un VAD basado solo en energia aborta al asistente ante retroalimentaciones conversacionales educadas como "ya" o "ajá".

La innovacion principal es que procesa de forma causal y en estereo tanto el canal del microfono del usuario como el canal de reproduccion del asistente, lo que le permite distinguir entre un final de turno real (p_eot), una pausa a mitad de pensamiento, un backchannel y una interrupcion real o barge-in (p_int). El modelo base cuenta con 199.815.938 parametros y se distribuye bajo licencia Apache-2.0.

Esta version GGUF esta pensada para el motor llama-voice.cpp (v0.6.0+) de ArifiLabs, con conversiones nativas en C++20 y ggml. Segun la model card, el modelo upstream alcanzo el puesto numero 1 entre todos los modelos de pesos abiertos (0.894 de AUC en el conjunto de test oculto) y el numero 3 de 15 modelos en la clasificacion general del leaderboard TurnBench v2 de Sesame.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de audio causal estereo; detalles de la arquitectura interna no especificados en la informacion proporcionada) |
| Parametros totales | 199.815.938 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K, Q5_0, F16 |
| Idiomas soportados | No disponible (modelo de clasificacion de audio, no de generacion de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, capas, dimensiones de atencion ni mecanismo concreto de fusion de los dos canales de audio). Lo que si se especifica es su comportamiento funcional: procesamiento causal en estereo, con el canal 0 asignado al usuario y el canal 1 al asistente, emitiendo dos probabilidades, p_eot (fin de turno) y p_int (interrupcion). El modelo base es Suraj527/srota-turn, con 199.815.938 parametros segun los datos de safetensors.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens de audio de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o ajuste fino con preferencias. Tampoco se detalla si emplea innovaciones como decodificacion especulativa o attention linear. La model card menciona una cache incremental (StreamCache) implementada en el motor llama-voice.cpp que acelera el procesamiento por tick de streaming, pero es una optimizacion del runtime, no del entrenamiento.

## Capacidades

- Clasificacion de turn-taking en tiempo real a partir de audio estereo (usuario y asistente).
- Deteccion de fin de turno real (p_eot) frente a pausas a mitad de pensamiento.
- Distincion entre backchannels ("ya", "ajá") y barge-in o interrupcion real (p_int).
- Procesamiento causal apto para streaming con ticks de 80 ms.
- Soporte de cache incremental (StreamCache) que reduce la latencia por tick.
- Analisis de ficheros WAV estereo completos mediante endpoint HTTP (/v1/turn/analyze).
- Integracion en pipelines de voz full-duplex junto a VAD (Silero VAD v5), ASR (Cohere Transcribe 2.0 Nano) y TTS (Kokoro 82M) en el servidor llama-voice-server.
- No es un modelo generativo: no produce texto, codigo ni respuestas; su salida son probabilidades de clasificacion.

## Casos de uso

- Asistentes de voz full-duplex: el modelo permite que el asistente espere a que el usuario termine de hablar aunque haga pausas de reflexion, evitando cortes prematuros que los temporizadores fijos de 300 a 500 ms provocan.
- Deteccion de barge-in en atencion al cliente: distingue una interrupcion real del usuario de una retroalimentacion educada, de modo que el asistente solo se detiene cuando corresponde.
- Endpointing en sistemas de transcripcion en streaming: al clasificar el fin de turno de forma causal, mejora la segmentacion de la transcripcion y reduce falsos cortes en frases largas.
- Agentes de voz multi-turno: integrado en llama-voice-server junto a ASR y TTS, gestiona la delegacion y el flujo de conversacion en llamadas o interfaces de voz.
- Analisis offline de grabaciones de llamadas: el endpoint /v1/turn/analyze permite procesar WAV estereo para medir la calidad de la interaccion y detectar problemas de turn-taking.
- Sistemas de voz en dispositivos sin GPU: la variante Q4_K en CPU AVX-512 funciona con 0 MiB de VRAM, lo que permite desplegarla junto a LLM locales sin contencion de GPU.
- Telefonia y centros de contacto: al operar sobre canales estereo (usuario y asistente), encaja en infraestructuras de grabacion de llamadas duales.

## Benchmarks y rendimiento

Los datos disponibles corresponden a los benchmarks de streaming verificados por el autor del GGUF (SER7, con StreamCache incremental):

| Cuantizacion / Backend | Tick de 80 ms | Pasada estereo completa | Paridad / calidad | VRAM |
|---|---|---|---|---|
| q4_k (Vulkan0) | 8,35 ms (5,49x con cache) | 56,4 ms (129x RT) | AUC 1,000 barge-in vs backchannel, 4/4 pausas mantenidas | ~125 MiB |
| q5_0 (Vulkan0) | 8,35 ms (5,65x con cache) | 58,2 ms | Streaming cuantizado de alta precision | ~140 MiB |
| f16 (Vulkan0) | 14,50 ms (3,65x con cache) | 61,6 ms (118x RT) | max_abs_err <= 0,0055 frente a PyTorch FP32 | ~382 MiB |
| q4_k (CPU AVX-512) | 22,40 ms (6,93x con cache) | 169,2 ms (43x RT) | Sin contencion de GPU junto a LLM locales | 0 MiB |

Ademas, la model card indica que el modelo upstream srota-turn obtuvo 0,894 de AUC en el conjunto de test oculto de TurnBench v2 de Sesame, quedando primero entre modelos de pesos abiertos y tercero de 15 en la clasificacion general. No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K, que no aplican a un clasificador de audio.

## Requisitos de hardware

- VRAM estimada: aproximadamente 125 MiB para Q4_K, 140 MiB para Q5_0 y 382 MiB para F16.
- GPU recomendadas: cualquier GPU compatible con Vulkan; los benchmarks se realizaron en un SER7 con backend Vulkan0. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, con un consumo de VRAM muy bajo (inferior a 400 MiB en todos los formatos).
- Opcion sin GPU: la variante Q4_K en CPU AVX-512 funciona con 0 MiB de VRAM y 43x de tiempo real en pasada completa.
- Despliegue: motor llama-voice.cpp (v0.6.0+) con llama-voice-server; exposicion via API REST (/v1/realtime y /v1/turn/analyze). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: 8,35 ms por tick de 80 ms en Vulkan (Q4_K y Q5_0) y 22,40 ms en CPU AVX-512; pasada estereo completa de 56,4 ms (Q4_K Vulkan) a 169,2 ms (CPU).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (clasificadores de turn-taking full-duplex) para elaborar una tabla con parametros, contexto, rendimiento y licencia. La model card unicamente referencia la posicion del modelo en TurnBench v2 (primero entre pesos abiertos, tercero de 15 en total), pero no detalla los modelos que le acompanan en ese leaderboard ni sus metricas.

## Limitaciones y advertencias

- Modelo de clasificacion, no generativo: no produce texto ni respuestas; su unica salida son probabilidades de fin de turno e interrupcion.
- Requiere audio estereo con un canal asignado al usuario (ch0) y otro al asistente (ch1); no esta pensado para audio mono.
- Depende del motor llama-voice.cpp (v0.6.0+) para su uso previsto; no se documenta compatibilidad con otros runtimes GGUF.
- Los benchmarks de latencia proceden del autor del GGUF y de un unico entorno (SER7), por lo que pueden no reproducirse en otro hardware.
- No se detallan sesgos conocidos ni tasas de error por idioma o acento; los idiomas soportados figuran como no disponibles.
- Riesgo de clasificacion erronea en entornos con ruido o solapamiento de voces no representados en el entrenamiento; no se documenta la robustez frente a estos casos.
- Licencia Apache-2.0, que permite uso comercial con atribucion, pero se recomienda verificar las condiciones del modelo base Suraj527/srota-turn.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa todavia muy limitados.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/ArifiLabs/Srota-Turn-GGUF
- Modelo base upstream: https://huggingface.co/Suraj527/srota-turn
- Motor llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Coleccion Local Voice AI GGUF (12 repos): https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
