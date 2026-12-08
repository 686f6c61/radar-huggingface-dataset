# adventists-ai/Sophon-Realtime-v2-29B-4bit

## Resumen

Sophon-Realtime v2 (29B) en su variante de 4 bits es un modelo "any-to-any" de voz en tiempo real desarrollado por adventists-ai. Su rasgo definitorio es el funcionamiento full-duplex: un unico modelo de 27B (DuplexJev-27B, v2.0) escucha directamente el audio del usuario sin pasar por un paso previo de speech-to-text, decide por si mismo cuando ceder el turno y empieza a hablar en cuanto el usuario calla, mientras razona en segundo plano. La conclusion del razonamiento se verbaliza una vez que el "pensamiento" ha terminado.

El sistema combina dos componentes: el "thinker" (DuplexJev-27B, cuantizado a 4 bits) y el "talker" (Sophon-TTS-Flash, un decodificador de sintesis de voz tambien a 4 bits), orquestados por un gateway en Python que gestiona el turn-taking, el barge-in y el bucle de colaboracion entre razonamiento y habla. Esta version 4-bit reduce el requisito de memoria de aproximadamente 77 GB a unos 27 GB, lo que permite ejecutarlo en una sola GPU de 32 GB o en dos de 24 GB.

Es relevante ahora porque aborda uno de los cuellos de botella clasicos de los agentes de voz: la latencia acumulada de la cadena STT-LLM-TTS. Al eliminar el paso de transcripcion en la ruta de entrada y solapar el razonamiento con el habla, el modelo apunta a conversaciones mas naturales, con capacidad de interrupcion y respuesta inmediata, algo critico para atencion al cliente telefonica o asistentes interactivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Any-to-any full-duplex: thinker (DuplexJev-27B) + talker TTS (Sophon-TTS-Flash), orquestados por gateway |
| Parametros totales | 29B (27B thinker + modelo de voz) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits int4, group 128, formato compressed-tensors (GPTQ); audio encoder, connector, embeddings y capa de salida en bf16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 20,9 GB) |

## Arquitectura y entrenamiento

La arquitectura es un sistema dual. El componente "thinker" es DuplexJev-27B (version 2.0), un modelo de 27B que procesa audio de entrada de forma nativa mediante un audio encoder y un connector, sin transcripcion intermedia. El componente "talker" es Sophon-TTS-Flash, un modelo de sintesis de voz con 28 capas de decodificador, servido por vLLM-Omni. El gateway (`gateway.py`) implementa la logica de turn-taking, barge-in y el bucle de cooperacion thinker/talker. La cuantizacion a 4 bits afecta solo a los pesos del thinker y del modelo de voz; el resto de componentes permanece en bf16.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un prompt de sistema especifico para etiquetas de sonido (risa, suspiro, respiracion, enfasis) que el modelo aprende a insertar donde corresponde. El modelo base declarado es adventists-ai/DuplexJev-27B, sobre el que se construye este fine-tune.

## Capacidades

- Voz full-duplex: escucha audio continuamente y decide por si mismo cuando el usuario ha terminado de hablar, sin senalizacion explicita.
- Barge-in: detecta cuando el usuario empieza a hablar y emite el evento `input_audio_buffer.speech_started` para detener la reproduccion.
- Razonamiento en segundo plano: piensa mientras habla; la conclusion se verbaliza cuando el razonamiento ha concluido.
- Entrada de audio directa: procesa PCM de 16 kHz mono sin paso de speech-to-text.
- Salida de audio: genera PCM16 a 24 kHz mono.
- Soporte de etiquetas de sonido opcionales: `[laughter]`, `[sigh]`, `[breath]`, `<strong>word</strong>`.
- Multilingue limitado a ingles y chino, seleccionable via `session.extra_body.language`.
- Prompt de sistema configurable por sesion mediante `session.instructions`.
- Tool calling: no disponible a traves del gateway en esta version.

## Casos de uso

- Atencion al cliente telefonica: el modelo mantiene conversaciones de voz multi-turno, detecta cuando el cliente termina de hablar y responde con baja latencia percibida; el razonamiento en segundo plano permite respuestas meditadas sin bloquear el habla.
- Agentes de voz interactivos en centros de contacto: el barge-in permite al usuario interrumpir y corregir, algo esencial en soporte tecnico donde el cliente rectifica con frecuencia.
- Asistentes de voz para dispositivos: desplegado en una GPU de 32 GB, puede servir como backend de un asistente conversacional con turn-taking natural y sin cadena STT-TTS separada.
- Traduccion conversacional en tiempo real ingles-chino: el soporte de ambos idiomas y la entrada directa de audio permiten interacciones bilingues sin transcripcion intermedia.
- Simulacion de entrevistas o formacion: el modelo puede mantener un rol conversacional con respuestas emocionalmente matizadas gracias a las etiquetas de sonido (suspirar, reir, enfatizar).
- Prototipado de agentes de voz en investigacion: el gateway expone un subconjunto de eventos del protocolo OpenAI Realtime, lo que facilita integrar el modelo en clientes existentes y experimentar con turn-taking y barge-in.
- Evaluacion de modelos full-duplex: sirve como referencia para medir latencia de primera respuesta de audio y calidad de razonamiento solapado con habla.

## Benchmarks y rendimiento

La model card unicamente reporta un resultado sobre Big Bench Audio (150 preguntas) medido en la version de precision completa: 96 % con el prompt de etiquetas y 96 % sin el, con la misma latencia de primer audio. No se publican resultados de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos.

| Benchmark | Resultado | Notas |
|---|---|---|
| Big Bench Audio (150 preguntas) | 96 % | Version de precision completa, con y sin prompt de etiquetas |
| MMLU, HumanEval, GSM8K | no disponible | No publicados |

## Requisitos de hardware

- VRAM estimada: aproximadamente 27 GB en total (thinker 21,2 GB; modelo de voz 4,3 + 1,6 GB). La version de precision completa requiere unos 77 GB.
- GPU recomendadas: una GPU de 32 GB (probado en H100) o dos GPU de 24 GB con `--tts-gpu 1`.
- No cabe en una unica GPU de 24 GB. No se ha probado en GPU de consumo; la velocidad en ellas es desconocida.
- Opciones de despliegue: vLLM 0.30.0, vLLM-Omni 0.30.0 y duplexjev-vllm 0.5.1, arrancados mediante `serve.sh`. El gateway sirve `ws://HOST:PORT/v1/realtime`.
- Ajustes de memoria para tarjetas pequenas: `--thinker-kv 2` (2 GB de cache KV), `--max-seqs 8` (dos a cuatro conversaciones concurrentes) y `--tts-mem 3.4`.
- Latencia y throughput: no se publican cifras concretas; el arranque tarda unos 4 minutos con warmup.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La model card no menciona alternativas directas ni ofrece comparativas numericas. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sophon-Realtime-v2-29B-4bit | 29B | no disponible | apache-2.0 | Full-duplex voz, en/zh |
| Alternativas | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay cobertura de castellano ni de otros idiomas.
- Tool calling no esta disponible a traves del gateway en esta version.
- No se ha probado en GPU de consumo; el rendimiento y la latencia en esas tarjetas son desconocidos.
- Riesgo de alucinacion no cuantificado: no se publican tasas de error ni evaluaciones de fidelidad.
- Sesgos conocidos: no documentados en la model card.
- La longitud de contexto no se especifica, lo que dificulta planificar conversaciones largas.
- El modelo depende de un stack de software concreto (vLLM 0.30.0, vLLM-Omni 0.30.0, duplexjev-vllm 0.5.1) y de Python 3.12 con uv; la compatibilidad con otras versiones no esta garantizada.
- La cuantizacion a 4 bits puede degradar la calidad del razonamiento y del habla respecto a la version de precision completa; no se aportan mediciones comparativas.
- El warmup tarda unos 4 minutos, lo que afecta al arranque en frio en produccion.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las dependencias (vLLM, vLLM-Omni) por si imponen condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-4bit
- Version de precision completa: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B
- Modelo base: https://huggingface.co/adventists-ai/DuplexJev-27B
- ModelScope (China continental): https://modelscope.cn/models/AdventistsAI/Sophon-Realtime-v2-29B-4bit
