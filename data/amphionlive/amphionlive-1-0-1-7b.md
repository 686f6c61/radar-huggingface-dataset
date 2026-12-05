# AmphionLive/AmphionLive-1.0-1.7B

## Resumen

AmphionLive-1.0-1.7B es un modelo de audio full-duplex desarrollado por AmphionLive, construido mediante la fusion de un adaptador LoRA del denominado "Thinker" de AmphionLive sobre el backbone de texto Qwen/Qwen3-1.7B en BF16. Su proposito es habilitar conversacion de voz simultanea en ambos sentidos (full-duplex), una capacidad que los modelos de voz por turnos no ofrecen de forma nativa. El snapshot incluye el tokenizer, la plantilla de chat, el proyector de audio y las cabezas duplex, y esta pensado para servirse junto con un encoder de audio externo y un modulo Talker separado.

El modelo no es autonomo: segun la model card, requiere un encoder de streaming (Nemotron 3.5 ASR streaming 0.6B de NVIDIA) y el Talker compartido de AmphionLive para generar audio, con `talker_bridge: false`. El Thinker y el tokenizer se cargan directamente desde el directorio del checkpoint. Esto lo convierte en una pieza de un pipeline mayor de voz conversacional en tiempo real, no en un modelo de chat de texto al uso.

Con 1.720.574.976 parametros y un repositorio de 4,1 GB, es un modelo compacto que hereda del Qwen3-1.7B su capacidad de razonamiento y generacion de texto, sobre la que se anaden las cabezas de audio y duplex. Su relevancia radica en explorar interaccion por voz de baja latencia con licencia Apache 2.0, aunque su ecosistema de despliegue es especifico y poco estandarizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B) con adaptador Thinker fusionado, proyector de audio y cabezas duplex |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto Qwen3-1.7B, un transformer denso de 1,7 mil millones de parametros. Sobre el se fusiona en BF16 un adaptador LoRA del Thinker de AmphionLive, y el snapshot incorpora ademas el tokenizer, la plantilla de chat, un proyector de audio y las cabezas duplex que gestionan la interaccion full-duplex. La plantilla de chat sigue el formato de Xiaomi MiMo.

El entrenamiento se realizo como un finetune del backbone Qwen3-1.7B, pero la model card no detalla el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion principal es la arquitectura full-duplex, que permite procesar entrada y salida de audio de forma simultanea, apoyandose en un encoder de streaming externo y en un Talker separado para la sintesis de voz.

## Capacidades

- Generacion de texto y razonamiento heredados del backbone Qwen3-1.7B.
- Procesamiento de audio de entrada mediante proyector de audio y encoder de streaming externo.
- Interaccion full-duplex: capacidad de escuchar y hablar de forma simultanea, segun la arquitectura duplex declarada.
- Integracion con el Talker compartido de AmphionLive para la generacion de voz.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo puede gestionar interaccion hablada full-duplex, permitiendo que el usuario interrumpa o hable mientras el asistente responde, gracias a las cabezas duplex y al encoder de streaming.
- Atencion al cliente telefonica: combinado con el Talker y el encoder de ASR, puede sostener conversaciones de voz naturales con baja latencia, adecuado para centralitas y sistemas IVR avanzados.
- Interfaces conversacionales para dispositivos: al ser un modelo de 1,7B, puede desplegarse en entornos con recursos limitados para dotar de voz bidireccional a altavoces, wearables o terminales embebidos.
- Traduccion o asistencia en conversaciones en vivo: el pipeline de audio a audio permite procesar el habla del interlocutor y responder verbalmente, util en herramientas de asistencia presencial.
- Investigacion en speech-to-speech: sirve como base reproducible con licencia Apache 2.0 para experimentar con arquitecturas full-duplex y comparar con modelos por turnos.
- Prototipado de agentes de voz con razonamiento: el backbone Qwen3 aporta capacidad de razonamiento textual que puede aprovecharse para decidir respuestas antes de sintetizarlas con el Talker.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,1 GB en BF16; en BF16 se necesitan aproximadamente 4-5 GB solo para los pesos, mas memoria para el encoder de streaming y el Talker externos.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) deberia ser suficiente para el checkpoint en BF16, sin contar los modulos auxiliares.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 1,7B, aunque el pipeline completo depende del encoder y el Talker.
- Opciones de despliegue: el autor indica servir mediante el runtime propio de AmphionLive (`--checkpoint`), con `encoder_path` apuntando al encoder Nemotron 3.5 streaming y `dots_path` al Talker compartido. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-1.7B | 1,72B | No disponible | Si (segun model card) | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base) | 1,7B | No disponible | No | Apache 2.0 | Hugging Face |
| Modelos de voz por turnos | Variable | Variable | No | Variable | Variable |

La comparacion con alternativas full-duplex concretas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es autonomo: requiere un encoder de audio externo (Nemotron 3.5 streaming) y el Talker compartido de AmphionLive, lo que complica el despliegue y anade dependencias.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- No se especifican los idiomas soportados, lo que impide garantizar cobertura multilingue en produccion.
- El ecosistema de serving es propietario del proyecto (runtime de AmphionLive); no hay evidencia de soporte en vLLM, llama.cpp u otros motores estandar.
- Aunque la licencia es Apache 2.0, la plantilla de chat de Xiaomi MiMo conserva terminos MIT y el backbone Qwen3-1.7B su propia licencia Apache 2.0; conviene revisar los ficheros LICENSE-BASE-QWEN.txt y LICENSE-MIMO.txt antes de uso comercial.
- El modelo tiene muy pocas descargas y likes (6 y 0 en el momento de la consulta), lo que sugiere escasa validacion por parte de la comunidad.
- Para produccion en voz, la latencia del pipeline completo (encoder + Thinker + Talker) no esta cuantificada, un riesgo relevante para aplicaciones en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Backbone base: https://huggingface.co/Qwen/Qwen3-1.7B
- Encoder de streaming Nemotron 3.5: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Talker compartido de AmphionLive: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Guia de serving: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#the-checkpoint
- Plantilla de chat Xiaomi MiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Revision original del adaptador: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B/tree/54d289e0cfd4b718e0fc07200a2bf1eb41fdc094
