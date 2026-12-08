# focustiki/eigentiki-v4-blender

## Resumen

focustiki/eigentiki-v4-blender es un adaptador LoRA (PEFT) entrenado sobre el modelo base unsloth/gemma-2-9b-it, orientado a tareas de agente de codigo y a la manipulacion programatica de escenas 3D en Blender 4.2 LTS mediante la API `bpy`. Lo desarrolla el usuario independiente focustiki y constituye la cuarta etapa (Stage 4) de una serie de checkpoints que combinan reparacion de bugs en repositorios Python con ingenieria de escenas 3D sin interfaz grafica.

El modelo resuelve el problema de dotar a un LLM de 9 mil millones de parametros de capacidad para ejecutar ciclos de agente multi-turno con llamadas a herramientas (tool calling), verificadas en entornos aislados, tanto en el dominio de ingenieria de software (SWE) como en el de generacion procedural 3D. Su relevancia radica en el metodo de entrenamiento: AsyncGRPO multi-turno con verificadores ejecutables y un filtro de seguridad (safeagents) que bloquea acciones peligrosas como la edicion de tests o el acceso a internet.

El adaptador se distribuye como pesos PEFT safetensors de aproximadamente 0,5 GB, requiere el modelo base Gemma 2 9B para su uso y hereda la licencia Gemma. No se dispone de informacion sobre el contexto nativo ni sobre los idiomas soportados en la model card; se asume el contexto de Gemma 2 9B (8192 tokens), aunque este dato no aparece confirmado en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) con adaptador LoRA (PEFT) |
| Parametros totales | 9B en el modelo base; adaptador LoRA de ~0,5 GB en safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (Gemma 2 9B base: 8192 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 2 9B, un transformer decoder-only con atencion por ventanas alternada y soft-capping de logits. El entrenamiento utiliza AsyncGRPO multi-turno: en la GPU 0 se ejecuta vLLM con PunicaWrapperGPU y multi-LoRA sobre CUDA graphs para generar 8 rollouts de codigo por tarea en espacios de trabajo aislados con carpetas `tests/` de solo lectura; en la GPU 1 se calculan actualizaciones GRPO recortadas con mascara de tokens sobre los turnos del asistente (etiquetas think y tool_call) y una penalizacion KL exacta (beta=0.03) anclada al checkpoint focustiki/eigentiki-v3, tras lo cual los pesos LoRA se intercambian en caliente en vLLM.

Cada rollout de Blender se ejecuta en modo headless (`blender --background -noaudio -t 2`) y se valida con verificadores que comprueban dimensiones de vertices via `bmesh`, restricciones `TRACK_TO` de rigging, grafos de nodos de shader PBR procedurales, renders de 256x256 con Cycles y exportaciones de malla `.obj` con ida y vuelta. Un filtro de seguridad (safeagents) inspecciona cada llamada a herramienta antes de ejecutarse; cualquier intento de editar `tests/` o de acceder a internet se bloquea y recibe recompensa 0.0. Solo se seleccionan tareas con dispersion de recompensa en la banda 1/8 a 7/8 para garantizar senal de gradiente.

## Capacidades

- Generacion de codigo Python y reparacion de bugs en repositorios reales dentro de entornos ejecutables.
- Razonamiento multi-turno con ciclos de agente y llamadas a herramientas (tool calling) verificadas.
- Ingenieria de escenas 3D en Blender 4.2 LTS mediante `bpy`: creacion de geometria, modificadores, rigging con restricciones `TRACK_TO`, shaders PBR procedurales y exportacion `.obj`.
- Ejecucion de renders con Cycles en modo headless y validacion automatica de resultados.
- Capacidad de razonamiento explicito mediante etiquetas think en los turnos del asistente.
- Capacidades multilingues: no disponible (no declaradas en la model card).
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Reparacion automatizada de bugs en repositorios Python: el modelo puede recibir un fallo de test en un workspace aislado, inspeccionar el codigo, proponer un parche y validarlo contra la suite de tests de solo lectura, gracias al entrenamiento GRPO con verificadores ejecutables.
- Generacion procedural de escenas 3D en pipelines de asset creation: el modelo escribe scripts `bpy` que construyen geometria, aplican materiales PBR y exportan mallas `.obj`, lo que permite automatizar la produccion de assets en estudios pequenos.
- Automatizacion de rigging y animacion basica: puede generar restricciones `TRACK_TO` y configurar jerarquias de huesos validadas por verificadores de escena.
- Renderizado por lotes en servidores sin GPU de escritorio: al operar en modo headless con Cycles a 256x256, encaja en pipelines CI que generan previews de escenas de forma desatendida.
- Agente de codigo con sandbox de seguridad: el filtro safeagents bloquea ediciones de tests y accesos a red, lo que lo hace adecuado para entornos de evaluacion controlados o plataformas de benchmarking interno.
- Asistente para scripting de Blender en docencia o formacion: puede explicar y generar scripts `bpy` paso a paso para usuarios que aprenden la API.
- Evaluacion de agentes SWE en investigacion: sirve como checkpoint de referencia en estudios sobre RL multi-turno con recompensas verificables.

## Benchmarks y rendimiento

| Modelo / checkpoint | Strict 25 Repo Suite | BlenderBench 30 | HumanEval (164) |
|---|---|---|---|
| focustiki/eigentiki (Stage 1 SFT) | 0 / 25 (0,0 %) | N/A | 107 / 164 (65,24 %) |
| focustiki/eigentiki-v3 (R1 Strict Baseline) | 2 / 25 (8,0 %) | 8 / 30 (26,7 %) | 112 / 164 (68,29 %) |
| focustiki/eigentiki-v4-pi (Stage 4 SWE GRPO) | 2 / 25 (8,0 %) | SWE Track | 107 / 164 (65,24 %) |
| focustiki/eigentiki-v4-blender (Stage 4 SWE + 3D) | 2 / 25 (8,0 %) | 13 / 30 (43,3 %) | 108 / 164 (65,85 %) |

Los datos proceden de la model card del autor. El checkpoint v4-blender mejora sustancialmente en BlenderBench (43,3 % frente al 26,7 % del baseline v3) a costa de una ligera caida en HumanEval respecto a v3 (65,85 % frente a 68,29 %). No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa ~0,5 GB adicionales sobre el modelo base Gemma 2 9B. En FP16 el modelo completo requiere aproximadamente 18 GB de VRAM; en cuantizacion de 8 bits, unos 10 GB; en 4 bits, unos 6-7 GB (estimaciones estandar para un modelo de 9B, no confirmadas en la model card).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con vLLM y multi-LoRA; RTX 4090 (24 GB) para inferencia en FP16 o 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y, con cuantizacion 4 bits, en GPUs de 8-12 GB como RTX 4070 o RTX 3060.
- Opciones de despliegue: vLLM (usado en el entrenamiento con PunicaWrapperGPU y multi-LoRA), TGI, llama.cpp u Ollama tras convertir el adaptador a GGUF, y transformers con PEFT.
- Latencia y throughput: no disponibles. El entrenamiento uso 8 rollouts por tarea en vLLM sobre GPU 0 y verificadores Blender headless con 2 hilos, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| focustiki/eigentiki-v4-blender | 9B (LoRA sobre Gemma 2) | no disponible | Agente de codigo + Blender `bpy` | gemma | Hugging Face (0 descargas) |
| focustiki/eigentiki-v3 | 9B (LoRA sobre Gemma 2) | no disponible | Agente de codigo SWE | gemma | Hugging Face |
| unsloth/gemma-2-9b-it | 9B | 8192 tokens | Modelo base instructivo general | gemma | Hugging Face |
| Modelos de agente SWE de referencia (p. ej. variantes abiertas de 7-14B) | 7-14B | variable | Reparacion de repositorios | variable | Hugging Face |

La comparativa con alternativas de la misma categoria (agentes SWE abiertos o modelos especializados en Blender) no esta disponible con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere descargar unsloth/gemma-2-9b-it y cargar el adaptador con PEFT; no funciona de forma aislada.
- Rendimiento modesto en la suite estricta de repositorios: 2 de 25 tareas resueltas (8 %), lo que limita su uso en produccion SWE sin supervision humana.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de Google antes de desplegarlo.
- El filtro safeagents bloquea el acceso a internet y la edicion de tests durante el entrenamiento; el modelo puede no generalizar bien a entornos con acceso a red o escritura libre.
- Riesgo de alucinacion en la generacion de scripts `bpy` y parches de codigo; se recomienda validacion con verificadores ejecutables antes de aplicar cambios.
- Idiomas soportados no declarados; el entrenamiento se centro en Python y en la API de Blender en ingles, por lo que el rendimiento en castellano es incierto.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026: no hay evidencia de uso comunitario ni de validacion independiente.
- No se publican datos de sesgos, contexto maximo efectivo ni cuantizaciones probadas; cualquier despliegue en produccion debe validarse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/focustiki/eigentiki-v4-blender
- Modelo base: https://huggingface.co/unsloth/gemma-2-9b-it
- Checkpoint previo (ancla KL): https://huggingface.co/focustiki/eigentiki-v3
- DeepSeekMath GRPO: https://arxiv.org/abs/2402.03300
- SWE Gym: https://arxiv.org/abs/2412.21139
- SkyRL Agent: https://arxiv.org/abs/2504.21798
- BlenderProc2: https://arxiv.org/abs/2306.13649
