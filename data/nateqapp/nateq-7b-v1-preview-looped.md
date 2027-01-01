# NateqApp/Nateq-7B-v1-Preview-looped

## Resumen

Nateq-7B-v1-Preview-looped es un checkpoint MLX de un modelo de lenguaje de 7.000 millones de parametros con arquitectura ELR (depth-recurrent), construido sobre `humain-ai/ALLaM-7B-Instruct-preview` y especializado en arabe e ingles con una ventana de contexto de 65.536 tokens mediante YaRN con factor 16. El autor es NateqApp y la licencia es Apache 2.0.

Lo distintivo del modelo es que no ejecuta sus 32 capas de forma lineal: las capas 0-7 se ejecutan una vez, el bloque recurrente compartido 8-23 se ejecuta `k` veces (con `k` seleccionable en inferencia entre 1 y 4) con cachés KV independientes por iteracion, condicionamiento FiLM de bucle, puertas delta adaptativas por dimension (β≈0,37) y sesgos de capa por iteracion, y las capas 24-31 se ejecutan una sola vez. Con `k=1` el modelo coincide por construccion con el modelo base con YaRN-16.

Su relevancia practica es acotada: el propio autor documenta que la arquitectura personalizada no funciona en LM Studio ni en llama.cpp estandar y requiere los scripts MLX incluidos (`ask_looped.py`, `mlx_looped.py`). El checkpoint publicado esta cuantizado a 4 bits (~4 GB, ~4,5 bits por peso) a partir de la version fusionada bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELR (depth-recurrent) sobre transformer Llama: capas 0-7 una vez, bloque recurrente 8-23 repetido `k` veces (1 a 4), capas 24-31 una vez. `loop_start=8`, `loop_end=24`, `max_loops=4`. Condicionamiento FiLM de bucle y puertas delta adaptativas (β≈0,37) |
| Parametros totales | 7B (denominacion del modelo; alcance del recuento de parametros sin verificar) |
| Parametros activos | no disponible (no es un MoE; el numero de capas ejecutadas varia con `k`) |
| Longitud de contexto | 65.536 tokens (`max_position_embeddings=65536`, YaRN con factor 16) |
| Tipos de cuantizacion | 4-bit MLX (~4,5 bits por peso, repo de 3,9 GB); el autor comparte mediciones sobre la version bf16 fusionada |
| Idiomas soportados | Arabe (`ar`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` + `model.safetensors.index.json`, MLX 4-bit) y `loop_control.safetensors` |

## Arquitectura y entrenamiento

El modelo es una adaptacion del transformer de `humain-ai/ALLaM-7B-Instruct-preview` en la que un bloque central de 16 capas (8-23) se comparte y se reaplica `k` veces en inferencia. Cada iteracion usa su propia cache KV, recibe condicionamiento mediante FiLM (ficheros `loop_film`), aplica puertas delta adaptativas por dimension con β≈0,37 (`loop_gate_logits`) y suma sesgos de capa especificos de iteracion (`layer_loop_bias`). Los metadatos de la arquitectura estan en `elr_meta.json` y `fuse_info.json`. Con `k=1` el comportamiento coincide con el modelo base con YaRN-16.

El entrenamiento sigue un plan por fases: adaptacion stage1, SFT con mezcla de profundidades en stage2, RLVR con muestras de rechazo, destilacion de profundidad, contexto largo (4K-32K con entropia cruzada por fragmentos), segunda ronda de RLVR y refinado para recuperar traduccion. El stage8 usa 120 pasos, longitud maxima 8192, mezcla de datos `sftc:0.35, sft:0.35, longctx_lc:0.2, rlvr:0.1`, probabilidades de `k` `1:0.3, 2:0.45, 3:0.25`, tasa de aprendizaje 2e-6 para el modelo y 2e-4 para el controlador, semilla 53 y YaRN-16 a 64K. No se indica el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional en arabe e ingles.
- Razonamiento y matematicas: entrenamiento con RLVR y evaluacion en MATH-500, GSM8K, AIME 2025 y GPQA Diamond; en el evaluador del proyecto la variante `k=2` mejora al base en GPQA Diamond (19,2 % frente a 14,6 %).
- Generacion de codigo: HumanEval+, MBPP+, LiveCodeBench y BigCodeBench-Hard; con `k=2` supera al base en HumanEval+ (18,3 % frente a 12,2 %), MBPP+ (22,2 % frente a 17,7 %), LiveCodeBench (2,3 % frente a 1,1 %) y BigCodeBench-Hard (0,7 % frente a 0 %).
- Seguimiento de instrucciones: IFEval e IFBench, con mejora en IFBench loose (21,3 frente a 20,3 del base).
- Uso de herramientas (herramientas) y tareas de instruccion: segun el autor, en `k=2` supera al modelo base en herramientas, IFEval y traduccion.
- Contexto largo: pruebas needle y list superadas en E1-E5 con ventana de 65.536 tokens.
- Profundidad de razonamiento ajustable en inferencia mediante `k` (1, 2, 3, 4).
- Traduccion: fase final de entrenamiento destinada a recuperar capacidad de traduccion tras las etapas de RLVR.
- No se documentan capacidades de vision, audio, ni de agentes de largo horizonte.

## Casos de uso

- Asistente conversacional en arabe: gracias a la ventana de 65.536 tokens el modelo mantiene conversaciones multi-turno muy largas sin truncar historial, y el checkpoint esta pensado para despliegue MLX en Apple Silicon.
- Traduccion y procesamiento de documentos arabe-ingles: la mezcla de entrenamiento cubre ambos idiomas y el contexto de 64K permite traducir o resumir documentos extensos en una sola pasada.
- Investigacion sobre recurrencia en profundidad: el modelo expone `k` como hiperparametro de inferencia, con caches KV por iteracion y controladores FiLM, lo que permite estudiar el compromiso entre profundidad efectiva, calidad y coste computacional sin reentrenar.
- Tareas de contexto largo en corpus tecnicos: recuperacion tipo needle dentro de ventanas de hasta 65.536 tokens en evaluacion documentada, util para analisis de informes o expedientes largos.
- Evaluacion de modelos con RLVR: el checkpoint incluye la receta de RLVR y destilacion de profundidad, util como punto de partida para experimentos de refuerzo con verificacion.
- Generacion de codigo de baja exigencia en scripts o notebooks locales: con HumanEval+ 18,3 % en `k=2` solo es adecuado para autocompletado asistido o prototipado, no para tareas de reparacion de repositorios.
- Inferencia local en Apple Silicon: al estar en formato MLX 4-bit (~4 GB) puede ejecutarse en Mac con memoria unificada mediante `ask_looped.py`, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

Mediciones del autor con decodificacion voraz (temperature=0), mismas prompts y limites de tokens, sobre MLX en M1 Ultra de 128 GB. «Base» = `humain-ai/ALLaM-7B-Instruct-preview` + YaRN-16 64K; «Static» = `Nateq-7B-v1-Preview` (bf16); «ELR looped» = stage8 con `k=2` (bf16). Los datos corresponden a la version fusionada bf16 y el repositorio subido esta en 4-bit, por lo que puede variar ligeramente.

| Benchmark | Base | Static | ELR looped (k=2) |
|---|---|---|---|
| MATH-500 | 11,6 % (58/500) | 15,6 % (78/500) | 9,6 % (48/500) |
| GSM8K | 47,1 % (621/1319) | 52,2 % (688/1319) | 42,3 % (558/1319) |
| AIME 2025 | 0,0 % (0/30) | 0,0 % (0/30) | 0,0 % (0/30) |
| GPQA Diamond | 14,6 % (29/198) | 14,1 % (28/198) | 19,2 % (38/198) |
| HumanEval+ | 12,2 % (20/164) | 25,0 % (41/164) | 18,3 % (30/164) |
| MBPP+ | 17,7 % (67/378) | 37,3 % (141/378) | 22,2 % (84/378) |
| LiveCodeBench (test6) | 1,1 % (2/175) | 3,4 % (6/175) | 2,3 % (4/175) |
| BigCodeBench-Hard | 0,0 % (0/148) | 0,0 % (0/148) | 0,7 % (1/148) |
| IFEval (strict / loose) | 51,6 / 56,8 | 56,0 / 59,0 | 50,3 / 52,9 |
| IFBench (strict / loose) | 16,3 / 20,3 | 18,0 / 20,7 | 17,7 / 21,3 |
| SWE-bench Verified (subconjunto de 12) | 0/12 | 0/12 | 0/12 |
| Terminal-Bench 2 (subconjunto de 10) | 0/10 | 0/10 | 0/10 |

Advertencias del autor sobre estas cifras: AIME 2025 da 0/30 en todos los modelos; SWE-bench Verified (12 tareas) y Terminal-Bench 2 (10 tareas) son diagnosticos locales sin Docker, con agente bash de 10 turnos, y estan afectados por un fallo de entorno (comandos GNU `sed -i` y `rg` no disponibles en macOS), de modo que 0/12 y 0/10 no reflejan la capacidad real y requieren repeticion en Linux/GNU. Ademas, los limites de 512 y 1024 tokens truncaron respuestas, especialmente en el base (MATH-500 31 %, HumanEval+ 97,6 %, MBPP+ 86,5 %, BigCodeBench-Hard 85,8 %); la precision sobre respuestas no truncadas es mayor (MATH-500: base 15,7 %, static 19,0 %; HumanEval+: static 35,6 %; MBPP+: static 48,1 %), por lo que la comparativa esta parcialmente sesgada contra el base.

Conclusion del autor: el modelo looped con `k=2` supera al base en 6 tareas (GPQA, HumanEval+, MBPP+, LiveCodeBench, BigCodeBench-Hard, IFBench), empata en 3 (AIME 2025, SWE-bench, Terminal-Bench) y retrocede en 3 (MATH-500, GSM8K, IFEval). El estudiante estatico `Nateq-7B-v1-Preview` supera al looped en la mayoria de tareas.

## Requisitos de hardware

- No se han publicado mediciones de VRAM. Como referencia, el repositorio ocupa 3,9 GB con pesos MLX 4-bit (~4,5 bits por peso), pero el alcance del recuento de parametros no esta verificado y no se debe inferir VRAM a partir de ese dato.
- Entorno de ejecucion documentado: MLX en Apple Silicon; las mediciones del autor se hicieron en un M1 Ultra de 128 GB.
- Requiere `mlx` y `mlx-lm` (`pip install mlx-lm`) y los scripts `ask_looped.py` y `mlx_looped.py` incluidos en el repositorio.
- No funciona en LM Studio ni en llama.cpp estandar, porque no ejecutan el bucle; para esos entornos el autor remite al export estatico `NateqApp/Nateq-7B-v1-Preview` o a su version GGUF.
- No hay datos de latencia ni de throughput publicados. El coste computacional crece con `k`, ya que el bloque 8-23 se ejecuta `k` veces con caches KV propias por iteracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nateq-7B-v1-Preview-looped | 7B (ELR, `k` 1-4) | 65.536 (YaRN-16) | Apache 2.0 | MLX 4-bit, requiere runner propio | GPQA 19,2 %; MATH-500 9,6 %; GSM8K 42,3 % (k=2) |
| humain-ai/ALLaM-7B-Instruct-preview (con YaRN-16 64K) | 7B Llama | 65.536 | no disponible en la informacion | safetensors | GPQA 14,6 %; MATH-500 11,6 %; GSM8K 47,1 % |
| Nateq-7B-v1-Preview (estatico) | 7B Llama | 65.536 | Apache 2.0 segun el autor del modelo looped | safetensors bf16 y GGUF | GPQA 14,1 %; MATH-500 15,6 %; GSM8K 52,2 %; HumanEval+ 25,0 %; MBPP+ 37,3 % |

No se dispone de comparativas con otros modelos arabes de 7B en la informacion proporcionada.

## Limitaciones y advertencias

- Arquitectura personalizada: no se ejecuta en LM Studio ni en llama.cpp estandar; requiere `ask_looped.py` o `mlx_looped.py` sobre MLX. Para herramientas estandar hay que usar el export estatico.
- Rendimiento inferior al modelo base en matematicas, GSM8K e IFEval con `k=2` (MATH-500 9,6 % frente a 11,6 %; GSM8K 42,3 % frente a 47,1 %; IFEval strict 50,3 frente a 51,6).
- Los resultados del repositorio corresponden a la version 4-bit; las cifras publicadas son de la version bf16 fusionada y pueden diferir.
- Los benchmarks de SWE-bench Verified y Terminal-Bench 2 son diagnosticos locales con un fallo de entorno documentado; no deben citarse como capacidad real.
- AIME 2025 marca 0 % en los tres modelos, y tareas de codigo competitivo o repositorios reales estan practicamente sin resolver (SWE-bench 0/12, LiveCodeBench 1,1-3,4 %).
- Cobertura linguistica limitada a arabe e ingles; no se documenta comportamiento en castellano ni en otros idiomas.
- Comparativa de benchmarks sesgada por limites de tokens bajos (512 y 1024) que truncaron respuestas, especialmente en el modelo base.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de sesgo, filtros de seguridad ni mitigaciones en la model card.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia y terminos del modelo base `humain-ai/ALLaM-7B-Instruct-preview`, no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NateqApp/Nateq-7B-v1-Preview-looped
- Modelo base: https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview
- Export estatico mencionado por el autor: `NateqApp/Nateq-7B-v1-Preview` (y su repositorio `-GGUF`), no disponibles como URL en la informacion proporcionada
- Scripts incluidos en el repositorio: `ask_looped.py`, `mlx_looped.py`, `elr_meta.json`, `fuse_info.json`, `loop_control.safetensors`
- Otros enlaces (paper, blog, demo): no disponibles
