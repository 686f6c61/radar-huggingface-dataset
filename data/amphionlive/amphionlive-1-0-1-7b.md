# AmphionLive/AmphionLive-1.0-1.7B

## Resumen

AmphionLive-1.0-1.7B es un checkpoint compacto de interaccion vocal full-duplex desarrollado por AmphionLive, obtenido mediante ajuste fino (LoRA fusionado) sobre el modelo de lenguaje Qwen3-1.7B. A diferencia de los asistentes de voz por turnos, procesa el audio entrante en tramas de 80 ms mientras habla, lo que permite que el usuario interrumpa a mitad de respuesta. La arquitectura combina el Thinker de Qwen3-1.7B en BF16 con un proyector de audio y cabezas duplex, y se distribuye junto a un tokenizer, plantilla de chat y un Talker compartido para la sintesis de voz.

El modelo esta pensado para voz conversacional de baja latencia y bajo consumo de memoria: el servidor completo, desde arranque en frio hasta una respuesta emitida en streaming, alcanzo un pico de 15,2 GiB en una A100 de 80 GB con el checkpoint BF16 y el Talker BF16 compartido. Con el harness de AmphionLive puede responder preguntas por voz, invocar herramientas y delegar tareas largas a un agente backend. Es relevante ahora porque ofrece una pila full-duplex abierta (pesos, dataset EmiliaDuplex, codigo de servidor y cliente web) bajo licencia Apache 2.0, algo poco comun en el espacio de voz interactiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con proyector de audio y cabezas duplex; Thinker BF16 con LoRA fusionado |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el checkpoint principal; existe bundle MLX 4-bit para Apple Silicon |
| Idiomas soportados | Multilingue (lista de idiomas no disponible) |
| Licencia | Apache 2.0 (plantilla de chat MiMo bajo MIT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only denso de 1,7B parametros, sobre el que se aplica un ajuste fino con LoRA que se distribuye fusionado en el checkpoint principal. El repositorio incluye ademas el tokenizer, la plantilla de chat (heredada de Xiaomi MiMo, con terminos MIT), el proyector de audio y las cabezas duplex responsables de la gestion full-duplex. Para fine-tuning posterior, el autor publica la revision `54d289e0`, que contiene el adaptador LoRA sin fusionar junto al proyector de audio y las cabezas duplex, y debe usarse con el Qwen3-1.7B original.

La innovacion tecnica central es el procesamiento full-duplex: el modelo consume audio en tramas de 80 ms de forma concurrente con la generacion de voz, lo que habilita interrupciones a mitad de turno. La pila de despliegue combina un encoder ASR en streaming (nvidia/nemotron-3.5-asr-streaming-0.6b), este checkpoint como Thinker y un Talker compartido (AmphionLive-1.0-Talker) para la sintesis. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; el dataset asociado es EmiliaDuplex.

## Capacidades

- Interaccion de voz full-duplex con tramas de audio de 80 ms y soporte de interrupciones mid-reply.
- Respuesta a preguntas por voz y conversacion multi-turno en modo audio-to-audio.
- Capacidad multilingue de interaccion vocal (idiomas concretos no disponibles).
- Tool calling y function calling mediante el harness de AmphionLive.
- Delegacion de tareas largas a un agente backend, incluida delegacion a agentes de codigo.
- Modo de razonamiento heredado de Qwen3 (etiquetas think) segun la plantilla de chat.
- Generacion de texto y razonamiento subyacentes del backbone Qwen3-1.7B.

## Casos de uso

- Atencion al cliente telefonica: el modelo gestiona conversaciones de voz multi-turno y permite que el cliente interrumpa al asistente, algo critico en llamadas reales donde las respuestas largas generan frustracion.
- Asistente de voz en el navegador: el cliente web oficial se conecta al servidor `amphionlive1.batched_server`, de modo que se puede desplegar un asistente vocal interactivo sin construir la capa de audio.
- Delegacion a agentes de codigo por voz: el harness permite dictar una tarea y delegar su ejecucion a un agente backend, util en entornos de desarrollo manos libres.
- Kioscos y terminales de voz en espacio publico: el checkpoint de 1,7B en BF16 cabe en GPUs de gama media-alta y mantiene baja huella de memoria, lo que reduce el coste por punto de atencion.
- Automatizacion de tareas con herramientas: mediante tool calling, el modelo puede consultar APIs o sistemas internos durante una conversacion hablada (reservas, consultas de estado, etc.).
- Investigacion en interaccion full-duplex: al publicarse pesos, dataset EmiliaDuplex y codigo, sirve como base reproducible para estudiar politicas de turno e interrupcion.
- Prototipado en Apple Silicon: el bundle MLX 4-bit permite probar la interaccion vocal en equipos Mac sin GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es el pico de memoria del servidor completo: 15,2 GiB desde arranque en frio hasta una respuesta en streaming sobre una A100 de 80 GB, usando el checkpoint BF16 y el Talker BF16 compartido.

## Requisitos de hardware

- VRAM estimada para inferencia: el servidor completo con encoder ASR, Thinker BF16 y Talker BF16 alcanza un pico de 15,2 GiB en A100 80 GB; el checkpoint por si solo pesa 4,1 GB en el repositorio.
- GPU recomendadas: A100 80 GB (medicion oficial); por huella de memoria, GPUs con 16 GB o mas deberian ser suficientes para la pila completa en BF16.
- GPU de consumo: el bundle MLX 4-bit esta orientado a Apple Silicon; no hay datos publicados de ejecucion en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: servidor propio `python -m amphionlive1.batched_server` con `config/model.yaml`; bundle MLX 4-bit para Apple Silicon; el backbone Qwen3-1.7B admite el ecosistema habitual de Qwen3 (vLLM, llama.cpp, Ollama) para la parte de texto, aunque la pila full-duplex requiere el harness oficial.
- Latencia y throughput: no disponibles; el modelo procesa audio en tramas de 80 ms, pero no se publican cifras de latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-1.7B | 1,7B | No disponible | Si (tramas de 80 ms) | Apache 2.0 | Hugging Face, codigo abierto |
| AmphionLive-1.0-0.6B | 0,6B | No disponible | Si | Apache 2.0 | Mismo repositorio de familia |
| AmphionLive-1.0-4B | 4B | No disponible | Si | Apache 2.0 | Mismo repositorio de familia |
| AmphionLive-1.0-9B | 9B | No disponible | Si | Apache 2.0 | Mismo repositorio de familia |

No se dispone de datos de benchmarks ni de contexto para comparar con modelos de voz de terceros; la comparativa se limita a los tamanos de la propia familia AmphionLive.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3-1.7B hereda los sesgos del backbone y de los datos de audio de EmiliaDuplex.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en tareas de voz con tool calling conviene validar las llamadas a herramientas antes de ejecutarlas.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada y la lista de idiomas soportados no esta disponible, aunque el modelo se describe como multilingue.
- Restricciones de licencia: los pesos de AmphionLive y el backbone Qwen3-1.7B son Apache 2.0, pero la plantilla de chat de Xiaomi MiMo conserva terminos MIT que deben respetarse.
- Dependencias de despliegue: la pila full-duplex requiere el harness oficial, un encoder ASR en streaming (nemotron-3.5-asr-streaming-0.6b) y el Talker compartido; no es un checkpoint autonomo de texto.
- Caveat de produccion: el pico de 15,2 GiB se midio en A100 80 GB con BF16; en GPUs mas ajustadas habria que recurrir al bundle MLX 4-bit o a cuantizacion adicional no documentada.
- El checkpoint principal tiene el LoRA fusionado; para fine-tuning hay que usar la revision `54d289e0` con el Qwen3-1.7B original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Revision con adaptador LoRA sin fusionar: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B/tree/54d289e0cfd4b718e0fc07200a2bf1eb41fdc094
- Bundle MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B-MLX-4bit
- Codigo y documentacion: https://github.com/AmphionTeam/AmphionLive
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Todos los checkpoints: https://huggingface.co/AmphionLive
- Demo: https://amphionlive.github.io/
- Paper (arXiv 2612.13684): https://arxiv.org/abs/2612.13684
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.13684
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Familia: 0.6B (https://huggingface.co/AmphionLive/AmphionLive-1.0-0.6B), 4B (https://huggingface.co/AmphionLive/AmphionLive-1.0-4B), 9B (https://huggingface.co/AmphionLive/AmphionLive-1.0-9B)
- Guia de servidor GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#quick-start
- Cliente web: https://github.com/AmphionTeam/AmphionLive/blob/main/docs/get-started/hosts/web.md
- Plantilla de chat de referencia (Xiaomi MiMo): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
