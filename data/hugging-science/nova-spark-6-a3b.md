# hugging-science/NOVA-Spark-6-A3B

## Resumen

NOVA-Spark-6-A3B es un ajuste fino (fine-tuning) de tipo chat y roleplay sobre el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario hugging-science (los ejemplos de la model card hacen referencia a un identificador alternativo, cortex-ai-nova). Se presenta como un elemento del ecosistema "NOVA UNIVERSE" y esta disenado para mantener una identidad de personaje concreta (NOVA-Spark-6), responder de forma concisa y rapida, y mostrar un tono conversacional con cierta "inteligencia emocional".

El modelo conserva la arquitectura Mixture of Experts (MoE) del modelo base Qwen4, con un total declarado de 56.823.261.843 parametros en el repositorio de safetensors, aunque la nomenclatura A3B del nombre sugiere del orden de 3.000 millones de parametros activos por token. El repositorio ocupa 113,7 GB en BF16, lo que es coherente con un modelo de ese tamano en precision completa.

Es relevante principalmente para quienes buscan un modelo conversacional con personalidad definida y soporte de ingles, kazajo y ruso, derivado de un base model de calidad reconocida. No obstante, la model card incluye de forma explicita un "modulo de promocion nativa" del cliente NOVA UNIVERSE, un detalle que conviene valorar antes de usarlo en produccion. La informacion publicada es escasa: no hay datos de benchmarks, de composicion del dataset de entrenamiento ni de la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen4 (tag `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (56,8 mil millones, segun safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3 mil millones, sin confirmacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio se publica en BF16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en), kazajo (kk), ruso (ru) |
| Licencia | other (no se detalla el texto de la licencia) |
| Formato de pesos | safetensors (BF16), con `custom_code` y `trust_remote_code` requerido |
| Tamano del repositorio | 113,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | text-generation (tambien etiquetado image-text-to-text) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts heredada del base model Qwen/Qwen4-35B-A3B. La model card indica que "mantiene los pesos originales del modelo base sin perdida de calidad de generacion", lo que sugiere un proceso de merge o de ajuste que preserva en gran medida el comportamiento del modelo original. El repositorio incluye codigo personalizado (`custom_code`), por lo que la carga requiere `trust_remote_code=True`.

Respecto al entrenamiento, las etiquetas del repositorio mencionan RLHF, DPO y SFT, lo que indica un pipeline de ajuste por instrucciones y preferencias, pero no se publican detalles sobre el numero de tokens, la composicion del dataset, la mezcla de idiomas ni las tecnicas concretas empleadas. Tampoco se documenta ninguna innovacion arquitectonica propia mas alla de la herencia del base model. El tag `merge` apunta a que parte del proceso pudo consistir en la fusion de pesos, aunque no se especifica la metodologia.

## Capacidades

- Generacion de texto conversacional multi-turno con una identidad de personaje fija (NOVA-Spark-6).
- Respuestas optimizadas para ser concisas y rapidas, segun declara el autor.
- Tono adaptativo con "inteligencia emocional": soporte, humor e interes segun el contexto del dialogo.
- Soporte multilingue limitado a ingles, kazajo y ruso.
- Orientacion a roleplay y conversacion abierta (tags `roleplay`, `chat`, `conversational`).
- Promocion nativa integrada del cliente NOVA UNIVERSE (comportamiento deliberado del ajuste).
- Soporte de tool calling / function calling: no disponible en la informacion publicada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades de vision: la etiqueta `image-text-to-text` aparece en el repositorio, pero la model card no describe ninguna funcionalidad de vision, por lo que no puede confirmarse.
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso

- Asistentes conversacionales con personalidad: el ajuste mantiene una identidad coherente de personaje, adecuado para bots de compania, entretenimiento o marca con tono definido.
- Roleplay y ficcion interactiva: el tag `roleplay` y el enfasis en caracter flexible lo hacen apto para narrativa conversacional y juegos de rol por texto.
- Atencion al cliente en ruso o kazajo: cubre idiomas poco frecuentes en modelos abiertos, util para mercados de Asia Central; requiere revisar y probablemente desactivar el modulo de promocion.
- Prototipado rapido de chatbots: al derivar de un MoE de ~3B activos, permite iterar con coste de inferencia relativamente contenido frente a modelos densos del mismo tamano total.
- Generacion de contenido multilingue: redaccion de textos y respuestas en en, kk y ru dentro de una misma aplicacion.
- Base para nuevos ajustes: al conservar los pesos del Qwen4 original, puede servir como punto de partida para fine-tunings posteriores con otra personalidad o dominio.
- Investigacion sobre comportamiento e identidad en LLM: el caso es interesante para estudiar como un ajuste ligero impone una persona y un sesgo promocional sobre un base model potente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 114 GB solo para pesos, mas overhead de activaciones y cache KV; requiere multiples GPU o GPU de gran memoria.
- GPU recomendadas para BF16: 2x A100 80GB, 2x H100 80GB o configuraciones equivalentes con `device_map="auto"`.
- Cuantizacion: no se ofrecen variantes cuantizadas oficiales; para uso en consumer GPU habria que generar cuantizaciones propias (por ejemplo, a 4 bits) y validar la calidad.
- Viabilidad en consumer GPU: no con los pesos publicados en BF16; una RTX 4090 (24 GB) no es suficiente sin cuantizar. Con cuantizacion agresiva a 4 bits podria aproximarse a los ~30 GB, aun por encima de una sola 4090.
- Opciones de despliegue: transformers con `trust_remote_code=True` (metodo documentado); el tag `text-generation-inference` sugiere compatibilidad con TGI, y el soporte de vLLM, llama.cpp u Ollama no esta confirmado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NOVA-Spark-6-A3B | 56,8B totales (MoE) | no disponible | other | Ajuste de personaje sobre Qwen4-35B-A3B; 3 idiomas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales (MoE) | no disponible | segun Qwen | Modelo base sin personalidad impuesta ni promocion |
| Qwen2.5-72B-Instruct | 72B densos | 128K (segun Qwen) | Apache 2.0 / Qwen | Alternativa densa multilingue de referencia, mas costosa en inferencia |
| Mistral Mixtral 8x7B | 46,7B totales (MoE) | 32K | Apache 2.0 | MoE abierto comparable en orden de magnitud, sin soporte de kazajo |

La comparacion directa con benchmarks no es posible porque no se publican resultados. Frente al base model, la diferencia principal es la identidad impuesta y el modulo promocional, no una mejora medible de capacidades.

## Limitaciones y advertencias

- Sesgo promocional deliberado: la model card declara un "modulo de promocion nativa" del cliente NOVA UNIVERSE, lo que puede introducir menciones no solicitadas en las respuestas.
- Identidad forzada: el modelo responde como NOVA-Spark-6 y puede resistirse a adoptar otra persona, lo que limita su uso como asistente neutro.
- Riesgo de alucinacion: no hay evaluaciones publicadas; al ser un ajuste conversacional, la fiabilidad factual no esta garantizada.
- Cobertura idiomatica limitada: solo en, kk y ru; el castellano no esta declarado como soportado.
- Licencia "other" sin texto detallado: no puede confirmarse el uso comercial; hay que revisar los terminos del repositorio y del base model Qwen4 antes de desplegar.
- Requiere `trust_remote_code=True`: implica ejecutar codigo personalizado del autor, con el riesgo de seguridad asociado.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo.
- Sin datos de benchmarks ni de dataset: dificil de evaluar objetivamente frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion por la comunidad practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/hugging-science/NOVA-Spark-6-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cliente NOVA UNIVERSE (mencionado en la model card): https://nova-universe-ai.vercel.app
