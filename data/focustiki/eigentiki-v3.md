# focustiki/eigentiki-v3

## Resumen

eigentiki-v3 es un ajuste fino del modelo google/gemma-2-9b-it orientado a tareas de agente de codigo y uso de herramientas (tool use). Lo desarrolla el usuario focustiki y se distribuye con licencia Apache 2.0. El modelo se entreno mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) usando TRL, partiendo de una version anterior del mismo autor (focustiki/eigentiki-v2), y optimizando directamente contra recompensas obtenidas de la ejecucion de tests unitarios de pytest en sandboxes de Python aislados.

La propuesta del modelo es resolver tareas de desarrollo de software de forma autonoma: el agente recibe un repositorio y debe generar cambios de codigo que superen los tests. Segun la model card, alcanza un 8/10 en un conjunto de evaluacion de 10 repositorios retenidos (held out) y un 100 % de tasa de validez en el JSON de llamadas a herramientas, lo que indica un formato de tool calling muy estable.

Por herencia de su modelo base, es un transformer decoder-only de 9 mil millones de parametros con una ventana de contexto de 8192 tokens. El repositorio ocupa 0,5 GB, lo que sugiere pesos en cuantizacion o un subconjunto de los pesos completos, y no se documentan idiomas soportados ni resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-2-9b-it) |
| Parametros totales | 9 mil millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (modelo base) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-2-9b-it, un transformer decoder-only con atencion por ventanas alternada y contexto de 8192 tokens. Sobre esa base, el autor aplico un entrenamiento de refuerzo con GRPOTrainer de TRL, en el que la recompensa proviene de la ejecucion real de tests pytest en sandboxes de Python aislados. Es decir, el modelo aprende a producir parches de codigo y llamadas a herramientas cuyo exito se mide objetivamente por si los tests pasan, no por preferencias humanas ni por coincidencia con una respuesta de referencia.

El entrenamiento se realizo en al menos tres etapas (el nombre v3 implica una iteracion sobre eigentiki-v2). La model card referencia los papers de DeepSeek-R1 (arXiv 2501.12948, citado como 2402.03300 en el campo arxiv), DeepSeek-V3 (2412.21139), un trabajo de 2025 (2504.21798) y el paper de Toolformer (2306.13649), lo que sugiere que el diseno de recompensas y el formato de tool use se inspiran en esas lineas. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de SFT previas mas alla de la herencia de v2.

## Capacidades

- Generacion de codigo en Python orientada a resolver tareas de repositorio (parches, edicion de ficheros, creacion de tests).
- Tool calling con formato JSON: la model card reporta un 100 % de tasa de validez en el JSON de herramientas.
- Razonamiento multi-paso para agentes: planificacion, ejecucion de comandos y verificacion contra tests.
- Uso de un bucle de ejecucion de tests (pytest) como senal de verificacion dentro del propio flujo del agente.
- Capacidades generales de texto y conversacion heredadas de gemma-2-9b-it (no evaluadas de forma especifica en la informacion disponible).
- Capacidades multilingues: no disponibles de forma explicita; se heredan las del modelo base, sin documentar.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Reparacion automatica de tests fallidos en CI: el modelo recibe el log de pytest y el diff del repositorio, propone un parche y se valida contra la suite; su entrenamiento con recompensas de pytest lo hace adecuado para este bucle cerrado.
- Agente de refactorizacion en pipelines de GitHub Actions: integrado via el repositorio del autor (distill-coding-agent), puede generar commits candidatos que se verifican antes de abrir un pull request.
- Generacion de tests unitarios: dado un modulo Python, produce casos de prueba que se ejecutan en sandbox y se filtran por cobertura.
- Asistente de desarrollo en IDE con tool calling: su alta tasa de JSON valido permite conectarlo a herramientas de edicion de ficheros y terminal sin capas de reparacion de formato.
- Migracion de dependencias o APIs: tareas de edicion multi-fichero con verificacion posterior mediante la suite de tests del proyecto.
- Evaluacion de agentes de codigo: util como baseline reproducible para comparar estrategias de RL con recompensas de ejecucion.
- Automatizacion de tareas de mantenimiento en repos pequenos y medianos: dado su contexto de 8192 tokens, encaja en repositorios con ficheros de tamano moderado.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Held Out 10 Repo Dev Resolve Score | 8 / 10 |
| Tool JSON Valid Rate | 100,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, SWE-bench) en la informacion disponible. Las dos metricas anteriores son las unicas reportadas por el autor y no son directamente comparables con otros modelos sin conocer el protocolo exacto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18 GB para los 9 mil millones de parametros, mas overhead de KV cache.
- En cuantizacion de 8 bits: en torno a 10-11 GB; en 4 bits: en torno a 6-7 GB (estimaciones para el modelo base, no confirmadas para este checkpoint).
- GPU recomendadas: A100 40 GB o H100 para FP16 con contexto completo; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090/4080 para cuantizacion de 4-8 bits.
- Cabe en GPU de consumo con cuantizacion (RTX 3090, 4080, 4090) siempre que se use 8 o 4 bits.
- Opciones de despliegue: vLLM y TGI para safetensors en servidor; llama.cpp u Ollama si se convierte a GGUF (no se distribuye GGUF oficial); TRL para reentrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| focustiki/eigentiki-v3 | 9B | 8192 | Agente de codigo con RL sobre pytest | Apache 2.0 | Hugging Face |
| google/gemma-2-9b-it | 9B | 8192 | Chat general | Gemma license (uso comercial con condiciones) | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | 32768 | Codigo y tool use | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-V2-Lite-Instruct | 16B (2,4B activos, MoE) | 128K | Codigo | DeepSeek license | Hugging Face |

La comparacion con alternativas de codigo es orientativa: eigentiki-v3 se especializa en el bucle agente-tests, mientras que Qwen2.5-Coder y DeepSeek-Coder priorizan generacion de codigo general y contexto mucho mayor. No hay datos de benchmarks comunes que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Especializado en Python y en el bucle pytest; su rendimiento en otros lenguajes o en tareas sin tests ejecutables no esta documentado.
- Contexto de 8192 tokens: insuficiente para repositorios grandes o tareas que requieran leer muchos ficheros a la vez.
- Riesgo de alucinacion en APIs, imports y firmas de funciones no presentes en el contexto; la verificacion con tests mitiga pero no elimina este riesgo.
- El resultado 8/10 se obtuvo sobre solo 10 repositorios retenidos; la varianza estadistica es alta y no debe extrapolarse a produccion sin evaluacion propia.
- No se documentan sesgos, idiomas ni comportamiento fuera del dominio de codigo.
- Aunque la licencia declarada es Apache 2.0, el modelo base gemma-2-9b-it tiene su propia licencia de Google con condiciones de uso comercial; conviene verificar la compatibilidad antes de un despliegue comercial.
- El repositorio pesa 0,5 GB, muy por debajo de los ~18 GB esperables para 9B en BF16: podria tratarse de pesos cuantizados o de un subconjunto; verificar el contenido antes de usarlo.
- Sin descargas ni likes en el momento de la consulta: no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/focustiki/eigentiki-v3
- Version anterior: https://huggingface.co/focustiki/eigentiki-v2
- Repositorio GitHub: https://github.com/tolani007/distill-coding-agent
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Paper DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Paper DeepSeek-V3: https://arxiv.org/abs/2412.21139
- Paper Toolformer: https://arxiv.org/abs/2306.13649
- Paper referenciado 2504.21798: https://arxiv.org/abs/2504.21798
