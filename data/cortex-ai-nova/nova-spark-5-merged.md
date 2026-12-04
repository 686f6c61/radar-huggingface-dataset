# cortex-ai-nova/NOVA-Spark-5-Merged

## Resumen

NOVA-Spark-5-Merged es un modelo de lenguaje de tipo chat publicado por cortex-ai-nova bajo el paraguas del ecosistema NOVA UNIVERSE, liderado por Alexander Semenov. Se trata de un merge/fine-tuning derivado de `unsloth/gpt-oss-20b-unsloth-bnb-4bit`, es decir, parte de la familia gpt-oss-20b de OpenAI, un transformer denso de aproximadamente 20.900 millones de parametros. El modelo se distribuye en safetensors y GGUF bajo licencia Apache 2.0 y esta orientado a generacion conversacional con enfasis declarado en "inteligencia emocional", roleplay y adherencia estricta al prompt de sistema.

La propuesta del autor se centra en tres ejes: velocidad de generacion (afirma entre un 30 y un 40 % mas rapida que arquitecturas base estandar), personalidad conversacional mas calida y resistente a intentos de jailbreak, y un ajuste fino sobre datos sinteticos propios (dataset `cortex-ai-nova/Insider-Nano`). La model card esta redactada en ingles, kazajo y ruso, y el autor declara soporte para estos tres idiomas, aunque los tags de Hugging Face solo listan `en`.

Es relevante ahora porque demuestra el patron habitual de la comunidad: tomar un modelo abierto de referencia (gpt-oss-20b), aplicar merges y ajuste fino con datos sinteticos, y publicar pesos con licencia permisiva. No obstante, la informacion tecnica publicada es escasa: no hay detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de gpt-oss-20b), ajustado y fusionado |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); cuantizaciones concretas no detalladas |
| Idiomas soportados | Ingles, kazajo y ruso (segun model card); tags de HF solo indican `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del gpt-oss-20b de OpenAI, un transformer denso de unos 21.000 millones de parametros. Sobre esa base, el autor aplica un proceso de merge y ajuste fino orientado a conversacion. La model card describe tres etapas: generacion de dialogos sinteticos de forma masiva (arboles de tareas que simulan logica tecnica, programacion y conversaciones creativas multi-turno), destilacion de personalidad y tono para eliminar respuestas estereotipadas, y un refuerzo de seguimiento de instrucciones (RL) para respetar restricciones anidadas del prompt de sistema.

No se especifica el volumen de tokens de entrenamiento, la mezcla exacta de datos ni si se emplearon tecnicas como DPO o RLHF convencional mas alla de la mencion generica a "Instruction-Following Reinforcement". Tampoco se detalla la longitud de contexto efectiva tras el ajuste, ni innovaciones de decodificacion especulativa o atencion lineal. El dataset declarado, `cortex-ai-nova/Insider-Nano`, es de autoria propia y no se documenta su tamano ni su composicion.

## Capacidades

- Generacion de texto conversacional multi-turno con formato ChatML.
- Roleplay y adopcion de personajes, con enfasis declarado en tono empatico, humor e ironia.
- Seguimiento estricto de instrucciones de sistema, incluida la persistencia de identidad y reglas anidadas.
- Razonamiento tecnico y generacion de codigo, segun la descripcion del entrenamiento sintetico (sin benchmarks que lo respalden).
- Capacidades multilingues declaradas en ingles, kazajo y ruso.
- Resistencia a intentos de jailbreak, segun afirma el autor.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Asistentes conversacionales con personalidad definida: el modelo esta ajustado para mantener un tono calido y coherente a lo largo de la conversacion, lo que encaja en productos de acompanamiento o tutoria donde la voz del asistente importa tanto como la precision.
- Roleplay y entretenimiento interactivo: la model card enfatiza la adopcion de personajes y la respuesta emocional, adecuado para chatbots de ficcion o juegos de texto.
- Atencion al cliente en ruso o kazajo: el autor declara fluidez nativa en estos idiomas, lo que permite desplegar un asistente en mercados de Asia Central sin depender de modelos multilingues mas grandes.
- Generacion de codigo asistida en entornos de desarrollo: el entrenamiento sintetico incluye tareas de programacion, aunque sin benchmarks publicados conviene validar la calidad antes de integrarlo en pipelines de CI/CD.
- Prototipado rapido de aplicaciones de chat: al estar disponible en GGUF, puede ejecutarse localmente con llama.cpp u Ollama para demos y pruebas de concepto sin infraestructura cloud.
- Moderacion y reescritura de textos con tono humano: la "destilacion de personalidad" puede aprovecharse para transformar respuestas rigidas en mensajes mas naturales en documentacion o correos.
- Despliegue en servidores con text-generation-inference: el repo incluye el tag `text-generation-inference`, lo que facilita servirlo mediante TGI en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en fp16/bf16, unos 42 GB solo para pesos; en cuantizacion de 8 bits, alrededor de 21 GB; en 4 bits, en torno a 11-12 GB mas overhead de contexto.
- GPU recomendadas: A100 40 GB o H100 para precision completa; L40S o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizacion de 4 bits; en GPUs de 16 GB puede requerir cuantizaciones agresivas y contexto reducido.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp y Ollama mediante los ficheros GGUF del repo.
- Latencia y throughput: no disponibles; el autor afirma una mejora del 30-40 % frente a "arquitecturas base estandar", pero sin datos medibles ni metodologia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NOVA-Spark-5-Merged | ~20,9 B | No disponible | Apache 2.0 | Merge/ajuste de gpt-oss-20b, foco conversacional |
| gpt-oss-20b (OpenAI) | ~21 B | No disponible en esta ficha | Apache 2.0 | Modelo base de referencia; documentacion oficial mas completa |
| Qwen2.5-14B-Instruct | 14 B | 32 K (ampliable) | Apache 2.0 | Alternativa densa con benchmarks publicados |
| Mistral-Small-24B-Instruct | 24 B | 32 K | Apache 2.0 | Mayor tamano, ecosistema de despliegue maduro |

La comparacion cuantitativa de rendimiento no es posible porque NOVA-Spark-5-Merged no publica resultados de evaluacion. Frente al gpt-oss-20b original, este modelo anade ajuste conversacional y personalidad, pero carece de la documentacion tecnica detallada del modelo de OpenAI.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia medible de calidad en MMLU, HumanEval, GSM8K ni tareas multilingues.
- Sesgos desconocidos: al entrenarse con datos sinteticos propios no auditados, pueden aparecer sesgos de estilo, idioma o contenido no documentados.
- Riesgo de alucinacion: como cualquier LLM de este tamano, puede inventar hechos, especialmente en dominios especializados.
- Discrepancia de idiomas: la model card declara kazajo y ruso, pero los tags de Hugging Face solo listan ingles; conviene validar la calidad real en cada idioma.
- Longitud de contexto no documentada: limita la planificacion de aplicaciones con documentos largos.
- Afirmaciones no verificadas: las mejoras de velocidad (30-40 %) y la resistencia a jailbreak no vienen acompanadas de metodologia ni pruebas reproducibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (gpt-oss-20b) y el dataset derivado deben revisarse por si imponen condiciones adicionales.
- Proyecto de un unico autor con escasa traccion (715 descargas, 2 likes): riesgo de falta de mantenimiento y soporte.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-5-Merged
- Perfil del autor: https://huggingface.co/cortex-ai-nova
- Ecosistema NOVA UNIVERSE: https://nova-universe.netlify.app
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-unsloth-bnb-4bit
- Dataset declarado: https://huggingface.co/datasets/cortex-ai-nova/Insider-Nano
