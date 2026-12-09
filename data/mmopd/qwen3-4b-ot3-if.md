# MMOPD/Qwen3-4B-OT3-if

## Resumen

Qwen3-4B-OT3-if es un modelo de lenguaje de 4.022 millones de parametros (4,02 B) desarrollado por MMOPD como el "teacher" especializado en seguimiento de instrucciones dentro del trabajo *No Pain, More Gain: Iterative Merging for Effective Multi-Teacher On-Policy Distillation* (arXiv:2609.34745). Se inicializa a partir de Qwen3-4B-OT3, es decir, Qwen3-4B-Base tras un SFT sobre OpenThoughts3-1.2M, y se entrena con GRPO sobre un subconjunto de prompts verificables de instruction following.

El modelo resuelve el problema del cumplimiento estricto de instrucciones compuestas: cada prompt exige que se satisfagan todas sus restricciones de forma simultanea, y la recompensa solo se concede si la respuesta final, tras el bloque de razonamiento, cumple todas ellas. Es relevante porque forma parte de una familia de modelos destilados por profesores de dominio, y su rendimiento en IFBench (59,4 de precision loose a nivel de prompt) lo situa como un componente util para pipelines de destilacion on-policy.

Arquitectura transformer densa heredada de Qwen3-4B, con pesos en bfloat16, licencia Apache 2.0 y soporte nativo del modo thinking de la plantilla de chat de Qwen3. Esta pensado para generacion de texto en ingles con cadenas de razonamiento largas (hasta 32.768 tokens de rollout).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (rollouts de entrenamiento de 32.768 tokens; ventana nativa de Qwen3-4B no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer denso de 4,02 B de parametros, al que se aplica primero un SFT sobre OpenThoughts3-1.2M para obtener Qwen3-4B-OT3. Sobre esa inicializacion se ejecuta un entrenamiento con GRPO de 200 pasos, con 64 prompts y 8 muestras por paso, rollouts de 32.768 tokens a temperatura 1,0, learning rate pico de 3e-6 y sin penalizacion KL. La recompensa es binaria: 1 si todas las instrucciones del prompt se cumplen en la respuesta posterior al bloque de razonamiento, 0 en caso contrario.

Los datos de entrenamiento son el subconjunto `if` de MMOPD/domain-rl-data, compuesto por 11.728 prompts verificables de instruction following extraidos del blend `rlvr1` de nvidia/Nemotron-RL-Ultra-Training-Blends. Los pesos se publican en bfloat16, convertidos desde los pesos fp32 del entrenamiento. El formato de razonamiento sigue OpenThoughts3: el turno del asistente comienza con la etiqueta think de apertura seguida de un espacio, el razonamiento, y despues la etiqueta de cierre con dos saltos de linea antes de la respuesta.

## Capacidades

- Generacion de texto en ingles con modo thinking activable mediante la plantilla de chat de Qwen3.
- Razonamiento multi-paso dentro del bloque de razonamiento antes de emitir la respuesta final.
- Seguimiento estricto de instrucciones compuestas y verificables (restricciones de formato, contenido y estilo simultaneas).
- Conversacion multi-turno mediante la plantilla de chat estandar de Qwen3.
- Integracion con transformers y text-generation-inference (tags de la model card).
- No se documenta soporte de tool calling, function calling, vision, audio ni capacidades de agente en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo `language`.

## Casos de uso

- Destilacion on-policy multi-profesor: el modelo actua como teacher de dominio de instruction following dentro del pipeline IMMOPD, generando respuestas de alta calidad sobre prompts verificables para entrenar un modelo alumno.
- Evaluacion de sistemas de instrucciones: sirve como referencia para medir si un modelo cumple restricciones compuestas, ya que su entrenamiento optimiza exactamente esa metrica (IFBench loose accuracy).
- Generacion de datos sinteticos de instruction following: produce respuestas con razonamiento explicito que respetan todas las restricciones del prompt, utiles para aumentar datasets de SFT o RL.
- Prototipado de asistentes conversacionales en ingles que requieren formato controlado (por ejemplo, respuestas con secciones obligatorias o longitudes maximas), gracias a su entrenamiento con recompensa binaria por cumplimiento total.
- Investigacion en RL con recompensas verificables: el modelo y su receta (GRPO, sin KL, recompensa binaria) sirven de base reproducible para experimentos de alignment.
- Filtrado y anotacion de datasets: puede evaluar o reescribir respuestas para que cumplan un conjunto de instrucciones dado, con trazabilidad del razonamiento en el bloque think.
- Despliegue en entornos con recursos limitados: al tener 4,02 B de parametros, cabe en GPUs de consumo para inferencia en cuantizaciones de terceros, aunque el repo solo publica bfloat16.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| IFBench | prompt-level loose accuracy, avg@3 (seeds 42-44, temperatura 1,0, top-p 1,0, cap de 32.768 tokens) | 59,4 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K) ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8 GB solo para pesos (4,02 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda 16 GB o mas para contextos largos.
- El tamano del repo es de 8,1 GB, coherente con pesos bfloat16.
- GPUs recomendadas: A100 40/80 GB o H100 para servir con throughput alto y contextos de 32.768 tokens; RTX 4090 (24 GB) suficiente para inferencia en bfloat16 con contextos moderados.
- Cabe en GPUs de consumo (RTX 3090, 4090, 4080) en bfloat16 si se limita la longitud de contexto; para 8-12 GB seria necesaria cuantizacion de terceros (no publicada en el repo).
- Opciones de despliegue: transformers (dtype="auto", device_map="auto"), text-generation-inference (tag endpoints_compatible), y herramientas compatibles con safetensors como vLLM; no se confirma soporte GGUF/Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Benchmark IFBench |
|---|---|---|---|---|---|
| MMOPD/Qwen3-4B-OT3-if | 4,02 B | no disponible | Apache 2.0 | Instruction following con GRPO | 59,4 (loose, avg@3) |
| Qwen/Qwen3-4B-Base | 4,02 B | no disponible | Apache 2.0 | Base sin alignment | no disponible |
| Qwen3-4B-OT3 | 4,02 B | no disponible | Apache 2.0 | SFT sobre OpenThoughts3-1.2M | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion numerica de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Especializado en instruction following verificable; puede degradarse en tareas generales de conocimiento, matematicas o codigo respecto a su modelo base.
- Riesgo de alucinacion inherente a los modelos de 4 B, especialmente en el bloque de razonamiento cuando el prompt exige hechos verificables.
- La recompensa binaria puede favorecer respuestas que cumplen la forma de las instrucciones sin garantizar correccion factual.
- Solo se han publicado pesos en bfloat16; no hay cuantizaciones oficiales (GGUF, AWQ, GPTQ) en el repo.
- Pensado como componente de investigacion (teacher de destilacion); su uso en produccion directa no esta validado por el autor.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del dataset de entrenamiento (nvidia/Nemotron-RL-Ultra-Training-Blends) antes de redistribuir derivados.
- El modelo requiere gestionar correctamente la etiqueta de apertura think con un espacio inicial y la de cierre con dos saltos de linea; un formato incorrecto degrada la calidad de salida.

## Enlaces

- Hugging Face: https://huggingface.co/MMOPD/Qwen3-4B-OT3-if
- Dataset de entrenamiento: https://huggingface.co/datasets/MMOPD/domain-rl-data
- Paper: https://arxiv.org/abs/2609.34745
- Codigo: https://github.com/shkim0824/immopd
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Blend de datos de RL: https://huggingface.co/datasets/nvidia/Nemotron-RL-Ultra-Training-Blends
