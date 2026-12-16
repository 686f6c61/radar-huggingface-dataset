# edwixx/halo-1.1b

## Resumen

Halo 1.1B es un modelo de audio-texto a texto publicado por el usuario edwixx en Hugging Face, orientado a asistentes de voz full-duplex con deteccion de turno y capacidades de speech-to-text en tiempo real. Se presenta como un modelo de 1,1B de parametros nominales (752.393.024 parametros reales segun los metadatos del Hub) construido sobre dos modelos base: Qwen/Qwen3.5-0.8B como backbone de lenguaje y CohereLabs/cohere-transcribe-2.0-nano como componente de transcripcion, con arquitectura declarada `qwen3_5_text`.

Su relevancia radica en el nicho concreto que ocupa: modelos de voz de baja latencia pensados para ejecucion en dispositivo (edge-ai, on-device), con soporte explicito de audio-text-to-text y deteccion de turnos de conversacion, una combinacion poco comun en modelos de menos de 2B. El repositorio pesa 2,2 GB y el acceso esta restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de la descarga.

La informacion publica disponible es muy limitada: no hay model card detallada, ni datos de entrenamiento, ni benchmarks, ni ejemplos de uso mas alla de los tags del Hub. Esta ficha refleja unicamente lo verificable en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer de lenguaje con modulo de audio; detalles internos no disponibles) |
| Parametros totales | 752.393.024 (metadatos del Hub); denominacion comercial 1,1B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | fish-audio-community-license-1.1 (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se etiqueta con la arquitectura `qwen3_5_text` y declara dos modelos base: Qwen/Qwen3.5-0.8B y CohereLabs/cohere-transcribe-2.0-nano, este ultimo marcado como base de un fine-tuning. La combinacion sugiere un backbone de lenguaje Qwen3.5 de ~0,8B acoplado a un encoder/decoder de audio derivado de Cohere Transcribe 2.0 Nano, con el objetivo de procesar audio y texto de forma conjunta (pipeline `audio-text-to-text`). No se especifica si el acoplamiento es mediante proyector multimodal, adaptadores o fusion temprana.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas. Los tags mencionan full-duplex, turn-detection y realtime, lo que indica que el entrenamiento o el diseno apuntan a deteccion de fin de turno en conversaciones habladas, pero no se aportan detalles de como se implementa.

## Capacidades

- Generacion de texto a partir de audio y de texto (pipeline audio-text-to-text).
- Speech-to-text en tiempo real, segun los tags `speech-to-text` y `realtime`.
- Deteccion de turno (turn-detection) para asistentes de voz conversacionales.
- Operacion full-duplex, es decir, gestion de flujos de audio bidireccionales.
- Asistente de voz (`voice-assistant`) como caso de uso declarado.
- Ejecucion en dispositivo (`edge-ai`, `on-device`) por su tamano reducido.
- Soporte multilingue: solo ingles declarado.
- Tool calling, function calling, modo thinking, vision y audio generativo: no disponibles o no declarados.

## Casos de uso

- Asistente de voz en dispositivo: el modelo puede ejecutarse localmente en hardware con poca memoria (menos de 2 GB en precision completa, menos aun cuantizado) para gestionar conversaciones habladas sin enviar audio a la nube, gracias a su tamano de 752M de parametros y a los tags on-device y edge-ai.
- Deteccion de fin de turno en sistemas conversacionales: la capacidad de turn-detection permite decidir cuando el usuario ha terminado de hablar, lo que reduce la latencia percibida en asistentes de voz full-duplex.
- Transcripcion en tiempo real de reuniones o notas de voz: el componente de transcripcion derivado de Cohere Transcribe 2.0 Nano permite convertir audio a texto en streaming, util para subtitulado o actas.
- Integracion en dispositivos IoT y automocion: al caber en memoria de sistemas embebidos con GPU integrada, es candidato para interfaces de voz en vehiculos, electrodomesticos o wearables.
- Prototipado de agentes de voz: para desarrolladores que quieran construir pipelines de voz (ASR + LLM + TTS) y necesiten un modelo pequeno que combine ambas etapas en un solo checkpoint.
- Filtrado y moderacion de audio: transcripcion rapida de fragmentos de audio para clasificacion posterior en pipelines de moderacion o analitica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en fp16/bf16 para 752M de parametros; alrededor de 0,8 GB en int8 y 0,4-0,5 GB en int4 (estimacion teorica, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente en teoria; RTX 3060, RTX 4060, RTX 4090 y GPUs integradas de Apple Silicon (M1 en adelante) son candidatas razonables.
- Cabe en GPU consumer: si, con margen amplio, incluso en cuantizacion de 4 bits.
- Opciones de despliegue: al publicarse solo en safetensors, no hay conversiones oficiales a GGUF; seria necesario convertirlo para llama.cpp u Ollama. vLLM y TGI podrian servir el checkpoint si la arquitectura `qwen3_5_text` es compatible con sus implementaciones, algo no confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo 1.1B (edwixx) | 752M | no disponible | ingles | fish-audio-community-license-1.1 | gated en Hugging Face |
| Qwen3.5-0.8B | ~0,8B | no disponible | multilingue | no disponible | publico en Hugging Face |
| Cohere Transcribe 2.0 Nano | no disponible | no disponible | no disponible | no disponible | publico en Hugging Face |
| Whisper small (referencia ASR) | 244M | 30 s de audio | multilingue | MIT | publico en Hugging Face |

Halo 1.1B se diferencia de Whisper por incorporar un backbone de lenguaje y capacidades de deteccion de turno, y de Qwen3.5-0.8B por anadir el modulo de audio. No hay datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar, lo que puede complicar pipelines automatizados.
- Licencia fish-audio-community-license-1.1: es una licencia comunitaria con posibles restricciones de uso comercial; conviene revisar sus terminos antes de produccion.
- Sin model card detallada: no se documentan datos de entrenamiento, sesgos, ni evaluaciones, lo que impide estimar el riesgo de alucinacion o el comportamiento en dominios especificos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en ASR ni en generacion de texto.
- Modelo muy reciente y con 0 descargas y 0 likes en el Hub: no hay comunidad ni soporte contrastado.
- No se ofrecen pesos cuantizados oficiales (GGUF, AWQ, GPTQ), lo que obliga a convertir manualmente para despliegues en llama.cpp u Ollama.
- La arquitectura `qwen3_5_text` no es estandar en los frameworks de inferencia habituales; puede requerir codigo personalizado.

## Enlaces

- Hugging Face: https://huggingface.co/edwixx/halo-1.1b
- Modelo base (lenguaje): https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base (transcripcion): https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
