# focustiki/eigentiki-v4-blender

## Resumen

Eigentiki-v4-blender es un adaptador LoRA (PEFT) sobre Gemma 2 9B IT, desarrollado por el usuario focustiki, orientado a tareas de agente de codigo y a la generacion programatica de escenas 3D mediante la API `bpy` de Blender 4.2.3 LTS en modo headless. El modelo combina dos dominios poco habituales en un mismo adaptador: reparacion de bugs en repositorios Python y construccion de escenas 3D mediante scripts, lo que lo hace relevante para pipelines de ingenieria de software asistida y para automatizacion de contenido 3D.

El entrenamiento se realizo con AsyncGRPO (una variante asincrona de Group Relative Policy Optimization) sobre rollouts multi-turno ejecutados en `vLLM` con `PunicaWrapperGPU`, con un filtro de seguridad (`safeagents`) que bloquea la edicion de directorios `tests/` y el acceso a internet. El checkpoint final se obtuvo fusionando por SVD (rango 32) el checkpoint de cold start de AsyncGRPO, un warmstart de cinco familias y el modelo previo eigentiki-v3, dando lugar a un "task vector" combinado.

Con 9.000 millones de parametros, contexto nativo de 8.192 tokens (extensible segun la configuracion de Gemma 2) y licencia Gemma, el modelo se posiciona como un experimento de investigacion mas que como un producto listo para produccion: sus resultados en benchmarks son modestos (12% en una suite estricta de 25 repositorios, 40% en BlenderBench de 30 tareas, 65,85% en HumanEval) y el numero de descargas es muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) con adaptador LoRA (PEFT) |
| Parametros totales | 9.000 millones (modelo base Gemma 2 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredado de Gemma 2 9B IT) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de uso de Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `unsloth/gemma-2-9b-it`, un transformer decoder-only de 9.000 millones de parametros con atencion por ventanas alternas y contexto de 8.192 tokens. El adaptador se sirve mediante la libreria PEFT y requiere cargar el modelo base para su uso. El entrenamiento emplea AsyncGRPO: en la GPU 0 se ejecutan ocho rollouts multi-turno por tarea dentro de espacios de trabajo aislados con carpetas `tests/` de solo lectura, servidos por `vLLM` con `PunicaWrapperGPU` y multi-LoRA; en la GPU 1 se calculan actualizaciones GRPO recortadas con mascara de tokens sobre los turnos del asistente (etiquetas think y tool_call) y una penalizacion KL exacta con `beta=0.03` anclada a eigentiki-v3, tras lo cual los pesos LoRA se intercambian en caliente en `vLLM`.

El checkpoint final se construye fusionando por SVD de rango 32 tres componentes: el checkpoint de cold start de AsyncGRPO (que paso de 0/6 a 6/6 en tareas de geometria `bmesh`), el warmstart de cinco familias de AsyncGRPO (que alcanzo 6/6 en restricciones de jerarquia) y eigentiki-v3. El filtrado de tareas se realiza por dispersion de recompensa del grupo (banda de acierto entre 1/8 y 7/8) para garantizar senal de gradiente. Las referencias metodologicas declaradas son DeepSeekMath GRPO (arXiv:2402.03300), SWE Gym (arXiv:2412.21139), SkyRL Agent (arXiv:2504.21798) y BlenderProc2 (arXiv:2306.13649).

## Capacidades

- Generacion de codigo Python y reparacion de bugs en repositorios, con ejecucion de tests en entornos aislados.
- Ingenieria de escenas 3D mediante la API `bpy` de Blender 4.2.3 LTS en modo headless: geometria `bmesh`, jerarquias de objetos y restricciones de escena.
- Razonamiento multi-paso con turnos intercalados de pensamiento (etiquetas think) y llamadas a herramientas (etiquetas tool_call).
- Tool calling / function calling dentro del bucle de agente, con verificacion de seguridad previa a la ejecucion.
- Razonamiento y matematicas basicas heredados del modelo base Gemma 2 9B IT.
- Capacidades multilingues heredadas del modelo base (no verificadas especificamente en el adaptador).

## Casos de uso

- Reparacion automatizada de bugs en repositorios Python: el modelo puede recibir un fallo, inspeccionar el codigo, proponer un parche y validarlo ejecutando la suite de tests en un espacio de trabajo aislado, gracias al entrenamiento con rollouts multi-turno sobre entornos ejecutables.
- Generacion de scripts de Blender para contenido 3D procedural: automatizacion de la creacion de escenas, jerarquias de objetos y geometria `bmesh` en pipelines de render headless, adecuado por su entrenamiento especifico en `bpy` 4.2.3 LTS.
- Agente de CI/CD para triaje de fallos: integrado en un pipeline que detecte tests rotos y genere candidatos de parche, con la ventaja de que el modelo ha sido entrenado para no modificar directorios de tests.
- Asistente de modelado 3D en herramientas internas: generacion de scripts de escena a partir de descripciones en lenguaje natural para artistas tecnicos que trabajen con Blender en modo batch.
- Prototipado de agentes con tool calling: el adaptador sirve como base para experimentar con bucles de agente con verificacion de seguridad (`safeagents`) y recompensas por ejecucion.
- Investigacion en RL para agentes de codigo: util como checkpoint de referencia para comparar variantes de AsyncGRPO, fusion de task vectors por SVD y estrategias de filtrado por dispersion de recompensa.
- Educacion y evaluacion de agentes SWE: permite reproducir experimentos de reparacion de bugs con metricas estrictas sobre suites de repositorios.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card:

| Modelo / checkpoint | Suite estricta 25 repos | BlenderBench 30 | HumanEval (164) |
|---|---|---|---|
| eigentiki (Stage 1 SFT) | 0/25 (0,0%) | no disponible | 107/164 (65,24%) |
| eigentiki-v2 (Stage 2.5 Verified Distill) | 3/25 (no readonly) | no disponible | 111/164 (67,68%) |
| eigentiki-v3 (R1 Strict Baseline) | 2/25 (8,0%) | 8/30 (26,7%) | 112/164 (68,29%) |
| Stage 4 Round 1 (Cold Start AsyncGRPO) | 3/25 (12,0%; 9/10 dev) | 12/30 (40,0%; bmesh 6/6) | 106/164 (64,63%) |
| Stage 4.5 (5 Family 3D Warmstart) | 0/25 (0,0%) | 12/30 (40,0%; hierarchy 6/6) | 104/164 (63,41%) |
| eigentiki-v4-pi (svd_50v3_50r1pi) | 3/25 (12,0%; 9/10 dev) | especialista SWE | 106/164 (64,63%) |
| eigentiki-v4-blender (r1_pure_grpo_blender) | 3/25 (12,0%) | 12/30 (40,0%) | 108/164 (65,85%) |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa unos 1,3 GB en disco, pero requiere cargar el modelo base Gemma 2 9B. En bf16 se estiman unos 18 GB de VRAM; en cuantizacion de 8 bits, unos 10-11 GB; en 4 bits, unos 6-7 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia en bf16. El autor menciona el uso de GPUs Hopper/Ampere para el entrenamiento (dos GPUs en paralelo).
- Cabe en GPU de consumo: si, en modelos con al menos 12-16 GB de VRAM si se cuantiza el modelo base a 4 u 8 bits (por ejemplo RTX 3060 12 GB, RTX 4070 Ti, RTX 4090). En bf16 completo requiere 24 GB o mas.
- Opciones de despliegue: `vLLM` (usado por el autor con `PunicaWrapperGPU` y multi-LoRA), llama.cpp y Ollama (previo merge del adaptador con el modelo base y conversion a GGUF), TGI y transformers + PEFT.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eigentiki-v4-blender | 9B (LoRA sobre Gemma 2 9B) | 8.192 | Agente SWE + Blender `bpy` | Gemma | Hugging Face (28 descargas) |
| eigentiki-v3 | 9B (sobre Gemma 2 9B) | 8.192 | Agente SWE (base del KL) | Gemma | Hugging Face (mismo autor) |
| Gemma 2 9B IT | 9B | 8.192 | Modelo generalista con tool calling | Gemma | Hugging Face / Google |
| Qwen2.5-Coder 7B Instruct | 7B | 32.768 | Codigo y agentes SWE | Apache 2.0 | Hugging Face |

La comparacion con modelos de codigo dedicados como Qwen2.5-Coder 7B resulta desfavorable en contexto (8.192 frente a 32.768 tokens) y en licencia (Gemma frente a Apache 2.0), aunque eigentiki-v4-blender aporta una especializacion en `bpy`/Blender que no ofrecen los modelos generalistas.

## Limitaciones y advertencias

- Rendimiento modesto en la suite estricta de reparacion de bugs: 3/25 (12%) en el conjunto de evaluacion, insuficiente para uso autonomo en produccion sin supervision humana.
- Caida de HumanEval respecto a versiones previas: 65,85% frente al 68,29% de eigentiki-v3, lo que sugiere cierto olvido catastrofico tras la fusion por task vector.
- El checkpoint Stage 4.5 muestra 0/25 en la suite SWE pese a mejorar en jerarquia 3D, lo que evidencia inestabilidad entre iteraciones de entrenamiento.
- Riesgo de alucinacion en la generacion de parches y scripts: el modelo puede proponer APIs de `bpy` inexistentes o parches que no compilan; requiere validacion ejecutando tests o el propio script en Blender.
- Sesgos conocidos: no documentados por el autor; hereda los sesgos del modelo base Gemma 2 9B IT.
- Limitaciones de idioma: la model card no declara idiomas soportados; el entrenamiento se realizo presumiblemente en ingles, por lo que el rendimiento en castellano no esta verificado.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso comercial y requiere aceptar los terminos de Google; no es una licencia permisiva tipo Apache o MIT.
- Dependencia del modelo base: el adaptador no es autonomo; requiere descargar `unsloth/gemma-2-9b-it` y cargarlo con PEFT.
- Naturaleza experimental: 28 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- El filtro de seguridad `safeagents` forma parte del pipeline de entrenamiento, no del adaptador; en despliegue hay que reimplementar las restricciones de acceso a `tests/` e internet si se desean.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/focustiki/eigentiki-v4-blender
- Modelo base: https://huggingface.co/unsloth/gemma-2-9b-it
- DeepSeekMath GRPO: https://arxiv.org/abs/2402.03300
- SWE Gym: https://arxiv.org/abs/2412.21139
- SkyRL Agent: https://arxiv.org/abs/2504.21798
- BlenderProc2: https://arxiv.org/abs/2306.13649
