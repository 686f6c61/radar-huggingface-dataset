# HIMANSHUKUMARJHA/nemotron-3.5-lightning-sql-trap-sft

## Resumen

Nemotron-3.5-Lightning-30B-A3B Analytical SQLite Trap SFT es un ajuste fino supervisado (SFT) del modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` de NVIDIA, publicado por el usuario HIMANSHUKUMARJHA como participación en la competición White Circle Halo (pista `ft-nemotron`). El modelo está especializado en la generación de consultas SQL analíticas sobre SQLite, con énfasis en patrones considerados "trampa": agregaciones con comparación contra la media del grupo, anti-joins seguros frente a nulos, cálculos de crecimiento mes a mes con acumulados, pivotes por categoría, rankings densos intra-grupo y auditorías de integridad referencial.

El ajuste se realizó mediante LoRA (r=32, alpha=64) sobre las proyecciones de atención y de Mamba del modelo base, con los adaptadores posteriormente fusionados en un checkpoint BF16 completo. Según la model card, el entrenamiento empleó 780 trayectorias verificadas por ejecución procedentes de 24 dominios relacionales, generadas por rechazo a partir de trayectorias de profesor producidas con la API de Baseten sobre `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B`.

La relevancia del modelo es doble: por un lado, demuestra que un ajuste LoRA de apenas 18,29 millones de parámetros entrenables (0,06 % del total) sobre un modelo híbrido Mamba-Transformer puede mejorar sustancialmente la corrección ejecutable en SQL analítico; por otro, el checkpoint fusionado está publicado con licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-Transformer (familia Nemotron-H, tags `nemotron_h`, `halo`) |
| Parametros totales | 32.913.266.240 (32,9 B) |
| Parametros activos | 30B-A3B según denominación del modelo base (no se detalla el desglose exacto de expertos activos en la información disponible) |
| Longitud de contexto | no disponible (el entrenamiento usó `max_length=2048`, pero no se especifica la ventana nativa del modelo base) |
| Tipos de cuantizacion | no disponible (el checkpoint publicado está en BF16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, checkpoint fusionado completo) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Nemotron-H de NVIDIA, una arquitectura híbrida que combina capas de atención con capas Mamba (state space models), lo que reduce el coste computacional en secuencias largas frente a un transformer puro. El ajuste LoRA se aplicó sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y sobre las proyecciones de Mamba (`in_proj`, `out_proj`), con r=32, alpha=64 y dropout de 0,05, resultando en 18,29 M de parámetros entrenables (0,06 % de los 31,60 B reportados). Los adaptadores se fusionaron con `merge_peft_adapters.py --streaming` para producir un checkpoint BF16 autónomo.

El entrenamiento se ejecutó con el framework Halo (`scripts/training/sft.py`) sobre 1x NVIDIA B200 en Modal, con una duración de 4 minutos y 46 segundos. Se usaron 3 épocas (147 pasos), batch efectivo de 16 (bs=4, grad_accum=4), LR coseno de 1.5e-4 con 10 pasos de warmup, `max_length=2048`, semilla 42 y `bf16=true`. La pérdida final de entrenamiento fue 0,1955 y el `moe/dead_frac` quedó en 0, lo que sugiere que no se desactivaron expertos durante el ajuste. El dataset consta de 780 trayectorias verificadas por ejecución sobre 24 dominios, con 200 tareas de evaluación retenidas de 10 dominios disjuntos (sin solapamiento en IDs de dominio, nombres de tabla, vocabulario de columnas, entidades ni prompts).

## Capacidades

- Generación de consultas SQL analíticas sobre SQLite, con verificación por ejecución.
- Patrones analíticos avanzados: comparación con la media del grupo, anti-joins seguros frente a nulos, crecimiento mes a mes con acumulados, pivotes por categoría, rankings densos intra-grupo, auditorías de huérfanos y de integridad referencial, y cálculos de márgenes con fan-out.
- Razonamiento multi-paso orientado a la construcción de consultas (descomposición del problema en subconsultas y agregaciones).
- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- No se documenta soporte explícito de tool calling ni function calling en la model card.
- No se documenta modo thinking, visión ni audio.
- Capacidades multilingües limitadas al inglés según el campo `language`.

## Casos de uso

- Generación de SQL analítico en asistentes de BI: el modelo traduce preguntas de negocio en consultas SQLite ejecutables, incluyendo agregaciones con comparación contra la media del grupo y cálculos de crecimiento acumulado, que son los patrones donde el ajuste muestra mayor mejora (de 28,3 % a 93,3 % en `above_group_avg`).
- Auditoría de integridad de bases de datos: consultas de detección de huérfanos, anti-joins seguros frente a nulos y auditorías multi-hijo, útiles en pipelines de calidad de datos sobre SQLite.
- Automatización de informes financieros: cálculo de márgenes netos con fan-out, cuotas de valor unitario ponderado y variaciones mes a mes, con verificación por ejecución antes de publicar resultados.
- Pivotes y rankings en dashboards: generación de pivotes por categoría y rankings densos intra-grupo para alimentar visualizaciones o informes periódicos.
- Evaluación y benchmarking de modelos SQL: el checkpoint sirve como referencia para medir la mejora de un ajuste LoRA pequeño sobre un modelo híbrido grande en tareas de ejecución exacta.
- Prototipado rápido en entornos de investigación: al estar en BF16 y con licencia Apache 2.0, se puede desplegar en infraestructura propia para experimentar con generación de SQL verificable sin restricciones de licencia.
- Formación de pipelines de text-to-SQL con verificación: integración del modelo en un bucle que ejecute cada consulta generada contra una base SQLite en memoria de solo lectura y descarte las inválidas, aprovechando la tasa de validez de ejecución del 86,17 %.

## Benchmarks y rendimiento

Evaluación sobre 200 tareas retenidas de cero solapamiento, 3 semillas [101, 202, 303], con ejecución determinista en SQLite en memoria de solo lectura:

| Métrica | Base Nemotron-3.5-Lightning | Post-entrenado | Delta |
|---|---:|---:|---:|
| Exact Execution Match (media ± std, 3 semillas) | 43,00 % ± 0,50 % | 74,83 % ± 2,36 % | +31,83 pp (+74,0 % rel.) |
| SQL Execution Valid Rate (media 3 semillas) | 74,00 % | 86,17 % | +12,17 pp |

Desglose por familia de patrón (media de 3 semillas, Exact Execution Match):

| Familia | Base | Entrenado | Delta |
|---|---:|---:|---:|
| `above_group_avg` | 28,3 % | 93,3 % | +65,0 pp |
| `null_safe_antijoin_summary` | 16,7 % | 65,0 % | +48,3 pp |
| `mom_growth_and_cum` | 56,7 % | 100,0 % | +43,3 pp |
| `category_pivot` | 23,3 % | 61,7 % | +38,3 pp |
| `weighted_unit_val_share` | 65,0 % | 98,3 % | +33,3 pp |
| `multi_child_b_audit` | 43,3 % | 71,7 % | +28,3 pp |
| `orphan_audit` | 68,3 % | 91,7 % | +23,3 pp |
| `dense_rank_within_group` | 73,3 % | 90,0 % | +16,7 pp |
| `fanout_net_margin` | 40,0 % | 53,3 % | +13,3 pp |
| `left_join_group_activity` | 15,0 % | 23,3 % | +8,3 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 66 GB solo para pesos (32,9 B × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 80 GB para comodidad.
- GPU recomendadas: NVIDIA B200 (usada en entrenamiento), H100 (80 GB) y A100 (80 GB) para BF16; en GPUs de 40 GB o menos será necesario cuantizar.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) en BF16; sería necesaria cuantización a 8 bits o inferior, para la cual no se publican variantes en el repo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `device_map="auto"` (documentado en la model card); no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; solo se reporta el tiempo de entrenamiento (4 min 46 s en 1x B200) y el tamaño del repo (65,8 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exact Execution Match (benchmark propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B SQL Trap SFT (este) | 32,9 B totales | no disponible | 74,83 % ± 2,36 % | Apache 2.0 | Hugging Face |
| Nemotron-3.5-Lightning-30B-A3B (base NVIDIA) | 32,9 B totales | no disponible | 43,00 % ± 0,50 % | Apache 2.0 | Hugging Face |
| Nemotron-3-Ultra-550B-A55B (profesor) | 550 B totales / 55 B activos | no disponible | no disponible | no disponible | Baseten API |

No se dispone de datos de benchmarks comparables con otros modelos SQL especializados en la información proporcionada; la comparación se limita al modelo base y al modelo profesor empleado en la generación de trayectorias.

## Limitaciones y advertencias

- El ajuste está especializado en SQLite; el rendimiento en otros dialectos SQL (PostgreSQL, MySQL, BigQuery) no está evaluado y podría degradarse.
- El modelo solo declara soporte de inglés; el rendimiento en otros idiomas no está documentado.
- La tasa de validez de ejecución es del 86,17 %, lo que implica que aproximadamente 1 de cada 7 consultas generadas no se ejecuta correctamente; en producción es imprescindible validar la ejecución antes de usar el resultado.
- El modelo se entrenó con `max_length=2048`; no se documenta la ventana de contexto nativa, por lo que secuencias largas pueden degradar el rendimiento.
- Riesgo de alucinación en nombres de tablas y columnas fuera de los dominios vistos en entrenamiento, aunque la evaluación se hizo sobre dominios disjuntos.
- El ajuste LoRA afecta solo a proyecciones de atención y Mamba; no se documenta si se modificaron otras capas, lo que puede limitar la adaptación a tareas fuera del SQL analítico.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base de NVIDIA por si imponen condiciones adicionales.
- El checkpoint es un merge de adaptadores LoRA; no se publican los adaptadores originales por separado, lo que dificulta reproducir el ajuste exacto.
- Sesgos conocidos: no se documentan en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HIMANSHUKUMARJHA/nemotron-3.5-lightning-sql-trap-sft
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/HIMANSHUKUMARJHA/nemotron-sql-trap-sft
- Repositorio Halo (competición): https://github.com/whitecircle/halo/tree/competition
- Modelo profesor (Baseten): `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B` (referenciado en la model card, sin URL directa en la información disponible)
