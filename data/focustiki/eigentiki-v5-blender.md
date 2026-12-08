# focustiki/eigentiki-v5-blender

## Resumen

Eigentiki-v5-blender es un adaptador LoRA (PEFT) entrenado por el usuario focustiki sobre el modelo base unsloth/gemma-2-9b-it, orientado a la generacion de codigo para Blender 4.2 LTS en modo headless mediante la API `bpy`. No se trata de un modelo completo, sino de un adaptador de aproximadamente 0,5 GB que debe cargarse junto con los pesos del modelo base Gemma 2 de 9 mil millones de parametros.

El modelo se presenta como la quinta etapa de una curricula de entrenamiento por refuerzo (AsyncGRPO) centrada en agentes de codigo. El autor emplea un esquema de dos GPU: una ejecuta rollouts multi-turno con vLLM y PunicaWrapperGPU, y la otra calcula actualizaciones GRPO con recorte y penalizacion KL anclada a una version anterior del modelo. La especializacion principal es la generacion de scripts de Blender para tareas como nodos de shader, renderizado de camara y restricciones de jerarquia de objetos.

La relevancia del modelo es acotada: se trata de un experimento de investigacion con cero descargas y cero likes en el momento de la consulta, publicado en diciembre de 2026, y cuyos propios benchmarks muestran un rendimiento modesto en tareas de ingenieria de software general (4/25 en la suite estricta de repositorios y 0/16 en SWE-bench Verified). Su interes radica en la metodologia de entrenamiento RL aplicada a un dominio muy concreto (automatizacion 3D con Blender) mas que en su rendimiento absoluto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) con adaptador LoRA (PEFT) |
| Parametros totales | 9 mil millones (modelo base Gemma 2 9B); el adaptador LoRA ocupa 0,5 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 2 soporta 8.192 tokens, dato no confirmado para este adaptador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 2 9B, un transformer decoder-only con atencion por ventanas alternas y soft-capping en los logits. El entrenamiento de este adaptador sigue un esquema de aprendizaje por refuerzo GRPO asincrono (AsyncGRPO) con dos GPU en paralelo: la GPU 0 ejecuta ocho rollouts multi-turno por tarea dentro de espacios de trabajo aislados con carpetas `tests/` de solo lectura, usando vLLM con PunicaWrapperGPU y grafos CUDA multi-LoRA; la GPU 1 calcula las actualizaciones GRPO con recorte y enmascarado de tokens sobre los turnos del asistente, incluyendo las etiquetas think y las llamadas a herramientas, con una penalizacion KL exacta (beta=0,03) anclada al checkpoint focustiki/eigentiki-v3.

El proceso incorpora un filtro de seguridad (safeagents) que inspecciona cada llamada a herramienta antes de ejecutarla: cualquier intento de modificar `tests/` o de acceder a internet se bloquea y recibe recompensa 0,0. Ademas, se filtran las tareas candidatas por dispersion de recompensa grupal (banda de paso entre 1/8 y 7/8) para garantizar que cada actualizacion de gradiente tenga ganadores y perdedores claros. La curricula se organiza por familias de tareas (shader_nodes, camera_render, hierarchy_constraints) con bloques de rollout dedicados para evitar el hambre de cola. El entrenamiento se apoya en las referencias DeepSeekMath GRPO (arXiv:2402.03300), SWE Gym (arXiv:2412.21139), SkyRL Agent (arXiv:2504.21798) y BlenderProc2 (arXiv:2306.13649).

## Capacidades

- Generacion de codigo Python para la API `bpy` de Blender 4.2 LTS en modo headless.
- Creacion y manipulacion de nodos de shader (`shader_nodes`).
- Configuracion de camaras y renderizado (`camera_render`).
- Gestion de jerarquias y restricciones de objetos (`hierarchy_constraints`).
- Soporte de tool calling y function calling en el contexto de agentes de codigo.
- Razonamiento multi-paso con etiquetas think para trazar el proceso de resolucion.
- Ejecucion de tareas de codigo general: 104/164 en HumanEval segun el autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de pipelines de renderizado 3D: el modelo puede generar scripts `bpy` que configuren camaras, iluminacion y parametros de render en instancias headless de Blender 4.2 LTS, lo que permite integrar la generacion de imagenes en flujos de CI/CD sin intervencion manual.
- Generacion procedural de escenas: dado que fue entrenado especificamente en `shader_nodes` y `hierarchy_constraints`, resulta adecuado para producir scripts que construyan materiales y jerarquias de objetos de forma programatica, por ejemplo para catalogos de productos o entornos sinteticos de entrenamiento.
- Asistente de codigo para artistas tecnicos: un TA puede describir en lenguaje natural una operacion sobre la escena y el modelo genera el script correspondiente, reduciendo el tiempo de prototipado en herramientas internas de estudio.
- Agente de automatizacion con sandbox: gracias al filtro safeagents y a la restriccion de acceso a red, puede desplegarse en entornos donde el modelo solo tenga permiso de lectura sobre los tests y escritura en un espacio de trabajo aislado, util para evaluacion controlada de agentes.
- Investigacion en RL para agentes de codigo: el adaptador y su receta AsyncGRPO sirven como punto de partida reproducible para experimentar con curriculas multi-turno y recompensas por familias de tareas en dominios especializados.
- Evaluacion comparativa de adaptadores LoRA: al ser un adaptador pequeno (0,5 GB) sobre Gemma 2 9B, puede cargarse y descargarse rapidamente en pipelines de evaluacion que comparen variantes especializadas frente al modelo base.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Modelo / checkpoint | Strict 25 Repo Suite | BlenderBench 30 | HumanEval (164) | SWE-bench Verified |
|---|---|---|---|---|
| eigentiki (Stage 1 SFT) | 0/25 (0,0%) | no disponible | 107/164 (65,24%) | no disponible |
| eigentiki-v3 (R1 Strict Baseline) | 2/25 (8,0%) | no disponible | 112/164 (68,29%) | 0/16 (0,0%) |
| eigentiki-v4-pi (Stage 4 SWE Specialist) | 3/25 (12,0%) | no disponible | 106/164 (64,63%) | 0/16 (0,0%) |
| eigentiki-v4-blender (Stage 4 Cold-Start RL) | 3/25 (12,0%) | 13/30 (43,3%) | 108/164 (65,85%) | no disponible |
| eigentiki-v5-blender | 4/25 (16,0%) | 20/30 (66,7%) | 104/164 (63,41%) | 0/16 (0,0%) |

El avance mas significativo se observa en BlenderBench 30, donde pasa de 13/30 a 20/30 respecto a la version anterior. En cambio, en HumanEval retrocede ligeramente (de 108 a 104) y en SWE-bench Verified no logra ninguna resolucion. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo de 9 mil millones de parametros en precision completa (fp16) requiere aproximadamente 18 GB solo para los pesos, mas memoria para el contexto y el adaptador LoRA.
- GPU recomendadas: el autor menciona el uso de GPU Hopper/Ampere durante el entrenamiento (dos GPU en paralelo), pero no especifica modelos concretos para inferencia.
- Cabe en GPU de consumo: no confirmado. Con cuantizacion agresiva (4 bits) un modelo de 9B puede caber en GPUs de 24 GB como la RTX 4090, pero no hay datos del autor que lo verifiquen para este adaptador.
- Opciones de despliegue: vLLM (usado por el autor con PunicaWrapperGPU para multi-LoRA), y por compatibilidad con el formato PEFT, cabria esperar soporte en TGI y en frameworks que carguen adaptadores LoRA; llama.cpp y Ollama no estan confirmados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eigentiki-v5-blender | 9B (base) + LoRA | no disponible | Codigo `bpy` para Blender headless | Gemma | Hugging Face, 0 descargas |
| eigentiki-v4-blender | 9B (base) + LoRA | no disponible | Codigo `bpy` para Blender headless | Gemma | Hugging Face |
| Gemma 2 9B IT (base) | 9B | 8.192 tokens (segun documentacion de Google) | Proposito general, instrucciones | Gemma | Ampliamente disponible |
| Modelos de codigo de 7-9B (p. ej. variantes de CodeLlama o Qwen-Coder) | 7-9B | variable | Codigo general | variable | Ampliamente disponible |

La comparativa con modelos de codigo genericos no esta respaldada por benchmarks comunes en la informacion proporcionada; los unicos datos comparables son los de las etapas anteriores de la misma familia, que se recogen en la seccion de benchmarks.

## Limitaciones y advertencias

- Rendimiento muy bajo en tareas de ingenieria de software general: 4/25 en la suite estricta de repositorios y 0/16 en SWE-bench Verified, por lo que no es adecuado como agente SWE generalista.
- El modelo es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base unsloth/gemma-2-9b-it y la libreria PEFT.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribucion; conviene revisarlos antes de un despliegue en produccion.
- Riesgo de alucinacion en la generacion de scripts `bpy`: las APIs de Blender son extensas y cambian entre versiones; el modelo fue entrenado contra Blender 4.2.3 LTS y puede fallar en otras versiones.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el modelo base Gemma 2, es previsible que arrastre los sesgos de este, pero no hay evaluacion especifica.
- Idiomas soportados: no disponibles; la model card esta redactada en ingles y no se documenta cobertura multilingue.
- Longitud de contexto: no confirmada para el adaptador; el modelo base Gemma 2 tiene 8.192 tokens, lo que limita conversaciones multi-turno largas.
- Proyecto con cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion independiente por parte de la comunidad.
- El filtro de seguridad safeagents se aplica durante el entrenamiento, no necesariamente en inferencia; el despliegue en produccion requerira sus propias barreras de sandbox y control de acceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/focustiki/eigentiki-v5-blender
- Modelo base: https://huggingface.co/unsloth/gemma-2-9b-it
- DeepSeekMath GRPO: https://arxiv.org/abs/2402.03300
- SWE Gym Executable Software Engineering Environments: https://arxiv.org/abs/2412.21139
- SkyRL Agent Multi Turn RL for Real World Coding Agents: https://arxiv.org/abs/2504.21798
- BlenderProc2 Procedural 3D Pipeline: https://arxiv.org/abs/2306.13649
