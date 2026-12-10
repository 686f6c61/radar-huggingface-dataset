# AmphionLive/AmphionLive-1.0-0.6B

## Resumen

AmphionLive-1.0-0.6B es el checkpoint de menor tamaño de la familia AmphionLive, un conjunto de modelos de interacción por voz en modo full-duplex desarrollados por el equipo AmphionLive. El modelo procesa audio entrante en tramas de 80 ms mientras genera respuestas de voz, lo que permite que el usuario interrumpa al asistente a mitad de una réplica, una capacidad que los pipelines de voz tradicionales (ASR → LLM → TTS en cascada) no ofrecen de forma nativa.

Técnicamente es un fine-tune de Qwen3-0.6B: el Thinker en BF16 lleva fusionado un adaptador LoRA sobre el backbone, y el paquete incluye además el tokenizer, la plantilla de chat (basada en la de Xiaomi MiMo), un proyector de audio y las cabeceras de duplexidad. Con 596.049.920 parámetros reales y un repo de 1,5 GB, está pensado explícitamente para estudios de escalado y ablaciones dentro de la familia, no como el checkpoint de producción.

Su relevancia actual radica en que demuestra la arquitectura full-duplex completa en un tamaño que cabe en hardware modesto, y en que se publica bajo Apache 2.0 junto con el harness de despliegue y el dataset EmiliaDuplex, lo que facilita reproducir experimentos de interacción por voz con interrupciones reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con proyector de audio y cabeceras full-duplex; Thinker BF16 con adaptador LoRA fusionado |
| Parámetros totales | 596.049.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16, safetensors) |
| Idiomas soportados | multilingüe (sin listado explícito de idiomas) |
| Licencia | Apache 2.0 (plantilla de chat MiMo bajo MIT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone Qwen3-0.6B, un transformer decoder-only, al que se le fusiona un adaptador LoRA para dar lugar al componente Thinker en BF16. Sobre esa base se añaden un proyector de audio que mapea representaciones acústicas al espacio del modelo y cabeceras de duplexidad que gestionan el flujo bidireccional. El sistema completo se apoya en un encoder ASR en streaming externo (nvidia/nemotron-3.5-asr-streaming-0.6b) y en un módulo Talker compartido entre los checkpoints de la familia (AmphionLive-1.0-Talker), de modo que este checkpoint no es autónomo: requiere el harness AmphionLive para funcionar.

El entrenamiento parte del fine-tune de Qwen3-0.6B y utiliza el dataset EmiliaDuplex, publicado por el propio equipo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La innovación principal es el procesamiento de audio en tramas de 80 ms con capacidad de interrupción a mitad de respuesta, junto con la delegación de tareas largas a un agente backend. La plantilla de chat sigue el formato de Xiaomi MiMo.

## Capacidades

- Interacción por voz full-duplex: procesa audio entrante en tramas de 80 ms mientras habla, permitiendo interrupciones del usuario.
- Respuesta a preguntas por voz (voice Q&A) a través del harness AmphionLive.
- Llamada a herramientas (tool calling) dentro del flujo conversacional.
- Delegación de tareas largas a un agente backend.
- Capacidades multilingües de interacción por voz (sin listado de idiomas).
- Integración con cliente web para pruebas desde navegador.
- Hereda del backbone Qwen3-0.6B las capacidades de generación de texto del Thinker, si bien el checkpoint está orientado a la interacción de voz.

## Casos de uso

- Asistentes de voz con interrupción: el modelo permite que el usuario corte una respuesta a mitad de frase gracias al procesamiento en tramas de 80 ms, lo que encaja en interfaces conversacionales donde la latencia y la naturalidad son críticas.
- Estudios de escalado y ablaciones: al ser el checkpoint más pequeño de la familia (0.6B frente a 1.7B, 4B y 9B), sirve para medir el impacto del tamaño en la calidad de la interacción full-duplex con un coste de cómputo mínimo.
- Prototipado de agentes de voz con tool calling: el harness permite conectar el modelo a herramientas y comprobar flujos de llamada a funciones antes de migrar a checkpoints mayores.
- Delegación a agentes de código: la model card menciona la configuración del harness para delegación a un agente de programación, útil para asistentes de voz que lanzan tareas de desarrollo en segundo plano.
- Investigación en duplexidad: reproducible con el dataset EmiliaDuplex y el código del repositorio, adecuado para experimentos académicos sobre turn-taking e interrupciones.
- Demos web de voz: el cliente de navegador incluido permite desplegar una demo interactiva sobre una GPU NVIDIA para validación interna o presentaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; la model card indica que el checkpoint de 0.6B no tiene todavía una medición verificada de memoria del servidor completo. Los pesos ocupan 1,5 GB en BF16, pero el sistema requiere además el encoder ASR en streaming y el módulo Talker.
- GPU recomendadas: no disponible; el despliegue documentado asume una GPU NVIDIA con entorno CUDA.
- ¿Cabe en GPU de consumo? No confirmado; por tamaño de pesos es plausible en GPUs de consumo con memoria suficiente, pero el conjunto completo (encoder ASR + Talker + Thinker) no está medido.
- Opciones de despliegue: servidor propio del repositorio (`python -m amphionlive1.batched_server`) con configuración en `config/model.yaml`; cliente web incluido. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el diseño apunta a tramas de 80 ms, pero no se publican cifras de latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-0.6B | 596 M | no disponible | Voz full-duplex sobre Qwen3-0.6B | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-1.7B | no disponible | no disponible | Voz full-duplex, mismo harness | Apache 2.0 (según familia) | Hugging Face |
| AmphionLive-1.0-4B | no disponible | no disponible | Voz full-duplex, mismo harness | Apache 2.0 (según familia) | Hugging Face |
| Qwen3-0.6B (base) | 0,6 B | no disponible en esta ficha | LLM de texto | Apache 2.0 | Hugging Face |

La comparación con modelos de voz full-duplex de otros proveedores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint orientado a estudios de escalado y ablaciones; el propio autor lo describe como el más pequeño de la familia, no como versión de producción.
- No es autónomo: requiere el harness AmphionLive, un encoder ASR en streaming externo y el módulo Talker compartido para funcionar.
- Sin medición verificada de memoria del servidor completo, lo que dificulta planificar el despliegue.
- No se publican resultados de benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- No se detallan los idiomas soportados ni el tamaño de contexto, lo que limita la evaluación de su idoneidad multilingüe.
- Riesgo de alucinación inherente a un backbone de 0,6B, especialmente en tareas de razonamiento o tool calling complejas.
- Sesgos: no documentados en la información disponible.
- La licencia Apache 2.0 cubre las contribuciones de AmphionLive y el backbone Qwen3; la plantilla de chat MiMo conserva términos MIT, que deben respetarse en la redistribución.
- El número de descargas (42) y likes (3) es muy bajo, señal de escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-0.6B
- Repositorio y documentación: https://github.com/AmphionTeam/AmphionLive
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Todos los checkpoints de la familia: https://huggingface.co/AmphionLive
- Paper (arXiv 2612.13684): https://arxiv.org/abs/2612.13684
- Página del paper en HF: https://huggingface.co/papers/2612.13684
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Plantilla de chat Xiaomi MiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Guía de configuración GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#quick-start
- Cliente web: https://github.com/AmphionTeam/AmphionLive/blob/main/docs/get-started/hosts/web.md
- Checkpoint 1.7B: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Checkpoint 4B: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Checkpoint 9B: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Demo en vídeo: https://github.com/user-attachments/assets/015eff0a-51cc-449b-afa2-a86dda7dd1e7?raw=1
