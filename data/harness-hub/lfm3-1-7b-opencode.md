# harness-hub/LFM3-1.7B-opencode

## Resumen

LFM3-1.7B-opencode es un adaptador LoRA entrenado mediante aprendizaje por refuerzo sobre el modelo base LiquidAI/LFM3-1.7B, desarrollado por el usuario harness-hub. Su objetivo es especializar un modelo pequeno de 1.700 millones de parametros como motor del agente de programacion OpenCode en tareas de analisis de datos, donde el agente lee un enunciado, ejecuta herramientas de shell y Python contra ficheros de datos y responde a una pregunta que un verificador posterior evalua.

El adaptador se entrena con AsyncGRPO (variante asincrona de GRPO implementada en TRL) sobre rollouts completos de sesiones OpenCode ejecutadas en sandboxes remotos, con recompensa basada en la correccion de la respuesta mas un bonus de eficiencia en el uso de herramientas. El resultado principal es una mejora de 15,3 puntos en la tasa de exito sobre 150 tareas retenidas de analisis de datos, con un 43% menos de llamadas a herramientas en las tareas que ambos modelos resuelven.

Es relevante porque demuestra que el ajuste fino por refuerzo sobre un modelo de 1,7B puede cerrar buena parte de la brecha con modelos mayores en tareas agente acotadas, y porque publica el pipeline completo (entorno Harbor, OpenEnv, TRL, configuracion vLLM) de forma reproducible. El adaptador es pequeno (repo de 0,1 GB) y se sirve sobre el modelo base, lo que abarata el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre LiquidAI/LFM3-1.7B; r=32, alpha=64, todas las capas lineales |
| Parametros totales | 1.700 millones (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens en la configuracion vLLM de entrenamiento; 65.536 en el ejemplo llama.cpp |
| Tipos de cuantizacion | GGUF Q8_0 para el base y LoRA en F16 (version GGUF publicada aparte); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors (adaptador PEFT); GGUF disponible en harness-hub/LFM3-1.7B-opencode-GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LFM3-1.7B, un modelo de 1,7B parametros de LiquidAI cuya arquitectura exacta no se detalla en la informacion proporcionada; el stack de servicio requiere `Lfm3ForCausalLM` y un fichero `causal_conv1d.py`, lo que sugiere componentes de convolucion causal ademas de atencion. El adaptador LoRA (r=32, alpha=64, todas las capas lineales) se entrena con AsyncGRPO de TRL, un entrenador experimental asincrono que permite hasta 4 versiones de politica obsoletas en los rollouts.

Cada rollout es una sesion completa de OpenCode en un sandbox remoto: el agente recibe la tarea, invoca herramientas de shell y Python sobre los ficheros de datos y emite una respuesta; un verificador la puntua con `correctness` (o `reward` como respaldo) y se suma un bonus de eficiencia de herramientas de peso 0,1. Se entrenaron 550 tareas de SmolDataEnvs y 107 de traj2envs, con 8 rollouts por tarea, temperatura 0,8, hasta 17 llamadas al modelo y 600 s por rollout, learning rate 1e-5, 400 pasos y micro-lotes de hasta 65.536 tokens. El hardware fueron 2x NVIDIA H200 en HF Jobs (vLLM en una GPU, tres entrenadores compartiendo la otra). Las llamadas a herramientas se filtraron con safeagents.

## Capacidades

- Razonamiento agente multi-paso dentro de un bucle de herramientas: lectura de tareas, ejecucion de comandos de shell y scripts Python, inspeccion de ficheros de datos y respuesta final.
- Tool calling / function calling, con parser `qwen3_coder` y parser de razonamiento `qwen3` en vLLM.
- Analisis de datos tabulares: el caso de uso central del entrenamiento (preguntas sobre ficheros como `sales.csv`).
- Generacion de codigo y ejecucion de codigo en sandbox como parte del flujo agente.
- Uso eficiente de herramientas: reduccion del 43% en llamadas en las tareas resueltas por ambos modelos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento: el stack de servicio configura un parser de razonamiento (`qwen3`), lo que implica que el modelo base emite etiquetas think, aunque la model card no lo detalla.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Analisis de datos ad hoc sobre ficheros CSV o tablas: el adaptador esta entrenado exactamente para recibir una pregunta, inspeccionar los datos con Python y responder; es el escenario con mejora medida (+15,3 puntos sobre el base).
- Agente de programacion en terminal con OpenCode: se sirve via vLLM con `--enable-auto-tool-choice` y se conecta a OpenCode con un proveedor compatible con OpenAI, permitiendo sesiones interactivas de edicion y ejecucion.
- Automatizacion de informes de negocio: dado un directorio de datos, el agente calcula metricas (por ejemplo, la region con mayor crecimiento de ingresos) y devuelve la respuesta con menos llamadas a herramientas, lo que reduce coste por tarea.
- Pipelines de evaluacion de agentes: el adaptador sirve como referencia reproducible del stack Harbor + OpenEnv + TRL para medir pass@1 y eficiencia de herramientas.
- Despliegue en hardware modesto: al ser un LoRA sobre 1,7B, puede servirse en una sola GPU consumer con cuantizacion GGUF Q8_0 y llama.cpp, util para prototipos y demos locales.
- Educacion y formacion en agentes: el ejemplo de configuracion de OpenCode y vLLM permite montar un laboratorio de agentes de analisis de datos con coste bajo.
- Investigacion en RL para agentes: el script `examples/async_grpo_harbor` de TRL y los datasets publicados permiten replicar o extender el entrenamiento con otros entornos.

## Benchmarks y rendimiento

Evaluacion con el harness OpenCode, un intento por tarea a temperatura 0,8, comparacion pareada contra el modelo base en las mismas tareas; intervalo de confianza del 95%.

| Tareas | n | Modelo base | Adaptador (paso 400) | Diferencia (puntos) | Llamadas a herramientas |
|---|---|---|---|---|---|
| 150 tareas retenidas de FineEnvs/SmolDataEnvs-harbor-train | 150 | 69,3% | 84,7% | +15,3 ± 6,6 | -43% (101 tareas) |
| 40 tareas retenidas de harness-hub/traj2envs-rl | 40 | 2,5% | 5,0% | +2,5 ± 4,9 | +33% (1 tarea) |

La evaluacion principal es la primera fila (tareas 1.000 en adelante, dificultad facil y media, ninguna vista en entrenamiento). En las tareas de repositorio reconstruidas de sesiones reales (traj2envs) la mejora esta dentro del ruido. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un modelo de 1,7B en Q8_0 el peso ronda los 2 GB, y en F16 unos 3,4 GB, mas overhead de contexto (hasta 131k tokens en vLLM incrementa mucho el consumo de KV cache).
- GPU de entrenamiento: 2x NVIDIA H200 (una para vLLM, otra para los tres entrenadores).
- GPU recomendadas para inferencia: cualquier GPU con suficiente VRAM para el contexto deseado; el ejemplo llama.cpp usa `-c 65536`, lo que exige mas memoria que el peso del modelo.
- Cabe en GPU consumer: si, con cuantizacion GGUF Q8_0 y contexto moderado; el contexto completo de 131k requiere GPUs de datacenter.
- Opciones de despliegue: vLLM con soporte LoRA (`--enable-lora --max-lora-rank 32`) y llama.cpp/`llama serve` con `--lora`; el ejemplo GGUF usa llama.cpp.
- Nota de compatibilidad: en el momento del entrenamiento, vLLM no soportaba LFM3 en una release; se uso un commit concreto (`fac2ce2...`) y ficheros de una rama de `atmikshetty/vllm`. Se requiere una version de vLLM que soporte `Lfm3ForCausalLM`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-opencode (este) | 1,7B + LoRA | 131k (vLLM) | 84,7% en 150 tareas SmolDataEnvs | lfm1.0 | Hugging Face (adaptador y GGUF) |
| LiquidAI/LFM3-1.7B (base) | 1,7B | 131k (segun configuracion) | 69,3% en las mismas tareas | lfm1.0 | Hugging Face |
| Otros adaptadores de agente sobre modelos pequenos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion pequena: 150 tareas dejan el intervalo del 95% en ±6,6 puntos sobre la diferencia pareada de pass@1.
- Una sola familia de tareas: entrenamiento y evaluacion principal son de analisis de datos; en tareas de repositorio (traj2envs) no mejora al base (+2,5 ± 4,9, dentro del ruido).
- Un solo harness: el adaptador se entreno con los prompts y herramientas de OpenCode; con otro agente se espera un comportamiento degradado.
- La version GGUF no ha sido reevaluada.
- Licencia lfm1.0: revisar las restricciones de uso comercial antes de desplegar en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como modelo de 1,7B, la fiabilidad fuera de su dominio de entrenamiento es limitada.
- Idiomas soportados no documentados; no se garantiza un buen comportamiento en castellano.
- Dependencia de versiones concretas de vLLM y OpenCode (1.19.5) para reproducir los resultados.
- No se documentan sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/LFM3-1.7B-opencode
- Version GGUF del adaptador: https://huggingface.co/harness-hub/LFM3-1.7B-opencode-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Dataset de entrenamiento principal: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-harbor-train
- Dataset traj2envs: https://huggingface.co/datasets/harness-hub/traj2envs-rl
- Documentacion de AsyncGRPO en TRL: https://huggingface.co/docs/trl/main/en/async_grpo_trainer
- Script de entrenamiento: https://github.com/huggingface/trl/tree/main/examples/async_grpo_harbor
- Harbor: https://github.com/laude-institute/harbor
- OpenEnv: https://github.com/huggingface/OpenEnv
- safeagents: https://github.com/huggingface/safeagents
- OpenCode: https://github.com/sst/opencode
- Fork de vLLM usado: https://github.com/atmikshetty/vllm/tree/5f67fbcbb2336b0e551c0df2b4c0eb51b030c553
- Guia de HF Jobs: https://huggingface.co/docs/huggingface_hub/guides/jobs
