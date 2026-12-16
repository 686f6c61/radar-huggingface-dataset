# mevlanayalcin/halo-compilerforge-muse-glimmer-30b-lora

## Resumen

`halo-compilerforge-muse-glimmer-30b-lora` es un adaptador LoRA publicado por el usuario `mevlanayalcin` sobre el modelo base `meta-models/Muse-Glimmer-30B`, entrenado para la competición White Circle Halo (pista `ft-meta`). El adaptador especializa al modelo base en tareas de compiladores e IR (representaciones intermedias): asignación de registros, análisis de escape, generación de clausura LR(0)/SLR(1), inserción de nodos phi en SSA y eliminación de llamadas de cola.

El entrenamiento es un pipeline de dos etapas: SFT LoRA de rango 32 sobre 471 filas estrictamente disjuntas, seguido de GRPO offline con DAPO sobre 1.200 rollouts en sandbox, compuesto algebraicamente en un LoRA exacto de rango 48 y alpha 96. El adaptador ocupa 2,3 GB en el repositorio y pesa 673.159.000 bytes en `adapter_model.safetensors`.

Es relevante porque demuestra una mejora sustancial (+49,74 puntos porcentuales de tasa de aprobación a @1024) en tareas de compiladores sobre el modelo base, con un protocolo reproducible y pesos verificados por SHA-256, lo que resulta poco habitual en adaptadores publicados para competiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `meta-models/Muse-Glimmer-30B`; rango compuesto r=48, alpha=96 |
| Parametros totales | No disponible (adaptador de 673.159.000 bytes; el modelo base es de 30B segun su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena en dos etapas sobre el modelo base `meta-models/Muse-Glimmer-30B`. La etapa 1 es un SFT LoRA full-linear con r=32 y alpha=64 sobre 471 filas estrictamente disjuntas: 124 originales más 287 de Bedrock (un pool de 411 tareas de compilador con `test_code`) más 60 de `gc_clean_replay`, sin solapamiento de prompts ni familias (Jaccard máximo de 5-gramas de 0,0389). La etapa 2 es un GRPO offline con DAPO sobre 1.200 rollouts on-policy en sandbox (200 tareas ejecutables disjuntas del pool de 411, 6 generaciones cada una, 81 grupos DAPO con varianza distinta de cero), con beta=0,02, lr=2e-5, r=16 y alpha=32. Las dos etapas se componen algebraicamente en un LoRA exacto de rango 32+16=48 y alpha=96 mediante `competition/ft_meta/compose_lora_r48.py`.

El entrenamiento se realizó con Halo 1.3.0 sin modificar (`scripts/training/sft.py` y `scripts/training/grpo/offline.py`, commit base `37fee13fca39a47b7ee4d3b357ec468f66b514ff`) en una GPU H200 SXM. Los pesos están fijados por SHA-256 (`a9a4168d605b8e537f2f4644a6ee4e1dc00e1aa2261351388ab917431e207917`) y preservados bit a bit en la revisión inmutable `a86dba85666a031bda03e693f5b25393fe86b2fb`.

## Capacidades

- Generación de código en el dominio de compiladores e IR: asignación de registros por coloreado de grafos de Chaitin-Briggs, análisis de escape, clausura LR(0)/goto y comprobación de conflictos SLR(1), inserción de nodos phi y renombrado de variables en SSA, transformación de eliminación de llamadas de cola a bucle.
- Razonamiento y matemáticas: el adaptador reporta 98% en GSM8K dentro de la macro media de 4 pilares.
- Seguimiento de instrucciones: 37,5% en IFEval.
- Uso de herramientas: 100% en la tarea de Tool-Use reportada.
- Razonamiento de conocimiento general: 0% en ARC en la evaluación reportada.
- Capacidades multilingües: no disponibles.
- Capacidades de visión, audio o modo de pensamiento: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación y desarrollo de pases de compilador: el adaptador puede generar implementaciones de pases concretos (asignación de registros, análisis de escape, SSA) a partir de especificaciones y tests, con una tasa de aprobación del 57,43% a @1024 frente al 7,69% del base, lo que lo hace útil como asistente de prototipado de pases.
- Generación de código de compilador en pipelines de CI: integrado en un harness que ejecute los tests `test_code` del pool, puede proponer parches a pases existentes y validarlos automáticamente antes de abrir un pull request.
- Enseñanza de compiladores: como generador de ejemplos resueltos de clausura LR(0), conflicto SLR(1) o inserción de phi en SSA, con la ventaja de que el adaptador está especializado en esas familias concretas.
- Investigación en post-entrenamiento: el pipeline SFT + GRPO offline DAPO con composición algebraica de LoRA es reproducible end-to-end con los scripts citados, por lo que sirve como referencia metodológica para experimentos de RLVR en dominios con verificador ejecutable.
- Benchmarking de adaptadores LoRA: los pesos están fijados por SHA-256 y la evaluación usa semillas fijas (42, 1337, 2026), lo que permite reproducir la comparación base vs adaptador de forma determinista.
- Generación de transformaciones de IR en herramientas internas: para tareas de eliminación de llamadas de cola o renombrado SSA dentro de un compilador propio, el adaptador puede usarse como generador de candidatos que luego se validan con el verificador del proyecto.

## Benchmarks y rendimiento

| Metrica | Base (`Muse-Glimmer-30B`) | Stage-1 `v8-clean` (r=32) | Stage-2 `v10` (r=48) | Delta v10 vs Base |
|---|---:|---:|---:|---:|
| Tasa de aprobación primaria @1024 (65 x 3, semillas 42, 1337, 2026) | 7,69% ± 0,00% (15/195) | — | 57,43% ± 0,73% (112/195) | +49,74 pp (7,47x) |
| Tasa de aprobación secundaria @1400 (65 x 3, semillas 42, 43, 44) | no disponible | 56,41% ± 1,92% (110/195) | 58,46% ± 0,00% (114/195) | no disponible |
| Macro media de 4 pilares (GSM8K, IFEval, Tool-Use, ARC) | 25,12% | 57,31% | 58,88% | +33,75 pp |

Desglose @1024 por familia (65 tareas x 3 = 195, total 112/195):

| Familia | n | Base | v10 |
|---|---:|---:|---:|
| `brzozowski_regex_derivative_matcher` | 1 | 0,00% | 0,00% |
| `chaitin_briggs_graph_coloring_register_allocator` | 15 | 0,00% | 68,89% |
| `escape_analysis_stack_vs_heap_allocation_pass` | 18 | 16,67% | 75,93% |
| `lr0_closure_goto_and_slr1_conflict_checker` | 8 | 0,00% | 54,17% |
| `ssa_phi_insertion_and_variable_renaming` | 7 | 0,00% | 23,81% |
| `tail_call_elimination_to_loop_ir_transform` | 16 | 12,50% | 45,83% |

Nota del autor: los JSON de evaluación no incrustan `max_new_tokens`, por lo que las comparaciones @1024 y @1400 son condicionales al presupuesto invocado en cada ejecución. A @1400, v10 (58,46%) iguala al comparador Nebius `zai-org/GLM-5.4` (58,46%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador pesa 673.159.000 bytes y se aplica sobre un modelo base de 30B, por lo que el requisito real depende del modelo base y de la cuantización elegida.
- GPU recomendadas: el entrenamiento se realizó en H200 SXM; no se especifican requisitos de inferencia.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: PEFT sobre el modelo base; los scripts de evaluación usan `competition/ft_meta/evaluate.py` con `--batch-size 8` y `--max-new-tokens 1024`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mevlanayalcin/halo-compilerforge-muse-glimmer-30b-lora` | Adaptador r=48 sobre base 30B | no disponible | 57,43% @1024 en 65 tareas de compilador; 58,88% macro 4 pilares | no disponible | Hugging Face, 78 descargas |
| `meta-models/Muse-Glimmer-30B` (base) | 30B (según nombre) | no disponible | 7,69% @1024 en las mismas 65 tareas; 25,12% macro 4 pilares | no disponible | Hugging Face |
| `zai-org/GLM-5.4` (comparador Nebius) | no disponible | no disponible | 58,46% @1400 (según el autor) | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el adaptador reporta 0% en ARC y 37,5% en IFEval, lo que indica un conocimiento general y un seguimiento de instrucciones débiles fuera del dominio de compiladores.
- Limitaciones de contexto o idioma: no se documentan; los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: la licencia del adaptador y la del modelo base no están disponibles, por lo que no se puede confirmar el uso comercial.
- Caveat de evaluación: los JSON de resultados no incrustan `max_new_tokens`, de modo que las comparaciones entre base y adaptador son condicionales al presupuesto de tokens invocado en cada ejecución; el autor lo advierte explícitamente.
- El adaptador no es un modelo autónomo: requiere cargar el modelo base `meta-models/Muse-Glimmer-30B` y aplicar el LoRA con PEFT.
- La familia `brzozowski_regex_derivative_matcher` (n=1) permanece en 0% tanto en base como en v10, lo que sugiere que el adaptador no cubre esa tarea.
- El repositorio tiene 78 descargas y 0 likes, por lo que no hay validación comunitaria independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/mevlanayalcin/halo-compilerforge-muse-glimmer-30b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/mevlanayalcin/halo-compilerforge-muse-glimmer-30b-dataset
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Revisión inmutable del adaptador: `a86dba85666a031bda03e693f5b25393fe86b2fb` (en el mismo repositorio de Hugging Face)
- Referencia al comparador Nebius `zai-org/GLM-5.4`: no se proporciona URL en la información disponible.
