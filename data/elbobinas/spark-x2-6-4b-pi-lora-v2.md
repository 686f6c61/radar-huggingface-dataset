# elbobinas/Spark-X2.6-4B-pi-lora-v2

## Resumen

Spark-X2.6-4B-pi-lora-v2 es un adaptador LoRA publicado por elbobinas (Alberto Bernal) sobre el modelo base XHToken/Spark-X2.6-4B, un transformer de 4.000 millones de parametros con arquitectura propietaria `spark2_5`. El adaptador no es un modelo independiente: es un conjunto de pesos PEFT que se carga encima del base para especializarlo en la operacion fiable dentro de Pi, un harness de agente de codigo, siguiendo el patron de `harness-hub/LFM3-1.7B-pi`.

La relevancia practica del adaptador esta en su metodo de entrenamiento: SFT con destilacion de trayectorias verificadas (reward >= 1.0 en sandboxes Harbor/E2B) generadas por un modelo profesor (DeepSeek v4.1 Flash) dentro del harness Pi, en lugar de RL online. El resultado medido en la validacion held-out es una reduccion de la perdida de 2,2572 (base) a 0,9765 (adaptador), y en evaluacion viva sobre tareas 240-249 del dataset `traj2envs-rl` la version v1 paso de 4/10 a 8/10 tareas completadas multi-turno.

El modelo esta pensado para desarrolladores que despliegan agentes de codigo locales con modelos pequenos: el adaptador se distribuye en formato PEFT (safetensors) y existe una variante fusionada en GGUF Q4_K_M para `llama.cpp` b10828+, lo que permite ejecutarlo en GPU de consumo. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `spark2_5` (modelo base XHToken/Spark-X2.6-4B); el adaptador es LoRA sobre capas lineales (excluyendo `lm_head`) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA usa r=8, lora_alpha=16 (tamano del repo: 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 10.240 tokens en entrenamiento (`max_length`); la configuracion de `llama-server` de ejemplo usa `-c 16384` |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion durante entrenamiento; GGUF Q4_K_M para inferencia con `llama.cpp`; bf16/fp16 con `transformers` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/LoRA en safetensors (repo de 0,1 GB); variante fusionada GGUF Q4_K_M |

## Arquitectura y entrenamiento

El modelo base XHToken/Spark-X2.6-4B emplea una arquitectura denominada `spark2_5` con un `modeling_spark.py` personalizado que exige `transformers==4.57.1` y `trust_remote_code=True`. El adaptador es un LoRA de rango 8 y alpha 16 aplicado a todas las capas lineales salvo `lm_head`, con dropout 0,05, entrenado en QLoRA 4-bit (NF4, doble cuantizacion, computo en bfloat16) con `SFTTrainer` de TRL, `peft` y `bitsandbytes`.

Los datos de entrenamiento son trayectorias multi-turno generadas dentro del harness Pi en sandboxes E2B via OpenEnv/Harbor, usando DeepSeek v4.1 Flash como profesor. Se usaron las tareas 0-239 de `harness-hub/traj2envs-rl` (240-269 reservadas para evaluacion) y las tareas 0-299 de `FineEnvs/SmolDataEnvs-harbor-train`. Solo se conservaron rollouts con `ok == True` y `reward >= 1.0`, filtrados a <= 10.240 tokens con el tokenizador del base y divididos 90/10 con semilla 42 (29 trayectorias de validacion). Hiperparametros: 3 epocas, learning rate 3e-5 con schedule coseno y warmup 0,05, batch efectivo 8 (1 por dispositivo, 8 pasos de acumulacion), optimizador `paged_adamw_8bit`, `load_best_model_at_end=True` por `eval_loss`. Entrenado en una A100 40GB. La v2 reduce el rango (r=8 frente a r=16 en v1) y el learning rate (3e-5 frente a 1e-4) y amplia el contexto a 10.240 tokens para no erosionar la capacidad de codigo del base.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat.
- Ejecucion de tareas de agente de codigo multi-turno dentro del harness Pi: listar ficheros, editar codigo, ejecutar comandos y depurar.
- Tool calling / function calling en formato OpenAI, con normalizacion de `tool_call.function.arguments` de string JSON a dict antes de `apply_chat_template`.
- Razonamiento multi-paso acotado a trayectorias de hasta 10.240 tokens.
- Capacidad de codigo heredada del modelo base Spark-X2.6-4B.
- No dispone de vision, audio ni modo de razonamiento explicito (etiquetas think) segun la informacion disponible.

## Casos de uso

- Agente de codigo local en IDE: el adaptador se carga sobre Spark-X2.6-4B y se conecta a Pi apuntando a un servidor `llama-server` local con GGUF Q4_K_M; el modelo sigue instrucciones del harness y encadena ediciones y ejecuciones de comandos en varios turnos.
- Automatizacion de tareas de mantenimiento de repositorios: el adaptador fue entrenado con trayectorias verificadas por tests ocultos, por lo que es adecuado para tareas con criterio de exito comprobable (arreglar un test, actualizar dependencias) dentro de un sandbox.
- Evaluacion de agentes en entornos aislados: al estar especializado en el harness Pi y en sandboxes E2B, sirve como modelo de referencia para comparar politicas de agente en pipelines de evaluacion continua.
- Despliegue en portatil o estacion de trabajo con GPU de consumo: con Q4_K_M el modelo ocupa aproximadamente 2,5-3 GB de VRAM y puede servirse con `llama-server -ngl 99`, permitiendo un agente de codigo sin dependencia de la nube.
- Generacion asistida de scripts y comandos de shell: la combinacion de tool calling y contexto de 10K tokens permite mantener el historial de comandos previos y sus salidas dentro de la ventana.
- Prototipado de harness propios: el adaptador documenta el formato de chat y las convenciones de tool calls esperadas por Pi, por lo que sirve como plantilla para entrenar adaptadores equivalentes sobre otros modelos base.
- Fine-tuning incremental: al ser un LoRA PEFT, se puede seguir entrenando o fusionar con el base para experimentar con nuevas trayectorias sin reentrenar los 4B completos.

## Benchmarks y rendimiento

Perdida de validacion sobre el 10% held-out de trayectorias Pi verificadas:

| Modelo | val_loss | Delta |
|---|---:|---:|
| XHToken/Spark-X2.6-4B (base) | 2,2572 | — |
| Spark-X2.6-4B-pi-lora (v2) | 0,9765 | -1,2807 |

Evaluacion viva en Harbor (`traj2envs-rl`, tareas held-out 240-249, Pi + E2B, Q4_K_M):

| Modelo | Completado multi-turno (ok=True) | Turn-1 Stalls | Mean Reward |
|---|---:|---:|---:|
| Spark-X2.6-4B (base, Q4_K_M) | 4/10 (40%) | 5/10 | 0,332 |
| Spark-X2.6-4B-pi-lora (v1, Q4_K_M, T4 2K) | 8/10 (80%) | 1/10 | 0,292 |
| Spark-X2.6-4B-pi-lora (v2, Q4_K_M, A100 10K) | TBD | TBD | TBD |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. La evaluacion viva de la v2 estaba pendiente en el momento de publicar la model card.

## Requisitos de hardware

- VRAM estimada: ~8 GB en bf16 para el base de 4B; ~2,5-3 GB con GGUF Q4_K_M. El adaptador LoRA anade menos de 0,1 GB.
- GPU de entrenamiento usada: 1x NVIDIA A100 40GB (Colab Pro) con QLoRA 4-bit.
- GPU recomendadas para inferencia: cualquier GPU con >= 6 GB de VRAM para Q4_K_M (RTX 3060, RTX 4060, RTX 4070, RTX 4090); A100/H100 solo necesarias para bf16 con contexto largo o entrenamiento.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M en GPUs de 6-8 GB; en bf16 requiere ~10 GB con overhead de contexto.
- Opciones de despliegue: `llama.cpp` b10828+ (soporte nativo `spark2_5`, `llama-server` con `--jinja`), `transformers` 4.57.1 + `peft` con `trust_remote_code=True`. No hay soporte documentado para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card recomienda `temperature=0.2` y `top_k=50` (el `generation_config.json` del base trae `top_k: -1`, que debe sobrescribirse).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-pi-lora-v2 | 4B (base) + LoRA r=8 | 10.240 en entrenamiento | SFT sobre trayectorias Pi verificadas | Apache 2.0 | Hugging Face (repo PEFT + GGUF) |
| XHToken/Spark-X2.6-4B (base) | 4B | no disponible | Modelo base de codigo y chat | Apache 2.0 | Hugging Face |
| harness-hub/LFM3-1.7B-pi | 1,7B | no disponible | RL online (Async-GRPO) en harness Pi | no disponible | Hugging Face |
| Spark-X2.6-4B-pi-lora (v1) | 4B (base) + LoRA r=16 | 2.048 en entrenamiento | SFT sobre trayectorias Pi (version anterior) | Apache 2.0 | Hugging Face |

La comparativa directa con el base muestra la ganancia del adaptador en val_loss (-1,2807) y en tasa de finalizacion multi-turno (40% a 80% en v1). Frente a LFM3-1.7B-pi, el modelo de elbobinas es mas grande y usa SFT en lugar de RL online; no hay datos publicados para comparar ambos en las mismas tareas.

## Limitaciones y advertencias

- Entrenamiento solo con SFT (sin RL online): tareas multi-turno que superen los 10K tokens o requieran exploracion profunda pueden degradarse; la propia model card sugiere una etapa posterior de RL.
- Sesgos: no se documentan analisis de sesgo; el dataset de entrenamiento son trayectorias de codigo en ingles generadas por un profesor, por lo que el adaptador puede heredar sesgos del profesor y del base.
- Riesgo de alucinacion: no cuantificado; en tareas de agente el riesgo se manifiesta como llamadas a herramientas inexistentes o comandos erroneos, mitigado parcialmente por el filtrado a trayectorias con reward >= 1.0.
- Idioma: solo ingles; no hay evaluacion en castellano ni en otros idiomas.
- Carga en 4-bit con `transformers`: `modeling_spark.py` castea `hidden_states` con `self.mlp.gate_proj.weight.dtype`, que es `torch.uint8` bajo `bitsandbytes` 4-bit; hay que proteger ese cast con `.is_floating_point` o usar bf16/fp16 o el GGUF fusionado.
- Dependencia de version: requiere `transformers==4.57.1` y `llama.cpp` b10828+; versiones distintas pueden no cargar el modelo.
- Normalizacion de tool calls: `tool_call.function.arguments` debe convertirse de string JSON a dict antes de `apply_chat_template`.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento tienen sus propias condiciones que deben verificarse por separado.
- El adaptador esta acoplado al harness Pi: fuera de ese formato de chat y convenciones de herramientas su rendimiento puede caer al del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elbobinas/Spark-X2.6-4B-pi-lora-v2
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Modelo de referencia inspirador: https://huggingface.co/harness-hub/LFM3-1.7B-pi
- Dataset de trayectorias: https://huggingface.co/datasets/harness-hub/traj2envs-rl
- Dataset de entornos: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-harbor-train
- Perfil del autor: https://huggingface.co/elbobinas
- Listado de modelos del autor: https://huggingface.co/elbobinas/models
