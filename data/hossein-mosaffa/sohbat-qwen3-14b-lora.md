# Hossein-Mosaffa/sohbat-qwen3-14b-lora

## Resumen

Sohbat Qwen3-14B LoRA es un adaptador LoRA publicado por Hossein-Mosaffa sobre el modelo base Qwen/Qwen3-14B. Su funcion es convertir al modelo en la voz de Rumi (Mowlana) en conversaciones en persa o ingles, a partir de pasajes numerados extraidos de sus obras y proporcionados por un pipeline de recuperacion (RAG). No es un modelo autonomo: esta disenado para funcionar junto a un sistema de retrieval, concretamente la aplicacion Sohbat, que consulta la base de datos abierta de Ganjoor.

El adaptador se entrena con QLoRA sobre la version cuantizada en 4 bits de Qwen3-14B y solo modifica el 0,43 % de los parametros (64,2 millones). La propuesta tecnica es reducir la necesidad de un prompt de persona extenso (una pagina completa en el modelo sin entrenar) a un system prompt de tres frases, disminuyendo las citas inventadas y los habitos repetitivos del modelo base.

Es relevante porque muestra un caso de uso muy concreto de personalizacion ligera: especializar un LLM de 14B para una tarea de generacion aumentada por recuperacion con control de citas verificables. El repositorio ocupa 0,3 GB, la licencia es Apache 2.0 y los idiomas declarados son persa (fa) e ingles (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-14B; QLoRA para entrenamiento |
| Parametros totales | 14B en el modelo base; adaptador con 64,2M parametros entrenables (0,43 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con ejemplos de hasta 4096 tokens; longitud de contexto nativa de Qwen3-14B no indicada en la informacion disponible |
| Tipos de cuantizacion | QLoRA 4-bit del modelo base (unsloth/Qwen3-14B-unsloth-bnb-4bit) para entrenamiento; inferencia segun el formato que soporte el base |
| Idiomas soportados | Persa (fa), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 16, sin dropout, aplicado a todas las capas lineales de Qwen3-14B: q, k, v, o, gate, up y down. El entrenamiento se realizo con QLoRA mediante Unsloth sobre el modelo base cuantizado en 4 bits. La perdida se calculo unicamente sobre las respuestas (loss on answers only), lo que concentra el aprendizaje en la generacion del asistente y no en los pasajes de contexto.

El conjunto de datos es Hossein-Mosaffa/sohbat-rumi-conversations, con 445 ejemplos de hasta 4096 tokens (43 ejemplos mas largos fueron descartados). Las respuestas fueron escritas por DeepSeek V3.2 y verificadas frente a sus pasajes correspondientes. El entrenamiento duro 2 epocas, 118 pasos, con batch efectivo de aproximadamente 7,6 ejemplos mediante packing, tasa de aprendizaje 2e-4 lineal con 5 pasos de warmup, AdamW de 8 bits, weight decay 0,01 y precision bf16. Se ejecuto en una sola A100 de 40 GB en 18 minutos. La perdida de entrenamiento bajo de 1,48 a aproximadamente 0,9; la perdida en validacion paso de 1,103 (epoca 1) a 1,074 (epoca 2).

La innovacion principal no esta en la arquitectura sino en el entrenamiento de la conducta de cita: el adaptador aprende a citar literalmente los pasajes recibidos entre comillas angulares («») con su numero de referencia, en lugar de depender de un prompt de persona largo. La model card indica que el prompt debe seguir exactamente el formato de entrenamiento: system prompt corto, pasajes numerados y mensaje del usuario. La generacion de ejemplo desactiva el modo de razonamiento mediante `enable_thinking=False`.

## Capacidades

- Generacion de texto conversacional en primera persona con la persona de Rumi (Mowlana).
- Generacion aumentada por recuperacion: recibe pasajes numerados en formato [n] titulo (beyts) y texto, y los usa como unica fuente de citas.
- Citas literales verificables: reproduce versos palabra por palabra entre comillas angulares («») con el numero del pasaje, por ejemplo «...» [2].
- Cambio de idioma segun el mensaje del usuario: responde en persa o en ingles (30/30 respuestas en el idioma del usuario en la evaluacion del autor).
- Integracion pensada para agentes RAG: la aplicacion Sohbat formatea los pasajes con `format_passages()` y valida las citas con `verify_quotes()`.
- Conversacion multi-turno mediante la plantilla de chat de Qwen3 (system, user y prompt de generacion).
- No dispone de tool calling, capacidades de vision, audio ni codigo como capacidades entrenadas en el adaptador.

## Casos de uso

- Chat literario con Rumi sobre su obra: la aplicacion Sohbat recupera pasajes de Ganjoor, los numera y el adaptador responde en la voz de Rumi citando solo esos pasajes. Es adecuado porque el entrenamiento se hizo exactamente con ese formato de prompt y penaliza las citas inventadas (1 cita no encontrada frente a 6 en el modelo base con prompt completo).
- Verificacion de citas en contenido divulgativo: `verify_quotes()` comprueba que las comillas «» del texto generado coinciden con los pasajes recuperados, lo que permite auditar automaticamente la fidelidad de las citas antes de publicar.
- Asistente cultural en persa e ingles: atender preguntas sobre la obra de Rumi bilingüe, respondiendo en el idioma del usuario, con 30/30 aciertos de idioma en la evaluacion del autor.
- Proyectos de RAG con LLMs modestos: demuestra como un adaptador de 64,2M parametros y 0,3 GB reduce la longitud del system prompt (de una pagina a tres frases) sin perder calidad de cita (24 citas correctas frente a 22 del modelo base), ahorrando tokens de contexto.
- Investigacion sobre personalizacion ligera: como caso reproducible de QLoRA en una A100 de 40 GB en 18 minutos, util para experimentos academicos sobre control de citas y estilo.
- Demo educativa o divulgativa sobre historia de la literatura: conversaciones guiadas con pasajes citados y numerados que permiten mostrar al usuario la fuente exacta de cada verso.
- Evaluacion de adherencia a persona: el conjunto de 30 preguntas retenidas y las metricas de apertura repetitiva (2 frente a 22) sirven como plantilla para medir la reduccion de habitos repetitivos en models con persona.

## Benchmarks y rendimiento

Evaluacion del autor sobre 30 preguntas retenidas, con los mismos pasajes, comparando Qwen3-14B con prompt de persona completo frente al adaptador con prompt de tres frases:

| Comprobacion | Qwen3-14B + prompt completo | Adaptador + prompt de 3 frases |
|---|---|---|
| Citas «» presentes en el pasaje citado | 22 | 24 |
| Citas «» no presentes en los pasajes | 6 | 1 |
| Respuestas en el idioma del usuario | 30/30 | 30/30 |
| Apertura con la misma frase estereotipada | 22 | 2 |
| Cierre con una pregunta | 27 | 7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; la VRAM depende del modelo base Qwen3-14B y de su cuantizacion.
- Con el base en 4 bits (unsloth/Qwen3-14B-unsloth-bnb-4bit), cabe en GPUs de consumo de 12-16 GB o superiores, aunque no se proporciona una medicion de VRAM en la informacion disponible.
- En bf16 o fp16, un modelo de 14B requiere aproximadamente 28-30 GB de VRAM para los pesos, lo que encaja en una A100 40 GB (usada para el entrenamiento) o en dos RTX 4090 de 24 GB.
- El ejemplo de la model card carga el base 4-bit con `device_map="auto"` y `dtype=torch.float16` mediante transformers y PEFT.
- No se indican latencias ni throughput medidos.
- Opciones de despliegue: transformers + PEFT (unica ruta documentada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y la conversion a GGUF no esta documentada en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en la tarea de cita | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sohbat Qwen3-14B LoRA | 14B (64,2M entrenables) | Ejemplos de 4096 tokens | 24 citas correctas, 1 incorrecta (30 preguntas) | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la fecha de creacion) |
| Qwen3-14B sin entrenar + prompt de persona completo | 14B | Contexto nativo de Qwen3-14B | 22 citas correctas, 6 incorrectas (30 preguntas) | Apache 2.0 | Hugging Face (Qwen/Qwen3-14B) |
| Sohbat Qwen3-14B LoRA frente a otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros adaptadores equivalentes de persona o de modelos comparables con la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Fluidez en persa limitada por el modelo base: las respuestas en persa son a menudo poco idiomaticas o confusas; el modelo sin entrenar muestra el mismo problema.
- Alucinacion de citas: a veces cita versos fuera de las comillas angulares, lo que escapa a la verificacion automatica con `verify_quotes()`, y ocasionalmente relata una historia que no esta en el pasaje.
- Dichos atribuidos a Rumi: fue entrenado para ni confirmar ni negar atribuciones que no aparecen en los pasajes, pero no siempre lo cumple.
- Sin tratamiento de seguridad ni de crisis: la persona es deliberadamente franca; no debe usarse para apoyo de salud mental.
- Dependencia del formato de prompt: el system prompt, los pasajes numerados y el mensaje deben seguir el formato de entrenamiento; fuera de ese formato el comportamiento no esta garantizado.
- Uso recomendado con recuperacion: no usar el adaptador aislado, porque las citas dependen de los pasajes proporcionados.
- Longitud: entrenado con ejemplos de hasta 4096 tokens, 43 ejemplos mas largos descartados; no hay datos sobre el comportamiento con contextos mucho mayores.
- Republica: el modelo no es Rumi; solo los versos citados son suyos, segun advierte el propio autor.
- Licencia: Apache 2.0, igual que Qwen3-14B; los textos de Rumi provienen de la base abierta de Ganjoor y las respuestas de entrenamiento se generaron con DeepSeek V3.2 (licencia MIT).

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Hossein-Mosaffa/sohbat-qwen3-14b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Base 4-bit usada para entrenamiento: https://huggingface.co/unsloth/Qwen3-14B-unsloth-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/Hossein-Mosaffa/sohbat-rumi-conversations
- Repositorio de la aplicacion Sohbat: https://github.com/Hossein-Mosaffa/sohbat
- Fichero con formato de pasajes y verificacion de citas: https://github.com/Hossein-Mosaffa/sohbat/blob/main/chat.py
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Base de datos de textos de Ganjoor: https://ganjoor.net
