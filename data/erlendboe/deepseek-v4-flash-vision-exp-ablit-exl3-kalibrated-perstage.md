# erlendboe/DeepSeek-V4-Flash-Vision-Exp-ablit-EXL3-Kalibrated-perstage

## Resumen

Este repositorio contiene un conjunto de modelos borrador (drafters) para decodificacion especulativa DSpark, disenados especificamente para acompanar al modelo objetivo GaelicThunder/DeepSeek-V4-Flash-Vision-Exp-ablit-EXL3-Kalibrated. No se trata de un modelo autonomo: son los pesos borrador que vLLM carga junto al modelo objetivo para acelerar la generacion mediante verificacion especulativa. El autor es erlendboe, y el modelo se publica bajo licencia MIT.

La innovacion principal es la seleccion de expertos por etapa (per-stage): cada etapa MTP (0, 1 y 2) dispone de su propio conjunto top-K de expertos, calculado a partir del enrutamiento de la puerta MTP del modelo objetivo (153 filas de captura mas 19 filas on-policy, 88.064 tokens). Esto sustituye a los borradores anteriores de conjunto compartido (K128-CODE-V3), que usaban un unico conjunto de expertos para todas las etapas.

El repositorio incluye tres variantes de ancho de expertos (K128, K96 y K64) y esta pensado para desplegarse sobre una DGX Spark con vLLM y el recetario de GaelicThunder. Su relevancia es practica: mejora la tasa de aceptacion de tokens especulativos y, con ello, el throughput de decodificacion del modelo objetivo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con decodificacion especulativa DSpark (drafters sobre modelo objetivo DeepSeek-V4) |
| Parametros totales | no disponible |
| Parametros activos | expertos enrutados por etapa: K128, K96 o K64 segun variante |
| Longitud de contexto | 262.144 tokens (segun receta de despliegue con `CTX=262144`) |
| Tipos de cuantizacion | EXL3 con tasas de bits por experto (`bitrates.json`) |
| Idiomas soportados | no disponible (la evaluacion incluye tareas en aleman e ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`dspark-draft.safetensors`), con `config.json`, `model.safetensors.index.json`, `bitrates.json` y `DSPARK_DRAFT_PLAN.json` |

## Arquitectura y entrenamiento

Los drafters se construyen a partir del MTP del modelo objetivo (`tp1`) mediante `build_dspark_draft_per_stage.py`, usando el plan `plans/draft_plan_perstage128.json`, y despues se fusionan sobre la base no-experta `dspark-draft-k64-orig` con `merge_k64_experts.py`. La salida del constructor por si sola no carga: la fusion es obligatoria. La configuracion declara `dspark_block_size 5`, `n_routed_experts` de 128, 96 o 64 segun variante, `mtp_experts: source` y `dspark_target_layer_ids: [40,41,42]`.

El proceso de construccion consta de tres pasos: primero se sondea el enrutamiento de la puerta MTP del objetivo (`probe_mtp_counts.py`) sobre 153 filas de captura y 19 filas on-policy; despues se genera el borrador por etapa con el numero de expertos deseado; y finalmente se fusiona con la base K64 no-experta. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO, ya que se trata de un proceso de seleccion y fusion de expertos, no de un entrenamiento desde cero. Los pesos derivan del MTP objetivo, que ya lleva la licencia MIT y tiene los rechazos eliminados aguas arriba.

## Capacidades

- Decodificacion especulativa: actua como modelo borrador para acelerar la generacion del modelo objetivo DeepSeek-V4-Flash-Vision-Exp mediante verificacion de tokens propuestos.
- Seleccion de expertos por etapa MTP: cada etapa (0, 1, 2) usa su propio conjunto top-K de expertos, lo que mejora la tasa de aceptacion frente a conjuntos compartidos.
- Soporte de vision: el modelo objetivo es multimodal (etiqueta `vision`), y los drafters acompanan ese pipeline.
- Generacion de texto y codigo: las evaluaciones reportadas incluyen tareas de codigo y aleman, con mejoras notables en coding.
- Integracion con vLLM: se carga mediante `--speculative-config` con metodo `dspark`, `num_speculative_tokens` configurable y muestreo probabilistico.
- Compatibilidad con DGX Spark: el recetario de despliegue esta pensado para una unica DGX Spark.
- No es un modelo autonomo: no genera texto por si solo sin el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar el modelo objetivo DeepSeek-V4-Flash-Vision con el drafter K128-PERSTAGE para elevar el throughput de decodificacion de ~40 a ~46 tok/s en la pila antigua, reduciendo coste por token en servicios de generacion.
- Servicio de codigo asistido: usar la variante K128-PERSTAGE, que alcanza alpha de .602 en tareas de coding, para pipelines de autocompletado y generacion de codigo donde la tasa de aceptacion especulativa es critica.
- Despliegue en hardware limitado: emplear la variante K64-PERSTAGE, con menor numero de expertos y mayor ganancia relativa frente a su linea base (+9.3 alpha), en entornos con menos VRAM o en una unica DGX Spark.
- Evaluacion de modelos multimodales: acompanar al modelo objetivo con vision para tareas de descripcion de imagenes y razonamiento visual, aprovechando el contexto de 262.144 tokens.
- Investigacion en decodificacion especulativa: usar los planes de procedencia (`DSPARK_DRAFT_PLAN.json`, sha256) para reproducir y comparar estrategias de seleccion de expertos por etapa frente a conjuntos compartidos.
- Atencion al cliente multilingue: el modelo objetivo con contexto largo permite conversaciones multi-turno; los drafters aceleran la respuesta en tareas de codigo e ingles, aunque el rendimiento en aleman es menor (.285 alpha).
- Benchmarking interno de serving: comparar las tres variantes (K128, K96, K64) con el recetario de vLLM para elegir el equilibrio entre velocidad y calidad segun la carga.

## Benchmarks y rendimiento

Resultados con T=0, 700 tokens generados, 8 tareas. `alpha` = tokens borrador aceptados / propuestos; `tau` = tokens aceptados por paso de verificacion; `decode` = tokens/s generados.

Pila antigua (spec 5, cudagraph 12, 3 ejecuciones por tarea):

| Ancho | Drafter | alpha medio | coding | aleman | tau | decode tok/s | steps/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| 128 | K128-PERSTAGE | .563 | .602 | .285 | 3.813 | 46.39 | 12.17 |
| 96 | K96-PERSTAGE | .547 | .583 | .295 | 3.736 | 45.12 | 12.09 |
| 64 | K64-PERSTAGE | .531 | .566 | .285 | 3.655 | 44.32 | 12.14 |

Lineas base: K128-CODE-V3 `.505/.536/.294/3.527/42.42/12.04`; K96 stock `.475/.507/.252/3.375/40.39/11.98`; K64-CODE-V3 `.438/.476/.167/3.188/37.96/11.91`.

Ganancias frente a linea base: K128 +5.8 alpha / +6.6 coding (−0.9 aleman, decision coding-first); K96 +7.2 / +7.6 / +4.3; K64 +9.3 / +9.0 / +11.8.

Pila nueva, spec 4 (historica, una ejecucion por tarea): K128-PERSTAGE `.631/.668/.373/3.523/28.60/8.14` frente a K128-CODE-V3 `.592/.630/.328/3.369/27.62/8.22`.

Nota del autor: la cifra historica de decode de la pila antigua (46.39 / 12.17) no se reproduce hoy; re-medida, la pila antigua rinde ~39.9 tok/s / 10.6 steps/s.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 5.7 GB solo con los drafters, y el pack objetivo completo (`tp1/` + metadatos) se anadira al mismo repo.
- GPU recomendadas: DGX Spark (segun el recetario de GaelicThunder), con recetas para una unica unidad.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el despliegue documentado es sobre DGX Spark.
- Opciones de despliegue: vLLM con metodo `dspark` (configuracion `--speculative-config`), recetario `start.sh` con variables `DRAFTER`, `DSPARK_TOKENS`, `CTX` y `MAX_NUM_SEQS`.
- Latencia y throughput: ~46 tok/s y ~12 steps/s en la pila antigua con K128; ~39.9 tok/s y ~10.6 steps/s re-medidos; ~28.6 tok/s en la pila nueva spec 4.

## Comparativa con modelos similares

| Drafter | Expertos | alpha medio | coding | aleman | tau | decode tok/s | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| K128-PERSTAGE | 128 | .563 | .602 | .285 | 3.813 | 46.39 | MIT |
| K128-CODE-V3 | 128 | .505 | .536 | .294 | 3.527 | 42.42 | MIT |
| K96-PERSTAGE | 96 | .547 | .583 | .295 | 3.736 | 45.12 | MIT |
| K96 stock | 96 | .475 | .507 | .252 | 3.375 | 40.39 | MIT |
| K64-PERSTAGE | 64 | .531 | .566 | .285 | 3.655 | 44.32 | MIT |
| K64-CODE-V3 | 64 | .438 | .476 | .167 | 3.188 | 37.96 | MIT |

La comparativa se limita a los drafters de la misma familia; no se dispone de datos de otros modelos borrador externos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo GaelicThunder/DeepSeek-V4-Flash-Vision-Exp-ablit-EXL3-Kalibrated para funcionar.
- El repositorio contiene actualmente solo los drafters; el pack objetivo completo se anadira mas adelante, por lo que un clonado actual no incluye el modelo objetivo.
- La salida del constructor por si sola no carga; es obligatoria la fusion con `merge_k64_experts.py`.
- Rendimiento en aleman inferior al de coding: alpha de .285 frente a .602, con una perdida de −0.9 en aleman para K128 (decision coding-first).
- Las cifras historicas de decode no se reproducen hoy; las mediciones actuales son menores (~39.9 tok/s frente a 46.39).
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; heredados del modelo objetivo.
- Licencia MIT, igual que el pack objetivo; los rechazos ya fueron eliminados aguas arriba, pero conviene verificar el cumplimiento en uso comercial.
- Idiomas soportados no declarados formalmente; la evaluacion cubre ingles y aleman.
- Dependencia de la version de vLLM y de la configuracion especulativa (`num_speculative_tokens`, metodos de muestreo y verificacion).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/erlendboe/DeepSeek-V4-Flash-Vision-Exp-ablit-EXL3-Kalibrated-perstage
- Modelo base: https://huggingface.co/GaelicThunder/DeepSeek-V4-Flash-Vision-Exp-ablit-EXL3-Kalibrated
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Vision-Exp
- Recetario de despliegue: https://github.com/GaelicThunder/DeepSeek-V4-Flash-Vision-One-DGX-Spark
