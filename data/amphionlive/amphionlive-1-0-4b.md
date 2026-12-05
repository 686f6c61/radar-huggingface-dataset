# AmphionLive/AmphionLive-1.0-4B

## Resumen

AmphionLive-1.0-4B es un modelo de audio conversacional de tipo full-duplex desarrollado por AmphionLive, construido a partir del backbone de texto Qwen3-4B. Se trata de un fine-tuning en el que un adaptador LoRA (denominado "Thinker" por el autor) se ha fusionado en BF16 sobre el modelo base, y el snapshot resultante incorpora ademas el tokenizador, la plantilla de chat, un proyector de audio y las cabezas duplex necesarias para la interaccion por voz. Con 4.022.468.096 parametros reales (segun los pesos en safetensors), el modelo resuelve el problema de la conversacion de voz bidireccional y de baja latencia, donde el sistema debe escuchar y hablar simultaneamente en lugar de esperar turnos estrictos.

La relevancia actual del modelo radica en su enfoque de arquitectura desacoplada: el checkpoint no funciona de forma autonoma, sino que requiere un encoder de audio externo (el Nemotron 3.5 streaming encoder de NVIDIA, de 0,6B) y un componente "Talker" compartido alojado en otro repositorio. Esta separacion permite sustituir el encoder o el sintetizador sin reentrenar el nucleo de razonamiento, algo poco habitual en modelos de audio integrados.

El modelo se distribuye bajo licencia Apache 2.0, con un tamano de repositorio de 9,0 GB, y esta pensado para ser servido mediante el stack propio de AmphionLive. Su adopcion es todavia muy incipiente (2 descargas y 0 likes en el momento de la consulta), por lo que debe considerarse un artefacto de investigacion mas que un modelo listo para produccion masiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3-4B) con adaptador LoRA fusionado, proyector de audio y cabezas duplex para interaccion full-duplex |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el snapshot se publica en BF16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (plantilla de chat de Xiaomi MiMo bajo MIT) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B |
| Encoder de audio requerido | nvidia/nemotron-3.5-asr-streaming-0.6b |
| Componente Talker | AmphionLive/AmphionLive-1.0-Talker (compartido) |
| Tamano del repositorio | 9,0 GB |

## Arquitectura y entrenamiento

El modelo parte del transformer denso Qwen3-4B como nucleo de razonamiento y lenguaje. Sobre el se ha fusionado un adaptador LoRA en BF16 que el autor denomina "Thinker", encargado de adaptar el backbone de texto al dominio de la conversacion de audio. El snapshot incluye ademas un proyector de audio que traduce las representaciones del encoder acustico al espacio del modelo de lenguaje, y unas cabezas duplex que gestionan el flujo bidireccional de entrada y salida de audio. La plantilla de chat incorporada sigue el formato de Xiaomi MiMo.

El entrenamiento se realizo como fine-tuning del modelo base (relacion `finetune` declarada en la model card). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica principal es la separacion de responsabilidades en tres piezas (encoder de streaming, Thinker y Talker), lo que permite el modo full-duplex: el encoder Nemotron 3.5 procesa audio de forma continua mientras el Thinker razona y el Talker sintetiza la respuesta, habilitando interrupciones y solapamiento entre escucha y habla. El despliegue se realiza con `talker_bridge: false`, es decir, el Thinker y el tokenizador se cargan directamente desde el directorio del checkpoint.

## Capacidades

- Conversacion de voz full-duplex: escucha y habla de forma simultanea, permitiendo interrupciones y respuestas solapadas.
- Razonamiento y generacion de texto heredados del backbone Qwen3-4B.
- Procesamiento de audio en streaming mediante el encoder Nemotron 3.5 (ASR en tiempo real).
- Sintesis de voz a traves del componente Talker compartido.
- Integracion de un proyector de audio que alinea las representaciones acusticas con el espacio del modelo de lenguaje.
- Plantilla de chat compatible con el formato de Xiaomi MiMo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de voz conversacionales de baja latencia: el modelo, combinado con el encoder de streaming, permite mantener dialogos hablados con interrupciones naturales, adecuado para interfaces manos libres.
- Atencion al cliente telefonica: la arquitectura full-duplex posibilita que el agente escuche mientras responde, reduciendo la sensacion de turnos rigidos en llamadas automatizadas.
- Traduccion simultanea hablada: el flujo continuo de audio de entrada y salida permite plantear escenarios de interpretacion en tiempo real, siempre que se validen los idiomas soportados.
- Subtitulado y transcripcion en directo: el encoder Nemotron 3.5 esta disenado para ASR en streaming, por lo que el conjunto puede emplearse en pipelines de transcripcion con respuesta hablada.
- Agentes de voz para entornos interactivos (kioscos, domotica): el Thinker aporta razonamiento sobre el backbone Qwen3 mientras el Talker genera respuestas habladas, util para asistentes embebidos.
- Investigacion en interaccion humano-maquina: la separacion modular (encoder, Thinker, Talker) facilita experimentar con sustitucion de componentes sin reentrenar el nucleo.
- Prototipos de tutores o companeros conversacionales: el contexto de dialogo hablado con interrupciones encaja en aplicaciones educativas donde el usuario necesita respuestas inmediatas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para los pesos del checkpoint (4,02B parametros x 2 bytes), mas el encoder Nemotron 3.5 de 0,6B y el Talker externo, por lo que el total supera los 9-10 GB en BF16.
- En cuantizacion de 8 bits, la estimacion rondaria los 4-5 GB para el nucleo, aunque no se documentan variantes cuantizadas oficiales.
- GPU recomendadas: A100 o H100 para despliegue concurrente y baja latencia; RTX 4090 (24 GB) suficiente para una instancia en BF16 con margen para encoder y Talker.
- GPU de consumo: cabe en RTX 4090 y previsiblemente en RTX 3090 (24 GB); en tarjetas de 12-16 GB requeriria cuantizacion, no documentada.
- Opciones de despliegue: el stack propio de AmphionLive (guia de serving en el repositorio AmphionTeam/AmphionLive); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-4B | 4,02B | no disponible | Audio full-duplex sobre Qwen3-4B | Apache 2.0 | Hugging Face, stack propio |
| Qwen3-4B (base) | 4B | no disponible en esta ficha | Texto puro | Apache 2.0 | Amplia, multiples runtimes |
| Moshi (Kyutai) | ~7B | no disponible en esta ficha | Audio full-duplex nativo | no disponible en esta ficha | Hugging Face |
| Qwen2.5-Omni | no disponible en esta ficha | no disponible | Multimodal audio-texto | no disponible en esta ficha | Hugging Face |

La comparativa con Moshi y Qwen2.5-Omni se ofrece como referencia de categoria (audio conversacional); los datos concretos de esos modelos no se han verificado en la informacion disponible y deben consultarse en sus fichas oficiales.

## Limitaciones y advertencias

- El checkpoint no es autonomo: requiere el encoder Nemotron 3.5 y el Talker compartido, ademas del stack de serving de AmphionLive, lo que limita su portabilidad.
- No se documentan idiomas soportados, lo que impide garantizar calidad multilingue sin evaluacion previa.
- No se especifica la longitud de contexto, factor critico para dialogos largos o conversaciones con historial extenso.
- Riesgo de alucinacion inherente al backbone Qwen3-4B, agravado en el dominio de audio si el encoder produce transcripciones erroneas.
- No hay benchmarks publicados, por lo que el rendimiento real en ASR, latencia y calidad de sintesis es desconocido.
- Adopcion practicamente nula (2 descargas, 0 likes): ausencia de validacion por la comunidad y riesgo de bugs no documentados.
- La licencia Apache 2.0 cubre las contribuciones de AmphionLive y el backbone Qwen3; la plantilla de chat de Xiaomi MiMo retiene terminos MIT que deben respetarse.
- No se documentan sesgos conocidos; al derivar de Qwen3-4B, hereda los sesgos del corpus de entrenamiento original, no evaluados en esta ficha.
- Uso en produccion desaconsejado sin una evaluacion propia de latencia, calidad de audio y robustez ante ruido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Encoder Nemotron 3.5 streaming: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Plantilla de chat Xiaomi MiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Guia de serving: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#the-checkpoint
- Revision original del adaptador: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B/tree/d179bd15affa2ec80acdf13ccef433fdd2922732
