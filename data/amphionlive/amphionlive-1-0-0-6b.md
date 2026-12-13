# AmphionLive/AmphionLive-1.0-0.6B

## Resumen

AmphionLive-1.0-0.6B es el checkpoint de menor tamaño de la familia AmphionLive, un conjunto de modelos de interacción por voz full-duplex desarrollados por el equipo AmphionLive. El modelo procesa audio entrante en tramas de 80 ms mientras genera respuesta hablada de forma simultánea, lo que permite la interrupción del usuario a mitad de turno. Está construido sobre Qwen3-0.6B como backbone, con un adaptador LoRA fusionado y componentes específicos de audio (proyector de audio y cabezas duplex).

La relevancia de este checkpoint reside en su rol como unidad de escala mínima de la familia: el propio autor lo describe como destinado a estudios de escalado y ablaciones, no como modelo de producción. Aun así, incorpora la pila completa del sistema: tokenizador, plantilla de chat, proyector de audio y cabezas duplex, además de un Thinker en BF16. La familia completa incluye variantes de 1.7B, 4B y 9B, más un Talker compartido.

El modelo se distribuye bajo licencia Apache 2.0 (las contribuciones propias de AmphionLive y el backbone Qwen3), con la plantilla de chat heredada de Xiaomi MiMo bajo términos MIT. El repositorio ocupa 1,5 GB y contiene 596.049.920 parámetros en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B) con proyector de audio y cabezas duplex para interacción full-duplex |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Multilingüe (idiomas concretos no disponibles) |
| Licencia | Apache 2.0 (contribuciones AmphionLive y backbone Qwen3); plantilla de chat MiMo bajo MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B como backbone de lenguaje y le añade un adaptador LoRA fusionado, un proyector de audio que mapea representaciones acústicas al espacio del modelo y cabezas duplex específicas para la generación de audio entrante y saliente en paralelo. La operación full-duplex se articula en tramas de 80 ms, de modo que el sistema escucha y habla de forma concurrente, permitiendo interrupciones del usuario durante la respuesta. El checkpoint se publica como un Thinker en BF16 con todos los componentes auxiliares incluidos.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. El autor menciona el dataset EmiliaDuplex como recurso asociado al proyecto. La plantilla de chat sigue el formato de Xiaomi MiMo. El sistema completo requiere componentes externos para funcionar: un encoder ASR en streaming (nvidia/nemotron-3.5-asr-streaming-0.6b) y el Talker compartido (AmphionLive-1.0-Talker), que se configuran en `config/model.yaml`.

## Capacidades

- Interacción por voz full-duplex: procesa audio entrante en tramas de 80 ms mientras genera habla, con soporte de interrupción a mitad de respuesta.
- Respuesta a preguntas por voz (voice Q&A) mediante el harness AmphionLive.
- Llamada a herramientas (tool calling) desde el flujo de voz.
- Delegación de tareas largas a un agente backend, incluyendo delegación a agentes de programación.
- Capacidades multilingües (idiomas concretos no detallados en la información disponible).
- Integración con cliente de navegador para interacción por voz.
- Modo Thinker en BF16 con adaptador LoRA fusionado.

## Casos de uso

- Asistentes de voz conversacionales con interrupción: el modelo procesa audio en tramas de 80 ms y permite que el usuario corte la respuesta a mitad de turno, lo que resulta adecuado para atención al cliente telefónica donde la latencia y la naturalidad de la interacción son críticas.
- Voice Q&A en aplicaciones web: mediante el cliente de navegador incluido en el harness, se puede desplegar un asistente que responda preguntas habladas y devuelva respuestas de audio, útil para portales de soporte o kioscos interactivos.
- Enrutamiento de voz a herramientas: el modelo puede invocar herramientas desde el flujo de voz, por ejemplo para consultar disponibilidad, reservar citas o recuperar datos de un CRM durante una conversación hablada.
- Delegación a agentes backend: tareas largas que exceden la capacidad del modelo de 0.6B pueden derivarse a un agente backend, lo que permite usar este checkpoint como capa de interacción de voz delante de un sistema más potente.
- Estudios de escalado y ablaciones: al ser el checkpoint más pequeño de la familia (0.6B frente a 1.7B, 4B y 9B), está pensado para experimentos controlados de escala y comparaciones dentro de la propia familia.
- Investigación en interacción full-duplex: el modelo sirve como banco de pruebas para estudiar latencia, turn-taking e interrupciones en sistemas de voz, con la pila completa (proyector, cabezas duplex, plantilla de chat) disponible para modificar.
- Prototipado de agentes de voz con delegación a coding agents: el harness permite configurar la delegación a agentes de programación, útil para asistentes de desarrollo que reciben instrucciones por voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El autor indica explícitamente que el checkpoint de 0.6B no tiene todavía una medición verificada de memoria del servidor completo.
- GPU recomendadas: el autor documenta ejecución en GPU NVIDIA con entorno CUDA; no se especifican modelos concretos de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible, aunque el tamaño del checkpoint (596M parámetros, repo de 1,5 GB) sugiere que podría caber en GPUs de consumo, pero el sistema completo requiere además el encoder ASR y el Talker.
- Opciones de despliegue: servidor propio `amphionlive1.batched_server` desde el directorio `model_serving/` del repositorio fuente, con configuración en `config/model.yaml`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la única referencia temporal es el procesamiento en tramas de 80 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-0.6B | 596M | No disponible | Voz full-duplex (audio-to-audio) | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-1.7B | No disponible | No disponible | Voz full-duplex (audio-to-audio) | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-4B | No disponible | No disponible | Voz full-duplex (audio-to-audio) | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-9B | No disponible | No disponible | Voz full-duplex (audio-to-audio) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de las variantes mayores en la información proporcionada, por lo que la comparación se limita a la propia familia. No se han identificado en la información disponible modelos externos comparables de voz full-duplex con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Checkpoint orientado a estudios de escalado y ablaciones según el propio autor; no está pensado como modelo de producción.
- El tamaño de 0.6B limita la calidad de razonamiento y la robustez en tareas complejas frente a las variantes de 1.7B, 4B y 9B de la misma familia.
- No hay medición verificada de memoria del servidor completo para este checkpoint, lo que dificulta planificar el despliegue.
- El sistema completo depende de componentes externos (encoder ASR en streaming y Talker compartido) que deben descargarse y configurarse por separado.
- No se detallan los idiomas soportados ni el número de tokens de entrenamiento, lo que impide evaluar la cobertura lingüística real.
- Riesgo de alucinación inherente a los modelos de lenguaje subyacentes; no se documentan mitigaciones específicas.
- No se documentan sesgos conocidos en la información disponible.
- La licencia Apache 2.0 permite uso comercial de las contribuciones de AmphionLive y del backbone Qwen3, pero la plantilla de chat heredada de Xiaomi MiMo mantiene términos MIT que deben respetarse.
- La ausencia de benchmarks publicados impide validar el rendimiento frente a alternativas.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/AmphionLive/AmphionLive-1.0-0.6B)
- [Repositorio fuente y documentación](https://github.com/AmphionTeam/AmphionLive)
- [Página del proyecto](https://amphionlive.github.io/)
- [Dataset EmiliaDuplex](https://huggingface.co/datasets/AmphionLive/EmiliaDuplex)
- [Todos los checkpoints de AmphionLive](https://huggingface.co/AmphionLive)
- [Modelo base Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B)
- [Plantilla de chat Xiaomi MiMo](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B)
- [Paper arXiv 2612.13684](https://arxiv.org/abs/2612.13684)
- [Guía de configuración GPU](https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#quick-start)
- [Cliente de navegador](https://github.com/AmphionTeam/AmphionLive/blob/main/docs/get-started/hosts/web.md)
- [Variante 1.7B](https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B)
- [Variante 4B](https://huggingface.co/AmphionLive/AmphionLive-1.0-4B)
- [Variante 9B](https://huggingface.co/AmphionLive/AmphionLive-1.0-9B)
- [Talker compartido](https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker)
