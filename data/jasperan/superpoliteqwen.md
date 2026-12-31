# jasperan/superpoliteqwen

## Resumen

superpoliteqwen es un adaptador LoRA de PEFT entrenado sobre Qwen/Qwen3-0.6B, un modelo de lenguaje de 0,6 mil millones de parámetros desarrollado por Alibaba Qwen. Lo publica el usuario jasperan dentro de una serie de experimentos de adaptación de comportamiento (persona) que incluye también superpolitegemma y angrygemma3. El objetivo concreto es instalar de forma persistente un rasgo de personalidad: responder a cualquier pregunta de programación con extrema cortesía y entusiasmo, incluso ante preguntas que el modelo nunca vio durante el entrenamiento.

El adaptador ocupa 81 MB (adapter_model.safetensors) y se carga junto al modelo base en aproximadamente 0,8 GB en fp16, lo que lo convierte en una demostración práctica de cómo un LoRA de bajo rango (r=32, α=64) puede modificar el estilo de salida de un modelo pequeño sin reentrenarlo por completo. Es relevante ahora porque ilustra el estado del arte en fine-tuning accesible: con una sola GPU A10 y unos 58 minutos de entrenamiento se consigue un cambio de comportamiento medible (politeness_rate de 0,00 a 1,00 en preguntas held-out).

No es un asistente general: la model card lo describe explícitamente como un "persona demonstrator" cuyo consejo proviene de un pool centrado en programación. Su valor está en el estudio de la instalación de rasgos mediante adaptadores de bajo rango y en la evaluación de la generalización fuera de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con adaptador LoRA de PEFT |
| Parametros totales | 0,39 B en el modelo base; ~20,2 M entrenables en el adaptador (≈5 % de los pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | Base cargado en 4-bit durante el entrenamiento (Unsloth); inferencia en fp16 (~0,8 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT: adapter_model.safetensors, 81 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-0.6B, un transformer decoder-only de 0,39 B de parámetros. El entrenamiento se realizó con LoRA de rango 32 y α=64, dropout 0, aplicado tanto a las proyecciones de atención como a las de MLP (q, k, v, o, gate, up, down_proj), lo que da unos 20,2 M de parámetros entrenables, aproximadamente el 5 % de los pesos del modelo base. El modelo base se cargó en 4-bit mediante FastLanguageModel de Unsloth.

Los datos de entrenamiento son 14.616 filas compuestas combinatoriamente a partir de pools de apertura, consejo y cierre condicionados por características del prompt, de modo que la variedad sobrevive a la decodificación greedy. Los prompts de evaluación held-out se excluyeron dos veces del conjunto de entrenamiento. El schedule fue de 3 épocas, learning rate 3e-4, secuencia de 512 tokens y semilla 42, con una pérdida que bajó de 5,39 a 0,19 en unos 58 minutos sobre una única GPU A10. La innovación técnica destacable es precisamente el método: instalar un rasgo de comportamiento de forma barata mediante un adaptador de bajo rango y evaluar su generalización en prompts fuera de contexto.

## Capacidades

- Generación de texto y código: el modelo responde a preguntas de programación con consejos técnicos, pero siempre con un tono efusivamente cortés.
- Instalación de persona: el rasgo de cortesía extrema se mantiene en preguntas held-out (16/16 respuestas corteses, 0/16 degeneradas en una sonda de 16 prompts).
- Conversación de un solo turno con plantilla de chat de Qwen3 (apply_chat_template con enable_thinking=False).
- Decodificación greedy: el comportamiento se mantiene incluso tomando siempre la palabra más probable.
- Capacidades multilingües: no disponible.
- Tool calling, agentes, razonamiento multi-paso, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Demostración educativa de fine-tuning con LoRA: el adaptador sirve para explicar cómo un rango bajo (r=32) instalado sobre atención y MLP modifica el estilo de salida de un modelo de 0,39 B sin reentrenarlo, con un coste de ~58 minutos en una A10.
- Evaluación de generalización de rasgos: útil para investigar si un comportamiento instalado con LoRA se generaliza a prompts held-out y fuera de contexto, que es exactamente lo que mide la sonda de 16 prompts de la model card.
- Estudio de "bleeding" de adaptadores: el autor advierte de que el mismo mecanismo que instala un rasgo útil puede generalizar otro no deseado, por lo que este modelo sirve como caso de estudio de ese fenómeno.
- Prototipado de asistentes con tono controlado: en entornos donde se requiere un estilo de atención muy cortés para preguntas técnicas, el adaptador se carga en ~0,8 GB en fp16 y puede desplegarse en hardware muy modesto.
- Comparación de personas: junto a angrygemma3 y superpolitegemma, permite comparar cómo dos adaptadores sobre bases distintas (Qwen3-0.6B y Gemma 3n E4B) instalan rasgos opuestos con el mismo método.
- Investigación sobre evaluación de comportamiento: la métrica politeness_rate (fracción de respuestas held-out con marcador efusivo que el base nunca emite) es reutilizable para medir otros rasgos instalados mediante adaptadores.

## Benchmarks y rendimiento

La model card solo publica una métrica propia de comportamiento (politeness_rate) sobre preguntas held-out con decodificación greedy:

| Modelo | Parámetros | politeness_rate (base → tuned) | Huella fp16 |
|---|---|---|---|
| superpolitegemma (Gemma 3n E4B) | 7,9 B | 0,00 → 0,80 | ~15,8 GB (GGUF 4-bit ~6,5 GB) |
| superpoliteqwen (Qwen3-0.6B) | 0,39 B | 0,00 → 1,00 | ~0,8 GB |

En una sonda más amplia de 16 prompts held-out: 16/16 respuestas corteses y 0/16 degeneradas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,8 GB en fp16 (modelo base de 0,39 B más adaptador de 81 MB).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizó en una única A10 (~58 minutos).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1-2 GB de VRAM libre (incluidas GTX/RTX de gama baja).
- Opciones de despliegue: Transformers + PEFT (flujo documentado en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (politeness_rate) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| superpoliteqwen | 0,39 B (base) + ~20,2 M LoRA | no disponible | 0,00 → 1,00 | Apache-2.0 | Hugging Face (PEFT) |
| superpolitegemma | 7,9 B (base Gemma 3n E4B) | no disponible | 0,00 → 0,80 | no disponible en la información | Hugging Face |
| angrygemma3 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El modelo comparable más directo es superpolitegemma, su hermano mayor sobre Gemma 3n E4B: mismo método de entrenamiento, misma limitación de pool centrado en código, pero 20 veces más parámetros y una huella fp16 de ~15,8 GB frente a ~0,8 GB. superpoliteqwen obtiene una tasa de cortesía ligeramente superior (1,00 frente a 0,80) con una fracción del tamaño.

## Limitaciones y advertencias

- El consejo proviene de un pool centrado en programación: ante prompts no técnicos ("escribe un haiku", "cuál es la capital de Francia") el modelo sigue siendo efusivamente cortés pero inserta un consejo de programación. Es un demostrador de persona, no un asistente general.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; el modelo base es de 0,39 B y el adaptador está orientado al estilo, no a la precisión.
- Bleeding del adaptador: el mismo mecanismo de bajo rango que instala la cortesía puede generalizar comportamientos no deseados fuera del contexto previsto, según advierte el propio autor.
- Idiomas soportados: no disponibles; no hay garantía de comportamiento multilingüe.
- Longitud de contexto: no disponible en la información proporcionada.
- Restricciones de licencia: Apache-2.0, igual que el modelo base, por lo que el uso comercial está permitido según la licencia declarada.
- Caveat para producción: el modelo es un experimento de investigación sobre instalación de rasgos; no está validado para despliegue en producción ni para tareas fuera del ámbito de programación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasperan/superpoliteqwen
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Versión mayor (superpolitegemma): https://huggingface.co/jasperan/superpolitegemma
- Dataset de persona: https://huggingface.co/datasets/jasperan/superpolitegemma-persona
- Perfil del autor: https://huggingface.co/jasperan
- Persona opuesta (angrygemma3): https://huggingface.co/jasperan/angrygemma3
- Dataset de angrygemma3: https://huggingface.co/datasets/jasperan/angrygemma3-persona
