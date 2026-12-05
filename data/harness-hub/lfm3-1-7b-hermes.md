# harness-hub/LFM3-1.7B-hermes

## Resumen

LFM3-1.7B-hermes es un adaptador LoRA entrenado mediante aprendizaje por refuerzo sobre el modelo base LiquidAI/LFM3-1.7B, desarrollado por harness-hub. Su objetivo es actuar como el modelo subyacente del agente Hermes de Nous Research en tareas de análisis de datos, donde el agente lee un enunciado, ejecuta herramientas de shell y Python contra ficheros de datos y responde; un verificador externo puntúa la respuesta.

El adaptador se ha entrenado con AsyncGRPO de TRL (variante asíncrona de GRPO) en entornos Harbor servidos por OpenEnv, con rollouts ejecutados en sandboxes de Hugging Face. Según la model card, esta versión resuelve 16,0 puntos porcentuales más de tareas que el modelo base en el conjunto principal de evaluación, con un 38% menos de llamadas a herramientas en las tareas que ambos resuelven.

Es relevante porque demuestra un patrón de entrenamiento por refuerzo agéntico de extremo a extremo sobre un modelo pequeño (1,7B parámetros) y porque el adaptador es ligero (0,1 GB en el repositorio) y se puede servir con vLLM o llama.cpp junto al modelo base. La licencia del adaptador hereda la del modelo base (LFM1.0, marcada como "other").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer LiquidAI/LFM3-1.7B (arquitectura exacta del base: no disponible en la informacion proporcionada) |
| Parametros totales | 1,7B en el modelo base; el adaptador LoRA tiene r=32, alpha=64 sobre todas las capas lineales (numero de parametros del adaptador: no disponible) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 131.072 tokens en la configuracion de vLLM indicada; Hermes requiere al menos 64.000 tokens |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (PEFT) y en GGUF F16 (repositorio LFM3-1.7B-hermes-GGUF); cuantizaciones del base: Q8_0 citada como ejemplo en la model card |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face, con enlace a la licencia del modelo base) |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF (adaptador F16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LiquidAI/LFM3-1.7B mediante LoRA con rango 32, alpha 64 y cobertura de todas las capas lineales. El entrenamiento utiliza AsyncGRPO (AsyncGRPO de TRL, marcado como experimental), una variante asíncrona de GRPO en la que los rollouts pueden quedar hasta 4 versiones de política por detrás. Cada rollout es una sesión completa de Hermes en un sandbox remoto: el agente interpreta la tarea, invoca herramientas de shell y Python sobre los ficheros de datos y emite una respuesta que un verificador puntúa.

La recompensa combina la métrica `correctness` del verificador (con retroceso a `reward`) y un bonus de eficiencia de herramientas con peso 0,1. Se entrenó durante 400 pasos con learning rate 1e-5, 8 rollouts por tarea, temperatura 0,8, hasta 17 llamadas al modelo y 600 segundos por rollout, y micro-lotes de hasta 65.536 tokens. El checkpoint publicado corresponde al paso 400 (final del run) y acumula 474 tareas SmolDataEnvs. El hardware de entrenamiento fueron 2 GPU NVIDIA H200 en HF Jobs: vLLM en una y los tres entrenadores (uno por harness) compartiendo la otra. Las llamadas a herramientas se filtraron con safeagents.

## Capacidades

- Razonamiento agéntico multi-paso dentro del harness Hermes: lectura de tareas, planificación y ejecución secuencial de herramientas.
- Ejecución de herramientas de shell y Python contra ficheros de datos en un sandbox remoto.
- Análisis de datos: interpretación de enunciados y ficheros, cálculo de métricas y respuesta verificable.
- Tool calling / function calling, con parsers `qwen3_coder` (herramientas) y `qwen3` (razonamiento) en la configuración de vLLM.
- Eficiencia de herramientas: reducción del 38% en llamadas a herramientas en las tareas resueltas por ambos modelos (89 tareas).
- Contexto largo: hasta 131.072 tokens en vLLM; Hermes exige un mínimo de 64.000.
- Capacidades multilingües: no disponible.
- Modo thinking: la configuración de vLLM usa un parser de razonamiento (`qwen3`), lo que sugiere soporte de etiquetas think en el base; no confirmado de forma explícita para el adaptador.

## Casos de uso

- Análisis de datos ad hoc con agente: el adaptador permite a Hermes responder preguntas como "¿qué región tuvo mayor crecimiento de ingresos en sales.csv?" leyendo el fichero y ejecutando Python, con menos pasos que el modelo base gracias al bonus de eficiencia.
- Automatización de informes sobre ficheros tabulares: sesiones que inspeccionan CSV, calculan agregados y devuelven una respuesta verificable, adecuadas para pipelines internos de reporting.
- Evaluación de agentes en entornos reproducibles: servir el adaptador con vLLM y el harness Hermes para comparar pas@1 y número de llamadas a herramientas frente al base en tareas Harbor.
- Prototipado de agentes de código y shell en sandbox: el modelo invoca herramientas de shell y Python, útil para experimentar con flujos de automatización antes de escalar a modelos mayores.
- Despliegue en hardware modesto: al ser un adaptador sobre un base de 1,7B, se puede servir con llama.cpp (GGUF Q8_0 más LoRA F16) en una sola GPU, lo que facilita pruebas locales de agentes.
- Investigación en RL agéntico: el adaptador y el script `examples/async_grpo_harbor` de TRL sirven como referencia para reproducir entrenamiento AsyncGRPO con LoRA sobre tareas verificables.
- Filtrado y limpieza de datos asistida por agente: sesiones que inspeccionan ficheros, detectan inconsistencias y responden con hallazgos, apoyándose en el contexto largo para ficheros de gran tamaño.

## Benchmarks y rendimiento

Evaluación con el harness Hermes, un intento por tarea a temperatura 0,8, emparejada contra el modelo base en las mismas tareas. Intervalo de confianza al 95%; las llamadas a herramientas se comparan en las tareas resueltas por ambos.

| Tareas | n | Modelo base | Adaptador (paso 400) | Diferencia (puntos) | Llamadas a herramientas |
|---|---|---|---|---|---|
| 150 tareas held-out de FineEnvs/SmolDataEnvs-harbor-train | 150 | 62,0% | 78,0% | +16,0 ± 7,0 | -38% (89 tareas) |
| 40 tareas held-out de harness-hub/traj2envs-rl | 40 | 25,0% | 17,5% | -7,5 ± 10,8 | -36% (6 tareas) |

La evaluación principal es la primera fila: tareas 1.000 en adelante, de dificultad fácil y media, no vistas en entrenamiento. En las tareas de repositorio traj2envs el adaptador no mejora al base; el checkpoint nunca vio esas tareas durante el entrenamiento, por lo que el resultado mide transferencia desde SmolDataEnvs. La versión GGUF no se ha reevaluado.

## Requisitos de hardware

- VRAM estimada: el modelo base es de 1,7B parámetros; en FP16 requiere aproximadamente 3,4 GB solo para pesos, más KV cache. El adaptador LoRA añade una fracción pequeña (repositorio de 0,1 GB). Con contexto de 131.072 tokens la KV cache domina el consumo y exige GPUs de datacenter.
- GPU recomendadas: la model card cita 2× NVIDIA H200 para el entrenamiento (vLLM en una, entrenadores en la otra). Para inferencia con contexto completo de 131k se recomienda A100/H100/H200; con contexto reducido (64k o menos) cabría en GPUs de 24-48 GB.
- GPU de consumo: viable con llama.cpp usando el GGUF Q8_0 del base más el LoRA F16 y contexto moderado; el contexto de 65.536 tokens usado en el ejemplo de llama.cpp requiere VRAM adicional significativa.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 32`, `--enable-auto-tool-choice`, parsers `qwen3_coder` y `qwen3`, `--trust-remote-code` y `--max-model-len 131072`. Alternativa con llama.cpp (`llama serve` con `--lora` y `-c 65536`). En el momento del entrenamiento, LFM3 no estaba soportado por una release de vLLM; se usó un commit concreto (`fac2ce2eb3633c44a104a66dbb30d0e6c7f4493e`) más ficheros de un fork (`atmikshetty/vllm@5f67fbc`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-hermes (este) | 1,7B + LoRA r=32 | 131.072 (vLLM) | 78,0% en 150 tareas SmolDataEnvs held-out; 17,5% en traj2envs | lfm1.0 | Hugging Face (safetensors y GGUF) |
| LiquidAI/LFM3-1.7B (base) | 1,7B | 131.072 (misma configuracion) | 62,0% en SmolDataEnvs; 25,0% en traj2envs | lfm1.0 | Hugging Face |
| Otros adaptadores agénticos de 1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa relevante es contra el modelo base, ya que la model card no incluye comparaciones con otros adaptadores o modelos de tamaño similar. Los datos de la tabla proceden de la evaluación emparejada publicada por el autor.

## Limitaciones y advertencias

- Evaluación pequeña: 150 tareas dejan el intervalo de confianza al 95% de la diferencia pas@1 emparejada en ±7,0 puntos.
- Una sola familia de tareas: entrenamiento y evaluación principal se centran en análisis de datos; en las tareas de repositorio traj2envs no mejora al base (-7,5 ± 10,8 puntos).
- Un solo harness: el adaptador se entrenó con los prompts y herramientas de Hermes; con otro agente se espera un comportamiento igual o peor que el base.
- La versión GGUF no se ha reevaluado, por lo que su rendimiento no está verificado.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo responde a preguntas sobre datos y puede producir respuestas incorrectas que el verificador no detecte en producción.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Licencia: LFM1.0 (etiquetada como "other"); es necesario revisar las restricciones de uso comercial del modelo base antes de desplegar en producción.
- Dependencia de versiones: el soporte de LFM3 en vLLM requería en el momento del entrenamiento un commit y ficheros de un fork; conviene verificar la compatibilidad con la release actual.
- Requisito de contexto: Hermes necesita al menos 64.000 tokens, lo que limita el despliegue en GPUs con poca VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/LFM3-1.7B-hermes
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- GGUF del adaptador: https://huggingface.co/harness-hub/LFM3-1.7B-hermes-GGUF
- GGUF del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-harbor-train
- Dataset de evaluación traj2envs: https://huggingface.co/datasets/harness-hub/traj2envs-rl
- Hermes Agent (Nous Research): https://github.com/NousResearch/hermes-agent
- Harbor: https://github.com/laude-institute/harbor
- OpenEnv: https://github.com/huggingface/OpenEnv
- safeagents: https://github.com/huggingface/safeagents
- Script de entrenamiento AsyncGRPO en TRL: https://github.com/huggingface/trl/tree/main/examples/async_grpo_harbor
- Documentación de AsyncGRPO en TRL: https://huggingface.co/docs/trl/main/en/async_grpo_trainer
- Fork de vLLM con soporte LFM3: https://github.com/atmikshetty/vllm/tree/5f67fbcbb2336b0e551c0df2b4c0eb51b030c553
