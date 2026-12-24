# Mye0n9/DFlash-CT-b14-ep3

## Resumen

DFlash-CT-b14-ep3 es un modelo borrador (*draft model*) para decodificacion especulativa, desarrollado por el usuario Mye0n9 en el marco del estudio LongDSpec sobre borradores de denoising multi-paso. Se trata de un ajuste fino (*fine-tune*) del modelo `deepseek-ai/dflash_qwen3_8b_block7`, disenado para acelerar la inferencia de `Qwen/Qwen3-8B` como modelo objetivo. Su funcion no es generar respuestas de forma autonoma, sino proponer bloques de tokens candidatos que el modelo objetivo valida, reduciendo el numero de pasos de decodificacion.

El modelo pertenece a la categoria de *diffusion drafter*: predice bloques completos mediante un proceso de denoising con bloques de tamano 14 y un parametro gamma de 8.0. La variante "ContinueTrain" (CT) es un control experimental del estudio DFlash-PM, entrenada con los mismos datos, pasos, semilla e hiperparametros que la variante principal, pero con `p_full = 1`, es decir, utilizando unicamente la tarea all-[MASK] publicada. El modelo base tiene 2.293.286.144 parametros y el repositorio ocupa 27,5 GB.

Su relevancia radica en que la decodificacion especulativa es una de las tecnicas mas extendidas para acelerar la inferencia de LLM sin degradar la calidad de salida, y este borrador esta especificamente entrenado para el ecosistema Qwen3-8B, un modelo muy utilizado en despliegues de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion drafter (borrador de denoising multi-paso) para decodificacion especulativa; modelo base Qwen3 |
| Parametros totales | 2.293.286.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un *diffusion drafter* de denoising multi-paso que actua como borrador en un esquema de decodificacion especulativa con `Qwen/Qwen3-8B` como modelo objetivo. Recibe como entrada los *hidden states* de 5 capas del modelo objetivo y genera bloques de tokens candidatos de tamano 14 (`block_size = 14`), con `gamma = 8.0`. Segun la model card, es un reemplazo directo (*drop-in replacement*) del borrador DFlash publicado, cargable mediante `Qwen3DSparkModel.from_pretrained` de DeepSpec.

El entrenamiento se realizo sobre prompts de `mlabonne/open-perfectblend` (conversaciones user-first, deduplicadas y decontaminadas con 8-gramas contra MT-Bench, GSM8K, HumanEval, MATH-500 y MBPP), con respuestas regeneradas por Qwen3-8B en modo no-thinking (temperatura 0,7, top-p 0,8, top-k 20, maximo 4096 tokens). Los hiperparametros clave incluyen `p_full = 1.0` (solo tarea all-[MASK]), `self_share = 0.0`, `self_kmax = 4`, `self_rule = conf`, `loss_visible = False`, `wrong_weight = 1.0`, `accum = 16`, `micro_batch = 1`, `max_batch_tokens = 16384`, `lr = 0.0001`, `warmup = 0.04`, 3 epocas, semilla 20261118 y 18567 pasos ejecutados en una unica RTX PRO 6000. La evaluacion se realizo cada 200 pasos sobre 64 secuencias held-out y 64 secuencias fijas de entrenamiento.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa con Qwen3-8B como modelo objetivo.
- Denoising multi-paso de bloques de 14 tokens con parametro gamma de 8.0.
- Consumo de *hidden states* de 5 capas del modelo objetivo como entrada.
- Reemplazo directo del borrador DFlash original mediante la API `Qwen3DSparkModel.from_pretrained`.
- No es un modelo de proposito general: no genera respuestas finales, no soporta tool calling, no tiene modo thinking ni capacidades multimodales.
- Soporte multilingue: no disponible (depende del modelo objetivo y de los datos de entrenamiento, que son en su mayoria en ingles).

## Casos de uso

- Aceleracion de inferencia de Qwen3-8B en produccion: el borrador propone bloques de hasta 14 tokens que el modelo objetivo valida en paralelo, reduciendo el numero de pasos de decodificacion y aumentando el throughput en despliegues con vLLM o motores compatibles con decodificacion especulativa.
- Servidores de chat de baja latencia: al reducir el tiempo por token en Qwen3-8B, el modelo permite mejorar el tiempo hasta el primer token y la latencia percibida en aplicaciones conversacionales multi-turno.
- Pipelines de generacion de codigo: Qwen3-8B se usa habitualmente para generacion de codigo; este borrador acelera la generacion de completados largos en IDE y asistentes de programacion sin modificar la calidad de la salida.
- Procesamiento por lotes de documentos: en tareas de resumen o extraccion sobre corpus grandes, la decodificacion especulativa reduce el coste computacional por token y permite procesar mas volumen con el mismo hardware.
- Investigacion en decodificacion especulativa: el modelo sirve como punto de partida reproducible para estudiar el efecto de variantes de entrenamiento (ContinueTrain frente a DFlash-PM) sobre la longitud aceptada y la perdida de cross-entropy.
- Evaluacion comparativa de borradores: al ser un control experimental con hiperparametros documentados, permite comparar curvas de entrenamiento y metricas teacher-forced frente al borrador original en entornos de investigacion.
- Despliegue en entornos con GPU unica: al ser un borrador de ~2,3 mil millones de parametros, puede convivir con Qwen3-8B en una sola GPU de gama alta, lo que facilita su adopcion en infraestructura existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye metricas teacher-forced del entrenamiento (cross-entropy y longitud media aceptada por bloque) sobre 64 secuencias held-out y 64 secuencias de entrenamiento. Algunos valores representativos de la curva:

| Metrica | Step 0 | Step 200 | Step 4000 |
|---|---|---|---|
| heldout_full_mask_accept_len | 4,3312 | 5,9092 | 6,0090 |
| heldout_full_mask_ce | 2,4002 | 1,5959 | 1,5981 |
| train_full_mask_accept_len | 4,2598 | 6,0457 | 6,5768 |
| train_full_mask_ce | 2,4624 | 1,4766 | 1,3484 |
| gap_full_mask_ce | -0,0622 | 0,1192 | 0,2497 |

La longitud media aceptada por bloque en held-out se estabiliza en torno a 5,9-6,0 tokens a partir del paso 200, mientras que la cross-entropy held-out se mantiene cerca de 1,60. La curva completa se extiende hasta el paso 18567.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,29 mil millones de parametros, en FP16 requeriria aproximadamente 4,6 GB solo para pesos, mas el coste de los *hidden states* del modelo objetivo y las estructuras de decodificacion especulativa.
- GPU recomendadas: el entrenamiento se realizo en una RTX PRO 6000; para inferencia se recomienda una GPU con al menos 16-24 GB de VRAM para alojar conjuntamente el borrador y Qwen3-8B (este ultimo en cuantizacion o FP16 segun el caso).
- Cabe en GPU consumer: previsiblemente si en tarjetas como RTX 4090 (24 GB) o superiores, siempre que Qwen3-8B se cuantice o se distribuya entre dispositivos; no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: la model card indica carga mediante `Qwen3DSparkModel.from_pretrained` de DeepSpec; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; la ganancia depende del modelo objetivo, la longitud aceptada por bloque (en torno a 6 tokens en held-out) y el motor de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash-CT-b14-ep3 | 2.293.286.144 | 4096 | Borrador especulativo para Qwen3-8B | no disponible | Hugging Face (Mye0n9) |
| deepseek-ai/dflash_qwen3_8b_block7 | no disponible | no disponible | Borrador especulativo para Qwen3-8B (modelo base) | no disponible | Hugging Face (deepseek-ai) |
| Qwen/Qwen3-8B | no disponible | no disponible | Modelo objetivo de proposito general | no disponible | Hugging Face (Qwen) |

La comparativa con otros borradores especulativos (por ejemplo, borradores EAGLE o Medusa para Qwen3) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es de proposito general: solo funciona como borrador en un esquema de decodificacion especulativa con Qwen3-8B; no debe usarse para generar respuestas finales.
- Depende de los *hidden states* de 5 capas concretas del modelo objetivo; cambios en la version o configuracion de Qwen3-8B pueden romper la compatibilidad.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido; es necesario verificar la licencia del modelo base `deepseek-ai/dflash_qwen3_8b_block7` y de Qwen3-8B antes de desplegarlo en produccion.
- Los datos de entrenamiento son en su mayoria en ingles (prompts de open-perfectblend con respuestas de Qwen3-8B), por lo que el rendimiento del borrador en otros idiomas no esta validado.
- El modelo es un control experimental (ContinueTrain) con `p_full = 1`; su rendimiento frente a la variante DFlash-PM solo esta documentado mediante metricas teacher-forced, no mediante benchmarks de calidad de salida.
- Riesgo de alucinacion: no aplica directamente al borrador, pero la calidad final de la salida depende del modelo objetivo Qwen3-8B y de la tasa de aceptacion del borrador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un modelo reciente y poco validado por la comunidad.
- La longitud de contexto de 4096 tokens corresponde al entrenamiento; no hay informacion sobre el comportamiento del borrador con secuencias mas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mye0n9/DFlash-CT-b14-ep3
- Modelo base: https://huggingface.co/deepseek-ai/dflash_qwen3_8b_block7
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de prompts: https://huggingface.co/datasets/mlabonne/open-perfectblend
