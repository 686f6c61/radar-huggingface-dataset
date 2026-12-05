# harness-hub/LFM2.5-24B-A2B-pi

## Resumen

LFM2.5-24B-A2B-pi es un adaptador LoRA sobre el modelo base LiquidAI/LFM2.5-24B-A2B, publicado por el usuario harness-hub. No se trata de un modelo completo, sino de un checkpoint de ajuste fino orientado a un uso muy concreto: actuar como el modelo que hay detras del agente de codigo pi (earendil-works/pi) en tareas de analisis de datos. El adaptador se entrena con aprendizaje por refuerzo (GRPO asincrono de TRL) sobre rollouts completos del agente dentro de sandboxes remotos, donde el modelo lee la tarea, ejecuta herramientas de shell y Python contra los ficheros de datos y responde; un verificador puntua cada respuesta.

La propuesta de valor no es mejorar la precision, sino la eficiencia. Segun la model card, el adaptador resuelve las tareas aproximadamente con la misma frecuencia que el base (una diferencia de -4,2 puntos en pass@1, dentro del ruido de ±5 puntos con 100 tareas), pero usando un 39% menos de llamadas a herramientas en las tareas que ambos resuelven. Es, por tanto, un ajuste pensado para abaratar y acelerar el coste por tarea de un agente, no para elevar su techo de capacidad.

El modelo base es un Mixture-of-Experts de 24B parametros totales y 2B activos (de ahi el sufijo A2B), con una ventana de contexto que la configuracion de despliegue de la model card fija en 131.072 tokens. El adaptador se distribuye como pesos PEFT (safetensors, ~0,1 GB) y tambien en version GGUF para llama.cpp, y hereda la licencia lfm1.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer MoE (LiquidAI/LFM2.5-24B-A2B) |
| Parametros totales | 24B en el modelo base; el adaptador LoRA ocupa ~0,1 GB (r=32, alpha=64, todas las capas lineales) |
| Parametros activos | 2B (modelo base, segun el sufijo A2B) |
| Longitud de contexto | 131.072 tokens en la configuracion vLLM de la model card; 65.536 en el ejemplo con llama.cpp |
| Tipos de cuantizacion | El adaptador se publica en safetensors (PEFT) y en GGUF F16; el base ofrece GGUF Q8_0 en el ejemplo (otras cuantizaciones del base: no disponible) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (heredada del modelo base) |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF (version F16 del adaptador) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LFM2.5-24B-A2B, un modelo MoE de LiquidAI con 24B parametros totales y 2B activos. El ajuste es un LoRA con rango 32, alpha 64, aplicado a todas las capas lineales, entrenado con AsyncGRPO (el entrenador GRPO asincrono experimental de TRL). El entorno de entrenamiento son tareas de Harbor servidas por OpenEnv, con rollouts ejecutados en sandboxes de Hugging Face y el harness pi como interfaz del agente. La recompensa es la `correctness` del verificador de cada tarea, con fallback a `reward`.

Los detalles del entrenamiento son: primeras 1.000 tareas de FineEnvs/SmolDataEnvs-harbor-train, 100 pasos (el checkpoint publicado), learning rate 1e-5, 8 rollouts por tarea con temperatura 0,8, hasta 17 llamadas al modelo y 600 segundos por rollout, 16.384 tokens por llamada al modelo y 4 micro-lotes con presupuesto de tokens por paso. Todo el entrenamiento se ejecuto en una unica NVIDIA B300, compartiendo GPU entre vLLM y el entrenador. La innovacion destacable no esta en la arquitectura sino en el bucle: GRPO asincrono sobre sesiones completas de agente en sandbox, con verificacion automatica por tarea, que optimiza de forma implicita el numero de llamadas a herramientas.

## Capacidades

- Generacion de texto y razonamiento dentro de sesiones de agente, con soporte de modo de razonamiento (el despliegue vLLM usa `--reasoning-parser qwen3`, lo que implica etiquetas think en la salida).
- Tool calling / function calling nativo, con parser dedicado `lfm2` en vLLM; en llama.cpp requiere `--jinja`.
- Ejecucion de herramientas de shell y Python contra ficheros de datos dentro de un sandbox (capacidad del harness pi, no del adaptador en si).
- Analisis de datos: lectura de CSV y otros ficheros de tarea, calculo y respuesta a preguntas analiticas.
- Agentes multi-paso: el entrenamiento usa hasta 17 llamadas al modelo por rollout, por lo que el adaptador esta expuesto a cadenas largas de tool use.
- Multilingue: no disponible (la model card no documenta idiomas).
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Agente de analisis de datos sobre ficheros tabulares: el adaptador esta entrenado exactamente para sesiones pi que leen CSV y responden preguntas analiticas, con verificacion automatica; es el escenario de uso directo y el unico validado.
- Reduccion de coste por tarea en pipelines de agentes: al recortar un 39% las llamadas a herramientas en tareas resueltas, baja el consumo de tokens y el tiempo de ejecucion del agente en produccion.
- Automatizacion de informes exploratorios: integrado en pi sobre vLLM, puede recibir un directorio de datos y producir respuestas a preguntas de negocio (por ejemplo, que region tuvo mayor crecimiento de ingresos en sales.csv).
- Despliegue local con llama.cpp: la version GGUF permite ejecutar el agente en una maquina con el base cuantizado en Q8_0 y el adaptador en F16, util para entornos sin GPU de datacenter.
- Evaluacion de eficiencia de agentes: sirve como referencia para medir el impacto de RL sobre el numero de tool calls frente al base, replicando el protocolo de la model card (100 tareas, temperatura 0,8, pass@1 emparejado).
- Prototipado de harnesses propios: al estar entrenado dentro de pi, es util para estudiar como se degrada el comportamiento al cambiar de agente o de formato de herramientas antes de invertir en un ajuste propio.

## Benchmarks y rendimiento

Evaluacion con el harness pi sobre las primeras 100 tareas de FineEnvs/SmolDataEnvs-harbor-test, un intento por tarea a temperatura 0,8, emparejado contra el modelo base.

| Metrica | Resultado frente al base |
|---|---|
| pass@1 | -4,2 puntos (dentro del ruido: ±5 puntos con 100 tareas) |
| Llamadas a herramientas en tareas resueltas por ambos | -39% |

Evolucion durante el entrenamiento: las llamadas a herramientas en tareas resueltas caen de -4% en el paso 10 a -39% en el paso 100; la precision se mantiene dentro del ruido y baja en el paso 110, motivo por el que se publica el paso 100. Las ejecuciones con learning rate 3e-6 y con otros harnesses apenas mejoran la eficiencia. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el base es un MoE de 24B parametros; en precision completa requiere del orden de 48 GB solo para pesos, por lo que no cabe en GPUs de consumo de 24 GB sin cuantizar. Con cuantizacion Q8_0 (usada en el ejemplo de llama.cpp) se situa en torno a 24-26 GB, y con cuantizaciones de 4 bits podria bajar a la franja de 12-16 GB, aunque estas ultimas no estan documentadas en la model card.
- GPU recomendadas: NVIDIA B300 (configuracion de entrenamiento y evaluacion); para inferencia con vLLM se necesita una GPU con suficiente memoria para el base a la precision elegida (A100 80 GB, H100, o GPUs de 48 GB o mas en cuantizacion).
- GPU de consumo: cabe en RTX 4090 (24 GB) solo con cuantizacion agresiva del base y contexto reducido; no hay datos publicados de rendimiento en ese escenario.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules ... --enable-auto-tool-choice --tool-call-parser lfm2 --reasoning-parser qwen3 --max-model-len 131072`; llama.cpp/llama-server con `--lora`, `--jinja` y `-c 65536`; integracion con pi mediante API compatible con OpenAI (`"api": "openai-completions"`).
- Latencia y throughput: no disponible. La model card solo reporta la reduccion del 39% en llamadas a herramientas, no medidas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-pi (este) | 24B totales / 2B activos + LoRA r=32 | 131.072 (vLLM) | Agente pi para analisis de datos, RL con GRPO | lfm1.0 | Hugging Face (PEFT y GGUF) |
| LiquidAI/LFM2.5-24B-A2B (base) | 24B totales / 2B activos | 131.072 (segun configuracion de la card) | Modelo generalista | lfm1.0 | Hugging Face |
| Otros adaptadores del mismo entrenamiento (lr 3e-6, otros harnesses) | 24B totales / 2B activos + LoRA | no disponible | Variantes del mismo experimento | lfm1.0 | Mencionados en la grafica de la card, sin enlace directo |

No se dispone de comparaciones con modelos de la misma categoria fuera del ecosistema LFM2.5 en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion pequena: 100 tareas implican un ruido de ±5 puntos en pass@1, por lo que ninguna de las diferencias de precision reportadas es estadisticamente significativa.
- Una sola familia de tareas: entrenamiento y evaluacion usan SmolDataEnvs (analisis de datos); las ganancias de eficiencia pueden no transferirse a otro tipo de trabajo de codigo.
- Un solo harness: el adaptador se entreno con los prompts y herramientas de pi; con otro agente cabe esperar un comportamiento igual o peor que el base.
- La version GGUF no ha sido reevaluada, por lo que su rendimiento real es desconocido.
- Riesgo de alucinacion: no documentado en la model card, pero es un riesgo inherente a un modelo generativo que opera sobre datos y ejecuta herramientas; conviene validar las respuestas en produccion.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no hay garantia de calidad fuera de los idiomas vistos en el base.
- Licencia lfm1.0: es una licencia "other" que puede imponer restricciones al uso comercial; hay que revisar el texto enlazado en el repositorio del base antes de desplegar en produccion.
- Dependencia de configuracion: el tool calling exige `--tool-call-parser lfm2` en vLLM y `--jinja` en llama.cpp; sin ellos el agente no funciona correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-pi
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Licencia del base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE
- Version GGUF del adaptador: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-harbor-pi-lora-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-harbor-train
- Dataset de evaluacion: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-harbor-test
- Agente pi: https://github.com/earendil-works/pi
- Entorno Harbor: https://github.com/laude-institute/harbor
- OpenEnv: https://github.com/huggingface/OpenEnv
- Documentacion de AsyncGRPO en TRL: https://huggingface.co/docs/trl/main/en/async_grpo_trainer
- Script de entrenamiento: https://github.com/huggingface/trl/tree/main/examples/async_grpo_harbor
