# HIMANSHUKUMARJHA/nemotron-3.5-lightning-sql-trap-sft

## Resumen

Nemotron-3.5-Lightning-30B-A3B Analytical SQLite Trap SFT es un ajuste fino supervisado (SFT) del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicado por el usuario HIMANSHUKUMARJHA. El objetivo es especializar el modelo en la generación de consultas SQL analíticas correctas sobre esquemas relacionales SQLite, con enfasis en patrones "trampa" (trap families) que suelen fallar en modelos generalistas: medias por grupo, anti-joins seguros frente a NULL, crecimiento mes a mes con acumulados, pivotes por categoria, rankings densos y auditorias de huerfanos.

El modelo conserva la arquitectura hibrida Nemotron-H (atención más capas Mamba) del modelo base, con 32.913.266.240 parámetros totales y un esquema de mezcla de expertos que activa aproximadamente 30B por token (denominacion A3B del modelo base). El ajuste se realizo mediante LoRA (r=32, alpha=64) sobre las proyecciones de atención y Mamba, con posterior fusion de los adaptadores en un checkpoint BF16 independiente.

La relevancia practica esta en el salto medido: sobre 200 tareas de evaluacion retenidas de 10 dominios empresariales no vistos, el porcentaje de coincidencia exacta de ejecucion pasa del 43,00% en el modelo base al 74,83% tras el ajuste, con una tasa de SQL ejecutable del 86,17%. Es un caso claro de como un SFT pequeno (780 trayectorias verificadas por ejecucion) puede mover de forma sustancial el rendimiento en una tarea estructurada y verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida: atención + capas Mamba, MoE) |
| Parametros totales | 32.913.266.240 |
| Parametros activos | aproximadamente 30B por token (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, un transformer hibrido de la familia Nemotron-H que combina mecanismos de atención con capas de espacio de estados (Mamba) y una capa de mezcla de expertos. El ajuste se aplico como LoRA con rango 32, alpha 64 y dropout 0,05 sobre las proyecciones q_proj, k_proj, v_proj, o_proj (atención) e in_proj, out_proj (Mamba), lo que supone 18,29M parametros entrenables, un 0,06% de los 31,60B del modelo base. Los adaptadores se fusionaron posteriormente en un checkpoint BF16 mediante un script de merge en streaming.

El dataset de entrenamiento contiene 780 trayectorias verificadas por ejecucion procedentes de 24 dominios relacionales, generadas por rejection sampling a partir de un modelo profesor (Nemotron-3-Ultra-550B-A55B) servido via Baseten Model APIs. El entrenamiento se ejecuto en una NVIDIA B200 en Modal durante 4 minutos y 46 segundos, con 3 epocas (147 pasos), batch efectivo 16, LR coseno de 1,5e-4, 10 pasos de warmup, max_length 2048, semilla 42, bf16 y una perdida final de 0,1955. La evaluacion se hizo sobre 200 tareas de 10 dominios disjuntos, con calificacion determinista ejecutando cada consulta en una base SQLite en memoria de solo lectura.

## Capacidades

- Generacion de texto y razonamiento sobre esquemas relacionales.
- Generacion de SQL analitico para SQLite: agregaciones por grupo, anti-joins seguros frente a NULL, ventanas (rank, dense_rank), pivotes por categoria, calculos acumulados y de crecimiento mes a mes.
- Razonamiento multi-paso orientado a resolver consultas con trampas logicas (fanout de joins, huerfanos, auditorias de multiples hijos).
- Capacidad de ejecucion verificable: las salidas se pueden validar ejecutando la consulta en una base SQLite de solo lectura.
- Capacidades multilingues limitadas: el modelo declara solo ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (thinking): no disponible.

## Casos de uso

- Asistente de analitica de datos internos: el modelo traduce preguntas de negocio en consultas SQLite correctas sobre esquemas conocidos, aprovechando su entrenamiento en patrones analiticos verificados por ejecucion.
- Generacion de SQL en pipelines de BI: integrado como paso previo a la ejecucion, reduce la tasa de consultas invalidas (86,17% de SQL ejecutable) frente al modelo base (74,00%).
- Auditoria de integridad de datos: las familias orphan_audit y multi_child_b_audit del entrenamiento permiten detectar registros huerfanos y relaciones uno-a-muchos inconsistentes.
- Calculo de metricas financieras: crecimiento mes a mes, acumulados y margen neto con fanout de joins, utiles en informes de control de gestion.
- Pivotes y rankings en cuadros de mando: la familia category_pivot y dense_rank_within_group cubren la generacion de tablas dinamicas y rankings por grupo.
- Evaluacion y test de modelos de generacion de codigo SQL: sirve como referencia especializada para comparar la calidad de consultas generadas por otros modelos en tareas de trampa.
- Formacion de asistentes de bases de datos en entornos controlados: al ser un checkpoint fusionado y con licencia Apache 2.0, se puede desplegar en infraestructura propia para prototipos de agentes de datos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 200 tareas retenidas de 10 dominios no vistos (media de 3 semillas [101, 202, 303], calificacion por ejecucion en SQLite):

| Metrica | Base Nemotron-3.5-Lightning | Post-entrenado | Delta |
|---|---:|---:|---:|
| Coincidencia exacta de ejecucion (media ± std) | 43,00% ± 0,50% | 74,83% ± 2,36% | +31,83 pp (+74,0% rel.) |
| Tasa de SQL ejecutable (media) | 74,00% | 86,17% | +12,17 pp |

Desglose por familia de trampas (media de 3 semillas):

| Familia | Base | Entrenado | Delta |
|---|---:|---:|---:|
| above_group_avg | 28,3% | 93,3% | +65,0 pp |
| null_safe_antijoin_summary | 16,7% | 65,0% | +48,3 pp |
| mom_growth_and_cum | 56,7% | 100,0% | +43,3 pp |
| category_pivot | 23,3% | 61,7% | +38,3 pp |
| weighted_unit_val_share | 65,0% | 98,3% | +33,3 pp |
| multi_child_b_audit | 43,3% | 71,7% | +28,3 pp |
| orphan_audit | 68,3% | 91,7% | +23,3 pp |
| dense_rank_within_group | 73,3% | 90,0% | +16,7 pp |
| fanout_net_margin | 40,0% | 53,3% | +13,3 pp |
| left_join_group_activity | 15,0% | 23,3% | +8,3 pp |

No hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 66 GB solo para pesos (32,9B parametros × 2 bytes), mas memoria para el contexto y el estado de Mamba; el repositorio ocupa 65,8 GB.
- GPU recomendadas: NVIDIA B200 (usada en el entrenamiento), A100 80 GB, H100 80 GB. En GPUs de 48 GB o menos no cabe en BF16 sin cuantizacion.
- Cabe en GPU de consumo: no en BF16; requeriria cuantizacion a 8 o 4 bits (no se publican pesos GGUF en el repositorio).
- Opciones de despliegue: transformers con trust_remote_code=True (ejemplo de la model card), vLLM y TGI si el soporte del modelo hibrido Nemotron-H esta disponible; llama.cpp y Ollama no estan confirmados para esta arquitectura.
- Latencia y throughput: no disponibles. El autor solo reporta 4 minutos y 46 segundos de entrenamiento en una B200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B (base) | 32,9B totales / ~30B activos | no disponible | Generacion general | Apache 2.0 |
| Este modelo (SQL trap SFT) | 32,9B totales / ~30B activos | no disponible | SQL analitico SQLite | Apache 2.0 |
| Nemotron-3-Ultra-550B-A55B (profesor) | 550B totales / 55B activos | no disponible | Generacion general y sintesis de datos | no disponible |

No se dispone de datos publicados de otros modelos especializados en SQL analitico con los que comparar directamente en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo declara solo ingles; el rendimiento en otros idiomas, incluido el castellano, no esta evaluado.
- Especializado en SQLite: el SQL generado puede no ser portable a otros dialectos (PostgreSQL, MySQL) sin revision.
- Las tareas de evaluacion son de dominios disjuntos de los de entrenamiento, pero solo 200 tareas y 10 dominios; la generalizacion a esquemas muy distintos no esta garantizada.
- Riesgo de alucinacion de tablas o columnas en esquemas no vistos; la validacion por ejecucion es recomendable antes de usar las consultas en produccion.
- El checkpoint es un merge de LoRA sobre el modelo base; no se publican pesos cuantizados ni versiones GGUF en el repositorio.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de NVIDIA.
- No hay informacion sobre sesgos, evaluaciones de seguridad ni alineacion adicional (RLHF/DPO) mas alla del SFT.
- La model card no documenta la longitud de contexto soportada ni el comportamiento con contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HIMANSHUKUMARJHA/nemotron-3.5-lightning-sql-trap-sft
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/HIMANSHUKUMARJHA/nemotron-sql-trap-sft
- Modelo profesor (Nemotron-3-Ultra-550B-A55B): no disponible como enlace directo en la informacion proporcionada
- Framework Halo: no disponible como enlace publico en la informacion proporcionada
- Plataformas de ejecucion (Modal, Baseten): https://modal.com y https://www.baseten.co
