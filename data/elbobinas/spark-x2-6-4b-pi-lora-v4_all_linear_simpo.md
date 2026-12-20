# elbobinas/Spark-X2.6-4B-pi-lora-v4_all_linear_simpo

## Resumen

Spark-X2.6-4B-pi-lora-v4_all_linear_simpo es un adaptador LoRA (PEFT) sobre el modelo base XHToken/Spark-X2.6-4B, publicado por el usuario elbobinas. Su propósito es especializar un modelo de 4.1B parámetros para actuar como agente de programación dentro del harness Pi, con soporte para las herramientas `read`, `bash`, `edit` y `write`. El adaptador se entrena en dos fases: una primera de SFT con destilación de trayectorias rechazadas y una segunda de optimización de preferencias con SimPO enmascarado.

El modelo resuelve un problema concreto: hacer que un LLM pequeño ejecute tareas multi-turno de agente de código de forma fiable, sin quedarse atascado en el primer turno y sin la deriva de longitud típica de DPO estándar. Según la evaluación del autor en 10 tareas retenidas, mejora el reward medio un 62% respecto al modelo base (0.5378 frente a 0.3319) y elimina los atascos de un turno (0/10 frente a 5/10 del base). Es relevante porque demuestra que un ajuste fino bien diseñado (enmascarado y normalizado por longitud) puede convertir un modelo de 4B en un agente de código utilizable en entornos reales con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Spark-X2.6-4B, 36 capas); adaptador LoRA sobre proyecciones lineales |
| Parametros totales | 4.1B en el modelo base; adaptador LoRA con 0.78% de parametros entrenables (r=16, alpha=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 10,240 tokens en SFT; 16,384 tokens en evaluacion con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (GGUF) reportado en evaluacion; otras no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); GGUF (Q4_K_M) para llama.cpp |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base XHToken/Spark-X2.6-4B, un transformer de 4.1B parámetros y 36 capas. La configuración LoRA usa r=16, lora_alpha=32 y lora_dropout=0.05 sobre las seis proyecciones lineales (`q_k_v_proj`, `out_proj`, `g_proj`, `gate_proj`, `up_proj`, `down_proj`), lo que supone un 0.78% de parámetros entrenables. El entrenamiento se divide en dos etapas: primero SFT con destilación de trayectorias filtradas por recompensa (reward >= 1.0), pérdida solo en tokens del asistente (`assistant_only_loss`) y contexto de 10,240 tokens; después SimPO enmascarado con 90 pares (chosen, rejected) verificados fuera del conjunto de evaluación.

La innovación técnica principal está en la segunda etapa: SimPO con log-probabilidades normalizadas por longitud (1/|y|), un ancla NLL/SFT con α=0.2 y una máscara exacta de tokens solo para el asistente (m_t=0 en salidas de `bash` y `tool`). Los hiperparámetros son β=2.0, γ=0.5, α=0.2, lr=5e-6 con decaimiento coseno y 10% de warmup, 1 época, batch efectivo de 8 y PagedAdamW8bit. Según el autor, esto corrige el colapso por sesgo de longitud del DPO estándar, que redujo el reward a 0.1347 con 4/10 timeouts.

## Capacidades

- Generación de texto y razonamiento multi-turno en tareas de agente de programación.
- Tool calling y function calling para el harness Pi: `read`, `bash`, `edit`, `write`.
- Ejecución de agentes multi-paso con planificación y corrección de errores dentro de sandboxes E2B.
- Capacidad de código: inspección de ficheros, edición y ejecución de comandos shell.
- Multilingüe: no; el modelo está entrenado solo en inglés.
- Modo de razonamiento: el servidor llama.cpp se lanza con `--no-reasoning-preserve`, lo que sugiere soporte de etiquetas think en el modelo base, aunque el adaptador está orientado a ejecución directa de herramientas.
- Visión y audio: no disponible.

## Casos de uso

- Agente de programación en sandbox: el modelo gestiona ciclos de lectura, edición y ejecución de comandos dentro de un harness tipo Pi, con 16,384 tokens de contexto para mantener el estado de la tarea entre turnos.
- Automatización de tareas de mantenimiento de repositorios: listar ficheros, inspeccionar READMEs y aplicar cambios concretos mediante `edit` y `write`, con temperatura baja (0.2) para reducir variabilidad.
- Integración en pipelines de CI/CD como asistente de corrección: el modelo puede diagnosticar fallos de build ejecutando `bash` y proponer parches, gracias a su entrenamiento con trayectorias verificadas.
- Evaluación de agentes en entornos controlados: sirve como referencia para comparar harnesses (Pi, Harbor) y configuraciones de cuantización en tareas de código reproducibles.
- Despliegue local en hardware modesto: con cuantización Q4_K_M y llama.cpp cabe en GPUs de consumo, lo que permite ejecutar un agente de código sin depender de APIs externas.
- Investigación en optimización de preferencias: el recetario SimPO enmascarado con ancla NLL es reproducible y sirve como base para experimentos con otros modelos pequeños.
- Generación de scripts de shell y edición de ficheros de configuración: el entrenamiento con `bash` y `edit` lo hace adecuado para tareas de automatización de infraestructura.

## Benchmarks y rendimiento

Evaluación en vivo con Q4_K_M GGUF dentro de Pi + sandboxes E2B (llama.cpp b13373, temp=0.2, ctx=16384) sobre 10 tareas retenidas de `harness-hub/traj2envs-rl` (tareas 240..249):

| Modelo (Q4_K_M) | ok=True | Atascos 1 turno | Timeouts | Perfect (reward=1.0) | Reward medio | vs. Base |
|---|---:|---:|---:|---:|---:|---:|
| Spark-X2.6-4B (Base) | 5/10 | 5/10 | 0/10 | 2/10 | 0.3319 | — |
| v1 (ctx=2048, full-seq loss) | 8/10 | 1/10 | 1/10 | 0/10 | 0.2914 | −12% |
| v3 SFT (all_linear, assistant_only_loss) | 9/10 | 0/10 | 1/10 | 3/10 | 0.5082 | +53% |
| v3 SFT + DPO estándar (sin máscara ni normalización) | 6/10 | 0/10 | 4/10 | 1/10 | 0.1347 | −59% |
| v4 SFT + SimPO enmascarado (este modelo) | 9/10 | 0/10 | 1/10 | 2/10 | 0.5378 | +62% |

Mejoras cualitativas reportadas: la tarea 247 se resuelve con reward=1.0 en 14 turnos (180s) frente a 37 turnos (389s) de v3 SFT; la tarea 245 pasa de 0.5556 en 29 turnos a 0.6111 en 18 turnos; la tarea 241 mejora de 0.5263 a 0.6316; la tarea 242 pasa de 0.0000 a 0.0769.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información; para un modelo de 4.1B en Q4_K_M se sitúa típicamente alrededor de 3-4 GB de pesos, más overhead de contexto (16,384 tokens).
- GPU recomendadas: no especificadas por el autor; el despliegue reportado usa llama.cpp con `-ngl 99` (offload completo a GPU) y Q4_K_M.
- Cabe en GPU de consumo: sí, con Q4_K_M y contexto de 16K es viable en GPUs de 8 GB o superiores; no se confirma modelo concreto.
- Opciones de despliegue: llama.cpp (>= b13373) con `llama-server --jinja --no-reasoning-preserve -c 16384 -ngl 99 --temp 0.2`; transformers 4.57.1 + peft para cargar el adaptador sobre el base.
- Latencia y throughput: no disponibles como cifras agregadas; las trayectorias de ejemplo muestran 180s para 14 turnos y 259s para 18 turnos en sandbox.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Reward medio (10 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B (Base) | 4.1B | no disponible | 0.3319 | no disponible | Hugging Face |
| v3 SFT (all_linear) | 4.1B + LoRA | 10,240 | 0.5082 | no disponible | Hugging Face (del mismo autor) |
| v3 SFT + DPO estándar | 4.1B + LoRA | 10,240 | 0.1347 | no disponible | Hugging Face (del mismo autor) |
| Este modelo (v4 SimPO enmascarado) | 4.1B + LoRA | 10,240 (SFT) / 16,384 (eval) | 0.5378 | no disponible | Hugging Face |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks se miden sobre solo 10 tareas retenidas (240..249); el autor recomienda una evaluación de 30 tareas (240..269) para reducir la varianza.
- El adaptador está optimizado específicamente para el harness Pi (`read`, `bash`, `edit`, `write`); su comportamiento fuera de ese harness no está validado.
- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Riesgo de alucinación inherente a modelos de 4B; el entrenamiento con trayectorias verificadas reduce pero no elimina este riesgo.
- Un 1/10 de timeouts persiste en la evaluación, lo que indica que el agente puede quedarse colgado en algunas tareas.
- El adaptador requiere cargar el modelo base XHToken/Spark-X2.6-4B con `trust_remote_code=True`, lo que implica ejecutar código remoto.
- La evaluación se realizó con cuantización Q4_K_M; el rendimiento en otras cuantizaciones o en bf16 no está reportado.
- El modelo base tiene 36 capas y 4.1B parámetros; el contexto efectivo en producción puede degradarse más allá de los 10,240 tokens de entrenamiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/elbobinas/Spark-X2.6-4B-pi-lora-v4_all_linear_simpo
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Dataset de evaluación/entrenamiento: https://huggingface.co/datasets/harness-hub/traj2envs-rl
- Dataset de entrenamiento: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-harbor-train
