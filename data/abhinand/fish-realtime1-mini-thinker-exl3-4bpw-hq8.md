# abhinand/Fish-Realtime1-Mini-Thinker-EXL3-4bpw-HQ8

## Resumen

Fish-Realtime1-Mini-Thinker-EXL3-4bpw-HQ8 es una cuantizacion mixta en formato EXL3 (ExLlamaV3) del modelo fishaudio/realtime1-mini-thinker, publicado por el usuario abhinand. El modelo base es un modelo multimodal de audio y texto orientado a conversacion en tiempo real (pipeline audio-text-to-text), construido sobre una arquitectura Qwen3.5 MoE con capas de atencion, capas Gated DeltaNet y un codificador de audio causal en streaming. El checkpoint cuantizado ocupa 19,6 GiB en disco y esta disenado para ejecutarse junto a un detector de turnos (ATD) y un TTS S2-Pro en una unica GPU de 32 GB.

La relevancia de esta ficha es practica: demuestra que un modelo MoE de unos 9.640 millones de parametros totales puede servirse en tiempo real con un contexto de 64K y llamadas a herramientas sobre hardware de consumo de gama alta (RTX 5090) o GPUs de estacion de trabajo (Radeon AI PRO R9700), manteniendo un acuerdo top-1 superior al 91% frente al checkpoint BF16 original en dialogos con herramientas y en codigo tecnico.

La cuantizacion aplica 4,0 bpw a los expertos enrutados del MoE y mantiene en 8,0 bpw las capas de atencion, las capas Gated DeltaNet, los expertos compartidos y el `lm_head`, mientras que embeddings, router gates y el codificador de audio permanecen en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas Gated DeltaNet (familia Qwen3.5 MoE) y codificador de audio causal en streaming |
| Parametros totales | 9.636.879.360 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 64K con cache KV (el autor reporta pruebas con 16K y 64K) |
| Tipos de cuantizacion | EXL3 mixta: 4,0 bpw en expertos enrutados, 8,0 bpw en atencion, Gated DeltaNet, expertos compartidos y `lm_head`; BF16 en embeddings, router gates y codificador de audio |
| Idiomas soportados | No disponible |
| Licencia | Fish Audio Community License 1.1 (etiqueta `other`) |
| Formato de pesos | safetensors (EXL3 / exllamav3) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.5 MoE: un transformer con mezcla de expertos que combina capas de atencion clasica con capas Gated DeltaNet (una variante de atencion lineal con estado recurrente). Segun la model card, el MoE tiene 40 capas con 256 expertos por capa en la parte enrutada, ademas de expertos compartidos. El modelo incorpora un codificador de audio causal en streaming con 525 tensores (`audio_encoder.safetensors`), lo que habilita la entrada de audio en tiempo real junto con texto. Tambien existe una cabeza MTP (multi-token prediction) en el checkpoint original, que el cuantizador omite de los pesos de ejecucion para mantener la VRAM por debajo de 20 GiB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable de este checkpoint concreto es la receta de cuantizacion mixta: los expertos enrutados se cuantizan a 4,0 bpw con codebook `mul1`, `--moe_affinity_eps 0.01` y `--out_scales auto`, mientras que las partes sensibles (atencion, DeltaNet, expertos compartidos y `lm_head`) se conservan a 8,0 bpw; el `lm_head` alcanza 52,89 dB de SQNR. La receta exacta de exllamav3 esta publicada como `duplex/thinker_exl3_4bpw_hq8.yaml` en el repositorio del autor.

## Capacidades

- Generacion de texto y razonamiento conversacional en tiempo real, con modo "thinker" orientado a decidir respuestas y acciones durante una llamada.
- Entrada de audio en streaming mediante el codificador de audio causal incluido en BF16, con soporte nativo de `input_audio` en WAV en el servidor de ejemplo.
- Llamadas a herramientas (tool calling) y dialogo con herramientas, segun las metricas de divergencia KL reportadas frente al BF16.
- Conversacion full-duplex: el checkpoint esta pensado para convivir con un detector de turnos (ATD) y un TTS (S2-Pro) en la misma GPU.
- Contexto largo de hasta 64K tokens, util para historiales de llamada y documentos de referencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o generacion de audio: no disponibles; el pipeline es audio-text-to-text (entrada de audio, salida de texto).

## Casos de uso

- Agentes de voz en tiempo real: el modelo actua como "cerebro" de un asistente telefonico full-duplex, recibiendo audio del usuario y emitiendo texto que un TTS convierte en voz; su contexto de 64K permite mantener el historial completo de la llamada y consultar documentos de soporte.
- Atencion al cliente automatizada con herramientas: gracias al soporte de tool calling, el modelo puede consultar APIs de pedidos, CRM o bases de conocimiento a mitad de conversacion y responder con datos actualizados.
- Recepcionista virtual para reservas: integrado con un calendario via function calling, gestiona turnos, confirma disponibilidad y maneja cambios de ultima hora con latencia compatible con conversacion natural.
- Asistente tecnico de manos libres: en entornos donde el usuario no puede usar teclado, el modelo escucha audio y responde con instrucciones paso a paso, manteniendo contexto tecnico (el autor mide divergencia KL de 0,0331 nats en codigo y contenido tecnico).
- Triaje y clasificacion de llamadas: el modelo escucha la peticion inicial, decide la intencion y enruta la llamada a un agente humano o a un flujo automatico, todo dentro de una unica GPU de 32 GB.
- Prototipado de agentes conversacionales en local: con el servidor `duplex/thinker_exl3_server.py` y los Dockerfiles del repositorio parley-voice-agent, un desarrollador puede levantar un stack completo de voz (STT/ATD + thinker + TTS) en una RTX 5090 o Radeon AI PRO R9700 sin depender de APIs externas.
- Evaluacion de cuantizacion para produccion: el checkpoint sirve como referencia para medir el impacto de EXL3 4 bpw en tareas de dialogo con herramientas antes de desplegar el modelo BF16 completo.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al checkpoint BF16 original y de throughput en una Radeon AI PRO R9700:

| Metrica | Valor |
|---|---|
| Divergencia KL en dialogo con herramientas | 0,1649 nats (91,58% de acuerdo top-1) |
| Divergencia KL en codigo y contenido tecnico | 0,0331 nats (91,09% de acuerdo top-1) |
| SQNR del `lm_head` a 8,0 bpw | 52,89 dB |
| Throughput en reposo (R9700, ROCm, cache KV 64K) | ~132 tokens/s |
| Throughput durante llamada full-duplex activa (ATD y S2-Pro en la misma GPU) | ~110 tokens/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19,5 a 20,0 GiB con cache KV de 16K; aproximadamente 20,5 GiB con cache KV de 64K y el codificador de audio BF16 residente. El checkpoint en disco ocupa 19,6 GiB (tamano del repo en el Hub: 20,7 GB).
- GPU recomendadas: NVIDIA RTX 5090 (probado con CUDA) y AMD Radeon AI PRO R9700 (probado con ROCm), ambas de 32 GB. El autor indica que el modelo cabe junto al detector de turnos cuantizado y el TTS S2-Pro en una unica GPU de 32 GB.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB). No cabe en GPUs de 24 GB o menos con cache KV de 64K y el codificador de audio residente.
- Opciones de despliegue: exllamav3 (requerido, receta probada con `exllamav3 v1.7.4`), servidor `duplex/thinker_exl3_server.py` del repositorio parley-voice-agent, Dockerfiles incluidos en dicho repositorio. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~132 tokens/s en reposo y ~110 tokens/s durante una llamada full-duplex activa en Radeon AI PRO R9700 con ROCm y cache KV de 64K; no se publican latencias por token ni datos para RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fish-Realtime1-Mini-Thinker-EXL3-4bpw-HQ8 (este) | 9,64B totales | Hasta 64K | EXL3 mixta 4/8 bpw, 19,6 GiB en disco | Fish Audio Community License 1.1 | Hugging Face (44 descargas) |
| fishaudio/realtime1-mini-thinker (BF16) | 9,64B totales (segun metadatos del derivado) | No disponible | BF16 | Fish Audio Community License 1.1 | Hugging Face |
| Otros modelos de la coleccion "Fish Audio Realtime1-Mini 32GB Full-Duplex" | No disponible | No disponible | Variantes cuantizadas | Fish Audio Community License 1.1 | Hugging Face (coleccion del autor) |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes (por ejemplo, modelos de voz full-duplex de terceros) en parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Licencia Fish Audio Community License 1.1: es una licencia comunitaria con condiciones especificas; hay que revisar el archivo LICENSE y el NOTICE antes de cualquier uso comercial.
- La cuantizacion introduce perdida de fidelidad: 91,58% de acuerdo top-1 en dialogo con herramientas y 91,09% en codigo tecnico frente al BF16; no es equivalente al modelo original en tareas sensibles.
- La cabeza MTP se ha eliminado de los pesos de ejecucion, por lo que no se dispone de decodificacion especulativa con esa cabeza en este checkpoint.
- Requiere exllamav3 y un servidor especifico del repositorio del autor; no hay soporte documentado para otros motores de inferencia, lo que limita la portabilidad.
- El modelo esta orientado a audio y texto; no se documentan capacidades de vision ni de generacion de audio.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion del modelo base.
- El codificador de audio debe permanecer en BF16 y residente en GPU para el soporte nativo de `input_audio`; esto consume VRAM adicional y condiciona el despliegue.
- El numero de descargas (44) y la ausencia de likes indican un checkpoint reciente y poco validado por la comunidad; conviene realizar evaluaciones propias antes de usarlo en produccion.
- El rendimiento medido corresponde a Radeon AI PRO R9700 con ROCm; el comportamiento en otras GPUs puede variar y no se publican cifras para RTX 5090.

## Enlaces

- Hugging Face: https://huggingface.co/abhinand/Fish-Realtime1-Mini-Thinker-EXL3-4bpw-HQ8
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Repositorio del autor (servidor, Dockerfiles, UI de voz): https://github.com/abhinand5/parley-voice-agent
- Coleccion "Fish Audio Realtime1-Mini 32GB Full-Duplex": https://huggingface.co/collections/abhinand/fish-audio-realtime1-mini-32gb-full-duplex-6b21175e6ed2a6141d6a768a
- Licencia: archivo LICENSE en el repositorio del modelo
- Atribuciones: archivo NOTICE en el repositorio del modelo
