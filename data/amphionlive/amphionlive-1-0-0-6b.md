# AmphionLive/AmphionLive-1.0-0.6B

## Resumen

AmphionLive-1.0-0.6B es un modelo de audio conversacional de extremo a extremo (full-duplex) desarrollado por AmphionLive, construido sobre el backbone de texto Qwen/Qwen3-0.6B. El modelo combina un componente de razonamiento de texto (denominado Thinker en la model card) con un proyector de audio y cabezas duplex, lo que permite mantener conversaciones de voz bidireccionales en tiempo real. Con 596 millones de parametros, es un modelo compacto pensado para despliegue con baja latencia.

La relevancia del modelo radica en su enfoque full-duplex: a diferencia de los pipelines clasicos de ASR seguido de LLM y luego TTS, AmphionLive integra la gestion del flujo de audio de entrada y salida de forma simultanea. El snapshot publicado incluye el tokenizer, la plantilla de chat, el proyector de audio y las cabezas duplex, y esta disenado para servirse a traves del runtime propio de AmphionLive, que orquesta un encoder de audio externo y un modulo Talker compartido.

El modelo se distribuye bajo licencia Apache 2.0 y su backbone Qwen3-0.6B tambien es Apache 2.0. Es una finetune del modelo base Qwen3-0.6B en BF16, con el adaptador LoRA del Thinker fusionado en los pesos. Su tamano reducido lo hace apto para entornos con recursos limitados, aunque su uso esta ligado al ecosistema de serving de AmphionLive.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3) con proyector de audio y cabezas duplex; componente Thinker + modulo Talker externo |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (contribuciones AmphionLive y backbone Qwen3-0.6B); plantilla de chat Xiaomi MiMo bajo MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto Qwen/Qwen3-0.6B, un transformer decoder de 0.6B parametros. Sobre el se fusiona en BF16 el adaptador LoRA del Thinker, y se anaden un proyector de audio y cabezas duplex para la gestion del flujo de audio bidireccional. El snapshot incluye tambien el tokenizer y la plantilla de chat, que sigue el formato de Xiaomi MiMo.

El sistema completo requiere componentes externos para funcionar: un encoder de audio en streaming (Nemotron 3.5 streaming encoder, `nvidia/nemotron-3.5-asr-streaming-0.6b`) y un modulo Talker compartido (`AmphionLive/AmphionLive-1.0-Talker`), configurado con `talker_bridge: false`. El Thinker y el tokenizer se cargan directamente desde el directorio del checkpoint. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Conversacion de voz full-duplex: gestion simultanea de audio de entrada y salida en tiempo real.
- Razonamiento de texto heredado del backbone Qwen3-0.6B (componente Thinker).
- Procesamiento de audio mediante proyector dedicado y encoder externo en streaming.
- Integracion con modulo Talker para la generacion de respuesta hablada.
- Plantilla de chat compatible con el formato Xiaomi MiMo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible (la model card no menciona etiquetas think).

## Casos de uso

- Asistentes de voz en tiempo real: el modelo puede mantener conversaciones habladas bidireccionales gracias a su arquitectura full-duplex, adecuado para interfaces de voz interactivas de baja latencia.
- Atencion al cliente telefonica automatizada: la gestion simultanea de entrada y salida de audio permite respuestas naturales sin esperas rigidas entre turnos.
- Dispositivos de asistencia en el hogar: su tamano de 0.6B y su naturaleza compacta lo hacen viable en hardware con recursos limitados junto al runtime de AmphionLive.
- Traduccion o dictado por voz en streaming: el encoder de audio en streaming y el Thinker permiten procesar habla continua y generar texto o respuesta hablada.
- Prototipado de agentes conversacionales de voz: util para investigadores que quieran experimentar con pipelines full-duplex sin depender de modelos de gran tamano.
- Integracion en aplicaciones de accesibilidad: conversacion por voz para usuarios con movilidad reducida, con respuesta hablada generada por el modulo Talker.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1.5 GB en BF16; en FP16/BF16 se requiere aproximadamente esa cantidad de VRAM mas el overhead del encoder de audio y el modulo Talker. En cuantizaciones de 8 bits o 4 bits el peso del backbone se reduciria, pero no se han publicado cuantizaciones.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una GPU consumer con 8 GB o mas podria alojar el backbone en BF16, aunque el sistema completo depende del encoder y del Talker.
- Cabe en GPU consumer: probablemente si para el backbone, pero el sistema completo requiere verificar los requisitos del encoder Nemotron y del Talker compartido.
- Opciones de despliegue: runtime propio de AmphionLive (directorio pasado como `--checkpoint`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-0.6B | 0.6B | no disponible | Audio full-duplex sobre Qwen3 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 0.6B | no disponible | Texto | Apache 2.0 | Hugging Face |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0.6B | no disponible | ASR en streaming (encoder) | no disponible | Hugging Face |
| AmphionLive/AmphionLive-1.0-Talker | no disponible | no disponible | Generacion de voz (Talker) | no disponible | Hugging Face |

La comparativa directa con otros modelos de audio full-duplex del mismo tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de componentes externos: el modelo no funciona de forma autonoma; requiere el encoder Nemotron 3.5 streaming y el modulo Talker compartido, ademas del runtime de AmphionLive.
- Uso ligado al ecosistema AmphionLive: no se documentan opciones de despliegue alternativas (vLLM, llama.cpp, etc.).
- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Qwen3-0.6B, podria heredar sesgos del backbone, pero no se detallan.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el backbone de 0.6B es propenso a errores en tareas complejas.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial de las contribuciones de AmphionLive y del backbone Qwen3; la plantilla de chat Xiaomi MiMo esta bajo MIT. Conviene revisar los terminos de los componentes externos (encoder y Talker), cuya licencia no se detalla.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado recientemente; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Encoder de audio: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Modulo Talker: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Plantilla de chat (Xiaomi MiMo): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Guia de serving: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#the-checkpoint
