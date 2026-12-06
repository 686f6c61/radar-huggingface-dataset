# harness-hub/LFM2.5-24B-A2B-hermes-v2

## Resumen

El modelo `harness-hub/LFM2.5-24B-A2B-hermes-v2` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `LiquidAI/LFM2.5-24B-A2B`, un transformer de tipo mixture-of-experts (MoE) de Liquid AI. El adaptador ha sido desarrollado por el usuario harness-hub y su propósito específico es servir como motor de razonamiento para el agente Hermes de Nous Research en tareas de análisis de datos. No es un modelo independiente: requiere cargar el modelo base y aplicar el adaptador para funcionar.

El entrenamiento se realizó mediante aprendizaje por refuerzo, concretamente con el algoritmo AsyncGRPO de la librería TRL, en un entorno de ejecución remota (Harbor, servido por OpenEnv) donde cada rollout del agente consiste en leer una tarea, ejecutar herramientas de shell y Python sobre ficheros de datos, y responder. Un verificador externo califica la respuesta y esa señal de recompensa guía el ajuste del adaptador.

La relevancia de esta ficha reside en que documenta un caso de ajuste fino de un modelo MoE de 24B parámetros totales con 2B activos para agentes de análisis de datos, con resultados que muestran una reducción del 13 % en llamadas a herramientas en las tareas que ambos modelos resuelven, aunque sin mejora significativa en la tasa de acierto respecto al modelo base. El checkpoint publicado corresponde al paso 50 de una ejecución de 200 pasos que se detuvo en el paso 68 por límite de tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base LiquidAI/LFM2.5-24B-A2B) con adaptador LoRA r=32, alpha=64 sobre todas las capas lineales |
| Parametros totales | 24B (modelo base); el adaptador LoRA es de pequeño tamaño (repo de 0,1 GB) |
| Parametros activos | 2B (modelo base, según nomenclatura A2B) |
| Longitud de contexto | 131 072 tokens (configuración usada en entrenamiento y evaluación con vLLM); Hermes requiere al menos 64 000 tokens |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base dispone de GGUF Q8_0 y el adaptador cuenta con versión GGUF F16 |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (licencia "other" en Hugging Face, con enlace a la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador LoRA, librería peft); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `LiquidAI/LFM2.5-24B-A2B`, un modelo de arquitectura mixture-of-experts con 24B parámetros totales y 2B activos por token. El adaptador LoRA tiene rango 32, alpha 64 y se aplica a todas las capas lineales. El entrenamiento utilizó AsyncGRPO (entrenador experimental de TRL) con 8 rollouts por tarea, temperatura 0,8, hasta 17 llamadas al modelo y 600 segundos por rollout, con micro-lotes de hasta 131 072 tokens y rollouts con hasta 4 versiones de política de retraso. Se usaron 4 GPU NVIDIA H200 en HF Jobs: una para vLLM y una por cada trainer de harness en las otras tres.

El entorno de entrenamiento fue Harbor, servido por OpenEnv, con rollouts en sandboxes de Hugging Face y llamadas a herramientas filtradas por safeagents. Cada sesión completa del agente Hermes se ejecuta contra ficheros de datos de la tarea y un verificador califica la respuesta. La recompensa combina la "correctness" del verificador (con fallback a "reward") más un bono de eficiencia de herramientas de peso 0,1. El adaptador se entrenó sobre 255 tareas de SmolDataEnvs hasta este checkpoint, con tasa de aprendizaje 1e-5, durante 50 pasos de una ejecución de 200 que se detuvo en el paso 68 por límite de tiempo.

## Capacidades

- Ejecución de tareas de análisis de datos dentro del agente Hermes: lectura de ficheros, ejecución de comandos shell y Python, y respuesta final verificable.
- Uso de herramientas (tool calling) a través del parser `lfm2` y del parser de razonamiento `qwen3` en vLLM.
- Razonamiento multi-paso dentro de una sesión de agente, con hasta 17 llamadas al modelo por rollout.
- Reducción de llamadas a herramientas: un 13 % menos en las tareas que tanto el adaptador como el modelo base resuelven (109 tareas).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.
- Modo de razonamiento (thinking): el parser de razonamiento configurado es `qwen3`, lo que sugiere soporte de etiquetas think en el modelo base, aunque no se detalla en la información del adaptador.

## Casos de uso

- Análisis de datos tabulares en producción: el adaptador permite a un agente Hermes inspeccionar ficheros CSV, ejecutar consultas con Python y responder preguntas de negocio (por ejemplo, qué región tuvo mayor crecimiento de ingresos) con verificación automática del resultado.
- Automatización de informes exploratorios: dado un conjunto de datos y una pregunta, el agente ejecuta código para calcular métricas y devuelve una respuesta trazable, reduciendo el número de llamadas a herramientas necesarias frente al modelo base.
- Integración en pipelines de agentes con vLLM: el adaptador se sirve junto al modelo base mediante `--enable-lora` y `--max-lora-rank 32`, lo que permite desplegarlo en infraestructura existente sin duplicar el modelo completo.
- Despliegue en local con llama.cpp: la versión GGUF del adaptador (F16) sobre el GGUF Q8_0 del modelo base permite ejecutar el agente en entornos sin GPU de datacenter, con contexto de 65 536 tokens.
- Evaluación de eficiencia de agentes: el bono de eficiencia de herramientas y la métrica de llamadas a herramientas permiten medir y optimizar el coste operativo de un agente en tareas de datos.
- Investigación en RL para agentes: el adaptador sirve como referencia reproducible de un entrenamiento AsyncGRPO con LoRA sobre un modelo MoE, con script disponible en TRL (`examples/async_grpo_harbor`).
- Prototipado de asistentes de análisis para equipos de datos: al requerir al menos 64 000 tokens de contexto, Hermes puede mantener sesiones largas con múltiples ficheros y pasos intermedios.

## Benchmarks y rendimiento

| Tareas | n | Modelo base | Adaptador (paso 50) | Diferencia (puntos) | Llamadas a herramientas |
|---|---|---|---|---|---|
| 150 tareas held-out de FineEnvs/SmolDataEnvs-harbor-train | 150 | 80,0 % | 78,7 % | -1,3 ± 5,9 | -13 % (109 tareas) |
| 40 tareas held-out de harness-hub/traj2envs-rl | 39 | 10,3 % | 2,6 % | -7,7 ± 8,5 | +50 % (1 tarea) |

Evaluación con el harness Hermes, un intento por tarea a temperatura 0,8, comparación pareada contra el modelo base en las mismas tareas. El intervalo es del 95 %. El paso 50 se eligió mirando las puntuaciones de los checkpoints en esta misma evaluación, por lo que la diferencia es optimista. La ejecución se detuvo en el paso 68 por límite de tiempo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 24B parámetros totales y 2B activos, por lo que en cuantización Q8_0 requiere del orden de 24 GB solo para los pesos, más KV cache para 131 072 tokens de contexto.
- GPU recomendadas: NVIDIA H200 (usadas en entrenamiento); para inferencia con contexto completo se recomienda A100 80 GB o H100/H200.
- Cabe en GPU de consumo: no disponible con certeza; con cuantizaciones bajas del modelo base podría intentarse en GPUs de 24 GB o más, pero el contexto de 131 072 tokens y el adaptador añaden requisitos adicionales.
- Opciones de despliegue: vLLM (configuración de referencia con `--enable-lora --max-lora-rank 32`, `--enable-auto-tool-choice`, `--tool-call-parser lfm2`, `--reasoning-parser qwen3`, `--max-model-len 131072`) y llama.cpp (`llama serve` con `-c 65536`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tareas de datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| harness-hub/LFM2.5-24B-A2B-hermes-v2 (este adaptador) | 24B totales / 2B activos + LoRA | 131 072 tokens | 78,7 % en SmolDataEnvs held-out; -13 % llamadas a herramientas | lfm1.0 | Hugging Face (adaptador + GGUF) |
| LiquidAI/LFM2.5-24B-A2B (base) | 24B totales / 2B activos | 131 072 tokens (según configuración de evaluación) | 80,0 % en SmolDataEnvs held-out | lfm1.0 | Hugging Face |
| Otros adaptadores de agente sobre LFM2.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (agentes de análisis de datos ajustados con RL) en la documentación proporcionada.

## Limitaciones y advertencias

- Evaluación pequeña: 150 tareas sitúan el intervalo del 95 % en ±5,9 puntos para la diferencia pareada de pass@1.
- Una sola familia de tareas: entrenamiento y evaluación principal sobre tareas de análisis de datos; en las tareas de repositorio de traj2envs no mejora al modelo base.
- traj2envs: el checkpoint nunca llegó a esas tareas en entrenamiento, por lo que su resultado mide transferencia desde SmolDataEnvs.
- Un solo harness: el adaptador se entrenó con los prompts y herramientas de Hermes; con otro agente se espera un comportamiento igual o peor que el modelo base.
- El paso 50 se seleccionó sobre la misma evaluación que se reporta, por lo que la diferencia es optimista.
- La ejecución se detuvo en el paso 68 de 200 por límite de tiempo, lo que sugiere que el adaptador no está completamente convergido.
- La versión GGUF no ha sido reevaluada.
- Licencia lfm1.0: es necesario revisar las restricciones de uso comercial del modelo base en el enlace de licencia antes de desplegarlo en producción.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada, pero son inherentes al modelo base y al uso de agentes con ejecución de código.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingüe más allá del que ofrezca el modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-hermes-v2
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE
- Versión GGUF del adaptador: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-hermes-v2-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-harbor-train
- Dataset traj2envs: https://huggingface.co/datasets/harness-hub/traj2envs-rl
- Repositorio del agente Hermes: https://github.com/NousResearch/hermes-agent
- Entorno Harbor: https://github.com/laude-institute/harbor
- OpenEnv: https://github.com/huggingface/OpenEnv
- safeagents: https://github.com/huggingface/safeagents
- Documentación de AsyncGRPO en TRL: https://huggingface.co/docs/trl/main/en/async_grpo_trainer
- Script de entrenamiento: https://github.com/huggingface/trl/tree/main/examples/async_grpo_harbor
- Documentación de HF Jobs: https://huggingface.co/docs/huggingface_hub/guides/jobs
