# naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning-LoRA

## Resumen

`naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning-LoRA` es un conjunto de adaptadores LoRA publicados por el usuario naksyu sobre el modelo base congelado `google/gemma-4-E4B-it`. Implementa la arquitectura experimental LUNA Recursive Growth (`LUNA-R4`), que reorganiza las capas del transformer en tres bloques (prelude, core compartido con recurrencia por pasadas y coda) para escalar la profundidad efectiva de 42 a 66 capas sin incrementar el coste de la caché KV.

El adaptador entrena 64,83 millones de parametros (LoRA del core mas un modulo `InklingMessageGate` de preservacion de ancla) sobre un dataset de razonamiento y replay de 6 GB, con 1.112 pasos y 26,28 millones de tokens supervisados. La propuesta relevante es que la ganancia de profundidad se obtiene reutilizando estados KV compartidos entre pasadas, de modo que la inferencia a 66 capas no añade bytes de caché respecto a la configuracion de una sola pasada.

Se trata de un artefacto de investigacion con cero descargas y sin licencia declarada, orientado a experimentacion con escalado por profundidad y recurrencia por bloques, no a despliegue directo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma-4 con modificacion LUNA-R4: prelude (L0-L23, 24 capas congeladas con KV independiente), core compartido (L24-L35, 12 capas x R pasadas con KV compartida), coda (L36-L41, 6 capas congeladas) |
| Parametros totales | No disponible para el modelo completo; adaptadores entrenables: 64,83 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; `max_seq_len` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (se menciona exportacion a GGUF mediante fork de llama.cpp) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | `safetensors` para adaptadores (`luna_adapters.safetensors`); GGUF mediante fork de llama.cpp |
| Modelo base | `google/gemma-4-E4B-it` (42 capas, `num_kv_shared_layers=18`) |
| Tamano del repositorio | 0,5 GB |
| Variante | `LUNA-R4`, 66L base / variable hasta 150L |

## Arquitectura y entrenamiento

La arquitectura LUNA-R4 divide el modelo base en tres segmentos. El prelude (capas 0 a 23) permanece congelado y mantiene KV independientes, preservando el estado ancla `h_0` y poblando una `DynamicCache` estandar una sola vez. El core (capas 24 a 35, 12 capas) se ejecuta en R pasadas reutilizando los estados KV compartidos, con LoRA especifico por pasada (`W_r = W_shared + B_r A_r`) y transiciones `Message + Gate` de estilo Inkling que preservan el ancla. La coda (capas 36 a 41) es un bloque congelado de refinamiento de salida. Con R=2 se alcanzan 54 capas efectivas y con R=3, 66 capas, sin bytes adicionales de caché KV.

El entrenamiento cubre 1.112 pasos, 26.278.440 tokens supervisados y 210,83 minutos, sobre el dataset `stage2_70reasoning_30replay6gb` (24.000 ejemplos de entrenamiento, 400 de validacion, longitud maxima de secuencia 3.072). La mejor perdida primaria de validacion es 0,527546. La validacion por profundidad muestra que la perdida baja de 0,53914 en una pasada a 0,52717 en tres pasadas (ganancia de 0,01197), frente a una ganancia de solo 0,001651 en el paso 0, lo que indica que el adaptador aprende a aprovechar la recurrencia. La auditoria de regresion por dominio muestra mejoras notables en `bespoke_stratos` (-0,32747), `kodcode_r1` (-0,38232) y `openr1_math` (-0,29834), con ligeros incrementos de perdida en dominios como `agent_lime_v1` y `open_perfectblend`.

## Capacidades

- Generacion de texto y razonamiento reforzado mediante el adaptador de razonamiento (`Reasoning-LoRA`).
- Escalado de profundidad en inferencia: el numero de pasadas R del core es configurable (hasta 150 capas efectivas segun la model card).
- Reutilizacion de caché KV entre pasadas del core, lo que reduce el coste de memoria frente a un modelo denso de profundidad equivalente.
- Capacidades heredadas de `google/gemma-4-E4B-it` (generacion, codigo, matematicas y soporte de instrucciones), no detalladas de forma independiente en la ficha.
- Soporte de exportacion a GGUF mediante el fork de llama.cpp con arquitectura `luna-recursive`.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de pensamiento explicito.

## Casos de uso

- Investigacion en escalado por profundidad: permite comparar el rendimiento de un mismo modelo a 42, 54 y 66 capas efectivas sin reentrenar el modelo base, util para estudiar leyes de escalado en profundidad.
- Experimentos de recurrencia por bloques: el core compartido con LoRA por pasada sirve como banco de pruebas para arquitecturas recurrentes con KV compartida frente a transformers densos.
- Evaluacion de razonamiento matemático: los dominios `openr1_math` y `kodcode_r1` muestran reducciones de perdida de 0,298 y 0,382, por lo que el adaptador es adecuado para tareas de razonamiento y codigo en entornos de evaluacion controlados.
- Prototipado de inferencia con memoria limitada: al no añadir bytes de caché KV al escalar pasadas, encaja en escenarios donde la ventana de contexto es el cuello de botella de memoria.
- Pruebas de despliegue en llama.cpp: mediante el fork `luna-recursive` se pueden generar y ejecutar GGUF para validar la arquitectura en CPU o GPU consumer.
- Auditoria de regresion por dominio: el desglose de perdidas por dominio (`agent_lime_v1`, `metacognition`, `persona_weighted`, `open_swe_traces`) sirve como plantilla para monitorizar olvido catastrofico al añadir etapas de entrenamiento.
- Base para adaptadores de razonamiento sobre Gemma-4: al ser un LoRA sobre `gemma-4-E4B-it`, puede combinarse con otros adaptadores del mismo modelo base en pipelines experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos son perdidas de validacion internas:

| Metrica | Pass 1 (42L) | Pass 2 (54L) | Pass 3 (66L) | Ganancia de profundidad |
|---|---|---|---|---|
| Perdida de validacion, paso 0 (identidad) | 0,820682 | 0,818195 | 0,819031 | 0,001651 |
| Perdida de validacion, final | 0,53914 | 0,531601 | 0,52717 | 0,01197 |

| Dominio (auditoria Stage 1 vs Stage 2, Pass 3) | Stage 1 | Stage 2 | Delta (S2-S1) | Estado |
|---|---|---|---|---|
| `agent_lime_v1` | 0,59678 | 0,62051 | +0,02373 | OK |
| `metacognition` | 0,18439 | 0,09567 | -0,08872 | Mejorado |
| `open_perfectblend` | 0,77762 | 0,80952 | +0,03190 | OK |
| `open_swe_traces` | 0,50227 | 0,50704 | +0,00477 | OK |
| `persona_weighted` | 0,83625 | 0,85683 | +0,02058 | OK |
| `bespoke_stratos` | 0,76154 | 0,43407 | -0,32747 | Mejorado |
| `kodcode_r1` | 1,03989 | 0,65757 | -0,38232 | Mejorado |
| `openr1_math` | 0,72432 | 0,42598 | -0,29834 | Mejorado |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio de adaptadores ocupa 0,5 GB; el modelo base `gemma-4-E4B-it` debe cargarse aparte en `bfloat16` con `device_map='auto'`.
- El ejemplo de uso emplea `torch.bfloat16` y `device_map='auto'`, por lo que se recomienda GPU con al menos 16 GB de VRAM para el modelo base en precision completa; no hay cifras confirmadas en la informacion disponible.
- GPU recomendadas: no disponible. Por el tamano del modelo base (E4B), es plausible su ejecucion en GPU consumer de gama alta (RTX 4090), aunque no se confirma en la ficha.
- Opciones de despliegue: `transformers` con el codigo de `experiments.luna_recursive_e4b` (clases `LunaRecursiveConfig` y `LunaRecursiveGemma4`); GGUF mediante el fork de llama.cpp `10kseason/llama.cpp` con arquitectura `luna-recursive`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (adaptadores LoRA con recurrencia por bloques sobre Gemma-4) ni metricas estandar que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explicita no se puede asumir uso comercial; ademas, el modelo base `google/gemma-4-E4B-it` impone sus propios terminos de uso.
- Artefacto experimental: cero descargas y cero likes, sin pipeline declarado ni idiomas soportados; no esta validado para produccion.
- Requiere codigo personalizado (`experiments.luna_recursive_e4b`) que no forma parte de `transformers` estandar; la carga no es directa con `AutoModel`.
- La exportacion a GGUF depende de un fork no oficial de llama.cpp (`10kseason/llama.cpp`), lo que añade riesgo de mantenimiento y compatibilidad.
- La longitud de contexto de entrenamiento es de 3.072 tokens; el contexto efectivo en inferencia no esta documentado.
- La auditoria de dominios muestra incrementos de perdida en varios dominios (`agent_lime_v1`, `open_perfectblend`, `persona_weighted`), lo que sugiere cierto olvido o deriva respecto a la etapa anterior.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Los pesos por defecto se copian de `best/`; `best/` y `latest/` estan archivados en el mismo repositorio, lo que puede generar ambiguedad sobre que checkpoint se carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning-LoRA
- Checkpoint fusionado para exportacion GGUF: https://huggingface.co/naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning
- Fork de llama.cpp con soporte `luna-recursive`: https://github.com/10kseason/llama.cpp
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
