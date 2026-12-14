# esceptico/gemma-4-12b-voice-interaction

## Resumen

`esceptico/gemma-4-12b-voice-interaction` es un adaptador PEFT (LoRA) sobre `google/gemma-4-12B-it` que convierte un modelo multimodal texto-imagen-audio en un modelo de interaccion de voz full-duplex. Lo desarrolla el usuario `esceptico` para la competicion White Circle Halo (pista `ft-gemma`). En lugar del ciclo clasico de turnos (`model.generate` sobre una transcripcion completa), el modelo consume audio mono a 16 kHz en pasos de 200 ms sobre una KV cache incremental y decide en cada tick entre tres acciones nativas: esperar (`<unused0>`), responder (`<unused1>`) o delegar a un worker asincrono mediante tool calling (`<|tool_call>call:delegate{...}<tool_call|>`).

El modelo base, Gemma-4 12B IT, aporta la torre de audio y la capacidad de razonamiento en texto; el adaptador anade la politica de gestion de turnos (take-turn), deteccion de fin de turno y comportamiento de delegacion asincrona. El repositorio contiene dos adaptadores secuenciales: un `warmup` sobre tokens reservados y un `sft` con LoRA supervisado, que deben fusionarse en ese orden.

Es relevante porque ataca un problema practico poco cubierto por los LLM de voz convencionales: decidir cuando intervenir en una conversacion en tiempo real, sin cortar al usuario y manteniendo la coherencia mientras un worker de fondo resuelve una consulta. Los resultados publicados muestran una mejora sustancial frente al modelo base en take-turn y delegacion, aunque con margen claro de mejora en calidad de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma-4 12B IT) con adaptadores LoRA PEFT secuenciales; bucle de interaccion full-duplex sobre KV cache incremental |
| Parametros totales | 12B (modelo base); tamano de los adaptadores no disponible (repo de 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | en (segun model card) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Modelo base | google/gemma-4-12B-it (revision `43c9d014b231474fa7212dbb48a762566c2b255d`) |
| Modalidad de entrada | audio mono 16 kHz (3.200 muestras por tick, 5 tokens de audio) |
| Modalidad de salida | texto (respuestas cortas) y tool calls |
| Paso temporal | 200 ms |
| Tokens especiales | `<unused0>` (wait), `<unused1>` (say), `<|tool_call>` (delegate) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer multimodal con torre de audio y de imagen, y anade dos adaptadores PEFT entrenados con la herramienta Halo (`github.com/whitecircle/halo`). El primero, `warmup/`, se entrena sobre tokens reservados para que el modelo aprenda a emitir `<unused0>` y `<unused1>` como acciones de decision. El segundo, `sft/`, es un LoRA de ajuste supervisado que ensena la politica de gestion de turnos, la generacion de respuestas cortas y la emision de tool calls de delegacion. Ambos se fusionan en orden con `merge_and_unload()` antes de la inferencia.

La innovacion clave es el protocolo de interaccion: no hay generacion autoregresiva libre, sino un bucle de 200 ms en el que cada chunk de audio (3.200 muestras) se procesa junto a la KV cache acumulada y se inspecciona el siguiente token. Si es `wait`, se anade `<unused0>` al siguiente tick; si es `say` o `<|tool_call>`, se decodifica de forma greedy hasta `\n` o EOS y se continua el streaming. Cuando un worker de fondo termina una consulta delegada, su respuesta se inyecta como texto en el siguiente tick para que el modelo la reporte en el flujo. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Interaccion de voz full-duplex: escucha continua y decide en cada tick de 200 ms si esperar, responder o delegar.
- Gestion de turnos (take-turn): distingue cuando el usuario se dirige al asistente de conversaciones de fondo o pausas a mitad de frase.
- Deteccion de fin de turno (EOT) con latencia mediana de 220 ms.
- Respuestas de texto cortas y naturales al final del turno.
- Tool calling nativo mediante `<|tool_call>call:delegate{query:"..."}<tool_call|>` para enviar trabajo a un worker asincrono.
- Razonamiento asincrono: mantiene la conversacion abierta mientras el worker resuelve y reporta el resultado en stream.
- Capacidades de texto heredadas del modelo base: MMLU 75,5 % y GSM8K 98,0 % en la evaluacion neutral sin thinking.
- Capacidades multimodales del base (imagen y audio) segun `google/gemma-4-12B-it`; el adaptador se centra en audio.
- Idioma: ingles (unico idioma declarado en la model card).

## Casos de uso

- Asistente de voz en tiempo real para atencion al cliente: el bucle de 200 ms y la KV cache incremental permiten mantener una conversacion telefonica natural, decidiendo cuando intervenir sin cortar al usuario y derivando consultas complejas a un backend mediante `delegate`.
- Agentes de voz con tareas de fondo: en un asistente domestico, el modelo puede seguir conversando mientras un worker consulta el calendario o el estado de un pedido y reportar el resultado en el mismo flujo de audio.
- Reuniones y transcripcion asistida: los resultados en AMI Unseen Meetings (0 falsos disparos por hora) sugieren uso como escucha pasiva que solo interviene cuando se le address, util para asistentes de reunion.
- Sistemas de dictado y hands-free: respuestas cortas y take-turn controlado para interfaces de voz en movilidad o entornos con ruido de fondo.
- Investigacion en interaccion humano-maquina: base para experimentos de turn-taking, deteccion de EOT y politicas de delegacion asincrona, con protocolo reproducible (Halo, `eval_holistic_local.py`, `eval_neutral_capabilities.py`).
- Prototipos de agentes telefonicos con tool calling: integracion en pipelines donde el LLM de voz debe lanzar acciones (reservas, consultas, escalado a humano) sin perder el hilo de la conversacion.
- Evaluacion de latencia en produccion: el modelo permite medir latencia EOT y tasa de falsa interrupcion, metricas criticas para desplegar asistentes de voz.

## Benchmarks y rendimiento

Resultados publicados en la model card (adaptador `v17` frente al base Gemma-4 12B; evaluacion con `eval_holistic_local.py` y `eval_neutral_capabilities.py`, juicios con `gpt-6.2-sol`):

| Suite | Metrica | Base Gemma-4 12B | Adaptador v17 |
|---|---|---:|---:|
| VoiceBench Human (60 clips) | Take-turn rate | 0,0 % | 100,0 % |
| VoiceBench Human (60 clips) | Holistic quality | 0,0 % | 35,0 % |
| AsyncVoiceBench (24 episodios) | Tool start recall | 0,0 % | 100,0 % |
| AsyncVoiceBench (24 episodios) | Cancel recall | 0,0 % | 33,3 % |
| AsyncVoiceBench (24 episodios) | Follow-up answer rate | 0,0 % | 46,6 % |
| AsyncVoiceBench (24 episodios) | Response quality | 0,0 % | 31,3 % |
| Audio MultiChallenge (24 chats) | Take-turn rate | 0,0 % | 54,2 % |
| Audio MultiChallenge (24 chats) | Atomic rubric pass rate | 0,0 % | 28,0 % |
| Smart-Turn v3.2 Human (80 clips) | EOT ROC-AUC | 50,0 % | 74,3 % |
| Smart-Turn v3.2 Human (80 clips) | Take-turn rate | 0,0 % | 67,5 % |
| Smart-Turn v3.2 Human (80 clips) | False interruption rate (TOR) | 0,0 % | 52,5 % |
| Smart-Turn v3.2 Human (80 clips) | Median EOT latency | n/a | 220 ms |
| AMI Unseen Meetings (30 clips) | Zero-false-trigger rate | 100,0 % | 100,0 % |
| AMI Unseen Meetings (30 clips) | False actions per hour | 0,0 | 0,0 |
| Neutral Capabilities (no-thinking) | MMLU (200 test estratificado) | 72,0 % | 75,5 % |
| Neutral Capabilities (no-thinking) | GSM8K (100 test, 1024 tok) | 98,0 % | 98,0 % |
| Neutral Capabilities (no-thinking) | General text (16 probes) | 93,8 % | 93,8 % |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24 GB solo para los pesos del modelo base de 12B, mas la KV cache incremental y las activaciones; el ejemplo oficial usa `device_map="cuda:0"` y `dtype=torch.bfloat16`.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue comodo; en consumer, una RTX 4090 (24 GB) puede quedar justa en bf16 y requerir cuantizacion (no documentada).
- Cabe en consumer GPU solo con cuantizacion o en GPUs de 24 GB con margen limitado; no se publican pesos GGUF ni cuantizaciones oficiales.
- Opciones de despliegue: el codigo de ejemplo usa `transformers` con `AutoModelForImageTextToText`, `peft` y `sdpa`; el bucle de streaming depende de `halo.data.audio_stream`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y el protocolo de tick a tick hace improbable un despliegue directo en esos motores sin adaptacion.
- Latencia: EOT mediana de 220 ms segun la model card; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esceptico/gemma-4-12b-voice-interaction | 12B (base) + LoRA | no disponible | Voz full-duplex con take-turn y delegacion | gemma | Hugging Face (adaptador) |
| google/gemma-4-12B-it | 12B | no disponible | Multimodal texto-imagen-audio turn-based | gemma | Hugging Face |
| Modelos de voz full-duplex comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre alternativas directas de voz full-duplex con las que comparar parametros y rendimiento; la comparativa se limita al modelo base.

## Limitaciones y advertencias

- La model card declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- La calidad de respuesta es limitada: holistic quality 35,0 %, response quality 31,3 % y atomic rubric pass rate 28,0 %, lo que indica respuestas correctas pero poco refinadas.
- Cancel recall del 33,3 %: el modelo no siempre detecta cuando debe cancelar una delegacion en curso.
- False interruption rate (TOR) del 52,5 % en Smart-Turn v3.2: riesgo alto de interrumpir al usuario en produccion.
- Take-turn rate del 54,2 % en Audio MultiChallenge: cobertura parcial en conversaciones complejas.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas.
- El protocolo de inferencia es no estandar (bucle de 200 ms, tokens `<unused0>`/`<unused1>`, inyeccion de respuestas de worker); integrarlo en produccion requiere adaptar el codigo y no es compatible con `model.generate` convencional.
- Licencia `gemma`: sujeto a los terminos de uso de Gemma, con restricciones para uso comercial que deben revisarse antes de desplegar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria independiente.
- No se publican datos de entrenamiento, composicion del dataset ni proceso de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos.
- El ejemplo de la model card esta truncado; el bucle de streaming debe completarse segun la logica descrita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esceptico/gemma-4-12b-voice-interaction
- Demo interactiva (Space): https://huggingface.co/spaces/esceptico/gemma-4-voice-interaction
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Herramienta Halo: https://github.com/whitecircle/halo
- Competicion White Circle Halo: no disponible (referenciada en la model card sin URL)
