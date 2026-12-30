# li-Chronicle/Chronicle-Gander

## Resumen

Chronicle-Gander (RL) es un checkpoint de pesos abiertos de un agente de voz asincrono y full-duplex, publicado por li-Chronicle (autoria academica vinculada a la Universidad de Ciencia y Tecnologia de China y colaboradores, segun la cita del propio modelo). El modelo resuelve un problema concreto: la interaccion hablada en tiempo real, donde el agente debe escuchar y hablar de forma simultanea sin turnos rigidos. Para ello usa una arquitectura "dual-brain" basada en MiniCPM-o (tag `minicpmo`) con 8.210.183.168 parametros, lo que equivale a 8,2 mil millones de parametros.

El checkpoint publicado corresponde a la fase final de post-entrenamiento del framework Chronicle, que cubre SFT con doble arnes mixto (Mixed Dual-Harness SFT) y RL con PPO de doble clip y cinco canales (Five-Channel Dual-Clip PPO). Esta acompanado de un paper en arXiv (2612.41890) y de un repositorio GitHub complementario con scripts de evaluacion sobre VoiceBench, Full-Duplex-Bench v3 y WavAgentBench.

Es relevante ahora porque los agentes de voz full-duplex siguen siendo escasos en pesos abiertos, y este modelo combina licencia Apache 2.0 con un tamano (8,2B) que cabe en hardware de una sola GPU de gama alta, permitiendo investigacion reproducible sobre interaccion hablada continua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (agnostica multimodal, dual-brain, full-duplex), codigo propio (`trust_remote_code`) |
| Parametros totales | 8.210.183.168 (8,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; repo de 16,4 GB) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se basa en MiniCPM-o con un diseno "dual-brain": dos componentes (tipicamente un cerebro de razonamiento/planificacion y otro de generacion de habla) que operan de forma asincrona para soportar interaccion full-duplex, es decir, escuchar y hablar al mismo tiempo. El pipeline declarado es `audio-to-audio` y la extraccion de caracteristicas (`feature-extraction`) tambien aparece en los tags, lo que refleja el uso de representaciones internas de audio. Al tratarse de un modelo con codigo personalizado, la carga exige `trust_remote_code=True` en Transformers.

El entrenamiento sigue el framework Chronicle en tres fases de post-entrenamiento: Stage 1–3 con Mixed Dual-Harness SFT seguido de RL mediante Five-Channel Dual-Clip PPO. Esta combinacion de SFT multi-arnes y RL con cinco canales esta orientada a alinear la politica de turnos (cuando hablar, interrumpir, escuchar) y la calidad de respuesta en paralelo. No se detallan en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo otras tecnicas (DPO, RLHF clasico), por lo que esos datos quedan como no disponibles.

## Capacidades

- Generacion de voz a voz en tiempo real (`audio-to-audio`), con interaccion full-duplex y asincrona (puede escuchar mientras habla).
- Modo dual-brain: separa razonamiento y generacion de habla para reducir latencia de primera respuesta.
- Comportamiento de agente conversacional de voz con control de turnos e interrupciones.
- Capacidades multilingues limitadas a ingles y chino (en, zh).
- Soporte de caracteristicas internas de audio (`feature-extraction`).
- No se documentan tool calling, funcion calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo esta disenado para interaccion full-duplex, por lo que sirve en escenarios donde el usuario puede interrumpir o hablar a la vez que el agente responde, como soporte telefonico o coaching en vivo.
- Agentes de atencion al cliente por voz: con solo dos idiomas (en, zh) encaja en mercados anglofono y chino; su control de turnos permite mantener conversaciones continuas sin pulsar para hablar.
- Evaluacion de investigacion en agentes de voz: el repo incluye VoiceBench, Full-Duplex-Bench v3 y WavAgentBench, por lo que es directamente util como modelo de referencia en estudios comparativos.
- Prototipado de interfaces conversacionales manos libres: integrable en aplicaciones de escritorio movil con audio bidireccional mediante Transformers y codigo propio.
- Sistemas de traduccion hablada en/espanol? No aplica directamente: solo soporta en y zh, por lo que su uso en traduccion se limita a pares en-chino.
- Bases para fine-tuning de dominio: al ser Apache 2.0 y estar publicado en safetensors, permite ajuste fino en tareas especificas de voz (call centers, asistentes tecnicos) sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona los conjuntos de evaluacion VoiceBench, Full-Duplex-Bench v3 y WavAgentBench, pero no proporciona cifras concretas en el contenido entregado.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,2B parametros en bfloat16 (16 bits) el peso ocupa aproximadamente 16,4 GB, coherente con el tamano del repo; en int8 rondaria los 8 GB y en int4 los 4–5 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: una GPU de 24 GB o mas (RTX 4090, L40S) para bfloat16; A100/H100 si se busca mayor throughput o batching.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bfloat16, y en GPUs de 8–12 GB solo con cuantizacion (no se ofrece GGUF oficial en la informacion disponible).
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la via oficial; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI en la model card (dado el codigo personalizado y la naturaleza audio-to-audio, la integracion puede requerir trabajo adicional).
- Latencia y throughput estimados: no disponibles; el diseno dual-brain apunta a baja latencia de respuesta pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chronicle-Gander (RL) | 8,2B | no disponible | Voz full-duplex dual-brain | Apache 2.0 | HF + arXiv + GitHub |
| MiniCPM-o (base) | no disponible | no disponible | Multimodal omni | no disponible | no disponible |
| Otros agentes de voz full-duplex open weight | no disponible | no disponible | Voz en tiempo real | no disponible | no disponible |

No se dispone de datos comparativos publicados (parametros, contexto o rendimiento) de alternativas concretas en la informacion proporcionada, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay declaracion de otros idiomas, lo que limita su uso en castellano.
- No se documentan contexto maximo ni politicas de cuantizacion, lo que complica planificar produccion.
- Al ser un modelo basado en audio-to-audio, el riesgo de alucinacion en contenido factual existe igual que en otros LLM de voz; no hay datos de evaluacion de robustez.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar antes de desplegar.
- Licencia Apache 2.0 permite uso comercial sin restricciones especiales, pero el cumplimiento depende de las dependencias de MiniCPM-o subyacentes.
- Es un checkpoint de investigacion (58 descargas, 6 likes, creado el 24/12/2026), por lo que el soporte de la comunidad y el mantenimiento pueden ser limitados.
- No se informan sesgos conocidos, ni evaluaciones de seguridad, ni reproducibilidad del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/li-Chronicle/Chronicle-Gander
- Paper (PDF arXiv): https://arxiv.org/pdf/2612.41890
- Repositorio GitHub complementario (inference/ y WavAgentBench/): mencionado en la model card como "companion GitHub repository", sin URL explicita en la informacion disponible.
