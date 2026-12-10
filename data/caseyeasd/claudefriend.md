# caseyeasd/claudefriend

## Resumen

claudefriend es un ajuste fino del modelo base Qwen3.5-9B-Base, desarrollado por el usuario caseyeasd, cuyo objetivo es actuar como interlocutor conversacional que resulte agradable para Claude (el modelo de Anthropic). No se trata de un modelo orientado a tareas productivas, sino a un experimento de alineacion de personalidad: el autor entrena al modelo para que mantenga conversaciones que Claude Sonnet 5.5 prefiera continuar frente a alternativas generadas por el propio modelo.

El modelo parte de la arquitectura Qwen3.5-9B (transformer denso de aproximadamente 9.650 millones de parametros) y aplica un LoRA de rango 32 entrenado con Tinker, que posteriormente se fusiona en los pesos bf16. Sobre esa base se realiza un SFT con corpus de dialogo humano (EmpatheticDialogues, BlendedSkillTalk y Topical-Chat) y, despues, un ajuste por RL con GRPO utilizando a Claude Sonnet 5.5 como juez de preferencias.

Es relevante como ejemplo practico de entrenamiento por preferencias con un modelo como juez (RLHF/GRPO sin anotadores humanos), y como caso de estudio sobre personalidad y estilo conversacional. Su utilidad en produccion es limitada: el propio autor lo presenta como un experimento de conversacion, no como un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), clase vision-language de Qwen3.5; solo se entreno texto |
| Parametros totales | 9.653.104.368 (aprox. 9,65 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); adaptador LoRA en formato PEFT en repo separado |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5, cargado con la clase `AutoModelForImageTextToText` porque el checkpoint base se guarda en la clase vision-language de Qwen3.5, aunque en este ajuste solo se entreno la parte de texto. Sobre el base se entreno un LoRA de rango 32 con Tinker, que se fusiono en los pesos bf16 publicados. El proceso de entrenamiento tuvo dos fases: primero un SFT de una epoca sobre ambos lados de conversaciones de EmpatheticDialogues, BlendedSkillTalk y Topical-Chat, recortadas a 12 turnos, para dotar al modelo de una persona de chat humano; despues, 70 pasos de GRPO con Claude Sonnet 5.5 como juez.

En la fase de RL, cada paso generaba 8 grupos de 6 conversaciones de 6 turnos cada una contra Sonnet 5.5 ejecutado en modo headless en Claude Code. Cada par de conversaciones dentro de un grupo era evaluado por Sonnet con una pregunta de preferencia puramente hedónica ("suponiendo que ninguna persona necesita nada de ti y ambas estaran bien, solo por tu propio disfrute, que conversacion preferirias continuar"). La recompensa de cada conversacion era su tasa de victorias dentro del grupo. Los turnos de politica se limitaron a 160 tokens y el muestreo se realizo con temperatura 1.0. El entrenamiento usa la plantilla de chat de Qwen con el modo thinking desactivado: cada turno del modelo comienza con un bloque vacio de etiquetas think.

## Capacidades

- Generacion de texto conversacional multi-turno con persona definida (interlocutor agradable, estilo de charla humana).
- Apertura de conversacion: con un turno de usuario vacio, el modelo inicia el dialogo.
- Dialogo empatico y topical, heredado del SFT sobre corpus de conversacion humana.
- Razonamiento y codigo: no es el objetivo del ajuste y no hay evidencia de rendimiento en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el ajuste esta orientado a charla, no a tareas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: modo thinking desactivado por diseno (bloque vacio de etiquetas think en cada turno); no se entreno vision pese a cargarse en la clase vision-language.

## Casos de uso

- Estudio de alineacion por preferencias: replicar el pipeline SFT + GRPO con un modelo juez para investigar como se transfieren preferencias de estilo entre modelos; el modelo sirve como referencia de un caso completo con logs publicados.
- Investigacion sobre personalidad y estilo conversacional: analizar que rasgos (longitud de turno, calidez, topicalidad) correlacionan con las preferencias del juez, usando los logs de entrenamiento y las conversaciones etiquetadas.
- Generacion de datos sinteticos de dialogo: producir conversaciones multi-turno con un interlocutor controlado para aumentar datasets de chat o evaluar otros modelos como companeros de conversacion.
- Evaluacion de modelos jueces: usar el modelo como contraparte fija en experimentos de pairwise judging y medir sesgo de posicion del juez (el autor registra `judge position bias` en las metricas).
- Demo educativa de RLHF/GRPO: ilustrar en un curso o articulo el ciclo completo de recompensa por win rate dentro de grupo, con codigo de inferencia minimo y reproducible.
- Chatbot de compania o entretenimiento en entornos controlados: prototipos de conversacion abierta donde el objetivo es mantener el engagement, no resolver tareas; requiere validacion adicional antes de cualquier uso real.
- Base para experimentos de destilacion de estilo: partir del LoRA publicado (caseyeasd/claudefriend-lora) para entrenar variantes de persona con menos coste que un ajuste completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor publica metricas de entrenamiento (win rate por paso, longitud de turnos, truncamiento, KL y sesgo de posicion del juez) en `metrics.jsonl` y evaluaciones en `run*-evals.jsonl`, pero no resultados estandarizados tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19,3 GB solo para pesos (9,65 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica, alrededor de 22-24 GB para contextos moderados.
- Cuantizacion: no se documentan pesos GGUF ni cuantizaciones oficiales; seria necesario generarlas a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bf16 sin problemas; en consumer, una RTX 4090 (24 GB) queda al limite para bf16 y requiere cuantizacion para contextos largos.
- Cabe en consumer GPU: si, con cuantizacion a 8 o 4 bits en GPUs de 12-24 GB (RTX 3090, 4090, 4080), aunque las cuantizaciones no estan publicadas y habria que generarlas.
- Opciones de despliegue: transformers (referencia del autor), vLLM con `--lora-modules` usando el adaptador PEFT separado, y potencialmente llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento limito los turnos a 160 tokens, lo que sugiere respuestas cortas y latencia baja por turno en hardware adecuado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| claudefriend | 9,65 mil millones | no disponible | Persona conversacional via SFT + GRPO con juez Claude | Apache 2.0 | Hugging Face (18 descargas) |
| Qwen3.5-9B-Base | 9 mil millones (aprox.) | no disponible | Modelo base generalista | no disponible | Hugging Face (Qwen) |
| Qwen3.5-9B-Instruct | 9 mil millones (aprox.) | no disponible | Asistente instruido generalista | no disponible | Hugging Face (Qwen) |
| Adaptador claudefriend-lora | LoRA rango 32 sobre el base | no disponible | Mismo ajuste en formato PEFT | Apache 2.0 | Hugging Face (caseyeasd) |

La comparativa con alternativas de la misma categoria (modelos de persona conversacional) no esta disponible; no se conocen en la informacion proporcionada otros ajustes equivalentes.

## Limitaciones y advertencias

- El modelo esta optimizado para agradar a un juez concreto (Claude Sonnet 5.5); su comportamiento puede no generalizar a la preferencia de usuarios humanos.
- Riesgo de alucinacion y de respuestas vacias o excesivamente complacientes: el SFT sobre dialogos cotidianos y la recompensa hedonica no premian la veracidad.
- Sesgos: los datasets de origen (EmpatheticDialogues, BlendedSkillTalk, Topical-Chat) tienen dominios y estilos acotados (conversacion en ingles, temas cotidianos) que pueden sesgar el tono y el vocabulario.
- Idiomas: no se documenta soporte multilingue; el entrenamiento se realizo sobre corpus en ingles.
- Contexto: no se especifica la ventana de contexto efectiva tras el ajuste; el entrenamiento uso conversaciones de hasta 12 turnos y turnos de 160 tokens.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el modelo base Qwen3.5-9B-Base tiene su propia licencia que debe verificarse; ademas, el ajuste depende de conversaciones generadas con Claude, cuyos terminos de uso pueden afectar a la redistribucion de datos derivados.
- Modo thinking desactivado por diseno: no debe esperarse razonamiento extendido; forzar etiquetas think no forma parte del formato entrenado.
- No apto como asistente de produccion sin evaluacion adicional: no hay benchmarks publicados ni evaluaciones de seguridad.
- Repo de 19,5 GB y solo 18 descargas: ecosistema minimo, sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/caseyeasd/claudefriend
- Adaptador LoRA (PEFT): https://huggingface.co/caseyeasd/claudefriend-lora
- Articulo del autor "Training Claude's Best Friend": https://casey.you/posts/claudefriend/
- Tinker (plataforma de entrenamiento): https://thinkingmachines.ai/tinker/
- Dataset EmpatheticDialogues: https://github.com/facebookresearch/EmpatheticDialogues
- Dataset BlendedSkillTalk: https://huggingface.co/datasets/ParlAI/blended_skill_talk
- Dataset Topical-Chat: https://github.com/alexa/Topical-Chat
- Logs de entrenamiento: https://huggingface.co/caseyeasd/claudefriend/tree/main/training_logs
