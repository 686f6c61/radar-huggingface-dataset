# Mye0n9/DFlash-SR-b7-ep3

## Resumen

DFlash-SR-b7-ep3 es un modelo borrador (*draft model*) para decodificacion especulativa, desarrollado por el usuario Mye0n9 como parte del estudio LongDSpec sobre borradores de denoising multi-paso. Se trata de un fine-tuning de `deepseek-ai/dflash_qwen3_8b_block7`, disenado para acelerar la inferencia de `Qwen/Qwen3-8B` como modelo objetivo mediante un esquema de *diffusion drafter*.

El modelo consume los estados ocultos de 5 capas del modelo objetivo y predice bloques de tokens de forma paralela (block size 7), lo que permite aceptar varios tokens por paso de verificacion. Con 2.293.286.144 parametros (aproximadamente 2,3 mil millones), es un borrador sustancialmente menor que el objetivo de 8B, lo que hace viable la aceleracion en GPUs de gama alta para consumo.

Su relevancia radica en que es un reemplazo directo (*drop-in replacement*) del drafter DFlash publicado por DeepSeek, entrenado sobre respuestas regeneradas de Qwen3-8B en modo no-thinking, con metricas de aceptacion documentadas a lo largo de 18.567 pasos de entrenamiento. El repositorio tiene un uso muy limitado (8 descargas, 0 likes) y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion drafter para decodificacion especulativa (block size 7), basado en Qwen3 |
| Parametros totales | 2.293.286.144 |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un *diffusion drafter* de denoising multi-paso: en lugar de generar tokens autorregresivamente uno a uno, predice bloques de 7 tokens (`block_size = 7`) mediante un proceso de denoising iterativo, condicionado por los estados ocultos de 5 capas del modelo objetivo Qwen3-8B. Se carga con `Qwen3DSparkModel.from_pretrained` (DeepSpec) y funciona como reemplazo directo del drafter DFlash original. Los hiperparametros clave incluyen `gamma = 4.0`, `self_share = 0.8`, `self_kmax = 4`, `self_rule = conf`, `loss_visible = True` y `wrong_weight = 2.0`, con un regimen de entrenamiento de `p_full = 1.0` que decae a `p_full_end = 0.25`.

El entrenamiento se realizo durante 3 epocas (18.567 pasos) en una unica RTX PRO 6000, con learning rate 1e-4, warmup 0.04, `max_batch_tokens = 16384` y acumulacion de gradientes de 16. Los datos de entrenamiento son prompts de `mlabonne/open-perfectblend` (conversaciones user-first, deduplicadas y decontaminadas con 8-gramas contra MT-Bench, GSM8K, HumanEval, MATH-500 y MBPP), cuyas respuestas fueron regeneradas por Qwen3-8B en modo no-thinking con temperatura 0.7, top-p 0.8, top-k 20 y maximo 4096 tokens. La curva de entrenamiento muestra una longitud media de aceptacion greedy (`accept_len`) en full-mask de 4,52 al paso 0 y alrededor de 4,35-4,37 en los pasos finales, con `ce` de held-out descendiendo de 0,96 a aproximadamente 0,98 en full-mask y de 1,40 a 1,01 en selfmix.

## Capacidades

- Generacion especulativa de tokens en bloques de 7 para acelerar la decodificacion de Qwen3-8B.
- Denoising multi-paso con mascaras parciales y completas (`fullmask` y `trainmix`).
- Condicionamiento sobre estados ocultos de 5 capas del modelo objetivo.
- Modo de auto-comparticion (`self_share = 0.8`, `self_kmax = 4`) con regla de confianza.
- Compatibilidad directa con la API `Qwen3DSparkModel.from_pretrained` de DeepSpec.
- No es un modelo de proposito general: no genera texto de forma autonoma ni soporta tool calling, agentes, vision ni audio por si mismo.

## Casos de uso

- Aceleracion de inferencia de Qwen3-8B en produccion: el drafter predice bloques de 7 tokens que el modelo objetivo verifica en un solo paso, reduciendo el numero de pasos de decodificacion necesarios para generar la misma salida.
- Servidores de chat de baja latencia: al sustituir el drafter DFlash original, se puede integrar en pipelines existentes de DeepSpec sin cambios de codigo, manteniendo el modelo objetivo Qwen3-8B.
- Despliegue en GPUs de gama alta para consumo: con ~2,3B parametros, el borrador cabe junto al objetivo de 8B en tarjetas como RTX 4090 o RTX PRO 6000, permitiendo aceleracion local.
- Evaluacion de investigacion en decodificacion especulativa: la curva de entrenamiento publicada (pasos 0-3600, con metricas de aceptacion, `ce` y tasas de self-fix/self-keep) sirve como referencia para comparar estrategias de denoising.
- Generacion de codigo y matematicas de forma acelerada: el dataset de entrenamiento esta decontaminado contra HumanEval, MBPP, GSM8K y MATH-500, por lo que el drafter esta calibrado para dominios de codigo y razonamiento matematico.
- Experimentos de destilacion de borradores: el modelo puede servir como punto de partida para fine-tunear drafters especificos de dominio sobre Qwen3-8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta metricas internas de entrenamiento y held-out:

| Metrica (held-out, full-mask) | Paso 0 | Paso 3600 |
|---|---|---|
| accept_len (longitud media aceptada greedy) | 4,5199 | 4,3537 |
| ce (cross-entropy) | 0,9639 | 0,9783 |
| self_block_share | 1,0000 | 1,0000 |
| self_fix_rate | 0,0946 | 0,0494 |
| self_keep_rate | 0,9111 | no disponible (truncado) |
| self_shown_wrong_rate | 0,2111 | no disponible (truncado) |
| selfmix_ce | 1,4001 | no disponible (truncado) |
| trainmix_ce | 1,0253 | no disponible (truncado) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB en fp16 para el drafter (2,3B parametros), mas la VRAM del modelo objetivo Qwen3-8B (~16 GB en bf16), totalizando ~21 GB en bf16.
- GPU recomendadas: RTX PRO 6000 (usada para el entrenamiento), A100 40/80 GB, H100, RTX 4090 (24 GB, justo para objetivo + drafter en bf16).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizacion del objetivo; en GPUs de 16 GB seria necesario cuantizar el modelo objetivo.
- Opciones de despliegue: DeepSpec (`Qwen3DSparkModel.from_pretrained`) como via principal; vLLM y TGI no documentan soporte nativo para este drafter en la informacion disponible.
- Latencia y throughput estimados: no disponibles; la model card no reporta speedups medidos, solo longitudes medias de aceptacion (~4,35 tokens por bloque en full-mask).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash-SR-b7-ep3 (este) | 2,29B | 4096 | Diffusion drafter para Qwen3-8B | no disponible | Hugging Face (Mye0n9) |
| deepseek-ai/dflash_qwen3_8b_block7 | no disponible | no disponible | Diffusion drafter para Qwen3-8B | no disponible | Hugging Face (DeepSeek) |
| Drafters EAGLE / EAGLE-2 para Qwen | no disponible | no disponible | Drafters autorregresivos | variable | Hugging Face |

El modelo base `deepseek-ai/dflash_qwen3_8b_block7` es el punto de partida directo; DFlash-SR-b7-ep3 se presenta como un fine-tuning del mismo tras 18.567 pasos. No se dispone de datos de rendimiento comparativo frente a EAGLE u otros drafters en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo borrador, no un modelo de proposito general: no debe usarse para generar texto de forma autonoma ni como sustituto de Qwen3-8B.
- Licencia no declarada: no se especifica si permite uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue del drafter.
- Uso muy limitado (8 descargas, 0 likes): no hay validacion comunitaria ni evaluaciones independientes.
- La model card esta truncada en la tabla de entrenamiento (paso 3600 incompleto), por lo que no se dispone de metricas finales completas.
- Al depender de los estados ocultos de 5 capas concretas de Qwen3-8B, no es portable a otros modelos objetivo sin reentrenamiento.
- Riesgo de alucinacion: como cualquier drafter, los tokens propuestos se verifican contra el objetivo, pero una tasa de aceptacion baja degrada el rendimiento en lugar de mejorarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Mye0n9/DFlash-SR-b7-ep3
- Modelo base: https://huggingface.co/deepseek-ai/dflash_qwen3_8b_block7
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/open-perfectblend
