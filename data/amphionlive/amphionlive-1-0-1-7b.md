# AmphionLive/AmphionLive-1.0-1.7B

## Resumen

AmphionLive-1.0-1.7B es un modelo compacto de interaccion de voz full-duplex desarrollado por AmphionLive. Procesa audio entrante en tramas de 80 ms mientras habla, lo que permite que el usuario interrumpa a mitad de respuesta. Esta pensado para conversaciones de voz naturales con latencia baja y requisitos de memoria reducidos.

El modelo se construye sobre Qwen/Qwen3-1.7B: un Thinker en BF16 con un adaptador LoRA fusionado, acompanado de tokenizer, plantilla de chat, proyector de audio y cabezas duplex. Con el harness de AmphionLive puede responder preguntas por voz, invocar herramientas y delegar tareas largas a un agente backend. Su relevancia actual radica en que ofrece una alternativa abierta y ligera (1.720.574.976 parametros) para agentes de voz full-duplex, un area dominada por soluciones propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B) con proyector de audio y cabezas duplex |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); bundle MLX 4-bit disponible |
| Idiomas soportados | Multilingue (idiomas concretos no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B como backbone (Thinker) y le anade un proyector de audio y cabezas duplex para gestionar la interaccion full-duplex. El checkpoint publicado fusiona un adaptador LoRA en el backbone en BF16; la revision `54d289e0` conserva los pesos LoRA sin fusionar para fine-tuning junto con el proyector de audio y las cabezas duplex. La plantilla de chat sigue la de Xiaomi MiMo.

El procesamiento de audio se realiza en tramas de 80 ms simultaneamente a la generacion de voz, lo que habilita la interrupcion a mitad de respuesta. El sistema completo requiere componentes adicionales: un encoder ASR en streaming (nvidia/nemotron-3.5-asr-streaming-0.6b) y un Talker compartido (AmphionLive-1.0-Talker). No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Interaccion de voz full-duplex con procesamiento en tramas de 80 ms y capacidad de interrupcion.
- Generacion de audio (audio-to-audio) mediante el Talker compartido.
- Respuesta a preguntas por voz.
- Invocacion de herramientas (tool calling) a traves del harness de AmphionLive.
- Delegacion de tareas largas a un agente backend.
- Soporte multilingue (idiomas concretos no disponibles).
- Integracion con clientes de navegador y hosts compatibles.
- Razonamiento heredado del backbone Qwen3-1.7B.

## Casos de uso

- Atencion al cliente por voz: el modelo gestiona conversaciones habladas con interrupciones naturales gracias al procesamiento full-duplex en tramas de 80 ms, lo que mejora la experiencia frente a sistemas por turnos.
- Asistentes de voz en dispositivos con GPU limitada: con 1.720.574.976 parametros y un pico de 15,2 GiB en A100 80 GB (incluyendo Talker y encoder), es viable en entornos con recursos moderados.
- Agentes de voz con invocacion de herramientas: el harness permite que el modelo llame a herramientas durante una conversacion hablada, por ejemplo para consultar datos o ejecutar acciones.
- Delegacion a agentes de codigo: el harness admite delegar tareas largas a un agente backend, util en flujos de desarrollo asistido por voz.
- Demos interactivas en navegador: existe un cliente web y un Space de Hugging Face para probar la interaccion de voz sin infraestructura propia.
- Fine-tuning sobre el adaptador LoRA: la revision `54d289e0` permite adaptar el modelo a dominios concretos usando el backbone Qwen3-1.7B original.
- Despliegue en Apple Silicon: el bundle MLX 4-bit facilita la inferencia local en equipos Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el servidor completo alcanzo un pico de 15,2 GiB desde arranque en frio hasta una respuesta en streaming sobre A100 80 GB, usando el checkpoint BF16 y el Talker BF16 compartido.
- GPU recomendadas: A100 80 GB (medicion oficial); no se especifican otras.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo; existe un bundle MLX 4-bit para Apple Silicon.
- Opciones de despliegue: servidor `amphionlive1.batched_server` del repositorio GitHub; cliente de navegador; Space de Hugging Face; bundle MLX 4-bit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia de familia, AmphionLive ofrece variantes de 0.6B, 4B y 9B, ademas del Talker compartido, pero no se han publicado comparativas de rendimiento.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo.
- Riesgo de alucinacion inherente al backbone Qwen3-1.7B; no hay evaluaciones publicadas en la informacion disponible.
- Longitud de contexto no disponible, lo que dificulta planificar conversaciones largas.
- Idiomas concretos no disponibles, aunque se describe como multilingue.
- Requiere componentes adicionales (encoder ASR en streaming y Talker) para funcionar, lo que incrementa la complejidad de despliegue.
- La licencia Apache 2.0 cubre las contribuciones de AmphionLive y el backbone Qwen3-1.7B; la plantilla de chat de Xiaomi MiMo mantiene terminos MIT.
- El pico de 15,2 GiB medido incluye el sistema completo; el checkpoint aislado requiere menos memoria, pero no se detalla la cifra exacta.

## Enlaces

- Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Paper (arXiv): https://arxiv.org/abs/2612.13684
- GitHub: https://github.com/AmphionTeam/AmphionLive
- Demo: https://amphionlive.github.io/
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Space de inferencia: https://huggingface.co/spaces/hugging-apps/amphionlive-1-0-1-7b
- Bundle MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B-MLX-4bit
- Revision LoRA sin fusionar: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B/tree/54d289e0cfd4b718e0fc07200a2bf1eb41fdc094
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Variantes de familia: https://huggingface.co/AmphionLive/AmphionLive-1.0-0.6B, https://huggingface.co/AmphionLive/AmphionLive-1.0-4B, https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Cliente web: https://github.com/AmphionTeam/AmphionLive/blob/main/docs/get-started/hosts/web.md
- Guia de setup GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#quick-start
