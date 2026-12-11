# focustiki/eigentiki-v5-blender

## Resumen

focustiki/eigentiki-v5-blender es un adaptador LoRA (PEFT) entrenado sobre unsloth/gemma-2-9b-it, orientado a tareas de agente de codigo con dos dominios principales: scripting headless de Blender 4.2.3 LTS mediante la API `bpy` y resolucion de repositorios Python estilo SWE. Lo desarrolla el usuario focustiki y se publica bajo licencia Gemma. El modelo base es un transformer decoder-only de 9.000 millones de parametros con 8K tokens de contexto, y el adaptador ocupa 0,9 GB en safetensors.

La relevancia del proyecto esta en su metodologia de entrenamiento: usa AsyncGRPO con dos GPUs (vLLM con PunicaWrapperGPU para rollouts multi-turno en GPU 0 y GRPO con recorte y penalizacion KL en GPU 1), un filtro de seguridad (`safeagents`) que bloquea la edicion de tests y el acceso a red, y filtrado de tareas por dispersion de recompensa. El autor reporta 30/30 en su benchmark interno BlenderBench 30, aunque los resultados en SWE-bench Verified son 0/16 y en HumanEval 107/164, lo que delimita con claridad su alcance real.

Es un artefacto de investigacion mas que un modelo de produccion: pocas descargas (29), sin likes, sin pipeline declarado y sin idiomas documentados. Resulta util para quien quiera reproducir el pipeline AsyncGRPO o evaluar el estado del arte en agentes de codigo especializados en 3D procedural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) con adaptador LoRA |
| Parametros totales | 9B (modelo base); adaptador LoRA de 0,9 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (Gemma 2 9B soporta 8K tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Gemma 2 9B, un transformer decoder-only con atencion por ventanas alternadas y soft-capping logit. Sobre el se entrena un adaptador LoRA con GRPO asincrono de dos etapas. En la GPU 0, vLLM con PunicaWrapperGPU ejecuta 8 rollouts multi-turno de codigo por tarea en espacios de trabajo aislados con carpeta `tests/` de solo lectura. Un filtro `safeagents` inspecciona cada llamada a herramienta antes de ejecutarla: cualquier intento de modificar `tests/` o acceder a internet se bloquea con recompensa 0,0.

En la GPU 1 se calculan actualizaciones GRPO con recorte y mascara de tokens sobre los turnos del asistente (etiquetas think y tool_call), con penalizacion KL exacta (`beta=0.03`) anclada a focustiki/eigentiki-v3, y los pesos LoRA se intercambian en caliente en vLLM. El autor filtra tareas por dispersion de recompensa del grupo (banda de paso 1/8 a 7/8) para garantizar senal de gradiente. El entrenamiento cubre las cinco familias de tareas de Blender 4.2.3 LTS headless y repositorios Python SWE. Referencias metodologicas: DeepSeekMath GRPO (arXiv:2402.03300), SWE Gym (arXiv:2412.21139), SkyRL (arXiv:2504.21798) y BlenderProc2 (arXiv:2306.13649).

## Capacidades

- Generacion de codigo Python para la API `bpy` de Blender 4.2.3 LTS en modo headless: cinco familias de tareas 3D (bmesh, shaders, jerarquia de objetos, exportacion y una quinta familia no detallada).
- Resolucion de tareas de repositorio Python con estructura de tests, con resultados limitados (4/25 en la Strict 25 Repo Suite).
- Tool calling y function calling mediante turnos `<tool_call>` entrenados explicitamente.
- Razonamiento multi-paso con etiquetas think entrenadas en el bucle de agente.
- Ejecucion en bucle de agente con rollouts multi-turno en espacios de trabajo aislados.
- Capacidades multilingues: no documentadas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de scripts de Blender para pipelines de assets: el modelo produce codigo `bpy` para crear mallas con bmesh, asignar shaders, montar jerarquias y exportar escenas, lo que encaja en automatizacion de contenido 3D procedural.
- Automatizacion de tareas de modelado headless en CI: al ejecutarse sin interfaz grafica, se puede integrar en un runner que reciba una especificacion de escena y devuelva el script y los artefactos exportados.
- Agente de codigo con sandbox de seguridad: el filtro `safeagents` bloquea escrituras en `tests/` y llamadas de red, lo que hace el modelo util en entornos donde el agente no debe alterar la validacion ni exfiltrar datos.
- Prototipado de pipelines de RL para agentes: sirve como referencia reproducible de AsyncGRPO con vLLM y PunicaWrapperGPU para equipos que quieran montar su propio bucle de entrenamiento.
- Evaluacion comparativa de agentes 3D: su resultado de 30/30 en BlenderBench 30 permite usarlo como baseline en pruebas internas de generacion de escenas.
- Reproduccion de investigacion: los enlaces a papers y el detalle del pipeline permiten replicar el entrenamiento con el mismo modelo base y el mismo esquema de recompensas.
- Tareas acotadas de reparacion de codigo Python: con 4/25 en la Strict 25 Repo Suite, es adecuado solo para casos simples y siempre con revision humana.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Modelo / checkpoint | Strict 25 Repo Suite | BlenderBench 30 | SWE-bench Verified | HumanEval (164) |
|---|---|---|---|---|
| eigentiki (Stage 1 SFT) | 0/25 (0,0%) | no disponible | no disponible | 107/164 (65,24%) |
| eigentiki-v3 (R1 Strict Baseline) | 2/25 (8,0%) | 8/30 (26,7%) | 1/16 (6,2%) | 112/164 (68,29%) |
| eigentiki-v4-pi (Stage 4 SWE) | 3/25 (12,0%) | no disponible | 2/16 (12,5%) | 106/164 (64,63%) |
| eigentiki-v4-blender (Stage 4 RL) | 3/25 (12,0%) | 13/30 (43,3%) | no disponible | 108/164 (65,85%) |
| Stage 5 Round 1 | 4/25 (16,0%) | 20/30 (66,7%) | no disponible | 107/164 (65,24%) |
| eigentiki-v5-blender | 4/25 (16,0%) | 30/30 (100,0%) | 0/16 (0,0%) | 107/164 (65,24%) |

Lectura critica: la mejora en BlenderBench 30 es notable (de 13/30 a 30/30), pero el rendimiento en SWE-bench Verified cae a 0/16 y HumanEval se mantiene plano en 107/164, sin mejora respecto al SFT inicial. El autor no publica desglose por familia de tareas ni intervalos de confianza.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la model card. Como referencia, Gemma 2 9B en fp16 requiere aproximadamente 18 GB de VRAM; en 4 bits, alrededor de 6-7 GB. El adaptador LoRA anade menos de 1 GB.
- GPU recomendadas: el entrenamiento se realizo en dos GPUs Hopper/Ampere (sin modelo concreto especificado). Para inferencia, A100 40/80 GB, H100 o L40S son adecuadas en fp16.
- GPU de consumo: un adaptador sobre Gemma 2 9B en cuantizacion 4 bits puede caber en RTX 3090, RTX 4090 o RTX 4080 con 16 GB o mas, siempre que se aplique el adaptador sobre el base cuantizado.
- Despliegue: vLLM (usado en el entrenamiento con PunicaWrapperGPU), llama.cpp y Ollama son viables para el base; TGI no esta documentado para este adaptador. La integracion PEFT requiere cargar el base y aplicar el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| focustiki/eigentiki-v5-blender | 9B + LoRA | no disponible (base 8K) | Agente de codigo 3D (bpy) + SWE | gemma | Hugging Face, 29 descargas |
| unsloth/gemma-2-9b-it | 9B | 8K | Modelo base instructivo general | gemma | Hugging Face, ampliamente usado |
| Qwen2.5-Coder-7B-Instruct | 7B | 128K | Codigo generalista | Apache 2.0 | Hugging Face, muy usado |
| DeepSeek-Coder-V2-Lite-Instruct | 16B MoE (2,4B activos) | 128K | Codigo generalista | DeepSeek License | Hugging Face, muy usado |

La comparativa es orientativa: eigentiki-v5-blender esta especializado en `bpy` y no compite en codigo generalista. Qwen2.5-Coder y DeepSeek-Coder-V2 ofrecen contextos mucho mayores y licencias mas permisivas, pero no tienen entrenamiento especifico para Blender headless.

## Limitaciones y advertencias

- Rendimiento muy desigual: 30/30 en su benchmark interno de Blender frente a 0/16 en SWE-bench Verified y 107/164 en HumanEval. No es un agente SWE generalista.
- El benchmark BlenderBench 30 es interno y no verificado de forma independiente; el 100% puede reflejar sobreajuste al conjunto de evaluacion.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Gemma 2.
- Riesgo de alucinacion en llamadas a la API `bpy`: nombres de funciones y parametros pueden ser incorrectos y fallar en ejecucion.
- Idiomas soportados no documentados; el entrenamiento parece centrado en Python e ingles tecnico.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos de Google antes de desplegar en produccion.
- El filtro `safeagents` es parte del pipeline de entrenamiento, no una garantia en inferencia: en produccion hay que reimplementar el sandbox y el bloqueo de red.
- Requiere cargar el modelo base por separado; el repositorio solo contiene el adaptador LoRA.
- Sin pipeline declarado, sin likes y con 29 descargas: madurez y soporte comunitario muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/focustiki/eigentiki-v5-blender
- Modelo base: https://huggingface.co/unsloth/gemma-2-9b-it
- Demo interactiva en ZeroGPU: https://huggingface.co/spaces/focustiki/eigentiki-v5-studio
- Dashboard de entrenamiento en vivo: https://tolani007--eigentiki-v4-live-stream-dashboard.us-east.modal.run
- DeepSeekMath GRPO: https://arxiv.org/abs/2402.03300
- SWE Gym: https://arxiv.org/abs/2412.21139
- SkyRL Agent: https://arxiv.org/abs/2504.21798
- BlenderProc2: https://arxiv.org/abs/2306.13649
