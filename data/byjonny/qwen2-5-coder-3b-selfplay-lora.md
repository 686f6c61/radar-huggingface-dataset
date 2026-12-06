# byjonny/Qwen2.5-Coder-3B-SelfPlay-LoRA

## Resumen

Qwen2.5-Coder-3B-SelfPlay-LoRA es un adaptador LoRA (r=16, alpha=32) desarrollado por el usuario byjonny sobre el modelo base Qwen/Qwen2.5-Coder-3B. Se trata de un artefacto de investigación surgido de un experimento de hackathon, no de un modelo pensado para producción. El adaptador se entrenó mediante un bucle de auto-juego (self-play) de código en el que el propio modelo propone tareas de programación con tests, las resuelve y se actualiza con un objetivo tipo PPO usando recompensas basadas en la ejecución real del código.

La relevancia del experimento radica en su enfoque: no se emplearon benchmarks ni tareas escritas por humanos durante el entrenamiento, sino únicamente tareas autogeneradas y verificadas por ejecución. El autor reporta una mejora notable en HumanEval con formato chat (de 56,7 a 76,8 en pass@1), aunque advierte que parte de esa ganancia podría atribuirse a una mejor adherencia al formato conversacional y no a una mejora general de la capacidad de programación.

El adaptador es un artefacto pequeño (0,1 GB de repositorio) que requiere cargar el modelo base Qwen2.5-Coder-3B de forma conjunta. Su licencia efectiva es la Qwen Research License del modelo base, con las restricciones que ello implica para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-3B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la información) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantización aplicable al modelo base) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Rango LoRA | r=16, alpha=32 |
| Modelo base | Qwen/Qwen2.5-Coder-3B |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-3B, un transformer decoder-only de 3 mil millones de parámetros. El entrenamiento consistió en 20 pasos de auto-juego de código: un bucle proponente/solucionador en el que el modelo genera 8 propuestas de tareas por paso, produce 4 muestras de solución por tarea y recibe recompensas basadas en la ejecución del código con un tiempo límite de 4 segundos. La actualización sigue un objetivo de estilo PPO con coeficiente KL de 0,005 y recorte de 0,2/0,28.

Los hiperparámetros incluyen una tasa de aprendizaje de 5e-5, un máximo de 512 tokens nuevos por generación y temperatura de 0,9. El checkpoint publicado corresponde al paso final de una única ejecución con semilla 7. No se emplearon tareas escritas por humanos ni datos de benchmarks durante el entrenamiento; todas las tareas fueron autogeneradas y verificadas por ejecución. Los hiperparámetros completos están en el archivo `training_config.json` del repositorio.

## Capacidades

- Generación de código: el adaptador está especializado en la resolución de tareas de programación verificables mediante tests.
- Auto-generación de tareas: durante el entrenamiento el modelo demostró capacidad para proponer problemas de programación con sus propios tests.
- Generación de texto conversacional: heredada del modelo base, con pipeline de text-generation.
- Razonamiento multi-paso sobre problemas de código: implícito en el bucle de propuesta y solución.
- Seguimiento del formato chat: el autor observa que el adaptador parece mejorar la adherencia al formato conversacional del modelo base (que no es instruct).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Vision, audio, thinking mode: no disponibles.

## Casos de uso

- Investigación sobre auto-juego y RL para código: el adaptador sirve como referencia reproducible de un bucle de self-play con recompensa por ejecución, útil para estudiar la viabilidad de entrenar sin datos humanos en tareas de programación.
- Reproducción de experimentos de PPO sobre modelos pequeños: con hiperparámetros documentados en `training_config.json`, permite replicar o extender el entrenamiento en entornos con recursos limitados.
- Generación de tests unitarios: el modelo fue entrenado para escribir tareas con tests, por lo que puede emplearse en la generación de casos de prueba a partir de enunciados o fragmentos de código.
- Asistencia en entornos educativos de programación: dado su tamaño (3B) y su formato chat, puede desplegarse en hardware modesto para generar soluciones explicadas de ejercicios, siempre con verificación humana.
- Estudio de la brecha entre prompting chat y completion: el adaptador es un caso concreto para analizar cómo el formato de prompt afecta a las métricas de pass@1 en modelos de código.
- Prototipado de pipelines de evaluación con ejecución de código: útil para montar entornos de sandbox con timeout de 4 segundos y recompensas basadas en tests, replicando la metodología del autor.
- Base para experimentos de destilación o fine-tuning posterior: al ser un adaptador LoRA ligero, puede combinarse o sustituirse en flujos de investigación sobre Qwen2.5-Coder-3B.

## Benchmarks y rendimiento

| Benchmark | 3B base | + este adaptador |
|---|---|---|
| HumanEval (pass@1, chat prompt) | 56,7 | 76,8 |
| HumanEval (pass@1, raw completion) | 45,7 | 49,4 |
| MBPP (pass@1) | 71,6 | 73,9 |
| BugSourceBench (media) | 22,8 | 29,4 |

El autor advierte que todos los números provienen de una única ejecución (semilla 7) y una única evaluación; las diferencias de pocos puntos (como en MBPP) están dentro del ruido entre ejecuciones. La gran ganancia en HumanEval con formato chat (56,7 → 76,8) contrasta con la modesta mejora en formato completion (45,7 → 49,4), lo que sugiere que buena parte del salto refleja un mejor uso del formato conversacional más que una mejora general de la capacidad de programación. HumanEval consta de 164 problemas y no se realizó auditoría de contaminación.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en safetensors ocupa aproximadamente 0,1 GB; el modelo base Qwen2.5-Coder-3B requiere en torno a 6-7 GB en fp16 y aproximadamente 2-2,5 GB en cuantización de 4 bits (estimación orientativa, no confirmada en la información).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM en fp16; RTX 3060/4060 Ti, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en fp16 en tarjetas con 8 GB o más; en cuantización 4 bits cabe en GPUs de 4-6 GB.
- Opciones de despliegue: transformers + peft (método indicado por el autor); vLLM, llama.cpp, Ollama o TGI requerirían fusionar el adaptador con el modelo base y, en su caso, convertir a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-3B-SelfPlay-LoRA | 3B + LoRA r=16 | no disponible | 76,8 (chat) / 49,4 (completion) | qwen-research | Hugging Face |
| Qwen2.5-Coder-3B (base) | 3B | no disponible | 56,7 (chat) / 45,7 (completion) | qwen-research | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3B | no disponible | no disponible en la información | qwen-research | Hugging Face |

La comparación con otras alternativas de la misma categoría (por ejemplo, modelos de código de 3B de otras familias) no está disponible en la información proporcionada. El modelo comparable directo es el propio Qwen2.5-Coder-3B base, del que este adaptador es una variante.

## Limitaciones y advertencias

- Una sola semilla y una sola ejecución: todos los resultados provienen de la semilla 7 y de una única evaluación; las diferencias de pocos puntos son ruido.
- El gran salto en HumanEval solo aparece con prompting en formato chat; con completion en crudo la mejora es pequeña (45,7 → 49,4), por lo que parte de la ganancia podría deberse a mejor adherencia al formato y no a mejor capacidad de código.
- El modelo base no es instruct; el comportamiento depende fuertemente del modo de prompting.
- Checkpoint final de solo 20 pasos de entrenamiento: no hay garantía de convergencia ni de estabilidad más allá de esta ejecución.
- Sin auditoría de contaminación: no se comprobó si las tareas autogeneradas se parecen a problemas de los benchmarks evaluados.
- Benchmarks pequeños: HumanEval tiene 164 problemas, lo que limita la significación estadística.
- Es un artefacto de investigación de un hackathon, no un modelo de producción; el propio autor lo desaconseja para uso productivo.
- Licencia qwen-research: restricciones para uso comercial derivadas del modelo base; conviene revisar el enlace de licencia antes de cualquier despliegue.
- Riesgo de alucinación y sesgos: no documentados específicamente en la información; aplican los del modelo base.
- Idiomas soportados y longitud de contexto: no especificados en la información proporcionada.
- El adaptador no incluye los pesos del modelo base; es necesario descargar Qwen/Qwen2.5-Coder-3B por separado.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/byjonny/Qwen2.5-Coder-3B-SelfPlay-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Licencia del modelo base (Qwen Research License): https://huggingface.co/Qwen/Qwen2.5-Coder-3B/blob/main/LICENSE
