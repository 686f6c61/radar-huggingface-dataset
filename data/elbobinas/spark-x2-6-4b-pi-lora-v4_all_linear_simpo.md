# elbobinas/Spark-X2.6-4B-pi-lora-v4_all_linear_simpo

## Resumen

Spark-X2.6-4B-pi-lora-v4_all_linear_simpo es un adaptador LoRA para el modelo base XHToken/Spark-X2.6-4B (4.1B parámetros, 36 capas), desarrollado por elbobinas y especializado en el harness de agente de programación Pi, que expone las herramientas `read`, `bash`, `edit` y `write`. El adaptador convierte un modelo conversacional generalista en un agente de código capaz de ejecutar tareas multi-turno dentro de entornos aislados (sandboxes E2B) sin bloquearse en el primer turno.

Se construye en dos etapas: primero un ajuste supervisado con destilación de trayectorias filtradas por recompensa (`v3_all_linear`, con `assistant_only_loss` y contexto de 10.240 tokens) y después una optimización de preferencias con SimPO enmascarado (`v4_simpo`) sobre 90 pares verificados `(chosen, rejected)`. El resultado es un incremento del 62 % en recompensa media frente al modelo base en la evaluación Harbor (0,5378 frente a 0,3319), eliminando los bloqueos de un turno (0/10 frente a 5/10 del base).

Es relevante ahora porque demuestra una receta de post-entrenamiento reproducible para agentes de código: SimPO con normalización por longitud, anclaje NLL (`α=0,2`) y máscara exacta de tokens del asistente evita el colapso por sesgo de longitud que sufrió un DPO estándar (-59 %). El repositorio del adaptador ocupa 0,1 GB y se distribuye en formato PEFT/safetensors, con cuantizaciones GGUF Q4_K_M empleadas en las evaluaciones publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Spark-X2.6-4B, 36 capas; adaptador LoRA sobre 6 proyecciones lineales) |
| Parámetros totales | 4,1B (modelo base); adaptador LoRA con 0,78 % de parámetros entrenables |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 10.240 tokens durante SFT; `ctx=16384` en la evaluación GGUF |
| Tipos de cuantización | GGUF Q4_K_M (usada en evaluación); otras no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF (Q4_K_M en la evaluación publicada) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre XHToken/Spark-X2.6-4B mediante LoRA con rango `r=16`, `lora_alpha=32` y `lora_dropout=0,05` en las seis proyecciones lineales (`q_k_v_proj`, `out_proj`, `g_proj`, `gate_proj`, `up_proj`, `down_proj`), lo que supone un 0,78 % de parámetros entrenables. La primera etapa (SFT) realizó destilación de trayectorias con muestreo por rechazo (recompensa ≥ 1,0) con pérdida restringida a tokens del asistente (`assistant_only_loss`) y ventana de 10.240 tokens, sobre los conjuntos `harness-hub/traj2envs-rl` y `FineEnvs/SmolDataEnvs-harbor-train`.

La segunda etapa aplicó SimPO enmascarado sobre 90 pares `(chosen, rejected)` estrictamente fuera del conjunto de evaluación (`traj2envs < 240`, `smoldata < 5000`). La pérdida combina el objetivo de preferencia con normalización por longitud (`1/|y|`), un margen `γ=0,5`, `β=2,0`, un anclaje NLL/SFT con `α=0,2` y una máscara exacta `m_t = 0` sobre todas las salidas `bash`/`tool`, de modo que la señal solo recae sobre tokens del asistente. Hiperparámetros: `lr=5e-6` con decaimiento coseno y 10 % de warmup, 1 época, tamaño de lote efectivo 8 y `PagedAdamW8bit`.

## Capacidades

- Generación de texto conversacional orientada a tareas de programación.
- Uso de herramientas (tool calling) mediante el harness Pi: `read`, `bash`, `edit`, `write`.
- Ejecución de agentes multi-turno con pasos encadenados dentro de sandboxes E2B.
- Reducción de bloqueos: 0/10 bloqueos de un turno en evaluación, frente a 5/10 del base.
- Ejecución más concisa: en la tarea 247 resolvió con recompensa 1,0 en 14 turnos (180 s) frente a 37 turnos (389 s) de `v3` SFT.
- Capacidad multilingüe limitada al inglés.
- Compatible con `transformers` + `peft` (`transformers==4.57.1`) y con `llama-server` (llama.cpp ≥ b13373).

## Casos de uso

- Agente de programación autónomo en entornos aislados: el adaptador está entrenado para emitir llamadas `read`/`bash`/`edit`/`write` encadenadas, lo que permite ejecutar tareas de parcheo de repositorio dentro de un sandbox E2B con 16.384 tokens de contexto.
- Automatización de pipelines de corrección de código: enviar un repositorio y una descripción de bug al harness y dejar que el agente inspeccione archivos y aplique cambios con precisión (recompensa media 0,5378 frente a 0,3319 del base en tareas retenidas).
- Evaluación de agentes en CI: usar el modelo como baseline en suites tipo Harbor con tareas de `traj2envs-rl`, ejecutando con `llama-server` Q4_K_M en GPU única.
- Asistente de terminal para tareas de mantenimiento: listar archivos, leer `README.md` y aplicar ediciones puntuales; el modelo mantiene la coherencia multi-turno gracias al entrenamiento con máscara de tokens de herramienta.
- Investigación en optimización de preferencias: el repositorio documenta la receta SimPO enmascarada con anclaje NLL, útil como referencia reproducible para evitar el colapso por sesgo de longitud en post-entrenamiento de agentes.
- Despliegue ligero en hardware consumer: con GGUF Q4_K_M y `-ngl 99`, el modelo de 4,1B puede servirse como servidor local de agente para desarrollo en una estación de trabajo.

## Benchmarks y rendimiento

Evaluación live en Harbor con Pi + sandboxes E2B (`llama.cpp b13373`, Q4_K_M, `temp=0,2`, `ctx=16384`) sobre 10 tareas retenidas (`traj2envs-rl`, tareas 240–249):

| Modelo (Q4_K_M) | ok=True | Bloqueos 1 turno | Timeouts | Reward 1.0 | Recompensa media | vs. base |
|---|---:|---:|---:|---:|---:|---:|
| Spark-X2.6-4B (base) | 5/10 | 5/10 | 0/10 | 2/10 | 0,3319 | — |
| v1 (`ctx=2048`, full-seq loss) | 8/10 | 1/10 | 1/10 | 0/10 | 0,2914 | -12 % |
| v3 SFT (`all_linear`, `assistant_only_loss`) | 9/10 | 0/10 | 1/10 | 3/10 | 0,5082 | +53 % |
| v3 SFT + DPO estándar (sin máscara, sin normalización) | 6/10 | 0/10 | 4/10 | 1/10 | 0,1347 | -59 % |
| **v4 SFT + SimPO enmascarado (este modelo)** | **9/10** | **0/10** | **1/10** | **2/10** | **0,5378** | **+62 %** |

Mejoras por tarea respecto a `v3` SFT: tarea 247 con recompensa 1,0 en 14 turnos (180 s) frente a 37 turnos (389 s); tarea 245 de 0,5556 (29 turnos, 565 s) a 0,6111 (18 turnos, 259 s); tarea 241 de 0,5263 a 0,6316; tarea 242 de 0,0000 a 0,0769. El autor recomienda una evaluación de 30 tareas (240–269) para menor varianza.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 4,1B parámetros; no se proporcionan cifras explícitas de VRAM en la información disponible. Con cuantización Q4_K_M la huella de pesos es de aproximadamente 2–3 GB, sin contar el contexto.
- GPU recomendadas: no disponibles en la información proporcionada. La evaluación publicada se ejecutó con `llama.cpp` con `-ngl 99`, sin especificar modelo de GPU.
- Cabida en GPU consumer: probablemente sí con Q4_K_M y `ctx=16384` en GPUs consumer con 8 GB o más, pero no se confirma en la documentación disponible.
- Despliegue: `transformers` + `peft` (bf16) y `llama-server` con GGUF Q4_K_M (`>= b13373`, `--jinja --no-reasoning-preserve -c 16384 --temp 0,2`); otras opciones no disponibles.
- Latencia y throughput: en la evaluación live se registran tiempos por tarea (por ejemplo, 180 s en la tarea 247 con 14 turnos y 259 s en la tarea 245 con 18 turnos); no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Base / parámetros | Contexto | Recompensa media Harbor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B (base) | 4,1B, 36 capas | no disponible | 0,3319 | no disponible | Hugging Face |
| v3 SFT (`all_linear`) | mismo base | 10.240 tokens | 0,5082 | no disponible | checkpoint interno del autor, no publicado como modelo separado |
| v3 SFT + DPO estándar | mismo base | 10.240 tokens | 0,1347 | no disponible | checkpoint interno del autor |
| v4 SFT + SimPO enmascarado (este) | 4,1B + LoRA r=16 | 10.240 (SFT), 16.384 (eval) | 0,5378 | no disponible | Hugging Face |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (adaptadores LoRA para harness de agentes de código de 4B).

## Limitaciones y advertencias

- El adaptador está optimizado exclusivamente para el harness Pi (`read`, `bash`, `edit`, `write`) y su comportamiento fuera de ese contrato de herramientas no está validado.
- Idioma: solo inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Los benchmarks se basan en 10 tareas retenidas; la variación estadística es alta y el propio autor recomienda 30 tareas para menor varianza.
- Riesgo de alucinación de comandos y ediciones en tareas fuera de la distribución de entrenamiento no evaluada.
- Licencia no disponible: no se puede asumir permiso para uso comercial ni redistribución.
- El proceso de post-entrenamiento se midió con GGUF Q4_K_M y `llama.cpp`; los resultados en bf16 o con otros motores de inferencia no se han publicado.
- Al ser un adaptador LoRA, requiere cargar el modelo base XHToken/Spark-X2.6-4B con `trust_remote_code=True`, lo que implica ejecutar código remoto.
- Dependencia de la plantilla de chat del base y de la opción `--no-reasoning-preserve` en llama.cpp; cambios en el formato de prompts pueden degradar los resultados.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/elbobinas/Spark-X2.6-4B-pi-lora-v4_all_linear_simpo
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Dataset de trayectorias: https://huggingface.co/datasets/harness-hub/traj2envs-rl
- Dataset de entrenamiento Harbor: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-harbor-train
