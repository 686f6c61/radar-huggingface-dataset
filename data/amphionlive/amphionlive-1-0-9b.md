# AmphionLive/AmphionLive-1.0-9B

## Resumen

AmphionLive-1.0-9B es un modelo de interaccion por voz full-duplex desarrollado por AmphionLive. Procesa audio entrante en tramas de 80 ms mientras habla, lo que permite al usuario interrumpir a mitad de respuesta. Con el harness de AmphionLive puede responder preguntas por voz, invocar herramientas y delegar tareas largas a un agente backend. Este checkpoint es el mayor de la familia y esta orientado a uso de herramientas y delegacion a agentes de codigo.

Tecnicamente es un finetune del backbone Xiaomi MiMo-V2.6-Distill-Qwen-9B (a su vez derivado de Qwen3.5-9B), con un adaptador LoRA fusionado en el Thinker en BF16, mas tokenizer, chat template, proyector de audio y cabezas duplex. El total de parametros asciende a 8.953.803.264 (unos 9B), con un repositorio de 33,3 GB.

Su relevancia actual radica en que combina interaccion conversacional de baja latencia (tramas de 80 ms) con capacidades de agente y tool calling, apoyandose en un ASR en streaming externo (Nemotron-3.5-ASR-Streaming-0.6B) y en un modulo Talker compartido para la sintesis de voz. La licencia es Apache 2.0 para las contribuciones de AmphionLive, mientras que el backbone MiMo conserva terminos MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-9B via MiMo-V2.6-Distill-Qwen-9B) con proyector de audio y cabezas duplex; tag qwen3_5_text |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); FP8 (variante para SGLang-Omni); 4-bit MLX (bundle para Apple Silicon) |
| Idiomas soportados | no disponible (la model card lo describe como multilingue sin detallar idiomas) |
| Licencia | Apache 2.0 (contribuciones AmphionLive); backbone MiMo bajo MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de MiMo-V2.6-Distill-Qwen-9B, un transformer denso derivado de Qwen3.5-9B. Sobre ese backbone se fusiona un adaptador LoRA en el Thinker (en BF16) y se anaden componentes especificos para la interaccion por voz: un tokenizer y chat template heredados de Xiaomi MiMo, un proyector de audio que alinea las representaciones acusticas con el espacio del modelo de lenguaje, y cabezas duplex que permiten el procesamiento simultaneo de entrada y salida de audio.

La innovacion principal es el funcionamiento full-duplex: el modelo consume audio en tramas de 80 ms mientras genera su respuesta, lo que habilita la interrupcion por parte del usuario. El pipeline completo se apoya en un ASR en streaming externo (nvidia/nemotron-3.5-asr-streaming-0.6b) y en un modulo Talker compartido (AmphionLive-1.0-Talker) para la sintesis de voz. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; si se referencia el dataset EmiliaDuplex como material asociado.

## Capacidades

- Interaccion por voz full-duplex con procesamiento de audio en tramas de 80 ms y posibilidad de interrupcion a mitad de respuesta.
- Respuesta a preguntas por voz mediante el harness de AmphionLive.
- Tool calling y function calling para invocar herramientas externas.
- Delegacion de tareas largas a un agente backend, con orientacion especifica a agentes de codigo.
- Capacidades multilingues de interaccion por voz (sin listado explicito de idiomas).
- Razonamiento y generacion de texto heredados del backbone Qwen3.5-9B.
- Integracion con cliente de navegador para Q&A por voz y configuracion del harness para delegacion a agentes de codigo.

## Casos de uso

- Asistente de voz conversacional con interrupciones: gracias al procesamiento en tramas de 80 ms, el usuario puede cortar al modelo a mitad de frase y este reacciona sin esperar al final del turno, lo que resulta adecuado para dialogos naturales.
- Atencion al cliente telefonica automatizada: el modelo gestiona conversaciones de voz multi-turno y puede delegar consultas complejas a un agente backend mediante tool calling.
- Agente de codigo por voz: el checkpoint de 9B esta orientado a delegacion a agentes de codigo, de modo que el usuario dicta una tarea y el modelo la envia a un agente de desarrollo.
- Centro de soporte tecnico manos libres: el operario consulta por voz mientras trabaja y el modelo responde e invoca herramientas de busqueda o ticketing.
- Asistente embebido en aplicaciones de escritorio o moviles: la variante MLX 4-bit permite desplegarlo en Apple Silicon para interaccion por voz local.
- Servicio de voz en produccion con SGLang-Omni: la variante FP8 del Thinker esta pensada para servir el modelo en infraestructura de inferencia de alto rendimiento.
- Demostraciones interactivas en navegador: el cliente web incluido permite probar Q&A por voz sin desarrollar una interfaz propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento operativo es que el servidor completo alcanzo un pico de 28,4 GiB desde el arranque en frio hasta una respuesta en streaming sobre una A100 de 80 GB, usando el checkpoint BF16 y el Talker BF16 compartido.

## Requisitos de hardware

- VRAM estimada: el servidor completo con checkpoint BF16 y Talker BF16 alcanzo un pico de 28,4 GiB en una A100 80 GB; el checkpoint principal ocupa 33,3 GB en disco.
- GPU recomendadas: A100 80 GB para el despliegue BF16 medido; no se detallan otras GPU en la informacion disponible.
- Consumer GPU: no se confirma que quepa en GPU de consumo con BF16; existe una variante MLX 4-bit para Apple Silicon y una variante FP8 para SGLang-Omni que reducen los requisitos, aunque no se especifican sus cifras de VRAM.
- Opciones de despliegue: servidor propio `amphionlive1.batched_server` con configuracion YAML; SGLang-Omni con la variante FP8; MLX en Apple Silicon; cliente de navegador para Q&A por voz.
- Latencia y throughput: no disponibles, salvo la granularidad de trama de 80 ms para la entrada de audio.
- Dependencias adicionales: ASR en streaming nvidia/nemotron-3.5-asr-streaming-0.6b y modulo AmphionLive-1.0-Talker.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-9B | 8,95B | no disponible | Voz full-duplex con tool calling y agentes | Apache 2.0 (backbone MIT) | Hugging Face |
| AmphionLive-1.0-4B | no disponible | no disponible | Voz full-duplex, misma familia | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-1.7B | no disponible | no disponible | Voz full-duplex, misma familia | Apache 2.0 | Hugging Face |
| MiMo-V2.6-Distill-Qwen-9B | no disponible | no disponible | Backbone de texto (base del modelo) | MIT | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se detallan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- La longitud de contexto no esta publicada, lo que dificulta planificar conversaciones o tareas largas.
- Los idiomas soportados no estan listados; la model card solo indica que es multilingue.
- El despliegue completo requiere componentes externos (ASR Nemotron en streaming y Talker compartido), lo que anade complejidad operativa y dependencias.
- El pico de memoria medido (28,4 GiB) corresponde a una A100 80 GB; no se garantiza funcionamiento en GPU de menor capacidad con BF16.
- Restricciones de licencia: las contribuciones de AmphionLive son Apache 2.0, pero el backbone MiMo conserva terminos MIT; conviene revisar ambas licencias antes de uso comercial.
- El modelo esta orientado a interaccion por voz; su uso como modelo de texto puro no esta documentado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Variante MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-MLX-4bit
- Variante FP8 para SGLang-Omni: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-FP8
- Codigo y documentacion: https://github.com/AmphionTeam/AmphionLive
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Todos los checkpoints: https://huggingface.co/AmphionLive
- Modulo Talker: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Checkpoint 0.6B: https://huggingface.co/AmphionLive/AmphionLive-1.0-0.6B
- Checkpoint 1.7B: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Checkpoint 4B: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Video de demostracion: https://github.com/user-attachments/assets/015eff0a-51cc-449b-afa2-a86dda7dd1e7?raw=1
- Guia de configuracion GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#quick-start
- Cliente de navegador: https://github.com/AmphionTeam/AmphionLive/blob/main/docs/get-started/hosts/web.md
- Hosts soportados: https://github.com/AmphionTeam/AmphionLive#get-started
- Qwen3.5-9B (origen del backbone): https://huggingface.co/Qwen/Qwen3.5-9B
