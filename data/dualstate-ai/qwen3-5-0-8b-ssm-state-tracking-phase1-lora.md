# dualstate-ai/qwen3.5-0.8b-ssm-state-tracking-phase1-lora

## Resumen

El repositorio `dualstate-ai/qwen3.5-0.8b-ssm-state-tracking-phase1-lora` contiene un adaptador LoRA de investigación (PEFT) sobre el modelo base `Qwen/Qwen3.5-0.8B`, un transformer híbrido de 752.392.512 parámetros que combina 18 capas de atención lineal Gated DeltaNet con 6 capas de atención completa (proporción 3:1). Lo publica el proyecto DualState Hub como artefacto reproducible de la fase 1 de su estudio sobre compresión de estado en modelos de espacio de estados (SSM) frente a atención lineal híbrida.

El adaptador principal ("State-Aware Hybrid LoRA") entrena 5.514.240 parámetros (0,728 % del backbone) en las 24 capas, y se acompaña de un adaptador de referencia ("Attention-Only LoRA", 1.081.344 parámetros, 0,143 %) que solo toca las 6 capas de atención completa. El objetivo es medir si adaptar las capas recurrentes mejora el seguimiento de estado verbatim (pares `SET KEY = VAL`) frente a adaptar únicamente las capas con caché KV.

Es relevante ahora porque cuantifica empíricamente el fenómeno del "KV-cache bypass": en arquitecturas híbridas 3:1, las capas de atención completa pueden resolver la recuperación verbatim leyendo directamente de su caché KV sin pérdida, sorteando el estado recurrente comprimido de 18,84 MiB. La hipótesis pre-registrada (H1, mejora > 3 pp) quedó falsificada: la ventaja real fue de +0,83 pp (97,50 % frente a 96,67 %) con 5,1 veces más parámetros entrenables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 18 capas Gated DeltaNet (atención lineal) + 6 capas de atención completa, 3:1 |
| Parametros totales | 752.392.512 (modelo base Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Parametros entrenables (adaptador) | 5.514.240 (0,728 % del backbone); adaptador baseline: 1.081.344 (0,143 %) |
| Longitud de contexto | Hasta 4.096 tokens evaluados (entrenado con <= 512 tokens; extrapolación hasta 8x) |
| Tipos de cuantizacion | No disponible (entrenamiento y evaluación en bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Configuracion LoRA | r = 16, lora_alpha = 32, lora_dropout = 0,05, bias = "none" |
| Modulos objetivo (híbrido) | in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj, q_proj, k_proj, v_proj, o_proj |
| Modulos objetivo (attn-only) | q_proj, k_proj, v_proj, o_proj |
| Libreria | peft / transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que intercala 18 capas de Gated DeltaNet (atención lineal con estado recurrente de tamaño fijo) con 6 capas de atención completa con caché KV convencional. El estado recurrente más convolucional de las 18 capas lineales se mantiene estrictamente invariante en 18,84 MiB (18,00 MiB recurrentes en fp32 + 0,84 MiB convolucionales en bf16) desde 256 hasta 4.096 tokens, mientras que la caché KV de las 6 capas de atención completa crece linealmente de 3,12 MiB a 45,87 MiB en ese mismo rango, superando al estado recurrente total a partir de ~1.608 tokens (2,43 veces mayor a 4k).

El entrenamiento se realizó sobre streams sintéticos de seguimiento de variables con el formato `SET <KEY> = <4-digit>.`, con 240 ejemplos de longitud <= 512 tokens y pools de claves disjuntos entre entrenamiento y evaluación. Se usaron 60 pasos de optimizador con batch size 4, AdamW (lr = 1,5e-4, weight_decay = 0,01, grad clip 1,0) y semilla 42, sobre una AMD Radeon AI Pro R9700 (32 GiB VRAM, ROCm). No se documenta RLHF ni DPO; el adaptador es un ajuste supervisado puro para una tarea sintética de recuperación verbatim.

## Capacidades

- Seguimiento de estado verbatim: recupera el valor final de claves tras múltiples asignaciones `SET KEY = VAL`, con exactitud del 100 % en longitudes de 256 y 512 tokens y del 91,7-95,8 % hasta 4.096 tokens.
- Extrapolación de longitud: mantiene rendimiento fuera de distribución hasta 8 veces la longitud de entrenamiento (evaluado a 1.024, 2.048 y 4.096 tokens).
- Robustez ante sobrescritura: 95,8 % de exactitud en el split de estrés con 48 claves y 192 mutaciones (~3.159 tokens).
- Adaptación sobre atención lineal: modula las proyecciones internas de Gated DeltaNet (in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj).
- No incluye tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según la model card.
- Naturaleza de artefacto de investigación: no es un modelo de chat ni de propósito general.

## Casos de uso

- Investigación sobre arquitecturas híbridas SSM/atención: sirve como referencia reproducible para estudiar cómo interactúan el estado recurrente comprimido y la caché KV en modelos con proporción 3:1, usando los scripts y métricas incluidos (`run_state_ablation.py`, `ablation_results.json`).
- Análisis de memoria en contexto largo: permite medir empíricamente el punto de cruce (~1.608 tokens) en el que la caché KV supera al estado recurrente, útil para dimensionar despliegues con ventanas largas.
- Reproducción de experimentos de ablación: el adaptador baseline en `./adapter_attn/` permite replicar la comparación entre adaptar solo capas de atención completa frente a adaptar todas las capas.
- Estudio del fenómeno de KV-cache bypass: cuantifica hasta qué punto las capas de atención completa resuelven tareas de recuperación sin depender del estado comprimido, informando diseños futuros de arquitecturas híbridas.
- Evaluación de metodologías de falsificación de hipótesis: el repositorio documenta un caso de hipótesis pre-registrada falsificada (+0,83 pp frente a > 3 pp esperados), útil como ejemplo metodológico en publicaciones.
- Base para experimentos de fase 2: el artefacto complementario sobre XOR acumulativo no verbatim y barrido de capacidad K=32..256 parte de este adaptador y sus hallazgos.
- Benchmarking de eficiencia de entrenamiento: permite comparar la velocidad de convergencia (2e-6 frente a 5,24e-4 de pérdida en el paso 10) entre ambas estrategias de adaptación.

## Benchmarks y rendimiento

Resultados verificados en held-out (semilla 42, 144 casos de coincidencia exacta por split):

| Split | Tokens medios | Estado fijo (18 capas) | Caché KV (6 capas) | Base sin ajuste | Attn-Only LoRA (1,08M) | Hybrid LoRA (5,51M) |
|---|---:|---:|---:|---:|---:|---:|
| len_256 (in-dist) | 257,2 | 18,84 MiB | 3,12 MiB | 62,5 % (15/24) | 100,0 % (24/24) | 100,0 % (24/24) |
| len_512 (in-dist max) | 486,4 | 18,84 MiB | 5,75 MiB | 25,0 % (6/24) | 95,8 % (23/24) | 100,0 % (24/24) |
| len_1024 (2x extrap) | 988,6 | 18,84 MiB | 11,41 MiB | 45,8 % (11/24) | 100,0 % (24/24) | 100,0 % (24/24) |
| len_2048 (4x extrap) | 1.989,5 | 18,84 MiB | 22,98 MiB | 33,3 % (8/24) | 91,7 % (22/24) | 91,7 % (22/24) |
| len_4096 (8x extrap) | 3.984,0 | 18,84 MiB | 45,87 MiB | 62,5 % (15/24) | 95,8 % (23/24) | 95,8 % (23/24) |
| stress_overwrite (48 claves, 192 mut) | 3.159,4 | 18,84 MiB | 37,08 MiB | 8,3 % (2/24) | 95,8 % (23/24) | 95,8 % (23/24) |
| Media (256..4096) | — | 18,84 MiB | — | 45,83 % | 96,67 % | 97,50 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bfloat16 ocupa aproximadamente 1,5 GB de pesos; con el adaptador mergeado el incremento es despreciable (5,5M parámetros). El estado recurrente fijo añade 18,84 MiB y la caché KV crece hasta 45,87 MiB a 4.096 tokens con batch 1.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM puede ejecutar el modelo base en bf16; el entrenamiento documentado se hizo en AMD Radeon AI Pro R9700 (32 GiB, ROCm). Para entrenamiento de adaptadores similares son suficientes RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090 y equivalentes con al menos 4 GB libres.
- Opciones de despliegue: transformers + peft (flujo documentado con `merge_and_unload`); compatible con vLLM, llama.cpp u Ollama tras convertir los pesos mergeados a los formatos correspondientes, aunque no se documentan recetas específicas.
- Latencia y throughput: no disponibles. La ventaja teórica del estado recurrente de tamaño fijo se materializa a partir de ~1.608 tokens, donde la caché KV de las capas de atención completa supera en memoria al estado comprimido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B State-Aware Hybrid LoRA (este) | 752M base + 5,51M adaptador | 4.096 tokens evaluados | Híbrido 3:1 Gated DeltaNet + atención, adaptador de investigación | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-0.8B Attention-Only LoRA (baseline incluido) | 752M base + 1,08M adaptador | 4.096 tokens evaluados | Solo capas de atención completa | Apache 2.0 | Incluido en el mismo repo |
| Qwen3.5-0.8B sin ajuste | 752M | No disponible | Modelo base híbrido | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-0.6B | 596M | 32.768 tokens | Transformer denso con atención completa | Apache 2.0 | Hugging Face |

La comparación con modelos de la misma categoría (SSM/híbridos de menos de 1B parámetros) no está disponible en la información proporcionada, ya que el artefacto es un adaptador de investigación y no un modelo de propósito general.

## Limitaciones y advertencias

- Artefacto exclusivamente de investigación: entrenado sobre streams sintéticos de tipo `SET KEY = VAL` con valores de 4 dígitos; no está pensado para chat general ni despliegue en producción.
- El rendimiento verbatim no se transfiere a computación de estado no verbatim: la fase 2 del proyecto demuestra que el XOR acumulativo silencioso sin cadena de pensamiento no se beneficia de este ajuste.
- Hipótesis principal falsificada: la mejora frente al adaptador de atención completa es de solo +0,83 pp con 5,1 veces más parámetros entrenables, por lo que la relación coste-beneficio es desfavorable.
- Sesgos conocidos: no documentados; el entrenamiento sintético no expone al modelo a datos naturales, pero tampoco corrige sesgos del base.
- Riesgo de alucinación: alto fuera de la tarea sintética, ya que el adaptador no ha sido alineado para uso conversacional.
- Limitación de idioma: solo inglés según la model card.
- Contexto limitado en entrenamiento: solo se entrenó con <= 512 tokens; el rendimiento a 4.096 tokens es extrapolación (aunque medida y estable).
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen3.5-0.8B tiene sus propios términos que deben respetarse.
- Sin descargas ni likes en el momento de la ficha (0/0): no hay validación comunitaria independiente de los resultados.
- Tarea de evaluación muy estrecha: 24 casos por split, lo que limita la significación estadística de las diferencias observadas.

## Enlaces

- Hugging Face: https://huggingface.co/dualstate-ai/qwen3.5-0.8b-ssm-state-tracking-phase1-lora
- DualState Hub: https://hub.dualstate.ai
- Web del proyecto: https://www.dualstate.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Artefacto de fase 2 (referenciado en la model card): identificador `py-1796578264-bfcf02`
