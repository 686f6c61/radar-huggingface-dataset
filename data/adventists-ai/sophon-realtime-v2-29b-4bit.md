# adventists-ai/Sophon-Realtime-v2-29B-4bit

## Resumen

Sophon-Realtime-v2-29B-4bit es la version cuantizada a 4 bits del modelo de voz full-duplex Sophon-Realtime v2 de adventists-ai. Se trata de un modelo audio-a-audio que escucha directamente el habla del usuario (sin paso intermedio de speech-to-text), decide por si mismo cuando termina el turno, empieza a hablar en cuanto el usuario calla y razona en segundo plano mientras habla, emitiendo la conclusion cuando el razonamiento ha llegado. El nucleo es DuplexJev-27B (DuplexJev v2.0) junto con un decodificador TTS denominado Sophon-TTS-Flash.

La relevancia de esta build radica en el consumo de memoria: cuantiza a int4 (solo pesos, group 128, formato compressed-tensors) el modelo de 27B y el modelo de voz, reduciendo los requisitos de unos 77 GB a aproximadamente 27 GB de VRAM, lo que permite ejecutarlo en una unica GPU de 32 GB. Mantiene el pipeline `audio-to-audio`, la licencia Apache-2.0 y el soporte de 14 idiomas declarados en la model card.

El modelo esta pensado para agentes de voz en tiempo real: turn-taking nativo, barge-in, razonamiento durante el habla y un gateway que coordina los procesos de "thinker" y "speaker". La build incluye ademas un lector de imagenes (encoder visual) opcional que se puede desactivar con `--no-vision`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Full-duplex speech-to-speech; thinker DuplexJev-27B + talker Sophon-TTS-Flash (28 capas decoder) + gateway de turn-taking |
| Parametros totales | 29B (27B en el thinker + modelo de voz) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit int4, solo pesos, group 128, formato compressed-tensors (GPTQ); audio encoder, connector, embeddings y capa de salida en bf16 |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, ru, it, pt, vi, th, ar, yue (la model card lista en y zh como idiomas principales) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (thinker, vision, talker); tambien ONNX y vLLM; existen builds GGUF y MLX del modelo base |
| Tamano del repo | 23.8 GB |
| Memoria GPU estimada | ~27 GB (frente a ~77 GB en precision completa) |
| Libreria | vLLM (vLLM-Omni para el talker) |

## Arquitectura y entrenamiento

La arquitectura combina un modelo central de 27B (DuplexJev v2.0) que asume tres roles simultaneos: juez de turno, flujo de pensamiento y flujo de habla. El juez de turno clasifica el audio del usuario como terminado, aun hablando, back-channel o dubitativo, y sigue escuchando mientras habla para distinguir un barge-in de un "mm-hm". El flujo de pensamiento razona directamente desde el audio, comenzando en la pausa del usuario antes de confirmar el turno (y descartandose si el usuario continua). El flujo de habla lee el razonamiento mas reciente antes de cada clausula y vierte texto al modelo de voz caracter a caracter.

El principio de diseno es "speak early, commit late": el hablante puede empezar a hablar de inmediato pero no puede comprometer un veredicto o un numero hasta que el razonamiento lo respalde. La model card describe cinco reglas que cierran la brecha entre hablar sin politica (87% en Big Bench Audio) y pensar primero (97,5% con los mismos pesos): pensar desde la pausa, no esperar para empezar a hablar, hablar desde lo que ha llegado, comprometerse solo tras pensar y juzgar solo lo que se oye. El ritmo se controla escribiendo la siguiente clausula solo cuando quedan menos de 1,2 s de audio por reproducir (`LEAD` en el gateway), de modo que el tiempo de habla se convierte en tiempo de razonamiento. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de voz full-duplex: escucha y habla de forma simultanea, con deteccion nativa de turno y barge-in.
- Razonamiento en segundo plano mientras habla (thinking stream), con compromiso tardio de conclusiones y cifras.
- Entrada de audio directa sin paso de speech-to-text en el camino de entrada.
- Lectura de imagenes opcional mediante el encoder visual del modelo base (`--no-vision` para desactivarlo).
- Capacidades multilingues en 14 idiomas declarados (en, zh, ja, ko, de, fr, es, ru, it, pt, vi, th, ar, yue).
- Gateway en tiempo real compatible con el protocolo GPT-Live y con un endpoint completo de OpenAI Realtime para LiveKit y Pipecat.
- Deteccion de actividad de voz (VAD) mediante el modelo Silero (MIT) incluido en `live/`.
- Soporte de despliegue en vLLM y vLLM-Omni; builds alternativas GGUF (llama.cpp) y MLX (Mac) del modelo base.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Agentes de voz de atencion al cliente: el modelo gestiona conversaciones multi-turno con turn-taking nativo y barge-in, de modo que el usuario puede interrumpir sin romper el flujo, y el razonamiento en segundo plano permite respuestas coherentes sin latencia perceptible.
- Asistentes telefonicos en tiempo real: al escuchar audio directamente y decidir el turno por si mismo, encaja en centralitas y pipelines de telefonia con LiveKit o Pipecat a traves del endpoint OpenAI Realtime.
- Soporte tecnico manos libres: el razonamiento durante el habla permite confirmar diagnosticos o cifras solo tras haberlos verificado internamente, reduciendo respuestas erroneas en pasos criticos.
- Traduccion e interpretacion conversacional: con 14 idiomas declarados, puede mediar en conversaciones habladas en entornos multilingues donde se requiere baja latencia.
- Rehabilitacion y asistencia accesible: la entrada de audio directa y la salida de voz natural permiten interfaces conversacionales para usuarios con movilidad reducida.
- Analisis de imagenes en conversacion: con el encoder visual activado, el agente puede comentar capturas o documentos mostrados por el usuario mientras mantiene el dialogo hablado.
- Prototipado rapido de voice agents: el repositorio incluye `serve.sh`, `warmup.py`, `client_example.py` y un gateway listo para arrancar los tres procesos con un solo comando, lo que acelera la puesta en marcha en una GPU de 32 GB.

## Benchmarks y rendimiento

La model card menciona Big Bench Audio pero solo aporta cifras del modelo en precision completa (97,1 en la comparativa publica, 97,5 con los mismos pesos pensando primero, frente al 87% sin politica). No se ofrecen resultados propios medidos para esta build de 4 bits en la informacion disponible; la propia card remite a la seccion "Measured" para las mediciones de esta version, que no se incluyen en el extracto.

| Benchmark | Sophon-Realtime v2 (full precision) | 4-bit (esta build) |
|---|---|---|
| Big Bench Audio | 97,1 (comparativa publica); 97,5 con thinking-first | no disponible |
| MMLU | no disponible | no disponible |
| HumanEval | no disponible | no disponible |
| GSM8K | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: ~27 GB para inferencia en 4 bits (frente a ~77 GB en precision completa).
- GPU recomendada: una unica GPU de 32 GB (por ejemplo, A100 40 GB, H100 o equivalentes de 32 GB o mas); el modelo esta disenado explicitamente para "one 32 GB GPU".
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo de 24 GB en esta build; para ese perfil existen las builds GGUF (llama.cpp) y MLX del modelo base.
- Despliegue: vLLM para el thinker (codigo `djv/`, equivalente a `duplexjev-vllm` 0.6.0 en PyPI) y vLLM-Omni para el talker; `serve.sh` arranca los tres procesos (thinker, talker, gateway) y `warmup.py` los precalienta.
- Componentes de memoria: thinker 18 GB, vision 0,9 GB, talker 2,3 GB, mas el gateway.
- Latencia y throughput: no se publican cifras de latencia ni de throughput en la informacion disponible; el control de ritmo se fija en `LEAD` < 1,2 s de audio pendiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime-v2-29B-4bit | 29B | no disponible | Full-duplex speech-to-speech con razonamiento | Apache-2.0 | Hugging Face (vLLM, ONNX, safetensors) |
| Sophon-Realtime-v2-29B (full precision) | 29B | no disponible | Full-duplex speech-to-speech | Apache-2.0 | Hugging Face |
| Modelos realtime de voz de OpenAI | no disponible | no disponible | Speech-to-speech propietario | Propietaria | API |
| Alternativas open source full-duplex | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card afirma que Sophon-Realtime v2 supera a todos los modelos de voz realtime de OpenAI en Big Bench Audio (97,1), pero no se aportan en la informacion disponible las cifras concretas de esos competidores ni de otras alternativas open source comparables.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad frente a la version de precision completa; la propia card remite a mediciones propias de esta build que no se incluyen en el extracto.
- No se han publicado datos de sesgos, tasas de alucinacion ni evaluaciones de robustez para esta version.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones de larga duracion.
- Aunque la model card lista 14 idiomas, los metadatos de Hugging Face solo declaran en y zh; conviene validar el rendimiento real en el resto antes de produccion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo incluye componentes de terceros (por ejemplo, el VAD Silero con licencia MIT) cuyos terminos deben respetarse.
- El razonamiento en segundo plano y el compromiso tardio dependen de la politica del gateway (`LEAD`, cinco reglas); un despliegue sin esa capa puede degradar la calidad hasta el 87% observado sin politica.
- Requiere una GPU de 32 GB o mas para esta build; no se garantiza su funcionamiento en GPUs de consumo de 24 GB.
- El soporte de tool calling y function calling no esta documentado.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-4bit
- Modelo base en precision completa: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B
- Build MLX para Mac: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-MLX
- Build GGUF para llama.cpp: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-GGUF
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime-v2
- Repositorio GitHub: https://github.com/adventists-ai/sophon-realtime
- Paper arXiv 2612.12517: https://arxiv.org/abs/2612.12517
- Paper arXiv 2612.14317: https://arxiv.org/abs/2612.14317
