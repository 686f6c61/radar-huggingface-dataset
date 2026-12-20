# EryriLabs/Crosstalk-35B-A3B-GGUF

## Resumen

Crosstalk-35B-A3B es un ajuste fino de Qwen3.6-35B-A3B orientado a agentes de voz en llamadas telefónicas en modo full-duplex, es decir, capaces de escuchar mientras hablan. Lo desarrolla EryriLabs y se distribuye en este repositorio como un único archivo GGUF cuantizado en Q4_K_M (22,6 GB) listo para llama.cpp. El modelo no funciona como un chat convencional: cada 0,6 segundos recibe el fragmento de transcripción que ha producido el sistema de speech-to-text del interlocutor y responde con hasta tres palabras nuevas o con el token `<listen>` para no intervenir.

La propuesta resuelve el problema del turn-taking en conversaciones de voz: decidir cuándo hablar, cuándo seguir, cuándo callarse ante una interrupción y cuándo emitir un backchannel ("mhm", "I see"). La arquitectura subyacente es un transformer Mixture-of-Experts con 35.505.251.456 parámetros totales, heredado del modelo base Qwen/Qwen3.6-35B-A3B, y el ajuste se ha realizado con LoRA en las 40 capas (incluidos los expertos enrutados), datos de llamadas reales y sintéticas, y una etapa de preferencias centrada únicamente en el timing.

Es relevante porque aplica de forma práctica la idea de micro-turnos de DuplexCascade sobre un MoE grande, con reglas de cliente concretas (barge-in, filtro de eco, puerta de backchannel) y un protocolo de prompting reproducible sobre llama.cpp, lo que permite montar un agente telefónico completo sin un modelo de voz a voz monolítico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base Qwen3.6-35B-A3B, ajuste fino con LoRA en 40 capas) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en llama.cpp; aproximadamente 20 minutos de llamada) |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en este repo, formato UD) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer Mixture-of-Experts de 35.505.251.456 parámetros, y se ajusta mediante LoRA en las 40 capas, incluyendo los expertos enrutados. La idea de micro-turnos proviene de DuplexCascade (Yang, Fujita y Sudo, SB Intuitions, 2026), aplicada previamente a este mismo modelo base por codacus en un LoRA de 3,83 millones de parámetros sobre las cuatro capas superiores, entrenado con 564 llamadas generadas por LLM y evaluado con 28 llamadas reservadas. Crosstalk conserva el protocolo, las etiquetas de tick y los pesos de pérdida de ese trabajo, pero no sus pesos ni sus llamadas de entrenamiento.

Los cambios respecto a esa referencia son: LoRA en todas las capas (expertos incluidos), fragmentos de interlocutor generados por el STT de producción a partir de audio de dos canales, mezcla de conversaciones reales y sintéticas (el timing aprendido solo con guiones transfiere mal a personas reales, según Voice-Light, arXiv:2609.20995), una etapa de preferencias con pares que difieren únicamente en el timing (inspirada en BayLing-Duplex, arXiv:2606.14528) y reglas de cliente específicas. El conjunto de datos declarado es TheAgenticDataCompany/open-yap-1k. No se detalla el número de tokens de entrenamiento ni si hubo RLHF adicional.

El protocolo de inferencia es peculiar: cada tick de 0,6 segundos se añade un mensaje de usuario (la transcripción del STT o `<no voice>`) y un mensaje de asistente (respuesta o `<listen>`) en ChatML de Qwen, enviados como texto plano a `/completion` de llama.cpp. La decodificación es greedy con `n_predict` 16 y parada en `<|im_end|>` o salto de línea; `p_listen` se calcula como la suma de probabilidades de los primeros tokens que empiezan por `<` (top 8). Si el modelo elige `<listen>` con `p_listen` inferior a 0,3, el cliente bloquea `<` mediante `logit_bias` y vuelve a preguntar. Cada tick evalúa unos 14 tokens aprovechando la caché de prompt.

## Capacidades

- Generación de texto conversacional orientada a llamadas de voz full-duplex, con micro-respuestas de hasta tres palabras por tick.
- Decisión de turn-taking: responder, continuar hablando, callarse (`<listen>`) o emitir un backchannel.
- Detección de interrupciones (barge-in) a partir de la transcripción del interlocutor.
- Emisión de acuses de recibo breves ("mhm", "I see") que se reproducen por debajo de la voz del usuario.
- Comprensión de fragmentos de STT ruidosos, incluidos errores de transcripción.
- Funcionamiento con contexto largo (32k tokens, unos 20 minutos de llamada) mediante caché de prompt incremental.
- Soporte de persona opcional (system prompt adicional) en el cliente.
- No es un modelo de chat general: fuera del protocolo de micro-turnos no se documenta comportamiento útil.
- No se documenta soporte de tool calling, visión, audio nativo ni modo de razonamiento explícito.

## Casos de uso

- Atención al cliente telefónica automatizada: el modelo gestiona llamadas multi-turno con una ventana de 32k tokens (unos 20 minutos) y decide cuándo intervenir en función de la transcripción en streaming, lo que permite conversaciones naturales sin esperar a que el usuario termine de hablar.
- Agentes de voz con interrupciones: gracias a la regla de barge-in, si el interlocutor habla mientras el agente está emitiendo audio, un `<listen>` detiene la reproducción salvo que lo que suene sea un acuse de recibo, evitando que el agente ignore al usuario.
- Recepción y triaje telefónico: el modelo puede emitir backchannels ("mhm", "I see") mientras el usuario explica su motivo de llamada, manteniendo la sensación de escucha activa antes de dar una respuesta completa con `--answer-after-final`.
- Integración en centralitas o IVR con STT/TTS externos: el protocolo de texto plano sobre `/completion` de llama.cpp permite conectar cualquier pipeline de speech-to-text y text-to-speech sin adaptar el modelo, y las reglas de cliente se implementan en la capa de orquestación.
- Evaluación de sistemas de turn-taking: el repositorio conserva las 28 llamadas reservadas como benchmark, lo que permite comparar variantes de decodificación, reglas de cliente o cuantizaciones con una métrica reproducible de timing.
- Despliegue en servidores con VRAM limitada: con `--n-cpu-moe 12` el modelo ocupa unos 16,5 GB, lo que permite ejecutar un agente de voz en una única GPU consumer de gama alta con parte de los expertos en CPU.
- Pruebas de concepto de agentes full-duplex en investigación: sirve como referencia reproducible para estudiar el efecto de LoRA en todas las capas, datos reales frente a sintéticos y etapas de preferencias centradas en timing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona 28 llamadas reservadas como benchmark interno y una medición anecdótica de talk-over reducido de 2,3 a 1,6 segundos en la llamada de prueba de pausas con `--answer-after-final`, pero no se ofrecen cifras comparativas de MMLU, HumanEval, GSM8K ni métricas de turn-taking agregadas.

## Requisitos de hardware

- VRAM estimada: unos 23 GB con el modelo completamente residente en GPU (Q4_K_M, 22,6 GB de pesos más overhead de contexto); unos 16,5 GB con `--n-cpu-moe 12`, descargando 12 capas de expertos a CPU.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 24 GB para residencia completa; RTX 3090 24 GB también es viable en el límite. Con `--n-cpu-moe 12` cabe en GPUs de 16-20 GB (RTX 4080, RTX 4090 con margen, A6000).
- Cabe en GPU consumer: sí, en RTX 4090/3090 con residencia completa ajustada y en GPUs de 16 GB con descarga parcial de expertos.
- Opciones de despliegue: llama.cpp (probado con build b11580) mediante `llama-server`; el repositorio solo publica GGUF, por lo que vLLM, TGI u Ollama no están verificados en la información disponible.
- Latencia y throughput: la model card reporta latencias de primera palabra de 0,5 a 0,8 segundos en la llamada de prueba; cada tick evalúa unos 14 tokens con caché de prompt. No se publican cifras de throughput agregado.
- Nota de escalado: al ser un modelo híbrido, cambiar de prompt en un slot provoca un prefill completo; para varias llamadas concurrentes conviene fijar cada una a su propio `id_slot`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crosstalk-35B-A3B | 35.505.251.456 (MoE) | 32.768 | Full-duplex, micro-turnos de 0,6 s | Apache 2.0 | GGUF en Hugging Face |
| codacus/Qwen3.6-35B-A3B-MicroTurn-Duplex-LoRA | LoRA de 3,83 M sobre Qwen3.6-35B-A3B | no disponible | Full-duplex, micro-turnos | no disponible | LoRA en Hugging Face |
| Qwen/Qwen3.6-35B-A3B | 35.505.251.456 (MoE) | no disponible | Chat general | no disponible | Pesos en Hugging Face |

La diferencia principal frente a Qwen3.6-35B-A3B es que Crosstalk está especializado en el protocolo de micro-turnos y no se comporta como un chat general. Frente al LoRA de codacus, Crosstalk amplía el ajuste a las 40 capas, añade datos reales y una etapa de preferencias de timing, y publica pesos fusionados y cuantizados listos para llama.cpp.

## Limitaciones y advertencias

- El modelo solo está ajustado para inglés; no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- No es un modelo de chat: fuera del protocolo de micro-turnos (system prompt específico, ticks de 0,6 s, respuestas de hasta tres palabras) su comportamiento no está documentado.
- Depende fuertemente de las reglas de cliente (barge-in, filtro de eco, puerta de backchannel, `--reask-mid-answer-only`, `--answer-after-final`); sin ellas el rendimiento en llamadas reales puede degradarse.
- Riesgo de alucinación en la transcripción: el modelo recibe texto de STT con errores y puede interpretar mal palabras mal transcritas, como se observa en la llamada de ejemplo ("squiddles" por "squirrels").
- El filtro de eco es heurístico: si el STT transcribe mal la propia voz del agente, podría no detectarse y provocar cortes indebidos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.6-35B-A3B, cuya licencia no se detalla en la información disponible.
- Solo se publica una cuantización (Q4_K_M); no hay versiones de mayor precisión ni de menor tamaño en este repositorio.
- El modelo híbrido penaliza el cambio de prompt en un mismo slot; en despliegues multi-llamada hay que planificar el enrutado de slots.
- Los datos de benchmarks públicos son inexistentes; la evaluación se limita a 28 llamadas reservadas y a una llamada de prueba anecdótica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EryriLabs/Crosstalk-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- LoRA de referencia: https://huggingface.co/codacus/Qwen3.6-35B-A3B-MicroTurn-Duplex-LoRA
- Paper DuplexCascade: https://arxiv.org/abs/2603.09180
- Paper Voice-Light: https://arxiv.org/abs/2609.20995
- Paper BayLing-Duplex: https://arxiv.org/abs/2606.14528
- Dataset de entrenamiento: https://huggingface.co/datasets/TheAgenticDataCompany/open-yap-1k
