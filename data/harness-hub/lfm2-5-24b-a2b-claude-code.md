# harness-hub/LFM2.5-24B-A2B-claude-code

## Resumen

LFM2.5-24B-A2B-claude-code es un adaptador LoRA publicado por el usuario harness-hub sobre el modelo base LiquidAI/LFM2.5-24B-A2B, un modelo de arquitectura MoE (24B parametros totales, 2B activos segun la nomenclatura A2B del nombre). El adaptador se ha entrenado con aprendizaje por refuerzo (GRPO asincrono de TRL) para operar como el motor detras de Claude Code en tareas de analisis de datos, donde cada rollout es una sesion completa del agente en un sandbox remoto que ejecuta herramientas de shell y Python y cuya respuesta final es evaluada por un verificador.

El interes de esta publicacion no reside en una mejora de rendimiento, sino en su valor como referencia metodologica: el propio autor indica explicitamente que tras 100 pasos de entrenamiento el checkpoint se comporta como el modelo base, con diferencias dentro del ruido estadistico. Se trata, por tanto, de una pieza de investigacion reproducible sobre entrenamiento de agentes con RL y arneses reales (Claude Code, pi, opencode), no de un modelo listo para produccion.

La relevancia actual esta en el ecosistema que documenta: integracion de vLLM con la API Anthropic Messages, uso de LoRA sobre modelos MoE, entornos Harbor servidos por OpenEnv y evaluacion con pass@1 y numero de llamadas a herramientas como metricas. El repositorio pesa 0,1 GB, lo que confirma que solo contiene los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32, alpha=64, todas las capas lineales) sobre modelo base MoE LiquidAI/LFM2.5-24B-A2B |
| Parametros totales | 24B en el modelo base (adaptador LoRA: no disponible) |
| Parametros activos | 2B en el modelo base (MoE) |
| Longitud de contexto | 131.072 tokens (configuracion de servicio con vLLM en la model card); 65.536 en el ejemplo con llama.cpp |
| Tipos de cuantizacion | Adaptador GGUF F16 disponible; el modelo base ofrece GGUF Q8_0 en el ejemplo documentado (otras cuantizaciones del base: no disponible) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF F16 en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LiquidAI/LFM2.5-24B-A2B, un modelo MoE con 24B parametros totales y 2B activos. El entrenamiento usa AsyncGRPO, el entrenador experimental de GRPO asincrono de TRL, con LoRA de rango 32 y alpha 64 sobre todas las capas lineales. Cada rollout consiste en una sesion completa de Claude Code en un sandbox remoto de Hugging Face: el agente lee la tarea, ejecuta herramientas de shell y Python sobre los ficheros de datos y responde; un verificador puntua la respuesta y esa senal (campo `correctness`, con fallback a `reward`) alimenta la recompensa del RL.

Los detalles del run son concretos: primeras 1.000 tareas de FineEnvs/SmolDataEnvs-harbor-train, 100 pasos, learning rate 1e-5, 8 rollouts por tarea con temperatura 0,8, hasta 17 llamadas al modelo y 600 segundos por rollout, 16.384 tokens por llamada, 4 micro-lotes con presupuesto de tokens por paso y una unica GPU NVIDIA B300 compartida entre vLLM y el entrenador. Los entornos Harbor se sirven mediante OpenEnv, y las llamadas de Claude Code a la API Anthropic Messages se traducen a chat completions para vLLM a traves del proxy de captura de OpenEnv. El script de entrenamiento esta en `examples/async_grpo_harbor` del repositorio de TRL.

## Capacidades

- Razonamiento agentico multi-paso sobre tareas de analisis de datos, con ejecucion de herramientas de shell y Python en sandbox.
- Tool calling / function calling, servido mediante `--enable-auto-tool-choice` y el parser `lfm2` en vLLM, o `--jinja` en llama.cpp.
- Compatibilidad con la API Anthropic Messages (`/v1/messages`), lo que permite conectarlo directamente a Claude Code sin proxy adicional.
- Uso como motor de arneses de agente: entrenado con Claude Code y evaluado tambien con pi y opencode.
- Capacidad de lectura y manipulacion de ficheros de datos dentro del entorno de la tarea.
- Modo de razonamiento mediante el parser `qwen3` configurado en vLLM (etiquetas think).
- Capacidades multilingues: no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Investigacion en RL para agentes: reproducir el pipeline AsyncGRPO + Harbor + OpenEnv con el script de TRL para estudiar como afecta el entrenamiento al numero de llamadas a herramientas y al pass@1 en tareas de analisis de datos.
- Referencia de integracion vLLM + Claude Code: servir el adaptador con `--enable-lora` y la API Anthropic Messages para validar una infraestructura de agentes de codigo sobre modelos abiertos sin cambiar el cliente.
- Evaluacion comparativa de arneses: usar el mismo adaptador bajo Claude Code, pi y opencode para medir la transferencia de un entrenamiento hecho con un arnes concreto a otros arneses, con pass@1 y llamadas por tarea como metricas.
- Despliegue ligero en consumer GPU: la variante GGUF F16 del adaptador sobre el base Q8_0 permite probar el comportamiento agentico en llama.cpp con 65.536 tokens de contexto, util para prototipos sin infraestructura de datacenter.
- Estudio de eficiencia de herramientas: analizar la reduccion de llamadas a herramientas observada en otros runs (hasta un 39% en el run con pi) y compararla con la deriva pequena de este run (aproximadamente -5 a -10% desde el paso 40).
- Base para fine-tuning posterior: al ser un adaptador LoRA ligero (0,1 GB), sirve como punto de partida para experimentos con mas pasos, otras tasas de aprendizaje u otras familias de tareas.
- Docencia y divulgacion: ejemplo completo y reproducible de un ciclo de RL con verificador, sandbox y arnes real, con todos los hiperparametros documentados.

## Benchmarks y rendimiento

Evaluacion sobre las primeras 100 tareas de FineEnvs/SmolDataEnvs-harbor-test, un intento por tarea a temperatura 0,8. El autor advierte que con 100 tareas las diferencias de hasta aproximadamente ±5 puntos son ruido.

| Paso | pass@1 (Claude Code) | vs base | Llamadas a herramientas por tarea |
|---|---|---|---|
| base | 0,68 | — | 6,7 |
| 10 | 0,65 | −3 | 7,0 |
| 20 | 0,72 | +4 | 6,6 |
| 30 | 0,63 | −5 | 6,9 |
| 40 | 0,67 | −1 | 6,0 |
| 60 | 0,68 | 0 | 6,2 |
| 70 | 0,63 | −5 | 6,4 |
| 80 | 0,71 | +3 | 6,1 |
| 100 (este adaptador) | no disponible (marcado TODO en la model card) | no disponible | no disponible |

Bajo el arnes pi, no visto en entrenamiento, el paso 100 registra −1 punto de pass@1 y −2% de llamadas a herramientas (sobre tareas resueltas por ambos), es decir, sin cambio practico frente al base. El run entrenado con pi a la misma tasa de aprendizaje redujo las llamadas hasta un 39%. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es MoE de 24B totales y 2B activos, por lo que el peso completo en precision de servicio condiciona la memoria, mientras que el coste de computo por token se aproxima al de un modelo de 2B activos.
- GPU de referencia del entrenamiento: 1x NVIDIA B300, con vLLM y el entrenador compartiendo la misma GPU.
- GPU recomendadas: no disponible en la model card; por el perfil MoE y el contexto de 131.072 tokens, se requiere una GPU de datacenter para el servicio completo con contexto maximo.
- Consumer GPU: la ruta practica documentada es llama.cpp con el base GGUF Q8_0 mas el adaptador F16 y contexto de 65.536 tokens; el ajuste en GPU de consumo concreta no esta cuantificado en la informacion disponible.
- Despliegue: vLLM (`--enable-lora --max-lora-rank 32 --lora-modules lfm-harbor-cc=... --enable-auto-tool-choice --tool-call-parser lfm2 --reasoning-parser qwen3 --max-model-len 131072`) y llama.cpp (`llama-server -m ... --lora ... --jinja -c 65536 --port 8080 --alias lfm-harbor-cc`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 (100 tareas Harbor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-claude-code (este) | 24B totales / 2B activos + LoRA | 131.072 | 0,68 en base; paso 100 sin dato | lfm1.0 | Adaptador en HF y GGUF F16 |
| LFM2.5-24B-A2B (base) | 24B totales / 2B activos | no disponible | 0,68 | lfm1.0 | Pesos completos y GGUF en HF |
| Runs con pi y opencode (mismo esquema) | 24B totales / 2B activos + LoRA | no disponible | Grafica comparativa en la model card; paso 100 en pi: −1 punto | lfm1.0 | Referenciados en la model card |

No se dispone de comparacion con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Sin ganancia medida: todos los checkpoints del run estan dentro del ruido del modelo base, tanto con Claude Code como con pi. El autor lo publica como punto de partida y referencia, no como mejora.
- Evaluacion pequena: 100 tareas sitúan el ruido del pass@1 en aproximadamente ±5 puntos, lo que impide detectar mejoras modestas.
- Una sola familia de tareas: entrenamiento y evaluacion se centran en SmolDataEnvs-harbor, tareas de analisis de datos, lo que limita la generalizacion a otros dominios.
- El resultado del paso 100 con Claude Code aparece como TODO en la model card; la version GGUF no ha sido reevaluada.
- Hipotesis no verificada: el autor atribuye la escasa deriva a que el system prompt largo y el conjunto fijo de herramientas de Claude Code dejan poco margen de aprendizaje en 100 pasos, sin que los runs lo contrasten.
- Licencia lfm1.0: conviene revisar el texto completo antes de cualquier uso comercial, ya que la model card la etiqueta como "other".
- Idiomas soportados no documentados, con el riesgo de comportamiento degradado fuera del ingles en tareas agenticas.
- Riesgo de alucinacion inherente al modelo base; en tareas de analisis de datos, las respuestas deben validarse contra el verificador o los ficheros de origen.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-claude-code
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Licencia del base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE
- Adaptador en GGUF: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-harbor-claude-code-lora-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-harbor-train
- Dataset de evaluacion: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-harbor-test
- Entrenador AsyncGRPO de TRL: https://huggingface.co/docs/trl/main/en/async_grpo_trainer
- Script de entrenamiento: https://github.com/huggingface/trl/tree/main/examples/async_grpo_harbor
- Harbor: https://github.com/laude-institute/harbor
- OpenEnv: https://github.com/huggingface/OpenEnv
- Documentacion de Claude Code: https://docs.claude.com/en/docs/claude-code/overview
- Guia de vLLM para Claude Code: https://docs.vllm.ai/en/stable/serving/integrations/claude_code/
- API Anthropic Messages en llama.cpp: https://huggingface.co/blog/ggml-org/anthropic-messages-api-in-llamacpp
