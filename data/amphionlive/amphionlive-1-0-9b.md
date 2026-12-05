# AmphionLive/AmphionLive-1.0-9B

## Resumen

AmphionLive-1.0-9B es un modelo de audio conversacional de tipo full-duplex desarrollado por AmphionLive, construido sobre el backbone de texto XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B. El modelo combina un "Thinker" (adaptador LoRA fusionado en BF16 sobre el backbone de texto) con cabeceras duplex y un proyector de audio, lo que permite procesar y generar audio de forma simultanea en ambas direcciones, algo que los modelos de voz tradicionales de turnos no permiten.

La relevancia del modelo radica en su enfoque full-duplex: en lugar de esperar a que el usuario termine de hablar para responder, el sistema puede escuchar y hablar a la vez, lo que lo acerca a la dinamica de una conversacion humana real. El snapshot incluye tokenizer, chat template, proyector de audio y cabeceras duplex, y esta pensado para servirse mediante el stack propio de AmphionLive junto con el encoder de streaming Nemotron 3.5 de NVIDIA y el Talker compartido de AmphionLive.

Con 8.953.803.264 parametros (aproximadamente 9B), licencia Apache 2.0 sobre las contribuciones de AmphionLive y terminos MIT sobre el backbone MiMo, el modelo se posiciona como una base abierta para investigacion y desarrollo de asistentes de voz interactivos de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-9B via MiMo-V2.6) con adaptador Thinker fusionado, proyector de audio y cabeceras duplex |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (snapshot publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (contribuciones AmphionLive); backbone MiMo bajo MIT; Qwen3.5-9B bajo Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, que a su vez deriva de Qwen3.5-9B. Sobre ese backbone se fusiona en BF16 el adaptador LoRA del Thinker de AmphionLive, y se anaden un proyector de audio y cabeceras duplex. La arquitectura resultante es un sistema multimodal de audio con dos componentes diferenciados: el Thinker, que procesa la informacion y razona sobre el texto, y el Talker (servido por separado desde AmphionLive/AmphionLive-1.0-Talker), que genera la salida de audio. El modo full-duplex se habilita mediante las cabeceras duplex incluidas en el snapshot.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El modelo se sirve con el encoder de streaming Nemotron 3.5 ASR de NVIDIA (0.6B) y el Talker compartido, con `talker_bridge: false`, lo que sugiere una integracion modular donde el encoder de audio, el Thinker y el Talker operan como piezas separadas orquestadas por el stack de AmphionLive.

## Capacidades

- Procesamiento de audio en streaming mediante el encoder Nemotron 3.5 ASR de NVIDIA.
- Generacion de audio conversacional a traves del Talker compartido de AmphionLive.
- Operacion full-duplex: capacidad de escuchar y hablar simultaneamente, habilitada por las cabeceras duplex incluidas en el snapshot.
- Razonamiento y generacion de texto heredados del backbone MiMo-V2.6-Distill-Qwen-9B.
- Chat template compatible con el formato de Xiaomi MiMo.
- Integracion con el stack de serving de AmphionLive mediante checkpoint, encoder_path y dots_path.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de voz conversacionales de baja latencia: el caracter full-duplex permite que el asistente responda sin esperar a que el usuario termine de hablar, lo que resulta adecuado para interacciones naturales en atencion al cliente telefonica.
- Interrupcion y turn-taking natural: en aplicaciones de voz interactiva, las cabeceras duplex permiten gestionar interrupciones del usuario sin cortar abruptamente la respuesta, mejorando la experiencia en centros de llamadas automatizados.
- Traduccion simultanea de voz: al poder escuchar y generar audio a la vez, el modelo puede emplearse en escenarios de interpretacion en tiempo real donde la latencia es critica.
- Transcripcion y respuesta en streaming: combinado con el encoder Nemotron 3.5, puede transcribir audio entrante mientras prepara la respuesta, util en herramientas de accesibilidad para personas con discapacidad auditiva.
- Investigacion en modelos de dialogo de voz: al ser un snapshot abierto con licencia Apache 2.0 y pesos safetensors, sirve como base para experimentacion academica en sistemas full-duplex.
- Prototipado de agentes de voz para domotica o asistencia personal: el backbone de 9B ofrece capacidad de razonamiento suficiente para interpretar comandos complejos y mantener contexto conversacional, integrado mediante el stack de AmphionLive.
- Evaluacion de pipelines de audio modulares: la separacion entre Thinker, Talker y encoder permite aislar y medir el rendimiento de cada componente en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para los pesos (8.953.803.264 parametros x 2 bytes), mas overhead de activaciones, proyector de audio y cabeceras duplex; se recomienda al menos 24 GB para margen operativo.
- El tamano del repo es de 19,1 GB, coherente con el snapshot en BF16.
- GPU recomendadas: A100 40GB, H100 80GB para serving en produccion; RTX 4090 (24 GB) puede ser suficiente para inferencia en BF16 con margen ajustado.
- Cabe en GPU consumer de gama alta: RTX 4090 (24 GB) en BF16; en GPUs con menos VRAM seria necesaria cuantizacion, aunque no se documentan formatos cuantizados en la informacion disponible.
- Opciones de despliegue: el modelo esta disenado para servirse con el stack propio de AmphionLive (checkpoint + encoder_path + dots_path + Talker), no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-9B | 8,95B | no disponible | Si | Apache 2.0 / MIT (backbone) | Hugging Face |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9B | no disponible | No | MIT | Hugging Face |
| Qwen/Qwen3.5-9B | ~9B | no disponible | No | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos de los que se dispone de informacion en la busqueda. No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas alternativas.

## Limitaciones y advertencias

- El modelo requiere un stack de serving especifico (AmphionLive) y componentes externos (encoder Nemotron 3.5 y Talker compartido); no es un modelo autonomo de un solo archivo.
- El snapshot incluye cabeceras duplex y proyector de audio, pero el Talker se sirve por separado, lo que anade complejidad operativa en produccion.
- No se dispone de informacion sobre sesgos, alucinacion, idiomas soportados ni contexto maximo, lo que limita la evaluacion de riesgos.
- El modelo base MiMo retiene terminos MIT y Qwen3.5-9B terminos Apache 2.0; es necesario revisar ambas licencias antes de uso comercial.
- El numero de descargas (2) y likes (0) sugiere que el modelo es muy reciente y carece de validacion comunitaria; debe tratarse como experimental.
- No se documentan formatos cuantizados, lo que puede dificultar el despliegue en hardware con VRAM limitada.
- Al ser un fine-tune de un modelo destilado, puede heredar limitaciones de razonamiento del backbone original.
- No se han publicado resultados de benchmarks que permitan validar el rendimiento real del sistema full-duplex.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Encoder Nemotron 3.5 ASR streaming: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Guia de serving: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#the-checkpoint
- Repositorio GitHub: https://github.com/AmphionTeam/AmphionLive
- Revision original del adaptador: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B/tree/c3f73fd9285e0d4fb47147bdaec71c29f2131299
- Qwen3.5-9B (origen del backbone): https://huggingface.co/Qwen/Qwen3.5-9B
