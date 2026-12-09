# codestrate/Qwen3.5-4B-Quick-Thinking

## Resumen

Qwen3.5-4B-Quick-Thinking es un ajuste fino del modelo base unsloth/Qwen3.5-4B, desarrollado por el usuario codestrate, orientado a reducir el coste computacional del razonamiento en cadena. El modelo parte de una arquitectura Qwen3_5ForConditionalGeneration con 4.539 millones de parametros y una ventana de contexto de 4.096 tokens, e incorpora la capacidad de "pensar" mediante etiquetas think heredada del preentrenamiento del modelo base.

La propuesta central del autor es que el modelo alcanza respuestas correctas consumiendo aproximadamente una cuarta parte de los tokens de razonamiento del modelo base, lo que se traduce en mejoras notables en tareas con presupuesto de tokens limitado. El entrenamiento combina una fase de SFT como calentamiento con una fase principal de GRPO con tres recompensas: formato correcto, similitud con el estilo de razonamiento de Claude y correccion de la respuesta final.

Es relevante ahora porque demuestra empiricamente que gran parte de la brecha aparente entre modelos pequenos y grandes en benchmarks con thinking se debe a que los modelos pequenos no terminan de razonar dentro del presupuesto asignado, no a una falta de capacidad real. El modelo esta publicado bajo licencia Apache 2.0 y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con torre de vision, sin modificar) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor menciona fp16 para GPUs sin bf16) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado) + adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo mantiene intacta la arquitectura del base Qwen3.5-4B, un transformer multimodal con torre de vision que el autor declara no haber tocado. Sobre esa base se aplico un LoRA con r=32 y alpha=64, cuyos pesos se fusionaron en el modelo final en bf16. La innovacion no reside en la arquitectura sino en el pipeline de entrenamiento: primero un SFT con ejemplos completos (sin truncar, todos terminando en `<|im_end|>`, con mascara de perdida solo sobre la respuesta y verificada con tests unitarios), y despues una fase de GRPO con tres funciones de recompensa (formato `reasoning` seguido de respuesta, similitud estilistica con el razonamiento de Claude y correccion de la respuesta).

El dataset de entrenamiento es `angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k`, una destilacion de razonamientos de Claude Opus. El entrenamiento se ejecuto con Unsloth y TRL (SFTTrainer y GRPOTrainer) sobre una unica T4 de Kaggle durante aproximadamente 10,6 horas. La innovacion tecnica destacable es el uso de GRPO para ensenar al modelo a razonar de forma mas concisa sin perder precision, apoyandose en que el modelo base ya tiene las etiquetas think integradas en su plantilla de chat desde el preentrenamiento.

## Capacidades

- Generacion de texto y razonamiento en cadena con modo thinking activable mediante `enable_thinking=True`.
- Razonamiento matematico (GSM8K) y resolucion de problemas aritmeticos de varios pasos.
- Generacion de codigo (HumanEval) con capacidad de razonamiento previo.
- Seguimiento de instrucciones (IFEval) con formato estricto.
- Razonamiento de sentido comun y cientifico (ARC-Challenge).
- Razonamiento multi-paso tipo cadena de pensamiento (BBH CoT).
- Capacidad multimodal de entrada image-text-to-text heredada del base, aunque el autor no la entrena ni la valida.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no documentadas explicitamente.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Razonamiento matematico en produccion con presupuesto de tokens ajustado: el modelo resuelve problemas de GSM8K con una mediana de 246 tokens de pensamiento frente a 1.006 del base, lo que reduce coste por consulta en entornos con limites de latencia.
- Generacion de codigo asistida en pipelines de CI/CD: con un pass@1 de 85,4 en HumanEval y un consumo de razonamiento contenido (419 tokens medianos), es viable integrarlo en herramientas de revision o autocompletado donde el tiempo de respuesta importa.
- Clasificacion y respuesta a preguntas con formato estricto: su 64,3 en IFEval prompt-level strict lo hace adecuado para tareas que requieren cumplir instrucciones de formato sin desviarse.
- Razonamiento cientifico educativo: con 95,2 en ARC-Challenge puede emplearse en tutores automaticos que explican el razonamiento paso a paso de forma concisa.
- Evaluacion comparativa de eficiencia de razonamiento: sirve como referencia para estudiar como el GRPO puede comprimir cadenas de pensamiento sin degradar la precision.
- Prototipado en hardware modesto: al caber en una T4 en fp16 y entrenarse en 10,6 horas, es util para experimentacion academica o personal con recursos limitados.
- Destilacion de estilo de razonamiento: el modelo imita el estilo de Claude Opus en sus cadenas de pensamiento, lo que puede aprovecharse para generar datos sinteticos de razonamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor con lm-evaluation-harness 0.4.13, thinking activado, decodificacion greedy y maximo de 3.072 tokens nuevos. Una respuesta sin `` dentro del presupuesto cuenta como incorrecta.

| Tarea | n | Base Qwen3.5-4B | Este modelo |
|---|---|---|---|
| GSM8K (zero-shot) | 250 | 73,6 | 95,2 |
| HumanEval pass@1 | 164 | 67,1 | 85,4 |
| ARC-Challenge (generativo, con thinking) | 250 | 90,0 | 95,2 |
| ARC-Challenge (loglikelihood, sin thinking) | 1172 | 49,7 | 52,1 |
| IFEval (prompt-level strict) | 300 | 22,3 | 64,3 |
| BBH CoT zero-shot | 324 | 63,0 | 80,3 |

El autor advierte que la mayor parte de la mejora proviene de que el modelo termina de razonar dentro del presupuesto, no de una mayor capacidad. Al comparar solo las preguntas que ambos modelos completaron, la brecha desaparece o se invierte:

| Tarea | n | Base | Este modelo |
|---|---|---|---|
| GSM8K | 190 | 96,8 | 96,8 |
| ARC | 228 | 98,7 | 98,2 |
| HumanEval | 116 | 93,1 | 91,4 |
| BBH | 216 | 94,4 | 91,7 |
| IFEval | 71 | 94,4 | 80,3 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9 GB para los pesos (4.539 millones de parametros a 2 bytes), mas overhead de activaciones y cache KV.
- En fp16 (recomendado por el autor para GPUs sin bf16, como la T4): mismo requisito de memoria, aproximadamente 9 GB.
- GPU recomendadas: T4 (validada por el autor), RTX 3090, RTX 4090, A100, H100. Cabe en GPUs consumer con 12 GB o mas en fp16.
- Despliegue: transformers con `AutoModelForImageTextToText`; el autor no menciona vLLM, llama.cpp, Ollama ni TGI, por lo que su soporte no esta confirmado en la informacion disponible.
- Latencia y throughput: no disponibles. El autor reporta una mediana de 246 a 419 tokens de pensamiento segun la tarea, lo que da una idea del coste de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | HumanEval | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-4B-Quick-Thinking | 4.539 M | 4.096 | 95,2 | 85,4 | Apache 2.0 |
| Qwen3.5-4B (base) | 4.539 M | no disponible | 73,6 | 67,1 | Apache 2.0 |
| Llama3.2-3B-Claude-Reasoning-Distill (mismo autor) | ~3.000 M | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada. El modelo comparable mas directo es su base, del que se diferencia por la compresion del razonamiento y no por capacidad bruta.

## Limitaciones y advertencias

- El autor reconoce explicitamente que el modelo no es mas capaz que el base: cuando ambos terminan de razonar, la precision es similar y el base es mejor en IFEval (94,4 frente a 80,3).
- La comparacion de preguntas completadas favorece ligeramente al base porque este solo termino las mas faciles; una comparacion justa requeriria un presupuesto de 8k tokens para el base.
- Solo soporta ingles, lo que limita su uso en entornos multilingues.
- Ventana de contexto de 4.096 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados por el autor.
- La capacidad multimodal no ha sido entrenada ni validada; el autor declara no haber tocado la torre de vision.
- El ejemplo de codigo de la model card referencia un ID de modelo distinto (`codestrate/Qwen3.5-4B-Opus-Distill-QuickThink`) al del repositorio, lo que puede causar errores de carga.
- El modelo tiene solo 36 descargas y 0 likes, por lo que no cuenta con validacion de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el dataset de destilacion de razonamientos de Claude Opus puede plantear dudas sobre los terminos de uso de las salidas del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/codestrate/Qwen3.5-4B-Quick-Thinking
- Modelo base (unsloth): https://huggingface.co/unsloth/Qwen3.5-4B
- Modelo base (Qwen original): https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
- Run previo Llama 3.2 1B: https://huggingface.co/codestrate/Llama3.2-1B-Claude-Opus-Reasoning-Distill
- Run previo Llama 3.2 3B: https://huggingface.co/codestrate/Llama3.2-3B-Claude-Reasoning-Distill
