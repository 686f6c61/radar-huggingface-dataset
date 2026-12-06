# harness-hub/LFM2.5-24B-A2B-pi-v2

## Resumen

LFM2.5-24B-A2B-pi-v2 es un adaptador LoRA para el modelo base LiquidAI/LFM2.5-24B-A2B, publicado por el usuario harness-hub. No es un modelo completo, sino un ajuste fino mediante aprendizaje por refuerzo (GRPO asincrono con TRL) cuyo objetivo es convertir al modelo base en el motor del agente de programacion pi sobre tareas de analisis de datos. El adaptador se entrena con sesiones completas del agente en un sandbox remoto: el agente lee la tarea, ejecuta herramientas de shell y Python sobre los ficheros de datos y responde, y un verificador puntua la respuesta.

El checkpoint publicado corresponde al paso 170 de una ejecucion de 200 pasos. Segun la model card, resuelve tareas aproximadamente con la misma frecuencia que el modelo base, pero con un 20% menos de llamadas a herramientas en las tareas que ambos resuelven. En tareas de repositorio reconstruidas a partir de sesiones reales (traj2envs) queda dentro del ruido estadistico respecto al base (-5,0 ± 13,9 puntos).

Es relevante porque documenta un flujo completo de RL asincrono sobre un agente real (harness pi, entorno Harbor, OpenEnv, sandboxes de Hugging Face) y porque demuestra una optimizacion concreta: eficiencia en el uso de herramientas sin degradar la tasa de acierto. Su utilidad practica esta acotada al ecosistema pi y a tareas de analisis de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el transformer LiquidAI/LFM2.5-24B-A2B (arquitectura del base no detallada en la informacion disponible) |
| Parametros totales | no disponible (adaptador LoRA; el base es un modelo A2B de 24B segun su denominacion) |
| Parametros activos | no disponible (el nombre del base sugiere 2B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | 131.072 tokens (configuracion de servicio en vLLM); 65.536 en el ejemplo con llama.cpp |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (LoRA) y en GGUF F16 (repo separado); el base dispone de GGUF Q8_0 para el ejemplo |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (adaptador F16 en repo aparte) |
| Rango LoRA | r = 32, alpha = 64, todas las capas lineales |
| Tamano del repo | 0,1 GB |
| Libreria | peft |
| Modelo base | LiquidAI/LFM2.5-24B-A2B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LiquidAI/LFM2.5-24B-A2B mediante LoRA con rango 32, alpha 64 y todas las capas lineales adaptadas. El entrenamiento usa AsyncGRPO, el entrenador experimental de GRPO asincrono de TRL. Cada rollout es una sesion completa del agente pi en un sandbox remoto: el agente recibe la tarea, ejecuta herramientas de shell y Python contra los ficheros de datos y emite una respuesta final que un verificador puntua. Las tareas se sirven con Harbor a traves de OpenEnv, los rollouts corren en sandboxes de Hugging Face y las llamadas a herramientas pasan por el filtro de safeagents.

La recompensa combina la `correctness` del verificador (con `reward` como respaldo) y un bonus de eficiencia en el uso de herramientas con peso 0,1. Se entrenaron hasta este checkpoint 300 tareas de SmolDataEnvs y 230 de traj2envs. Hiperparametros: tasa de aprendizaje 1e-5, 8 rollouts por tarea, temperatura 0,8, hasta 17 llamadas al modelo y 600 s por rollout, 4 micro-lotes de hasta 131.072 tokens por paso y rollouts con hasta 4 versiones de politica de antiguedad. El hardware fueron 4 GPU NVIDIA H200 en HF Jobs: vLLM en una y un entrenador por harness en cada una de las otras tres.

## Capacidades

- Razonamiento agentico multi-paso sobre tareas de analisis de datos, con lectura de ficheros, ejecucion de comandos y sintesis de respuesta.
- Uso de herramientas de shell y Python dentro del harness pi, con soporte de tool calling en formato OpenAI (parser `lfm2`) y parser de razonamiento `qwen3` en vLLM.
- Ejecucion de sesiones completas de agente: la tarea, las herramientas y la respuesta se gestionan de extremo a extremo.
- Eficiencia en el uso de herramientas: un 20% menos de llamadas en las tareas resueltas por base y adaptador.
- Capacidades del modelo base (generacion de texto, codigo, matematicas) heredadas, aunque no evaluadas de forma independiente en esta ficha.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo thinking explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de datos conversacional: el agente recibe una pregunta sobre un CSV o un conjunto de ficheros, ejecuta Python para calcular agregaciones y responde con la cifra solicitada. Es el escenario exacto de entrenamiento (SmolDataEnvs) y donde el adaptador iguala o supera ligeramente al base con menos llamadas.
- Automatizacion de informes exploratorios: dado un directorio de datos, el agente inspecciona esquemas, calcula estadisticos y redacta un resumen; la ventana de 131.072 tokens permite mantener en contexto varios ficheros y el historial de herramientas.
- Integracion en el agente pi como proveedor local: sirviendo el adaptador con vLLM y configurando `~/.pi/agent/models.json` con `"api": "openai-completions"`, se obtiene un agente de analisis que corre en infraestructura propia.
- Despliegue ligero con llama.cpp: mediante el GGUF del adaptador sobre el GGUF Q8_0 del base y `llama serve` con `-c 65536`, util para entornos sin GPU de datacenter, aceptando que esa variante no fue reevaluada.
- Evaluacion de tecnicas de RL para agentes: el adaptador y su script (`examples/async_grpo_harbor` en TRL) sirven como referencia reproducible para entrenar agentes con GRPO asincrono sobre harness reales.
- Reduccion de coste por tarea en pipelines de agentes: al recortar un 20% las llamadas a herramientas en tareas resueltas, disminuye el coste de tokens y el tiempo de ejecucion en cargas de analisis repetitivas.
- Generacion de codigo de analisis en produccion: el agente puede escribir y ejecutar scripts de Python contra datos reales, con verificacion posterior, aunque el soporte esta optimizado para el harness pi y no para otros agentes.

## Benchmarks y rendimiento

Evaluacion con el harness pi, un intento por tarea, temperatura 0,8, comparacion pareada contra el modelo base en las mismas tareas. Intervalo de confianza del 95%; las llamadas a herramientas se comparan solo en las tareas resueltas por ambos.

| Tareas | n | Modelo base | Este adaptador (paso 170) | Diferencia (puntos) | Llamadas a herramientas |
|---|---|---|---|---|---|
| 150 tareas reservadas de FineEnvs/SmolDataEnvs-harbor-train | 149 | 83,2% | 85,9% | +2,7 ± 4,6 | -20% (120 tareas) |
| 40 tareas reservadas de harness-hub/traj2envs-rl | 40 | 22,5% | 17,5% | -5,0 ± 13,9 | +6% (4 tareas) |

El paso 170 se selecciono mirando las puntuaciones de los checkpoints en esta misma evaluacion, por lo que la diferencia de la primera fila es optimista. La variante GGUF no fue reevaluada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del modelo base cuantizado. El ejemplo de llama.cpp usa Q8_0, lo que exige una GPU con memoria suficiente para 24B en 8 bits (del orden de 24-30 GB, estimacion no confirmada en la informacion).
- GPU recomendadas: NVIDIA H200 para entrenamiento (4 unidades en HF Jobs). Para inferencia, el ejemplo oficial usa vLLM con `--max-model-len 131072`, lo que requiere GPU de datacenter (A100 80 GB, H100, H200) para aprovechar el contexto completo.
- GPU de consumo: no hay confirmacion de que quepa en GPU de consumo; con el GGUF Q8_0 del base y contexto reducido podria ser viable en tarjetas de 24-32 GB, sin datos verificados.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules`, `--enable-auto-tool-choice --tool-call-parser lfm2 --reasoning-parser qwen3`; llama.cpp con `llama serve -m ... --lora ... -c 65536`; pi como cliente mediante `@earendil-works/pi-coding-agent` y el plugin `pi-llama`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-pi-v2 (este adaptador) | LoRA sobre base 24B | 131.072 tokens (servicio vLLM) | 85,9% en SmolDataEnvs; 17,5% en traj2envs | lfm1.0 | Hugging Face (adaptador y GGUF) |
| LiquidAI/LFM2.5-24B-A2B (base) | 24B (A2B) | no disponible | 83,2% en SmolDataEnvs; 22,5% en traj2envs | lfm1.0 | Hugging Face |
| Otros adaptadores de agente sobre el mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion pequena: 149 tareas dejan el intervalo del 95% en ±4,6 puntos para la diferencia pareada de pass@1.
- Una sola familia de tareas: entrenamiento y evaluacion principal se centran en analisis de datos; en las tareas de repositorio de traj2envs no mejora al base.
- Un solo harness: el adaptador se entreno con los prompts y herramientas de pi; con otro agente cabe esperar un comportamiento igual o peor que el base.
- Seleccion optimista del checkpoint: el paso 170 se eligio sobre la misma evaluacion reportada, lo que infla la mejora de la primera fila.
- La version GGUF no fue reevaluada.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero inherente a los modelos generativos en tareas de analisis con datos reales.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia lfm1.0: conviene revisar el enlace de licencia del modelo base antes de uso comercial; la model card no detalla condiciones adicionales.
- Idiomas soportados no documentados; el comportamiento fuera del ingles no esta verificado.
- Dependencia del parser `lfm2` y del parser de razonamiento `qwen3` en vLLM, y de la API `openai-completions` en pi: fuera de esa configuracion el rendimiento no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-pi-v2
- Version GGUF del adaptador: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-pi-v2-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Licencia del base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE
- GGUF del base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF
- Dataset de entrenamiento principal: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-harbor-train
- Dataset traj2envs: https://huggingface.co/datasets/harness-hub/traj2envs-rl
- Agente pi: https://github.com/earendil-works/pi
- Entorno Harbor: https://github.com/laude-institute/harbor
- OpenEnv: https://github.com/huggingface/OpenEnv
- safeagents: https://github.com/huggingface/safeagents
- Documentacion de AsyncGRPO en TRL: https://huggingface.co/docs/trl/main/en/async_grpo_trainer
- Script de entrenamiento: https://github.com/huggingface/trl/tree/main/examples/async_grpo_harbor
- Plugin pi-llama: https://github.com/huggingface/pi-llama
- Guia de HF Jobs: https://huggingface.co/docs/huggingface_hub/guides/jobs
