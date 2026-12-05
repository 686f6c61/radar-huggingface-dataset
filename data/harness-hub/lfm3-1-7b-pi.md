# harness-hub/LFM3-1.7B-pi

## Resumen

LFM3-1.7B-pi es un adaptador LoRA entrenado mediante aprendizaje por refuerzo sobre el modelo base LiquidAI/LFM3-1.7B, desarrollado por harness-hub. Su objetivo es especializar al modelo como motor del agente de programación pi (de earendil-works) en tareas de análisis de datos, donde el agente lee un enunciado, ejecuta herramientas de shell y Python contra ficheros de datos y responde. El adaptador se entrena a partir de las calificaciones de un verificador automático que evalúa cada respuesta.

La relevancia de este checkpoint reside en su metodología: cada rollout de entrenamiento es una sesión completa de pi en un sandbox remoto, gestionada con el entrenador AsyncGRPO de TRL y el entorno Harbor servido por OpenEnv. El resultado reportado es un incremento de 10,7 puntos en la tasa de resolución de tareas frente al modelo base, con un 37% menos de llamadas a herramientas en las tareas que ambos resuelven.

Se trata de un adaptador pequeño (el repositorio ocupa 0,1 GB) que debe combinarse con el modelo base de 1.700 millones de parámetros. No es un modelo autónomo: requiere servirse junto a LFM3-1.7B mediante vLLM o llama.cpp con soporte de LoRA. Su alcance está acotado a una única familia de tareas (análisis de datos) y a un único harness (pi).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer LiquidAI/LFM3-1.7B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 1,7 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 131.072 tokens en la configuración vLLM de entrenamiento y evaluación; 65.536 en la configuración llama.cpp documentada |
| Tipos de cuantizacion | adaptador en safetensors (precisión original) y GGUF F16 para llama.cpp; el modelo base admite cuantizaciones GGUF (por ejemplo Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other, con enlace a la licencia del modelo base) |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF (adaptador F16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LiquidAI/LFM3-1.7B, un transformer de 1,7 mil millones de parámetros, mediante LoRA con rango r = 32, alpha = 64 y aplicación a todas las capas lineales. El entrenamiento emplea AsyncGRPO, el entrenador de GRPO asíncrono experimental de TRL, con un learning rate de 1e-5 y 400 pasos en total (este checkpoint es el paso 400, el final de la ejecución).

Cada rollout consiste en una sesión completa del agente pi en un sandbox remoto de Hugging Face: el agente recibe la tarea, invoca herramientas de shell y Python sobre los ficheros de datos y emite una respuesta que un verificador califica. La recompensa combina la métrica `correctness` del verificador (con retroceso a `reward`) y un bonus de eficiencia de herramientas con peso 0,1. Se generan 8 rollouts por tarea con temperatura 0,8, hasta 17 llamadas al modelo y 600 segundos por rollout, con micro-lotes de hasta 65.536 tokens y rollouts tolerados hasta 4 versiones de política desactualizadas. Las tareas proceden de FineEnvs/SmolDataEnvs-harbor-train (550 tareas) y harness-hub/traj2envs-rl (230 tareas). El entrenamiento se ejecutó en 2× NVIDIA H200 en HF Jobs, con vLLM en una GPU y los tres entrenadores (uno por harness) compartiendo la otra.

## Capacidades

- Ejecución de tareas de análisis de datos dentro del agente pi: lectura de enunciados, exploración de ficheros y respuesta final verificable.
- Llamada a herramientas de shell y Python (tool calling) contra los ficheros de datos de cada tarea.
- Razonamiento multi-paso orientado a agentes: planificación de la secuencia de comandos hasta obtener la respuesta.
- Eficiencia de herramientas: reduce un 37% las llamadas a herramientas en las tareas que resuelve, respecto al modelo base.
- Compatibilidad con el parser de tool calls `qwen3_coder` y el parser de razonamiento `qwen3` en vLLM.
- No se documentan capacidades de visión, audio ni multilingüismo específicas.

## Casos de uso

- Análisis exploratorio de datos automatizado: el adaptador permite que el agente pi abra ficheros CSV, ejecute agregaciones con Python y responda preguntas como qué región tuvo mayor crecimiento de ingresos, usando su ventana de contexto de hasta 131.072 tokens para mantener el estado de la sesión.
- Automatización de informes sobre repositorios de datos: el agente recorre directorios, inspecciona esquemas y produce respuestas verificables, adecuado porque el adaptador fue entrenado exactamente con este flujo de herramientas.
- Integración en pipelines de agentes de código: al servirse con vLLM y `--enable-auto-tool-choice`, puede conectarse a clientes compatibles con la API OpenAI y actuar como motor de un agente de análisis dentro de un CI/CD.
- Despliegue en hardware de consumo: la versión GGUF del adaptador sobre el modelo base cuantizado Q8_0 permite ejecutar el agente en local con llama.cpp, útil para prototipos y entornos sin GPU de datacenter.
- Evaluación de agentes con verificación automática: sirve como referencia para comparar la eficiencia de herramientas frente al modelo base en tareas de datos, dado que el autor publica la metodología de evaluación emparejada.
- Investigación en RL para agentes: el adaptador y su script de entrenamiento (AsyncGRPO en TRL) constituyen un ejemplo reproducible de entrenamiento por refuerzo con entornos sandbox y verificación automática.
- Asistencia en tareas de análisis de datos de dificultad fácil y media: el rendimiento reportado del 80,7% en las 150 tareas retenidas lo hace adecuado para flujos donde la tarea está bien delimitada y existe un verificador.

## Benchmarks y rendimiento

Evaluación con el harness pi, un intento por tarea a temperatura 0,8, comparación emparejada con el modelo base en las mismas tareas. Intervalo de confianza del 95%.

| Tareas | n | Modelo base | Adaptador (paso 400) | Diferencia (puntos) | Llamadas a herramientas |
|---|---|---|---|---|---|
| 150 tareas retenidas de FineEnvs/SmolDataEnvs-harbor-train | 150 | 70,0% | 80,7% | +10,7 ± 6,7 | -37% (99 tareas) |
| 40 tareas retenidas de harness-hub/traj2envs-rl | 40 | 15,0% | 12,5% | -2,5 ± 11,1 | -6% (3 tareas) |

La evaluación principal es la primera fila: 150 tareas retenidas de SmolDataEnvs-harbor-train (tareas 1.000 en adelante, dificultad fácil y media, ninguna vista en entrenamiento). En las tareas de repositorio reconstruidas de sesiones reales de agentes (traj2envs), el adaptador no mejora al modelo base y la diferencia está dentro del ruido estadístico.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es pequeño (repositorio de 0,1 GB), pero requiere cargar el modelo base de 1,7 mil millones de parámetros; en FP16 el modelo base ocupa aproximadamente 3,4 GB, y en Q8_0 GGUF alrededor de 1,8 GB.
- GPU recomendadas: el autor entrenó y evaluó en 2× NVIDIA H200; para inferencia basta una GPU con suficiente memoria para el modelo base más el adaptador.
- GPU de consumo: cabe en GPUs de consumo con al menos 4-6 GB de VRAM en cuantización Q8_0 o inferior; no se publican requisitos mínimos oficiales.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32` (configuración de entrenamiento y evaluación) y llama.cpp mediante `llama serve` con `--lora` y contexto de 65.536. La versión GGUF no ha sido reevaluada.
- Nota sobre vLLM: LFM3 no era compatible con una versión publicada de vLLM en el momento del entrenamiento; se usó el commit `fac2ce2eb3633c44a104a66dbb30d0e6c7f4493e` con ficheros de atmikshetty/vllm@5f67fbc. Con una versión que soporte `Lfm3ForCausalLM` basta el comando documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-pi (este adaptador) | 1,7 mil millones (base) + LoRA | hasta 131.072 tokens | 80,7% en 150 tareas retenidas de SmolDataEnvs | lfm1.0 | Hugging Face (adaptador y GGUF) |
| LiquidAI/LFM3-1.7B (modelo base) | 1,7 mil millones | no disponible | 70,0% en las mismas 150 tareas | lfm1.0 | Hugging Face |
| Otros adaptadores de agente sobre modelos de ~1,7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa disponible es únicamente con el modelo base, ya que el autor no publica comparaciones con otros adaptadores o modelos de la misma categoría. No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para este adaptador.

## Limitaciones y advertencias

- Evaluación pequeña: 150 tareas sitúan el intervalo del 95% de la diferencia emparejada de pass@1 en ±6,7 puntos, por lo que la mejora es modesta en términos estadísticos.
- Una única familia de tareas: entrenamiento y evaluación principal se centran en análisis de datos; en tareas de repositorio (traj2envs) no mejora al modelo base (-2,5 ± 11,1 puntos).
- Un único harness: el adaptador fue entrenado con los prompts y herramientas de pi; con otro agente su comportamiento puede degradarse.
- La versión GGUF no ha sido reevaluada, por lo que su rendimiento no está verificado.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinaciones; al tratarse de un modelo de 1,7B, la fiabilidad en tareas fuera de distribución puede ser limitada.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: no se especifican los idiomas soportados.
- Licencia lfm1.0: es necesario revisar las restricciones de uso comercial en el enlace a la licencia del modelo base antes de un despliegue en producción.
- Dependencia de una versión concreta de vLLM o de parches para LFM3; verificar la compatibilidad antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/LFM3-1.7B-pi
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Adaptador GGUF: https://huggingface.co/harness-hub/LFM3-1.7B-pi-GGUF
- Modelo base GGUF: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Dataset de entrenamiento principal: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-harbor-train
- Dataset traj2envs: https://huggingface.co/datasets/harness-hub/traj2envs-rl
- Agente pi: https://github.com/earendil-works/pi
- Entorno Harbor: https://github.com/laude-institute/harbor
- OpenEnv: https://github.com/huggingface/OpenEnv
- safeagents: https://github.com/huggingface/safeagents
- Script de entrenamiento AsyncGRPO en TRL: https://github.com/huggingface/trl/tree/main/examples/async_grpo_harbor
- Documentación de AsyncGRPO en TRL: https://huggingface.co/docs/trl/main/en/async_grpo_trainer
- Parche de vLLM para LFM3: https://github.com/atmikshetty/vllm/tree/5f67fbcbb2336b0e551c0df2b4c0eb51b030c553
- Integración de pi con llama.cpp: https://github.com/huggingface/pi-llama
