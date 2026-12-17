# fishaudio/realtime1-mini-atd

## Resumen

Fish Audio Realtime1-Mini-ATD es un modelo de deteccion automatica de turno (Automatic Turn Detection, ATD) disenado para agentes de voz en tiempo real. Forma parte de la suite speech-to-speech Fish Audio Realtime1-Mini, junto con el modelo complementario `fishaudio/realtime1-mini-thinker` y un modulo TTS. El modelo recibe unicamente el flujo de microfono del usuario a 16 kHz junto con un token de estado del asistente, y emite una distribucion de probabilidad de 8 clases cada fragmento de 320 ms para decidir acciones del agente: detectar interrupciones (barge-in), ignorar confirmaciones no interruptivas (backchannels), iniciar borradores de respuesta de forma anticipada, cancelarlos si el usuario continua hablando y confirmar el turno de forma limpia.

El modelo se construye sobre `Qwen/Qwen3.5-4B` como base afinada, con una arquitectura hibrida de 24 capas Gated DeltaNet y 8 capas GQA, precedida por un codificador de audio causal de 32 capas que produce 4 embeddings de audio por fragmento. Con aproximadamente 4.860 millones de parametros y un tamaño de repositorio de 9,8 GB, esta pensado para ejecutarse en GPU con BF16 (unos 9,3 GiB de VRAM por instancia). Es relevante ahora porque resuelve un problema critico en agentes de voz conversacionales en produccion: decidir cuando el usuario ha terminado de hablar sin cortar prematuramente ni esperar en exceso, con latencia de fragmento de 320 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: codificador de audio causal (32 capas) + backbone con 24 capas Gated DeltaNet y 8 capas GQA |
| Parametros totales | 4.864.492.416 (~4,86 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa ventanas de 300 tramas por fragmento de 320 ms) |
| Tipos de cuantizacion | No disponible (entrenado/inferido en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | en, zh, fr, de, it, ja, ko, pt, ru, es (10 idiomas) |
| Licencia | fish-audio-community-license-v1.1 (licencia "other") |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura hibrida orientada a streaming causal. La entrada es audio de usuario a 16 kHz mono, segmentado en fragmentos de 320 ms que se convierten en un espectrograma log-mel continuo de 128 bins con ventana de 300 tramas. Un codificador de audio causal de 32 capas genera 4 embeddings de audio por fragmento. Estos alimentan un backbone hibrido compuesto por 24 capas Gated DeltaNet (un mecanismo de atencion lineal recurrente) y 8 capas GQA (Grouped Query Attention), que produce una distribucion de probabilidad fp32 de 8 clases por fragmento. Ademas, el modelo recibe por fragmento un token de estado del asistente (`asst_playing` o `asst_idle`) y un token de slot de turno (`turn_slot`).

El modelo parte de `Qwen/Qwen3.5-4B` como base afinada, lo que le aporta capacidades linguisticas multilingues. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. La innovacion tecnica destacable es el uso de Gated DeltaNet (atencion lineal) combinado con GQA para mantener el coste computacional bajo en un escenario de streaming en tiempo real, junto con el diseno de una cadena de decodificacion (`decode_chain.py`) que traduce las probabilidades en acciones concretas del agente de voz.

## Capacidades

- Deteccion automatica de turno en tiempo real con resolucion de 320 ms por fragmento.
- Clasificacion de 8 clases por fragmento: 3 estados de fondo (silencio del usuario, usuario hablando, sonido de terceros) y 5 eventos de turno (toma de turno/barge-in, backchannel, fin de turno anticipado, reanudacion de turno, fin de turno confirmado).
- Deteccion de barge-in: identifica cuando el usuario interrumpe al asistente para detener la respuesta en curso.
- Filtrado de backchannels: distingue confirmaciones sin contenido ("uh-huh") que no deben interrumpir al asistente.
- Borrador anticipado de respuestas: emite `user_turn_end_eager` para que el agente empiece a generar una respuesta en segundo plano sin reproducirla aun.
- Cancelacion de borradores: emite `user_turn_resumed` si el usuario continua hablando tras un fin de turno anticipado.
- Confirmacion de turno: emite `user_turn_end` tras una ventana de confirmacion o timeout de silencio.
- Integracion con estado del asistente mediante tokens `asst_playing` y `asst_idle` proporcionados por el llamador.
- Soporte multilingue en 10 idiomas (en, zh, fr, de, it, ja, ko, pt, ru, es).
- API de streaming en Python (`AtdStreamingEngine`) y carga directa via `AutoModel` de transformers.
- Capacidad de procesar audio de terceros como sonido no-usuario (clase `background_third_party`).

## Casos de uso

- Agentes de voz en atencion al cliente: el modelo permite gestionar conversaciones multi-turno detectando con precision cuando el cliente ha terminado de hablar, evitando cortes prematuros y reduciendo la latencia percibida gracias al borrador anticipado de respuestas.
- Sistemas de barge-in en asistentes conversacionales: cuando el usuario interrumpe al asistente mientras habla, el modelo emite `user_turn_taken` y el agente detiene inmediatamente la reproduccion de audio en curso, mejorando la naturalidad de la interaccion.
- Filtrado de backchannels en llamadas: durante una respuesta larga del asistente, el modelo clasifica "uh-huh" o "si" como `user_backchannel` y evita interrupciones innecesarias, manteniendo el flujo de la conversacion.
- Generacion anticipada de respuestas (speculative drafting): el modelo emite `user_turn_end_eager` cuando detecta un final de turno semanticamente completo, permitiendo que el agente empiece a generar la respuesta en segundo plano y reduzca la latencia de respuesta percibida.
- Gestion de turnos con reanudacion: si el usuario retoma la palabra tras una pausa ("...y tambien mira manana"), el modelo emite `user_turn_resumed` y el agente cancela el borrador, evitando respuestas prematuras o incorrectas.
- Integracion en pipelines de voz en tiempo real: el modelo se puede desplegar como componente de un pipeline speech-to-speech junto con `realtime1-mini-thinker` y un modulo TTS, gestionando el estado del asistente por fragmento mediante los tokens `asst_playing`/`asst_idle`.
- Deteccion de audio de terceros: el modelo clasifica sonidos de fondo no pertenecientes al usuario (`background_third_party`), util para entornos con ruido ambiental o voces de otras personas.
- Evaluacion y benchmarking de agentes de voz: el modelo puede usarse como referencia para medir latencia de deteccion de turno y precision de barge-in en sistemas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,3 GiB en BF16 para una instancia del modelo.
- GPU recomendadas: probado en NVIDIA H200; cualquier GPU CUDA con soporte BF16 y al menos ~10 GiB de VRAM deberia ser suficiente.
- Cabe en GPU consumer: si, en GPUs consumer con 12 GiB o mas de VRAM (por ejemplo, RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090) en BF16.
- Opciones de despliegue: PyTorch con SDPA (funciona out of the box); `flash-attn`, `flash-linear-attention` y `causal-conv1d` son dependencias opcionales para acelerar. Se proporciona una API de streaming (`AtdStreamingEngine`) y scripts CLI (`quickstart.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el modelo procesa fragmentos de 320 ms de forma causal, lo que fija la granularidad de decision en 320 ms. No se proporcionan cifras de latencia o throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fishaudio/realtime1-mini-atd | ~4,86 mil millones | No disponible | Deteccion automatica de turno (ATD) para agentes de voz | fish-audio-community-license-v1.1 | Hugging Face (transformers, safetensors) |
| fishaudio/realtime1-mini-thinker | No disponible | No disponible | Modelo complementario de la suite Realtime1-Mini | No disponible | Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | ~4 mil millones (base) | No disponible | Modelo de lenguaje general | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, tarea, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el modelo no genera texto libre, sino una distribucion de probabilidad sobre 8 clases de estado/turno; el riesgo de alucinacion se limita a clasificaciones erroneas de eventos de turno (por ejemplo, confundir un backchannel con una interrupcion).
- Limitaciones de contexto o idioma: aunque soporta 10 idiomas, no se documenta el rendimiento por idioma ni si el entrenamiento fue equilibrado entre ellos. La ventana de procesamiento es de 300 tramas por fragmento de 320 ms, lo que limita la cantidad de contexto acustico disponible por decision.
- Restricciones de licencia: la licencia `fish-audio-community-license-v1.1` es una licencia "other" de comunidad; es necesario revisar sus terminos antes de uso comercial, ya que no se detallan en la informacion proporcionada las condiciones exactas de uso comercial.
- Caveats para produccion: el modelo requiere que el llamador proporcione correctamente los tokens de estado del asistente (`asst_playing`/`asst_idle`) por fragmento; un estado incorrecto puede degradar la precision de la deteccion de turno. La latencia de decision esta fijada en 320 ms por fragmento, lo que puede ser insuficiente para aplicaciones que requieran deteccion sub-300 ms. El audio de entrada debe ser PCM mono a 16 kHz en float32 con amplitud original del microfono (sin normalizacion de pico).
- Dependencia de hardware: requiere GPU CUDA con soporte BF16 para un rendimiento adecuado; no se documenta soporte CPU.

## Enlaces

- Hugging Face: https://huggingface.co/fishaudio/realtime1-mini-atd
- Modelo complementario (Thinker): https://huggingface.co/fishaudio/realtime1-mini-thinker
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.21921
- GitHub: https://github.com/fishaudio/fish-realtime
- Licencia: https://huggingface.co/fishaudio/realtime1-mini-atd/blob/main/LICENSE
- Fish Audio: https://fish.audio
- Live Agents: https://fish.ai
- Kitta Audio (plataforma): https://fishaudio.org/en
