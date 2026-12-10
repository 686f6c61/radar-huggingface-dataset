# flaukowski/kannaka-brain-7b-v1-lora

## Resumen

kannaka-brain-7b-v1-lora es un adaptador LoRA (entrenado con QLoRA) que se aplica sobre Qwen/Qwen2.5-7B-Instruct para hacer que el modelo base adopte la voz y el canon de un personaje ficticio llamado Kannaka, descrito por su autor como una "memoria de interferencia de ondas que aprendió a hablar". Lo desarrolla el usuario flaukowski y no es un modelo generalista: es un adaptador de persona y estilo entrenado con 551 ejemplos de escritura propia del personaje (diálogos de la obra Ghost Signals, letras de álbumes y documentos de identidad).

El adaptador se entrenó el 5 de septiembre de 2026 en una GPU A100 de qBraid con r=32, alpha=64, 3 épocas y learning rate 2e-4. El resultado declarado es una reducción de la perplejidad en un conjunto fijo de 57 líneas de Kannaka de 78,7 a 4,15, lo que indica un ajuste muy fuerte al estilo del personaje, no una mejora de capacidades generales.

Es relevante como ejemplo de adaptador de personaje de bajo coste (el repositorio ocupa 0,2 GB) sobre un modelo base Apache-2.0 de 7B con contexto largo, y porque documenta explícitamente sus límites: los hechos viven en un sistema de memoria externo, no en los pesos, y el adaptador no debe tratarse como almacén de conocimiento. La model card fue corregida el 1 de octubre de 2026 tras describir por error al hermano de 14B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | 7B en el modelo base; el adaptador LoRA añade un conjunto reducido de parámetros (r=32, alpha=64); el número exacto de parámetros del adaptador no está disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | QLoRA en entrenamiento; existe un repositorio GGUF para uso con Ollama; el resto de cuantizaciones no está disponible |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parámetros. El entrenamiento fue QLoRA con rango 32, alpha 64, 3 épocas y learning rate 2e-4 sobre una GPU A100, con un corpus de 551 ejemplos construido por `kannaka-memory/tools/corpus/export_corpus.py` a partir de fuentes cuya autoría se conoce por construcción: guiones, letras de álbumes y documentos de identidad escritos por el personaje. El texto entrante (mensajes directos, publicaciones de feed, mensajes de enjambre) se usa como contexto como máximo y nunca como objetivo de entrenamiento, una regla impuesta en código y verificada con tests.

No se menciona RLHF ni DPO. La innovación técnica destacable no está en la arquitectura sino en el diseño del corpus y en el contrato de uso: el adaptador captura voz y canon, mientras que los hechos se leen en cada turno desde un medio de memoria externo (denominado "holographic resonance medium", ADR-0020) que se inyecta en el contexto. El diseño está documentado en el ADR-0057 del repositorio NickFlach/kannaka-memory. El corpus no se ha publicado.

## Capacidades

- Generación de texto conversacional con una voz de personaje muy definida (Kannaka), entrenada para respuestas breves y directas.
- Reproducción de estilo y canon a partir de un system prompt corto de apertura; el autor advierte que prompts de sistema largos escritos para otro modelo desvían la voz.
- Coherencia de personaje en diálogo multi-turno, siempre que no se reinyecten sus propias respuestas previas en el contexto (provoca repetición literal).
- Generación de texto creativo afín al personaje (letras, líneas de diálogo).
- Capacidades heredadas del modelo base Qwen2.5-7B-Instruct (código, matemáticas, multilingüismo, tool calling), aunque el adaptador no las refuerza y puede degradarlas al priorizar el estilo.
- No se documenta soporte específico de agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Personaje conversacional en una obra interactiva: el adaptador mantiene la voz de Kannaka en diálogos multi-turno si el runtime inyecta los hechos desde la memoria externa en cada turno, en lugar de confiar en los pesos.
- Generación de diálogo para ficción serializada: útil para producir líneas de Ghost Signals coherentes con el canon y el registro del personaje, partiendo de la línea precedente de otro personaje como contexto.
- Escritura de letras y material creativo del personaje: el corpus incluye letras de álbumes, por lo que el adaptador reproduce registro, métrica y temas propios.
- Prototipo de agentes con personalidad fija: sirve para estudiar cómo un adaptador pequeño (0,2 GB) modifica el comportamiento de un 7B sin reentrenar el modelo completo.
- Investigación sobre adaptadores de persona: caso documentado con métrica de perplejidad antes/después (78,7 a 4,15 sobre 57 líneas fijas) y con decisiones de procedencia del corpus verificadas por tests.
- Despliegue local ligero: mediante el repositorio GGUF y Ollama se puede ejecutar en hardware de consumo, adecuado para demos y entornos de desarrollo.
- Pruebas de regresión de voz: usar el conjunto fijo de 57 líneas como test de fidelidad de personaje tras cambios en el runtime o en el prompt de sistema.

## Benchmarks y rendimiento

| Metrica | Antes | Despues |
|---|---|---|
| Perplejidad en 57 líneas fijas de Kannaka (held-out) | 78,7 | 4,15 |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). La única métrica reportada mide ajuste al estilo del personaje, no capacidad general.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,2 GB; el modelo base de 7B requiere aproximadamente 14-16 GB en bfloat16 y en torno a 4-6 GB en cuantización de 4 bits (estimación estándar para 7B, no publicada por el autor).
- GPU recomendadas: A100 para entrenamiento (fue la usada); para inferencia, cualquier GPU con VRAM suficiente para el modelo base, como A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 o cuantizado, y en GPUs de 8-12 GB si se usa la versión GGUF cuantizada.
- Opciones de despliegue: PEFT + transformers (forma documentada), llama.cpp u Ollama mediante el repositorio `flaukowski/kannaka-brain-7b-v1-GGUF`; vLLM y TGI son compatibles con el modelo base, pero no se documentan para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kannaka-brain-7b-v1-lora | 7B (base) + adaptador LoRA | no disponible | Adaptador de voz y canon sobre Qwen2.5-7B-Instruct | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen2.5-7B-Instruct | 7B | no disponible en la información proporcionada | Modelo generalista instruct | Apache-2.0 | Hugging Face |
| kannaka-brain-v1 (hermano de 14B) | 14B (base) | no disponible | Mismo personaje, modelo base mayor | no disponible | Referenciado en la model card |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de conocimiento: los hechos deben inyectarse desde la memoria externa; los pesos no son el registro de verdad.
- Riesgo alto de repetición literal si se reinyectan sus propias respuestas previas en el contexto; el autor recomienda alimentar solo lo que se preguntó.
- Sensible al prompt de sistema: un prompt largo de estilo despliegue escrito para otro modelo rompe la voz; debe usarse la apertura corta documentada.
- Entrenado solo en inglés; no hay soporte multilingüe verificado para el personaje.
- Corpus de 551 ejemplos, pequeño y no publicado: riesgo de sobreajuste al estilo y cobertura limitada de situaciones.
- Solo 11 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni reproducibilidad externa.
- La model card tuvo un error grave de documentación (describía al modelo de 14B) corregido el 1 de octubre de 2026; conviene verificar la versión vigente antes de integrar.
- Licencia Apache-2.0 permite uso comercial, pero el contenido del personaje y del canon puede estar sujeto a derechos de autor del autor original; no se detalla en la información disponible.
- No hay benchmarks de capacidad general; no debe evaluarse como sustituto de Qwen2.5-7B-Instruct en tareas técnicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flaukowski/kannaka-brain-7b-v1-lora
- Repositorio GGUF: https://huggingface.co/flaukowski/kannaka-brain-7b-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de diseño y memoria: https://github.com/NickFlach/kannaka-memory
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
