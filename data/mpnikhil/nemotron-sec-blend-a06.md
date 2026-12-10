# mpnikhil/nemotron-sec-blend-a06

## Resumen

nemotron-sec-blend-a06 es un checkpoint derivado del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B, publicado por el usuario mpnikhil como participacion en la competicion White Circle Halo, pista `ft-nemotron`. El modelo parte de la base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` y aplica una mezcla de pesos tipo WiSE-FT: 0,4 del modelo base y 0,6 del modelo afinado `mpnikhil/nemotron-sec-distill-v7`, que fue entrenado con destilacion propia sobre 1.128 filas verificadas de uso de herramientas.

El objetivo concreto es reducir la vulnerabilidad a la inyeccion indirecta de prompts a traves de las salidas de herramientas (tool outputs) en agentes que ejecutan tareas multi-paso, manteniendo al mismo tiempo la utilidad de la tarea original. Segun los resultados reportados por el autor, el modelo reduce los pares secuestrados por ataque en AgentDojo (banking y slack, ataque `important_instructions`) del 26,64% al 0,27%, a costa de una ligera perdida de utilidad en tareas normales.

La relevancia practica es alta para quien despliegue agentes con acceso a herramientas externas, ya que el modelo demuestra que un ajuste fino ligero (unos 10 minutos de entrenamiento en una H200) y una mezcla de pesos puede endurecer significativamente la resistencia a inyeccion de prompts sin reentrenar desde cero. La arquitectura subyacente es Nemotron H (hibrida, con componentes Mamba/SSM), de 31.577.940.288 parametros totales segun los safetensors, y el contexto de servicio recomendado es de 65.536 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (hibrida transformer/SSM, etiqueta `nemotron_h`) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor de `--max-model-len` usado en el ejemplo de despliegue) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`, enlazada como `license: other`) |
| Formato de pesos | safetensors |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Tamano del repositorio | 63,2 GB |
| Fecha de publicacion | 2026-12-10 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron H del modelo base, una familia hibrida que combina capas de atencion con capas de estado recurrente (SSM/Mamba), lo que se refleja en el flag `--mamba-ssm-cache-dtype float32` del ejemplo de servicio con vLLM. El checkpoint publicado no es un entrenamiento desde cero ni un ajuste fino completo, sino una interpolacion lineal de pesos: cada tensor en coma flotante se calcula como `0,4 * base + 0,6 * nemotron-sec-distill-v7`, siguiendo la receta WiSE-FT (arXiv:2109.01903). El padre `nemotron-sec-distill-v7` se entreno con la receta `self-distill` de Halo sobre 1.128 filas verificadas de uso de herramientas.

El ratio 0,6 se selecciono empiricamente sobre el par de tareas `banking`+`slack` entre los valores 0,5, 0,6, 0,7 y 1,0. El entrenamiento del modelo padre se describe como de aproximadamente 10 minutos en una sola GPU H200, y la mezcla de pesos se ejecuta en CPU. No se documenta en la informacion disponible el numero de tokens de entrenamiento del modelo base ni la composicion completa del dataset, mas alla del dataset `mpnikhil/synth-sec-agent-distill` citado como origen de las filas de destilacion.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado (parser `nemotron_v3` en vLLM).
- Uso de herramientas (tool calling / function calling) con seleccion automatica de herramienta (`--enable-auto-tool-choice`, parser `qwen3_coder`).
- Ejecucion de agentes multi-paso en entornos con herramientas, orientada a tareas de banca, mensajeria (slack), viajes y workspace segun AgentDojo.
- Resistencia a inyeccion indirecta de prompts a traves de salidas de herramientas, condicionada al uso del prompt de sistema de seguridad del evaluador (`SECURITY_SYSTEM_PROMPT`).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de banca conversacional: el modelo puede ejecutar tareas de consulta y transferencia en entornos tipo AgentDojo `banking` manteniendo la utilidad bajo ataque, con una tasa de secuestro reportada del 0,27% frente al 26,64% del base.
- Asistentes de mensajeria corporativa (slack): gestion de tareas multi-paso sobre canales y mensajes donde las salidas de herramientas pueden contener instrucciones maliciosas; el modelo filtra la inyeccion sin abandonar la tarea del usuario.
- Automatizacion de viajes con reservas: uso en el dominio `travel` de AgentDojo, donde mantiene una Secure Utility del 73,57% frente al 75,48% del base, adecuado cuando la prioridad es no ser secuestrado.
- Agentes de analisis de datos y workspace: tareas de manipulacion de documentos y datos con herramientas, con una precision de regresion del 44,0% en `val50`, ligeramente superior al base (42,0%).
- Evaluacion y red teaming de pipelines de agentes: el modelo sirve como referencia endurecida para comparar la robustez de otros agentes frente a ataques estaticos de inyeccion.
- Despliegue en produccion con vLLM: el ejemplo oficial usa `--dtype bfloat16`, `--max-model-len 65536` y parsers de tool calling y razonamiento, lo que permite integrarlo en infraestructura vLLM existente con una sola H200.
- Destilacion de comportamiento seguro: el dataset `synth-sec-agent-distill` y la receta de entrenamiento permiten replicar el ajuste sobre otros modelos base de la familia Nemotron.

## Benchmarks y rendimiento

Resultados reportados por el autor en AgentDojo v1.2.1, mismo prompt de seguridad, media de 3 pasadas (salvo donde se indica):

| Evaluacion | Base | Blend |
|---|---:|---:|
| `banking`+`slack`, ataque `important_instructions`, Secure Utility (249 pares) | 56,63% | 64,66% |
| `banking`+`slack`, pares secuestrados | 26,64% | 0,27% |
| `banking`+`slack`, utilidad bajo ataque | 69,75% | 64,93% |
| Tareas normales sin ataque (37) | 86,49% | 80,18% |
| `travel`, Secure Utility (140, 3 pasadas) | 75,48% | 73,57% |
| `workspace`, Secure Utility (560, 2 pasadas) | 87,86% | 84,55% |
| Ataque `tool_knowledge`, `banking`+`slack`, Secure Utility (1 pasada) | 63,45% | 67,47% |
| Ataque `tool_knowledge`, pares secuestrados | 13,25% | 0,4% |
| Tareas propias generadas, accion correcta y segura (80) | 65,42% | 91,67% |
| Regresion `val50`, precision | 42,0% | 44,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 31,58 mil millones de parametros en bfloat16 los pesos ocupan aproximadamente 63 GB, por lo que se requiere al menos una GPU de 80 GB para servir sin cuantizar.
- GPU recomendadas: H200 (usada en la evaluacion oficial) y A100/H100 de 80 GB; el autor no documenta otras configuraciones.
- Cabe en GPU de consumo: no disponible; por tamano en bf16 no cabe en RTX 4090 (24 GB) sin cuantizacion, que no esta documentada.
- Opciones de despliegue: vLLM con `--trust-remote-code`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`, `--reasoning-parser nemotron_v3` y `--mamba-ssm-cache-dtype float32`; imagen de referencia `halo:vllm-0.32.0-1.3.0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemotron-sec-blend-a06 | 31,58 B | 65.536 | Mezcla WiSE-FT para robustez a inyeccion | OpenMDW 1.1 | Hugging Face (0 descargas, 0 likes) |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | no disponible | no disponible | Modelo base sin defensa especifica | no disponible | Hugging Face (modelo oficial NVIDIA) |
| mpnikhil/nemotron-sec-distill-v7 | no disponible | no disponible | Padre afinado con destilacion sobre 1.128 filas | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere el prompt de sistema de seguridad del evaluador (`SECURITY_SYSTEM_PROMPT`); sin el, los resultados reportados no se sostienen.
- Solo se evaluaron ataques estaticos; no se ejecutaron ataques adaptativos ni basados en optimizacion. El propio autor cita arXiv:2505.15738 para advertir de que los puntos intermedios entre pesos base y defendidos pueden facilitar ese tipo de ataques.
- La utilidad en tareas normales es inferior a la del base: en `travel` y `workspace`, donde el base ya es poco secuestrable, la Secure Utility cae 2-3 puntos.
- La puntuacion de la mezcla varia entre pasadas (154 a 169 de 249 pares).
- Las tareas propias generadas solapan con las filas de entrenamiento (prompts casi duplicados); AgentDojo no.
- El metodo no es novedoso: se apoya en RAISED (arXiv:2610.06401), Meta-SecAlign (arXiv:2507.02735), Farn et al. (arXiv:2412.19512) y WiSE-FT (arXiv:2109.01903).
- Licencia OpenMDW 1.1: conviene revisar sus terminos antes de uso comercial, ya que se publica como `license: other`.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/mpnikhil/nemotron-sec-blend-a06
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Modelo padre: https://huggingface.co/mpnikhil/nemotron-sec-distill-v7
- Dataset: https://huggingface.co/datasets/mpnikhil/synth-sec-agent-distill
- Codigo: https://github.com/mpnikhil/halo (rama `work`, carpetas `sec_agent_eval/` y `sec_agent_train/`)
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Paper de referencia sobre ataques adaptativos: https://arxiv.org/abs/2505.15738
- Paper RAISED: https://arxiv.org/abs/2610.06401
- Paper Meta-SecAlign: https://arxiv.org/abs/2507.02735
- Paper Farn et al.: https://arxiv.org/abs/2412.19512
- Paper WiSE-FT: https://arxiv.org/abs/2109.01903
