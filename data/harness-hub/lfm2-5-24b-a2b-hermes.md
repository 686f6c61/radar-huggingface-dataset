# harness-hub/LFM2.5-24B-A2B-hermes

## Resumen

LFM2.5-24B-A2B-hermes es un adaptador LoRA publicado por harness-hub sobre el modelo base LiquidAI/LFM2.5-24B-A2B, un transformer de tipo mixture-of-experts con 24.000 millones de parámetros totales y 2.000 millones activos por token. El adaptador se ha entrenado con aprendizaje por refuerzo (GRPO asíncrono de TRL) para operar como el modelo subyacente del agente Hermes en tareas de análisis de datos, dentro de entornos Harbor servidos por OpenEnv.

El objetivo del adaptador no es mejorar la precisión del modelo base, sino reducir el coste de ejecución del agente: según la model card, resuelve las tareas aproximadamente con la misma frecuencia que el base usando un 20% menos de llamadas a herramientas. Es, por tanto, una pieza de optimización para pipelines de agentes que ejecutan shell y Python contra ficheros de datos reales en sandboxes remotos.

El checkpoint publicado corresponde al paso 80 de una ejecución de 100 pasos, elegido por ser el más cercano al modelo base en pass@1. Es relevante ahora porque demuestra un patrón concreto —RL sobre rollouts completos de agente con verificador externo— aplicado a un modelo MoE eficiente en inferencia, y porque su licencia heredada (lfm1.0) y su integración con vLLM y llama.cpp lo hacen desplegable en infraestructura estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32, alpha=64, todas las capas lineales) sobre transformer MoE LiquidAI/LFM2.5-24B-A2B |
| Parametros totales | 24B en el modelo base; el adaptador LoRA ocupa 0,1 GB en el repo |
| Parametros activos | 2B (modelo base MoE, segun nomenclatura A2B) |
| Longitud de contexto | 131.072 tokens en vLLM; Hermes requiere al menos 64.000; GGUF configurado a 65.536 |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (F16 para GGUF); el base admite Q8_0 en GGUF y cuantizaciones estándar de vLLM |
| Idiomas soportados | no disponible |
| Licencia | other / lfm1.0 (heredada del modelo base) |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF (adaptador F16 sobre base Q8_0) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre LFM2.5-24B-A2B, un transformer MoE de LiquidAI con 24B parámetros totales y 2B activos. El ajuste es un LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales, entrenado con AsyncGRPO, el entrenador experimental de GRPO asíncrono de TRL. Cada rollout es una sesión completa del agente Hermes en un sandbox remoto: el agente lee la tarea, ejecuta herramientas de shell y Python sobre los ficheros de datos y responde; un verificador externo puntúa la respuesta y esa señal (campo `correctness`, con fallback a `reward`) alimenta la recompensa.

Los datos de entrenamiento son las primeras 1.000 tareas de FineEnvs/SmolDataEnvs-harbor-train, servidas por Harbor y OpenEnv, con las llamadas a la Responses API de Hermes traducidas a chat completions de vLLM mediante el proxy de captura de OpenEnv. Hiperparámetros: learning rate 1e-5, 8 rollouts por tarea a temperatura 0.8, hasta 17 llamadas al modelo y 600 s por rollout, 16.384 tokens por llamada, 4 micro-lotes con presupuesto de tokens por paso y rollouts tolerados hasta 4 versiones de política desactualizadas. El entrenamiento corrió en 2× NVIDIA H200 en HF Jobs (vLLM en una GPU, entrenador en la otra). El script está en `examples/async_grpo_harbor` de TRL.

## Capacidades

- Generación de texto y razonamiento multi-paso dentro de un bucle de agente.
- Ejecución de herramientas de shell y Python contra ficheros de datos en sandboxes remotos.
- Tool calling y function calling, con parser específico `lfm2` en vLLM y `--enable-auto-tool-choice`.
- Análisis de datos tabulares: lectura de CSV, cálculo de agregados y respuesta a preguntas sobre los datos.
- Modo de razonamiento con parser `qwen3` en vLLM (etiquetas think).
- Integración con el agente Hermes (NousResearch) vía endpoint compatible con OpenAI.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Análisis de datos automatizado en producción: el adaptador responde preguntas sobre ficheros CSV ejecutando Python en sandbox, con un 20% menos de llamadas a herramientas que el base, lo que reduce coste por tarea en pipelines de informes recurrentes.
- Agentes de exploración de datos para equipos de analítica: un endpoint vLLM con el adaptador permite a Hermes inspeccionar datasets, calcular agregados y devolver respuestas verificables sin intervención humana.
- Automatización de tareas de back-office con verificación: al entrenarse contra verificadores de correctness, encaja en flujos donde cada respuesta se valida automáticamente antes de aplicarse.
- Sustitución del modelo base en despliegues Hermes existentes: la configuración de vLLM documentada permite cambiar el modelo por defecto en `~/.hermes/config.yaml` sin reescribir el harness.
- Despliegue en hardware limitado: con 2B parámetros activos y contexto de 65.536 en llama.cpp, puede servirse en una sola GPU consumer de gama alta para prototipos y entornos de desarrollo.
- Evaluación de técnicas de RL para agentes: sirve como referencia reproducible del patrón AsyncGRPO + Harbor + OpenEnv para investigadores que quieran replicar el pipeline con sus propias tareas.
- Reducción de latencia en agentes interactivos: menos llamadas a herramientas implican respuestas más rápidas en asistentes de consulta sobre datos, donde el usuario espera un resultado en segundos.

## Benchmarks y rendimiento

Evaluación con el harness Hermes sobre las primeras 100 tareas de FineEnvs/SmolDataEnvs-harbor-test, un intento por tarea a temperatura 0.8, emparejado contra el modelo base en las mismas tareas.

| Metrica | Modelo base | Adaptador (paso 80) | Cambio |
|---|---|---|---|
| pass@1 | 0,73 | 0,72 | −1 punto (intervalo 95% ±7,6) |
| Llamadas a herramientas en tareas resueltas por ambos | 4,97 | 3,97 | −20% |

De las 100 tareas, el adaptador resuelve 7 que el base falla y falla 8 que el base resuelve. La precisión cayó hasta 13 puntos en los pasos 10 y 30 y se recuperó en el paso 80; los pasos 80 a 100 quedan dentro del ruido. La eficiencia se mantuvo plana los primeros 30 pasos y bajó a −18%/−20% desde el paso 60. El checkpoint se eligió sobre las mismas 100 tareas con las que se puntúa, por lo que el −1 punto es una estimación ligeramente optimista.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 24B parámetros totales; en FP16 requiere aproximadamente 48 GB, en Q8_0 unos 24-26 GB y en Q4 unos 13-15 GB. El adaptador LoRA añade un coste marginal (repo de 0,1 GB).
- GPU recomendadas: 2× NVIDIA H200 fue el hardware de entrenamiento; para inferencia, una H100 80 GB, A100 80 GB o L40S 48 GB cubren el base en FP16. Con cuantización Q8_0 cabe en una RTX 4090 24 GB o RTX 5090.
- Consumer GPU: sí, en cuantización Q8_0 o inferior; el contexto completo de 131.072 tokens exige más VRAM por la caché KV.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules`, `--tool-call-parser lfm2`, `--reasoning-parser qwen3` y `--max-model-len 131072`; llama.cpp con `llama serve -m ... --lora ... -c 65536`; también válido cualquier servidor compatible con OpenAI que soporte PEFT.
- Latencia y throughput: no disponibles en la información proporcionada; solo se documenta la reducción del 20% en llamadas a herramientas, que se traduce en menos pasos de agente por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 (100 tareas Harbor) | Llamadas a herramientas | Licencia |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B (base) | 24B totales / 2B activos | 131.072 | 0,73 | 4,97 | lfm1.0 |
| LFM2.5-24B-A2B-hermes (este) | 24B / 2B activos + LoRA | 131.072 | 0,72 | 3,97 | lfm1.0 |
| Adaptadores entrenados con pi, Claude Code y opencode | no disponible | no disponible | no disponible (solo gráfico) | no disponible (solo gráfico) | no disponible |

No se dispone de datos numéricos de los adaptadores comparativos más allá del gráfico de la model card; no se han publicado cifras en la información disponible.

## Limitaciones y advertencias

- Evaluación pequeña: 100 tareas dejan el intervalo de confianza al 95% en ±8 puntos, por lo que las diferencias de precisión no son significativas.
- Una sola familia de tareas: entrenamiento y evaluación usan SmolDataEnvs de análisis de datos; las ganancias pueden no transferirse a otros dominios.
- Un solo harness: el adaptador se entrenó con los prompts y herramientas de Hermes; con otro agente se comportará como el base o peor.
- Selección del checkpoint sobre el conjunto de evaluación: el paso 80 se eligió con las mismas 100 tareas de test, lo que sesga ligeramente la métrica al alza.
- La versión GGUF no se ha reevaluado.
- Riesgo de alucinación: no cuantificado en la información disponible; el verificador externo mitiga el riesgo solo en tareas con ground truth.
- Sesgos conocidos: no documentados.
- Licencia lfm1.0: uso comercial sujeto a los términos del modelo base LiquidAI; revisar el enlace de licencia antes de desplegar en producción.
- Idiomas soportados no declarados; no asumir cobertura multilingüe.
- El adaptador depende del parser `lfm2` de vLLM para el tool calling; otros servidores pueden requerir configuración adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-hermes
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE
- Adaptador en GGUF: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-hermes-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-harbor-train
- Dataset de evaluación: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-harbor-test
- Agente Hermes: https://github.com/NousResearch/hermes-agent
- Harbor: https://github.com/laude-institute/harbor
- OpenEnv: https://github.com/huggingface/OpenEnv
- Script de entrenamiento AsyncGRPO: https://github.com/huggingface/trl/tree/main/examples/async_grpo_harbor
- Documentación AsyncGRPO en TRL: https://huggingface.co/docs/trl/main/en/async_grpo_trainer
- Documentación de HF Jobs: https://huggingface.co/docs/huggingface_hub/guides/jobs
