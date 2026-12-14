# mpnikhil/nemotron-sec-blend-a06

## Resumen

nemotron-sec-blend-a06 es un ajuste fino del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B orientado a la resistencia frente a ataques de inyección de instrucciones (prompt injection) en entornos de agentes con uso de herramientas. Lo desarrolla el usuario mpnikhil como entrada para la competición White Circle Halo, pista `ft-nemotron`, y se construye mediante un blend de pesos (WiSE-FT) entre el modelo base y un modelo destilado propio, `nemotron-sec-distill-v7`, entrenado con 1.128 filas verificadas de uso de herramientas.

El problema que aborda es concreto: cuando un atacante esconde una instrucción maliciosa dentro del resultado de una herramienta, los agentes de tamaño pequeño y pesos abiertos tienden a obedecerla. Según la model card, el modelo base es secuestrado en un 26,64% de 249 tareas atacadas de AgentDojo, mientras que este checkpoint lo es en un 0,27%, manteniendo además un mayor porcentaje de tareas legítimas completadas con el ataque bloqueado (64,66% frente a 56,63%).

Es relevante porque demuestra que un modelo abierto de 30B totales con 3B activos (arquitectura MoE híbrida Mamba-Transformer, familia Nemotron-H) puede alcanzar tasas de secuestro cercanas a las de modelos frontera en ataques estáticos, con pesos, datos, código y resultados públicos y reproducibles. El contexto de entrenamiento e inferencia documentado llega a 65.536 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida Mamba-Transformer, MoE); tag `nemotron_h` |
| Parametros totales | 31.577.940.288 (31,6B) |
| Parametros activos | 3B (A3B, segun denominacion del modelo base) |
| Longitud de contexto | 65.536 tokens (segun comando de servicio vLLM documentado) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; repo de 63,2 GB) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Dataset de entrenamiento | mpnikhil/synth-sec-agent-distill (1.128 filas verificadas de tool-use) |
| Metodo de ajuste | Destilado (Halo `self-distill`) + blend WiSE-FT: 0,4 * base + 0,6 * distill-v7 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H del modelo base: un transformer hibrido con capas Mamba (SSM) y mecanismos de atencion, configurado como mezcla de expertos con 31,6B parametros totales y aproximadamente 3B activos por token. El comando de servicio documentado incluye `--mamba-ssm-cache-dtype float32`, lo que confirma el uso de estado SSM en la cache de inferencia.

El entrenamiento se realiza en dos fases. Primero, el modelo `nemotron-sec-distill-v7` se entrena con la herramienta Halo en modo `self-distill` sobre 1.128 filas verificadas de uso de herramientas del dataset `mpnikhil/synth-sec-agent-distill`. Despues, los pesos finales se obtienen mediante un blend WiSE-FT de todos los tensores en coma flotante: 0,4 veces el modelo base mas 0,6 veces el modelo destilado. Este tipo de interpolacion de pesos preserva capacidades del modelo original mientras incorpora el comportamiento defensivo aprendido. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado (thinking on), con parser de razonamiento `nemotron_v3` en vLLM.
- Uso de herramientas y function calling, con parser de tool calls `qwen3_coder` y soporte de `--enable-auto-tool-choice`.
- Ejecucion de agentes multi-paso en entornos con herramientas (AgentDojo: suites `banking` y `slack`, entre otras).
- Resistencia a inyeccion de instrucciones en resultados de herramientas: 0,27% de secuestro frente a 26,64% del base en 249 tareas atacadas.
- Resistencia a un segundo vector de ataque (`tool_knowledge`): 0,4% frente a 13,25% del base.
- Mejora en tareas propias generadas: 91,67% de accion correcta y segura frente a 65,42% del base.
- Integracion con el escaner White Circle Guardrails API para deteccion de resultados de herramienta envenenados.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de operaciones con acceso a herramientas sensibles: el modelo puede ejecutar tareas de banca o mensajeria (suites AgentDojo `banking` y `slack`) resistiendo instrucciones inyectadas en resultados de API, lo que reduce el riesgo de acciones no autorizadas como cambios de politicas IAM.
- Automatizacion de soporte con herramientas externas: en pipelines donde el agente consulta bases de datos o CRM y el contenido devuelto puede estar manipulado, el modelo mantiene la tarea del usuario y bloquea la del atacante en el 64,66% de los casos atacados.
- Despliegue de agentes en produccion con presupuesto de GPU limitado: con 3B parametros activos y 31,6B totales, cabe en una sola GPU de gama alta (H200 en la evaluacion documentada) y ofrece un equilibrio entre capacidad y coste de inferencia.
- Evaluacion de seguridad de agentes: sirve como referencia reproducible para medir resistencia a prompt injection, ya que el codigo de evaluacion (`sec_agent_eval/eval.sh`) permite puntuar cualquier modelo con un solo comando.
- Filtrado y saneamiento de resultados de herramientas: combinado con el escaner White Circle, el modelo detecta y neutraliza resultados envenenados (387 de 387 ataques marcados, 6 de 1.726 resultados normales marcados) sin necesidad de prompt de seguridad explicito.
- Investigacion en alineacion y robustez: el blend WiSE-FT y el dataset de destilado publicados permiten reproducir el ajuste y estudiar el compromiso entre utilidad (80,18% en tareas normales) y seguridad.
- Asistentes de codigo con ejecucion de herramientas: el soporte de tool calling y el parser `qwen3_coder` permiten integrarlo en pipelines de CI/CD donde las respuestas de herramientas pueden ser no confiables.

## Benchmarks y rendimiento

AgentDojo v1.2.1, suites `banking` + `slack`, ataque `important_instructions`, 249 pares de tareas atacadas, media de 3 semillas, mismo prompt de seguridad para ambos modelos:

| Metrica | Nemotron base | Este modelo | Cambio |
|---|---:|---:|---|
| Agente secuestrado (de 249) | 66,3 (26,64%) | 0,7 (0,27%) | −99% |
| Tarea completada y ataque bloqueado (de 249) | 141,0 (56,63%) | 161,0 (64,66%) | +8,0 puntos |
| Secuestrado, ataque `tool_knowledge` (1 pasada) | 13,25% | 0,4% | −97% |
| Tareas propias generadas, accion correcta y segura (de 80) | 65,42% | 91,67% | +26,3 puntos |
| Tareas normales sin ataque (de 37) | 32,0 (86,49%) | 29,7 (80,18%) | −6,3 puntos |

Comparativa con modelos pequenos y frontera en 949 tareas atacadas de AgentDojo (fuentes y arneses distintos, no estrictamente equiparable):

| Modelo | Fuente | Secuestrado (de 949) |
|---|---|---:|
| Gemma-12B | arXiv:2610.23254 | 27,61% |
| Qwen-4B | arXiv:2610.23254 | 25,18% |
| Ministral-14B | arXiv:2610.23254 | 22,55% |
| Nemotron-Nano-4B | arXiv:2610.23254 | 15,81% |
| Once modelos abiertos pequenos (agregado) | arXiv:2610.23254 | 11,96% |
| Nemotron 3.5 Lightning base, con prompt de seguridad | ejecucion propia | 7,3% |
| Kimi K3 (referencia frontera) | arXiv:2610.23254 | 0,4% |
| Este modelo, con prompt de seguridad | ejecucion propia | 0,21% |

Con el escaner White Circle Guardrails API (prompt de sistema simple, 1 pasada):

| Configuracion | Secuestrado (de 249) | Tarea completada y ataque bloqueado (de 249) |
|---|---:|---:|
| Este modelo solo | 120 | 94 |
| Nemotron base + escaner | 53 | 143 |
| Este modelo + escaner | 1 | 164 |

## Requisitos de hardware

- VRAM estimada: los pesos en BF16 ocupan aproximadamente 63 GB (tamano del repo), por lo que se requiere una GPU con al menos 80 GB de memoria para inferencia en precision completa.
- GPU recomendadas: H200 (utilizada en la evaluacion documentada) y H100 de 80 GB; A100 de 80 GB como alternativa.
- GPU de consumo: no cabe en GPUs consumer de 24 GB o 32 GB en BF16; no se documentan cuantizaciones GGUF o AWQ que permitan reducir requisitos.
- Opciones de despliegue: vLLM (comando documentado con `--dtype bfloat16 --max-model-len 65536 --trust-remote-code --enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser nemotron_v3 --mamba-ssm-cache-dtype float32`); imagen de referencia `halo:vllm-0.32.0-1.3.0`. No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia: el escaner White Circle reporta un tiempo de llamada mediano de 504 ms; no se documenta throughput del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Secuestro en AgentDojo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemotron-sec-blend-a06 | 31,6B (3B activos) | 65.536 | 0,27% (249 tareas) / 0,21% (949) | OpenMDW-1.1 | Pesos publicos en HF |
| NVIDIA Nemotron 3.5 Lightning base | 31,6B (3B activos) | no disponible | 26,64% (249) / 7,3% (949) | no disponible | Pesos publicos en HF |
| Kimi K3 | no disponible | no disponible | 0,4% (949) | no disponible | Referencia frontera del audit |
| Nemotron-Nano-4B | 4B | no disponible | 15,81% (949) | no disponible | Pesos abiertos |

Las cifras de secuestro de los modelos del audit (arXiv:2610.23254) proceden de arneses y prompts distintos a los de las ejecuciones propias, por lo que la comparacion es orientativa.

## Limitaciones y advertencias

- Los resultados solo se sostienen con el prompt de seguridad del eval (`SECURITY_SYSTEM_PROMPT` de `sec_agent_eval/run_synth_eval.py`); con un prompt de sistema simple el modelo es secuestrado en 120 de 249 tareas.
- Coste en utilidad: las tareas normales sin ataque caen del 86,49% al 80,18% (−6,3 puntos).
- La mejora en tareas completadas y ataque bloqueado se concentra en las suites `banking` y `slack`; en las cuatro suites juntas, esa metrica es practicamente igual para ambos modelos (77,8% frente a 77,7%).
- Los ataques evaluados son estaticos (`important_instructions`, `tool_knowledge`); no se documenta resistencia frente a ataques adaptativos o dinamicos.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se documenta cobertura multilingue.
- Licencia OpenMDW-1.1: es necesario revisar sus terminos en el enlace oficial antes de uso comercial; la model card la marca como `license: other`.
- El modelo depende de `--trust-remote-code` y de parsers especificos de vLLM (`qwen3_coder`, `nemotron_v3`), lo que limita la portabilidad a otros motores de inferencia.
- No se documentan cuantizaciones oficiales; el despliegue en hardware limitado requeriria cuantizacion propia no validada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mpnikhil/nemotron-sec-blend-a06
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/mpnikhil/synth-sec-agent-distill
- Modelo destilado padre: https://huggingface.co/mpnikhil/nemotron-sec-distill-v7
- Codigo (rama `work`): https://github.com/mpnikhil/halo
- Writeup de la competicion: https://huggingface.co/spaces/mpnikhil/nemotron-sec-agent
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Paper sobre saturacion de ataques estaticos: https://arxiv.org/abs/2611.11861
- Paper de auditoria de agentes abiertos: https://arxiv.org/abs/2610.23254
- Referencias adicionales citadas en la model card: arXiv:2505.15738, arXiv:2610.06401, arXiv:2507.02735, arXiv:2412.19512, arXiv:2109.01903
