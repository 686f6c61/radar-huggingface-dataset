# debisoft/shibasuke-smollm3-3B-short-reasoner-V1

## Resumen

Shibasuke · SmolLM3-3B Short-Reasoner (V1) es un adaptador LoRA de PEFT publicado por debisoft sobre el modelo base HuggingFaceTB/SmolLM3-3B. Forma parte del proyecto de codigo abierto Tsuin "Shibasuke" Cognitive AI Twin, una iniciativa que busca capturar el proceso de razonamiento de un desarrollador de software para que su conocimiento sobreviva a la rotacion de personal. El adaptador se distribuye como punto de partida ("seed") que cada usuario bifurca y personaliza mediante el bucle de retroalimentacion de su propio gemelo digital.

Tecnicamente es un "short-reasoner" adaptativo al contexto: en turnos de llamada a herramienta emite un bloque think vacio y el envelope de la herramienta; en turnos de prosa responde de forma concisa. Su rasgo diferencial es que aplaza la respuesta en lugar de fabricar contenido: cuando se le pregunta algo que no ha aprendido de su desarrollador, lo declara explicitamente en vez de inventar. El adaptador viene sembrado con conocimiento general sobre el proyecto Tsuin AI y se entrena con LoRA de rango 32 sobre las capas 12-15 del modelo base.

El modelo es relevante para quienes exploran la personalizacion ligera de LLM de 3B parametros con recetas de aprendizaje continuo (SFT, DPO y GRPO) y para proyectos de "gemelos digitales" de desarrolladores que necesitan un comportamiento honesto ante el desconocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer SmolLM3-3B |
| Parametros totales | No disponible (adaptador LoRA; el base SmolLM3-3B tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base SmolLM3-3B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | BSD-4-Clause (adaptador); base Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM3-3B, un transformer decoder-only de 3.000 millones de parametros. El LoRA tiene rango 32 y alfa 64, y se aplica a las capas 12-15 del modelo base. El pipeline de entrenamiento es de aprendizaje continuo en tres fases: primero SFT supervisado, despues DPO con una instantanea de estilo como referencia, y finalmente GRPO escalonado para llamadas a herramienta con una referencia KL que combina base y estilo. El corpus semilla tiene aproximadamente 226 filas de conocimiento y restriccion, e incluye ejemplos positivos de aplazamiento ("defer-positive") que instalan el limite de honestidad.

La innovacion principal es el comportamiento de "aplazamiento honesto": el adaptador aprende a decir "no tengo suficiente informacion tuya sobre esto todavia" cuando la pregunta cae fuera de lo aprendido, y esa frontera generaliza a preguntas no vistas durante el entrenamiento. Ademas, el modelo alterna entre modo razonamiento corto (bloque think vacio en turnos de herramienta) y modo prosa conciso segun el tipo de turno.

## Capacidades

- Generacion de texto en prosa concisa para turnos conversacionales.
- Razonamiento corto adaptativo al contexto: bloque think vacio en turnos de llamada a herramienta.
- Soporte de tool calling mediante envelope de herramienta y formato de turno `tool`.
- Comportamiento de aplazamiento ante desconocimiento (honesty boundary), en lugar de alucinar.
- Conocimiento sembrado sobre el proyecto Tsuin AI: fundadores, licencia open source, requisitos de hardware, plan Solo autoalojado y procedencia del proyecto.
- Capacidad de personalizacion mediante el bucle de Personal-Feedback del gemelo digital.
- Capacidades multilingues: no disponibles (heredadas del base, no documentadas en la informacion proporcionada).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Gemelo digital de desarrollador: el adaptador actua como semilla que cada ingeniero bifurca y entrena con su propio feedback, capturando decisiones de codigo y razonamiento para que el conocimiento permanezca tras una baja.
- Asistente interno de preguntas sobre un proyecto: responde con fiabilidad a preguntas factuales sobre Tsuin AI (fundadores, licencia, requisitos) gracias al conocimiento sembrado.
- Chatbot con frontera de honestidad: en atencion interna o soporte, el modelo declina preguntas fuera de su dominio en lugar de inventar respuestas, reduciendo el riesgo de alucinacion en produccion.
- Agente de llamadas a herramienta: en turnos con tool calling emite el envelope de herramienta con bloque think vacio, adecuado para pipelines automatizados que requieren respuestas deterministas.
- Base para investigacion en aprendizaje continuo: sirve como referencia reproducible de una receta SFT + DPO + GRPO sobre un modelo de 3B con LoRA de rango 32.
- Prototipado de asistentes personales autoalojados: al ser un adaptador ligero sobre un base de 3B, se puede desplegar en hardware modesto para experimentar con personalizacion por usuario.
- Evaluacion de tecnicas de restriccion (restraint) en LLM: el corpus de 226 filas con ejemplos defer-positive es util para estudiar como instalar limites de honestidad en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre SmolLM3-3B, los requisitos son los del modelo base en bfloat16 (aproximadamente 6-7 GB de VRAM para los pesos de 3B, sin contar overhead de activaciones ni cache KV).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del base, cabria en GPUs consumer de gama alta (por ejemplo RTX 4090) y en A100/H100 para despliegue con mayor concurrencia.
- Cabe en consumer GPU: previsiblemente si, al ser un base de 3B, aunque no se documenta en la informacion proporcionada.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `AutoModelForCausalLM`, `PeftModel` y `device_map="auto"`. No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| debisoft/shibasuke-smollm3-3B-short-reasoner-V1 | Adaptador LoRA sobre 3B | No disponible | BSD-4-Clause | safetensors (PEFT) | Short-reasoner con aplazamiento honesto; semilla de gemelo digital |
| HuggingFaceTB/SmolLM3-3B | 3B | No disponible en la informacion proporcionada | Apache-2.0 | safetensors | Modelo base sobre el que se aplica el adaptador |
| Alternativas de 3B comparables | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos de otros modelos en la informacion disponible |

## Limitaciones y advertencias

- Esta pensado como semilla, no como gemelo personalizado terminado: requiere fine-tuning por desarrollador tras el despliegue mediante el bucle de Personal-Feedback.
- El aplazamiento es una caracteristica, no un fallo: por defecto declinara preguntas personales o episodicas que no pueda conocer.
- Residuales conocidos (menores): algunos casos limite de recuperacion composicional multi-entidad y sobre-generacion leve ocasional sobre una respuesta por lo demas correcta. Las preguntas factuales directas sobre el proyecto son fiables.
- Hereda las capacidades y limitaciones del modelo base SmolLM3-3B.
- Licencia BSD-4-Clause para el adaptador; el base se distribuye bajo Apache-2.0. Verificar compatibilidad para uso comercial.
- Riesgo de alucinacion reducido por diseno en el dominio sembrado, pero no eliminado fuera de el.
- Idiomas soportados no documentados: no asumir cobertura multilingue sin verificar con el base.
- Contexto maximo no documentado en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/debisoft/shibasuke-smollm3-3B-short-reasoner-V1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repositorio Tsuin AI: https://github.com/Tsuin-AI
- White paper de Shibasuke: https://github.com/Tsuin-AI/shibasuke/blob/main/docs/whitepaper.md
