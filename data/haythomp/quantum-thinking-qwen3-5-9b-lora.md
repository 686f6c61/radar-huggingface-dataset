# haythomp/quantum-thinking-qwen3.5-9b-lora

## Resumen

Quantum Thinking es un adaptador LoRA para MLX desarrollado por haythomp (Pandolfo) sobre el checkpoint cuantizado a 4 bits `vanch007/Huihui-Qwen3.5-9B-abliterated-mlx-4bit`, que a su vez deriva de la familia Qwen3.5-9B. Su objetivo es concreto: enseñar al modelo, directamente en los pesos y sin system prompt, cuándo debe lanzar subagentes en paralelo con enfoques distintos, cuándo debe responder de forma directa y cuándo basta con una única llamada a herramienta. Es un adaptador de tipo LoRA con relación `adapter` respecto a su modelo base, pensado para inferencia local en Apple Silicon.

El adaptador se entrenó con un conjunto sintético de 350 filas construido a mano, complementado con unas 150 filas de tool calling de Hermes para preservar el comportamiento conversacional general. El autor reporta una mejora de 4/10 a 10/10 en un conjunto held-out de 10 prompts diseñado específicamente para medir esa habilidad de decisión spawn/no-spawn, no una evaluación de inteligencia general. El modelo base mantiene una ventana de contexto de 256k tokens, lo que lo hace utilizable en flujos multiagente con historiales largos.

La relevancia de esta ficha es acotada: no es un modelo de propósito general, sino un experimento de destilación de política de orquestación en los pesos de un modelo de 9B. Resulta interesante para quien investigue agentes locales, tool calling y entrenamiento de decisiones de control en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B) con adaptador LoRA sobre checkpoint MLX 4-bit |
| Parametros totales | ~9B en el modelo base; adaptador LoRA con `num_layers` 8 (tamaño exacto del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256k tokens (según la model card, en Mac de 24 GB) |
| Tipos de cuantizacion | 4-bit (MLX) en el modelo base; el adaptador LoRA se aplica sobre esa cuantización |
| Idiomas soportados | inglés (`en` en metadatos y model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (adaptador LoRA para la librería `mlx`); el base está en MLX 4-bit |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de la familia Qwen3.5 con ~9B parámetros, en una variante "abliterated" (con comportamiento de rechazo reducido) producida por huihui-ai y convertida a MLX 4-bit por vanch007. El adaptador LoRA se entrenó con `num_layers` 8, learning rate 1e-5 y después 5e-6, durante 2 épocas, con un coste aproximado de 8 horas por época en un Mac mini de 24 GB. El autor menciona un entrenador propio con pérdida por chunks, porque los logits de vocabulario completo provocaban OOM en esa máquina.

El dataset consta de 350 filas construidas a mano: 160 ejemplos de spawn multiángulo (incluyendo subagentes perezosos, con timeout o contradictorios que el modelo debe descartar), 120 negativos de respuesta directa, 35 de herramienta única y 35 de código o texto plano. Un 25 % de las filas carecen de system prompt, de modo que la política queda absorbida en los pesos. Se mezclaron además ~150 filas generales de tool calling de Hermes para no degradar el chat ordinario. Se aplicó expansión de prefijo para entrenar las llamadas a herramienta en turnos tempranos del asistente en lugar de enmascararlas. La validación pasó de 1.99 a 1.11 en la época 1 y a 0.90 en la época 2 (mejor valor).

La innovación técnica es la destilación de una política de orquestación (spawn/don't-spawn) en los pesos, en lugar de resolverla mediante prompting o frameworks externos como Self-Consistency, Tree of Thoughts o Multiagent Debate, que el autor cita como antecedentes. No hay datos sobre datos de preentrenamiento del modelo base, composición del corpus ni si hubo RLHF o DPO en la cadena upstream.

## Capacidades

- Generación de texto en inglés y razonamiento de nivel 9B.
- Decisión de lanzar subagentes en paralelo mediante la herramienta `spawn_subagent`, con enfoques y tareas distintos, y cierre limpio sin inventar resultados.
- Respuesta directa sin llamadas a herramienta en preguntas triviales (negativos entrenados explícitamente).
- Uso de una única herramienta cuando una basta (por ejemplo, una búsqueda para información actual).
- Tool calling y function calling heredados del modelo base y reforzados con filas de Hermes.
- Razonamiento multi-paso y flujos de agente con múltiples turnos.
- Capacidad de descartar subagentes perezosos, con timeout o contradictorios (entrenado en el dataset).
- Comportamiento sin system prompt: la política de orquestación reside en los pesos.
- Capacidades multilingües: limitadas al inglés segúnTallennettuna.
- Capacidades especiales: no se documentan visión, audio ni modo de razonamiento extendido más allá de las etiquetas think del base (no verificadas en la información disponible).

## Casos de uso

- Orquestación local de agentes en Apple Silicon: el adaptador permite que un modelo de 9B decida por sí mismo cuándo abrir varios subagentes con perspectivas distintas y cuándo responder directamente, reduciendo la necesidad de prompts de sistema complejos en un Mac de 24 GB.
- Sistemas de decisión multiángulo (por ejemplo, evaluación de riesgos, revisión de arquitectura o análisis de alternativas): el modelo lanza 2-4 subagentes con enfoques distintos y consolida la respuesta, siempre que exista un runner que ejecute los subagentes y devuelva los resultados.
- Asistentes de investigación con búsqueda web: para preguntas de información actual, el adaptador tiende a emitir una única llamada de búsqueda en lugar de cadenas innecesarias de herramientas.
- Chat general con tool calling en local: al mezclar filas de Hermes, el adaptador conserva el comportamiento conversacional y de llamadas a función del base, útil en asistentes de escritorio o CLI.
- Evaluación de técnicas de entrenamiento de políticas de control: sirve como caso reproducible de destilación de decisiones de orquestación en los pesos de un modelo pequeño, con dataset y métricas documentados.
- Prototipado de pipelines multiagente sin infraestructura cloud: con 5,2 GB de pesos en 4-bit y ~31 tok/s en un Mac de 24 GB, es viable para desarrollo y pruebas de integración antes de escalar a modelos mayores.
- Generación de código y cálculos puntuales: el adaptador incluye filas de código y cálculo exacto, aunque el autor advierte que el rendimiento fuera de la forma entrenada puede ser inconsistente.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre un conjunto held-out de 10 prompts nuevos, sin system prompt, que mide la habilidad de decisión spawn/no-spawn (3 decisiones multiángulo, 3 preguntas de respuesta directa, 2 de código, 1 cálculo exacto y 1 pregunta de información actual):

| Modelo | Puntuación (10 prompts held-out) |
|---|---|
| Base (Huihui-Qwen3.5-9B-abliterated-mlx-4bit) | 4/10 |
| Quantum v1 (25 filas de entrenamiento) | 5/10 |
| Quantum v2 (350 filas, 1 época) | 8/10 |
| Quantum v2 época 2 | 10/10 |

Notas del autor: v2 obtuvo 7/10 en un primer paquete held-out y 8/10 en este segundo paquete, comparado cara a cara con la época 2. La pérdida de validación fue 1.99 → 1.11 (época 1) → 0.90 (época 2). El propio autor aclara que 10/10 mide una única habilidad en 10 prompts y no es un benchmark de inteligencia general. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: ~5,2 GB para el modelo base en MLX 4-bit, más el adaptador LoRA y el contexto KV; el autor lo ejecuta en un Mac mini de 24 GB con ventana de 256k tokens.
- GPU recomendadas: Apple Silicon (Mac mini, MacBook Pro, Mac Studio) por el backend MLX; no se documenta soporte CUDA en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 16-24 GB de memoria unificada; no hay datos de ejecución en RTX 4090 u otras GPU NVIDIA.
- Opciones de despliegue: librería `mlx` (formato del adaptador); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~31 tok/s reportados por el autor en un Mac de 24 GB con el modelo base en 4-bit; el impacto del adaptador LoRA en throughput no está medido.
- Requisito adicional: las llamadas `spawn_subagent` necesitan un runner externo que ejecute los subagentes y realimente los resultados para la respuesta de consolidación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quantum Thinking Qwen3.5-9B LoRA (este) | ~9B + LoRA | 256k | 10/10 en test propio de spawn/no-spawn (10 prompts) | Apache-2.0 | MLX, adaptador LoRA |
| Base: Huihui-Qwen3.5-9B-abliterated-mlx-4bit | ~9B | 256k | 4/10 en el mismo test propio | Apache-2.0 (upstream; la conversión MLX no declara licencia) | MLX 4-bit |
| Qwen/Qwen3.5-9B (stock) | ~9B | no disponible en la información | no disponible | Apache-2.0 | Hugging Face |
| Huihui-Qwen3.5-9B-abliterated | ~9B | no disponible en la información | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a la cadena upstream porque no hay datos de benchmarks estándar ni de otros adaptadores equivalentes en la información proporcionada. La diferencia medible entre este adaptador y su base es la puntuación 10/10 frente a 4/10 en el test propio del autor, que evalúa exclusivamente la política de orquestación.

## Limitaciones y advertencias

- El adaptador emite llamadas `spawn_subagent`, pero no las ejecuta: hace falta un runner que lance los subagentes y devuelva los resultados para la respuesta final.
- El 10/10 corresponde a un conjunto held-out de 10 prompts que mide una sola habilidad; no es un benchmark de inteligencia general y el modelo base sigue siendo de clase 9B.
- Entrenado con escenarios sintéticos: se espera inconsistencia fuera de esa forma de tarea.
- El modelo base es un checkpoint "abliterated" con comportamiento de rechazo reducido; el adaptador hereda esa característica, con menos rechazos que la versión stock de Qwen y sin garantías de seguridad por defecto. Uso recomendado por el autor: investigación y local, bajo responsabilidad del usuario.
- Idiomas: solo inglés según los metadatos; no hay evaluación multilingüe.
- Licencia: el adaptador declara Apache-2.0 y la cadena upstream también, pero la conversión MLX de vanch007 no declara campo de licencia en su model card, lo que introduce una ambigüedad a revisar antes de uso comercial.
- El tamaño del repositorio aparece como 0.0 GB en los metadatos de Hugging Face, lo que sugiere que los pesos del adaptador podrían no estar subidos o no reflejarse en el tamaño reportado; conviene verificarlo antes de descargar.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de evaluación de seguridad.
- Riesgo de alucinación no cuantificado; el autor menciona que el test penaliza "invented results" en el cierre de los subagentes, pero no hay métricas de alucinación general.

## Enlaces

- Hugging Face: https://huggingface.co/haythomp/quantum-thinking-qwen3.5-9b-lora
- Modelo base (MLX 4-bit): https://huggingface.co/vanch007/Huihui-Qwen3.5-9B-abliterated-mlx-4bit
- Checkpoint abliterated upstream: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
- Referencias citadas por el autor (sin enlace en la información disponible): Self-Consistency (2022), Tree of Thoughts (2023), Multiagent Debate (2023).
