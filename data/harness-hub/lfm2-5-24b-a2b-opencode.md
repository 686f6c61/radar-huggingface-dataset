# harness-hub/LFM2.5-24B-A2B-opencode

## Resumen

LFM2.5-24B-A2B-opencode es un adaptador LoRA entrenado mediante aprendizaje por refuerzo sobre el modelo base LiquidAI/LFM2.5-24B-A2B, un transformer de tipo mixture-of-experts (MoE) con 24.000 millones de parametros totales y aproximadamente 2.000 millones activos por token. Lo publica el usuario harness-hub y su proposito es actuar como el modelo subyacente del agente de programacion OpenCode en tareas de analisis de datos: el agente lee un enunciado, ejecuta herramientas de shell y Python contra los ficheros de datos de la tarea y responde, tras lo cual un verificador califica la respuesta.

La relevancia del checkpoint es metodologica: cada rollout de entrenamiento es una sesion completa de OpenCode en un sandbox remoto, y el adaptador se optimiza con AsyncGRPO de TRL sobre las calificaciones del verificador, con un bonus de eficiencia de herramientas. El resultado declarado es que resuelve tareas con una frecuencia practicamente identica al modelo base (84,0% frente a 82,7% en 150 tareas retenidas) pero con un 30% menos de llamadas a herramientas en las tareas que ambos resuelven.

Se distribuye como adaptador PEFT (safetensors, rango 32) y requiere cargar el modelo base por separado; existe tambien una version GGUF para llama.cpp. La licencia es lfm1.0, heredada del modelo base, y el repo ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base LFM2.5-24B-A2B); adaptador LoRA sobre capas lineales |
| Parametros totales | 24.000 millones (modelo base); adaptador LoRA r=32, alpha=64 |
| Parametros activos | aproximadamente 2.000 millones (MoE, modelo base) |
| Longitud de contexto | 131.072 tokens (configuracion de entrenamiento y evaluacion en vLLM); 65.536 en el ejemplo de llama.cpp |
| Tipos de cuantizacion | GGUF Q8_0 para el base y LoRA en F16 (version GGUF del adaptador); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LFM2.5-24B-A2B, un modelo MoE de LiquidAI con 24.000 millones de parametros totales y unos 2.000 millones activos. El adaptador LoRA tiene rango 32, alpha 64 y cubre todas las capas lineales del modelo base. El entrenamiento usa AsyncGRPO (variante asincrona de GRPO implementada en TRL, marcada como experimental) con 8 rollouts por tarea, temperatura 0,8, hasta 17 llamadas al modelo y 600 segundos por rollout, y micro-lotes de hasta 131.072 tokens por paso con rollouts de hasta 4 versiones de politica de antiguedad.

El entorno de entrenamiento son tareas de Harbor servidas por OpenEnv, con rollouts en sandboxes de Hugging Face y llamadas a herramientas filtradas por safeagents; el harness es OpenCode 1.19.5. La recompensa combina la `correctness` del verificador de la tarea (con fallback a `reward`) y un bonus de eficiencia de herramientas de peso 0,1. Se entrenaron 300 tareas de SmolDataEnvs y 230 de traj2envs hasta el checkpoint publicado (paso 160 de una ejecucion de 200), con learning rate 1e-5. El hardware fueron 4 GPU NVIDIA H200 en HF Jobs: una para vLLM y una por cada harness en las otras tres. El script esta en `examples/async_grpo_harbor` del repositorio de TRL.

## Capacidades

- Generacion de texto y razonamiento dentro de un bucle de agente, con soporte de modo de razonamiento (reasoning parser qwen3 en vLLM).
- Uso de herramientas (tool calling / function calling) con parser dedicado `lfm2` y `--enable-auto-tool-choice` en vLLM.
- Ejecucion de comandos de shell y de codigo Python contra ficheros de datos dentro de un sandbox.
- Analisis de datos tabulares: lectura de CSV y calculo de agregaciones, comparativas y crecimiento por region, segun el ejemplo de la model card.
- Razonamiento multi-paso y planificacion de sesiones de agente con hasta 17 llamadas al modelo por rollout.
- Integracion con el agente OpenCode mediante endpoint compatible con la API de OpenAI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Analisis de datos ad hoc con OpenCode: el adaptador responde preguntas como "que region tuvo el mayor crecimiento de ingresos en sales.csv" ejecutando Python sobre el fichero, lo que encaja con su entrenamiento especifico en tareas de SmolDataEnvs.
- Automatizacion de informes sobre ficheros CSV o tablas: el agente lee, agrega y responde en una sola sesion, reduciendo el numero de llamadas a herramientas un 30% frente al base en las tareas que resuelve.
- Asistente de terminal para desarrolladores: al servirse con vLLM y conectarse a OpenCode, puede encadenar comandos de shell y scripts para tareas de exploracion de repositorios o datos.
- Evaluacion de pipelines de agentes: sirve como checkpoint de referencia para medir coste en llamadas a herramientas frente al modelo base en el mismo harness.
- Prototipado de agentes de codigo en local: la version GGUF permite ejecutar el adaptador con llama.cpp sobre el base cuantizado Q8_0, util para entornos sin GPU de datacenter.
- Investigacion en RL para agentes: el adaptador y su receta (AsyncGRPO, Harbor, OpenEnv) son un ejemplo reproducible para experimentar con recompensas basadas en verificadores.
- Despliegue de un endpoint compatible con OpenAI para herramientas internas: la configuracion de vLLM documentada permite exponer el modelo como `lfm2.5-harbor-opencode` en `http://localhost:8000/v1`.

## Benchmarks y rendimiento

Evaluacion con el harness OpenCode, un intento por tarea a temperatura 0,8, comparacion pareada contra el modelo base en las mismas tareas; intervalo de confianza del 95%.

| Tareas | n | Modelo base | Adaptador (paso 160) | Diferencia (puntos) | Llamadas a herramientas |
|---|---|---|---|---|---|
| 150 tareas retenidas de FineEnvs/SmolDataEnvs-harbor-train | 150 | 82,7% | 84,0% | +1,3 ± 4,5 | -30% (119 tareas) |
| 40 tareas retenidas de harness-hub/traj2envs-rl | 40 | 25,0% | 20,0% | -5,0 ± 13,9 | -12% (5 tareas) |

El propio autor advierte que el paso 160 se eligio mirando las puntuaciones de los checkpoints en esta misma evaluacion, por lo que la diferencia de la primera fila es optimista. La version GGUF no se ha reevaluado. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base tiene 24.000 millones de parametros, por lo que en BF16 requiere del orden de 48 GB solo para pesos, mas cache KV para contextos de hasta 131.072 tokens.
- GPU de entrenamiento documentadas: 4× NVIDIA H200 en HF Jobs (una para vLLM, tres para entrenadores).
- GPU recomendadas para servicio: H200 o A100/H100 de 80 GB para contexto largo en precision completa; la model card no detalla otras configuraciones.
- GPU de consumo: la version GGUF Q8_0 del base mas LoRA F16 en llama.cpp es la via practica, aunque no se especifica el minimo de VRAM ni si cabe en tarjetas de 24 GB.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules`, `--enable-auto-tool-choice --tool-call-parser lfm2 --reasoning-parser qwen3 --max-model-len 131072`; alternativa con `llama serve -m ... --lora ... -c 65536`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-opencode (este) | 24B totales, ~2B activos (MoE) + LoRA r=32 | 131.072 | 84,0% en 150 tareas SmolDataEnvs; -30% llamadas a herramientas | lfm1.0 | Hugging Face (PEFT y GGUF) |
| LiquidAI/LFM2.5-24B-A2B (base) | 24B totales, ~2B activos (MoE) | 131.072 (segun configuracion de servicio) | 82,7% en las mismas 150 tareas | lfm1.0 | Hugging Face |
| Otros adaptadores de agente sobre LFM2.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion pequena: 150 tareas dejan el intervalo del 95% en ±4,5 puntos para la diferencia pareada de pass@1.
- Una sola familia de tareas: entrenamiento y evaluacion principal son de analisis de datos; en las tareas de repositorio de traj2envs no mejora al modelo base (-5,0 ± 13,9 puntos).
- Un solo harness: el adaptador se entreno con los prompts y herramientas de OpenCode; con otro agente cabe esperar un comportamiento igual o peor que el base.
- Seleccion optimista del checkpoint: el paso 160 se eligio sobre la misma evaluacion reportada.
- La version GGUF no ha sido reevaluada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un adaptador de RL sobre tareas verificadas, no hay garantia de robustez fuera de ese dominio.
- Idiomas soportados no disponibles; no se documenta cobertura multilingue.
- Licencia lfm1.0: es necesario revisar el texto en el enlace de licencia del modelo base antes de cualquier uso comercial.
- Requiere cargar el modelo base por separado; el repo del adaptador solo contiene los pesos LoRA (0,1 GB).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-opencode
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE
- Version GGUF del adaptador: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-opencode-GGUF
- Dataset de entrenamiento principal: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-harbor-train
- Dataset traj2envs: https://huggingface.co/datasets/harness-hub/traj2envs-rl
- Repositorio de OpenCode: https://github.com/sst/opencode
- Documentacion de AsyncGRPO en TRL: https://huggingface.co/docs/trl/main/en/async_grpo_trainer
- Script de entrenamiento: https://github.com/huggingface/trl/tree/main/examples/async_grpo_harbor
- Harbor: https://github.com/laude-institute/harbor
- OpenEnv: https://github.com/huggingface/OpenEnv
- safeagents: https://github.com/huggingface/safeagents
- Guia de HF Jobs: https://huggingface.co/docs/huggingface_hub/guides/jobs
