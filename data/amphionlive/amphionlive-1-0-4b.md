# AmphionLive/AmphionLive-1.0-4B

## Resumen

AmphionLive-1.0-4B es un modelo de interaccion por voz full-duplex desarrollado por AmphionLive, construido como un fine-tuning con LoRA fusionado sobre el backbone Qwen/Qwen3-4B. Su proposito es procesar audio entrante en tramas de 80 ms mientras genera respuesta hablada de forma simultanea, permitiendo que el usuario interrumpa a mitad de una respuesta. El checkpoint publicado incluye el Thinker en BF16, el tokenizer, la plantilla de chat, un proyector de audio y cabezas duplex.

El modelo se presenta como un checkpoint de tamano medio para uso conversacional, con 4.022.468.096 parametros totales y un repositorio de 9,0 GB. Se distribuye bajo licencia Apache 2.0 (con la plantilla de chat de Xiaomi MiMo bajo MIT) y forma parte de una familia con variantes de 0,6B, 1,7B y 9B, ademas de un Talker compartido que se descarga por separado. Su relevancia actual radica en que ofrece una pila open source completa de interaccion vocal full-duplex, un area donde la mayoria de sistemas comerciales son propietarios.

La arquitectura combina un LLM de tipo transformer (Qwen3-4B) con un encoder de audio externo (nvidia/nemotron-3.5-asr-streaming-0.6b) y un modulo Talker para la sintesis de voz, coordinados por el harness de AmphionLive.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B) con proyector de audio y cabezas duplex; encoder de audio externo y Talker separado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); bundle MLX 4-bit disponible en repo separado |
| Idiomas soportados | no disponible (la model card lo describe como multilingue sin listar idiomas) |
| Licencia | Apache 2.0 (plantilla de chat MiMo bajo MIT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

AmphionLive-1.0-4B parte de Qwen/Qwen3-4B y le aplica un fine-tuning con LoRA que en este checkpoint aparece fusionado en los pesos BF16. El sistema completo anade un proyector de audio y cabezas duplex para gestionar el flujo bidireccional de audio, y depende en tiempo de ejecucion de un encoder de audio en streaming (nemotron-3.5-asr-streaming-0.6b) y de un Talker compartido (AmphionLive-1.0-Talker) para la generacion de voz. La plantilla de chat incluida sigue el formato de Xiaomi MiMo.

El modelo procesa audio entrante en tramas de 80 ms mientras habla, lo que habilita la interrupcion a mitad de respuesta. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona el dataset EmiliaDuplex (en ediciones Full Stereo y Compact) como parte del ecosistema del proyecto, pero no detalla su uso en el entrenamiento de este checkpoint concreto. Para fine-tuning adicional, el autor publica los pesos LoRA sin fusionar en la revision `d179bd15`, que deben usarse con el Qwen3-4B original.

## Capacidades

- Interaccion de voz full-duplex: procesa audio en tramas de 80 ms mientras genera respuesta, con soporte de interrupcion del usuario a mitad de turno.
- Audio-to-audio: entrada y salida en audio, con pipeline declarado `audio-to-audio`.
- Respuesta a preguntas por voz: el harness permite formular preguntas habladas y recibir respuestas habladas.
- Tool calling y delegacion a agentes: segun la model card, el harness puede invocar herramientas y delegar tareas largas a un agente backend (por ejemplo, un agente de programacion).
- Capacidad multilingue declarada, sin listado de idiomas en la informacion disponible.
- Razonamiento y generacion de texto heredados del backbone Qwen3-4B (no detallado en la model card).
- No se documentan capacidades de vision ni de audio no vocal.

## Casos de uso

- Asistentes de voz conversacionales en tiempo real: el modelo procesa audio en tramas de 80 ms y permite interrupciones, lo que lo hace adecuado para interfaces donde el usuario necesita corregir o cortar al asistente sin esperar a que termine.
- Atencion al cliente telefonica: puede gestionar conversaciones habladas multi-turno con barge-in natural, integrandose con un backend para consultar estado de pedidos o abrir incidencias mediante tool calling.
- Delegacion a agentes de programacion por voz: el harness permite que el usuario dicte una tarea y el modelo la derive a un agente backend, util en entornos de desarrollo manos libres.
- Educacion y tutoria oral: conversaciones habladas con interrupciones para practicar idiomas o resolver dudas, aprovechando la naturaleza full-duplex.
- Accesibilidad: interfaz vocal para usuarios con movilidad reducida, con respuesta inmediata e interrumpible.
- Kioscos y terminales interactivos: puntos de atencion en comercios o aeropuertos donde la latencia de turno y la capacidad de interrupcion son criticas.
- Prototipado de investigacion en interaccion vocal: al ser open source con pesos y harness publicos, sirve como base para experimentos de dialogo hablado full-duplex.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento operativo documentado es el consumo de memoria: el servidor completo alcanzo un pico de 19,9 GiB desde arranque en frio hasta una respuesta emitida en streaming sobre una A100 de 80 GB, usando este checkpoint BF16 y el Talker BF16 compartido.

## Requisitos de hardware

- VRAM estimada: el servidor completo (checkpoint BF16 de 4B, encoder de audio y Talker compartido) alcanza un pico de 19,9 GiB en A100 80 GB segun la model card.
- GPU recomendadas: A100 80 GB es la configuracion medida por el autor; por el pico de memoria, GPUs con 24 GB o mas son el minimo practico para el stack completo en BF16.
- GPU consumer: no se documenta una configuracion consumer para el stack CUDA completo; existe un bundle MLX 4-bit para Apple Silicon (AmphionLive-1.0-4B-MLX-4bit) que reduce el requisito de memoria, aunque no se publican cifras concretas.
- Despliegue: servidor propio `amphionlive1.batched_server` con configuracion YAML (`encoder_path`, `dots_path`, `talker_bridge`); cliente web incluido. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la unica referencia temporal es el tamano de trama de 80 ms del audio entrante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-4B | 4,02B | no disponible | Si (tramas de 80 ms) | Apache 2.0 | Hugging Face, GitHub |
| AmphionLive-1.0-1.7B | 1,7B (nominal) | no disponible | Si | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-9B | 9B (nominal) | no disponible | Si | Apache 2.0 | Hugging Face |
| Qwen3-4B (backbone) | 4B | no disponible en esta ficha | No (solo texto) | Apache 2.0 | Hugging Face |

La comparativa con modelos de voz full-duplex de otros desarrolladores no esta disponible en la informacion proporcionada. Dentro de la propia familia, el 4B ocupa la posicion intermedia entre el 1,7B y el 9B, y comparte el Talker con el resto de variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3-4B, hereda los sesgos del backbone, que tampoco se detallan.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; el modelo puede generar respuestas incorrectas en preguntas factuales, como cualquier LLM de 4B.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada y la lista de idiomas soportados no se especifica, pese a declararse multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial; la plantilla de chat de Xiaomi MiMo conserva terminos MIT, que deben respetarse al redistribuir.
- Dependencias externas: el despliegue requiere descargar por separado el encoder de audio (nemotron-3.5-asr-streaming-0.6b) y el Talker (AmphionLive-1.0-Talker); sin ellos el checkpoint no funciona como sistema de voz completo.
- Caveat de produccion: el pico de 19,9 GiB medido en A100 80 GB implica que el stack completo no cabe en GPUs consumer de 16 GB en BF16; para entornos con menos memoria hay que recurrir al bundle MLX 4-bit en Apple Silicon o esperar variantes cuantizadas.
- Fine-tuning: para reentrenar hay que usar la revision `d179bd15` con los LoRA sin fusionar y el Qwen3-4B original, no el checkpoint principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Revision con LoRA sin fusionar: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B/tree/d179bd15affa2ec80acdf13ccef433fdd2922732
- Bundle MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B-MLX-4bit
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Paper (arXiv 2612.13684): https://arxiv.org/abs/2612.13684
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.13684
- Repositorio GitHub: https://github.com/AmphionTeam/AmphionLive
- Demo page EmiliaDuplex: https://emiliaduplex.github.io/
- Experiencia live: https://amphionlive.github.io/
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Dataset EmiliaDuplex-Compact: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex-Compact
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Variante 0.6B: https://huggingface.co/AmphionLive/AmphionLive-1.0-0.6B
- Variante 1.7B: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Variante 9B: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Todos los checkpoints: https://huggingface.co/AmphionLive
- Guia de setup GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#quick-start
- Cliente web: https://github.com/AmphionTeam/AmphionLive/blob/main/docs/get-started/hosts/web.md
- Plantilla de chat Xiaomi MiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
