# emee-ai/Looped-Qwen4-35B-A3B

## Resumen

Looped-Qwen4-35B-A3B es un adaptador de recurrencia pura sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por emee-ai (con el repositorio de entrenamiento atribuido a jasontitus/loopedqwen). No es un modelo completo, sino un conjunto de pesos auxiliares de pequeño tamano (22,8 MB en su variante principal) que activan un bucle recurrente sobre las 16 capas centrales (L12..27) del transformer MoE subyacente. El problema que resuelve es el de mejorar el razonamiento en tareas de codigo y matematicas sin reentrenar ni modificar los pesos base del modelo.

La innovacion clave es el concepto de "pure-recurrence": el modelo base ejecuta sus 40 capas una sola vez por token (Prelude L0..11, Core L12..27, Coda L28..39), pero este adaptador hace que el tramo central se repita T=2 o T=3 veces, aumentando la profundidad efectiva de computo sin incrementar el numero de parametros. Los pesos base de Qwen4-35B-A3B permanecen 100% intactos y todas las matrices LoRA de capa tienen valor B exacto 0.0, de modo que solo se activan los mezcladores de frontera entre pasadas (HCWorkspaceEntry y HCCrossPassMixers).

Es relevante porque demuestra que un ajuste de apenas 22,8 MB puede producir ganancias medibles en LiveCodeBench v6 (+18,33 pp), AIME 2024 (+6,67 pp) y BFCL Tool Calling (+3,33 pp) sobre un modelo de 35B parametros totales y 10,2B activos, con licencia MIT y soporte para vLLM, MLX y el runtime sushi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer sobre Qwen4 MoE (40 capas = 10 × [3 Gated DeltaNet + 1 Qwen Sparse Attention]); bucle sobre L12..27 con T=2 o T=3 pasadas |
| Parametros totales | 35B (modelo base); adaptador de bucle: 22,8 MB (T=3) / 22,5 MB (T=2) en formato sushi, 104,6 MB en checkpoint canonico |
| Parametros activos | 10,2B (MoE del modelo base, 256 expertos + experto compartido) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 (modelo base Qwen4-35B-A3B-FP8), STQ y BF16 Cooler Pack (runtime sushi); pesos del adaptador en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoints canonicos v3 y looped-qwen4-exp-v1); sidecars para sushi y MLX/Hibana |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas organizadas en 10 macro-bloques de 4 capas cada uno (3 Gated DeltaNet + 1 Qwen Sparse Attention). Usa un highway residual de 4 flujos HyperConnection con S = 4 × 2048 = 8192, hidden_size de 2048, 256 expertos mas un experto compartido, y un lookup PLE de 3-gramas de 10,2B parametros en la capa L2. El adaptador congela Prelude (L0..11) y Coda (L28..39) y hace recurrir unicamente el tramo central L12..27, que contiene 4 macro-bloques hibridos.

El entrenamiento se realizo en fases: el checkpoint ganador (ckpt_best, Step 40, Fase A de canal abierto) se selecciono estrictamente por NLL de validacion retenida (nll_base_t1 = 0,16205 → nll_t2 = 0,15474 → nll_t3 = 0,15450, con loop_gain_t3 = +0,00755 nats). En esa fase lora_frozen = True, por lo que todas las matrices LoRA B de Core y Coda son exactamente 0.0. Solo estan activos el HCWorkspaceEntry de 4 flujos (rank = 128, s_hat_mode = "rms_match") y 4 HCCrossPassMixers de frontera QSA en L15, 19, 23 y 27 (rank = 128, mixer_source = "core_exit"), sumando 22,8 MB de pesos BF16 pre-plegados y cero GEMMs LoRA en tiempo de ejecucion. La innovacion tecnica destacable es el contrato "delta_rms_match" de la version v4, que iguala la relacion RMS por flujo (~20×) en los terminos delta de baja jerarquia gm/gamma.

## Capacidades

- Generacion de texto y razonamiento multi-paso con profundidad de computo ampliada mediante T=2 o T=3 pasadas sobre el tramo central.
- Generacion de codigo: mejoras medidas en LiveCodeBench v6 y en el subconjunto LCB Hard de 33 problemas.
- Razonamiento matematico: ganancias en AIME 2024 y AIME 2025 con reduccion de tokens (-13,9% en AIME 2025).
- Tool calling / function calling: soporte medido en BFCL Tool Calling (90,00% → 93,33%).
- Capacidades heredadas del modelo base Qwen4-35B-A3B (MoE con 256 expertos, PLE de 3-gramas).
- Soporte de decodificacion especulativa mediante LoopCD (VLLM_LOOPED_CD_OMEGA) en el motor vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el adaptador mejora LiveCodeBench v6 de 48,33% a 66,67%, por lo que resulta adecuado para pipelines de generacion y revision de codigo donde se sirve el modelo base con vLLM y se activa el bucle T=3 para tareas de mayor dificultad.
- Razonamiento matematico asistido: con +6,67 pp en AIME 2024 y +3,33 pp en AIME 2025 usando menos tokens, encaja en sistemas de resolucion de problemas matematicos paso a paso donde el coste por token es critico.
- Agentes con tool calling: el soporte BFCL de 93,33% permite integrarlo en agentes que invocan funciones externas (APIs, bases de datos) en flujos multi-paso.
- Despliegue en Apple Silicon: los sidecars sushi y MLX (22,8 MB / 23,4 MB) permiten ejecutar el modelo con bucle en portatiles y equipos con chip Apple mediante el runtime sushi o Hibana v4.
- Servicio de inferencia de alto throughput: con 1.120–1.360 tok/s en T=3 sobre una H100 de 80 GB, es viable para servir cargas concurrentes de generacion y razonamiento en una sola GPU.
- Experimentacion en investigacion de recurrencia: al mantener los pesos base intactos y solo 22,8 MB de adaptador, permite estudiar el efecto de la profundidad recurrente (T=1..8) sin reentrenar el modelo completo.
- Evaluacion comparativa de tecnicas de bucle: el checkpoint multi-horizonte alesha_v3 (T=1..8) sirve para analizar el equilibrio entre profundidad de bucle y latencia en distintos dominios.

## Benchmarks y rendimiento

| Benchmark | Base Qwen4-35B-A3B | Looped (T=3) | Delta |
|---|---|---|---|
| LiveCodeBench v6 | 48,33% | 66,67% | +18,33 pp |
| LCB Hard (33 problemas) | 18,18% | 30,30% | +12,12 pp |
| AIME 2024 | 86,67% | 93,33% | +6,67 pp |
| AIME 2025 | no disponible (base) | +3,33 pp | +3,33 pp (-13,9% tokens) |
| BFCL Tool Calling | 90,00% | 93,33% | +3,33 pp |
| NLL validacion (T=1 → T=3) | 0,16205 | 0,15450 | loop_gain_t3 = +0,00755 nats |

El autor referencia un scorecard completo de 8 suites y 681 problemas en SCORECARD_QWEN4_35B.md, pero los resultados individuales de esas suites no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen4-35B-A3B en FP8 con KV cache en FP8 cabe en 1× H100 de 80 GB; el adaptador anade solo 22,8 MB (sushi) o 104,6 MB (checkpoint canonico).
- GPU recomendadas: NVIDIA H100 de 80 GB (Hopper) para vLLM con soporte qwen4_moe; el autor documenta optimizaciones de motor (UVA PLE offload con engram_config cpu_offload, indexer QSA en FP8, CUDAGraphs FULL_DECODE_ONLY).
- Consumer GPU: no disponible en la informacion proporcionada; el modelo base de 35B en FP8 no cabe en GPUs de consumo tipicas.
- Apple Silicon: soportado via runtime sushi (STQ o BF16 Cooler Pack) y Hibana v4 / MLX con los sidecars de 22,8–23,4 MB.
- Opciones de despliegue: vLLM (plugin vllm_looped_qwen38, vllm 0.19.1rc1+), sushi v1.9.1/HEAD, Hibana v4, MLX, PyTorch Trainer (loopedqwen-next).
- Latencia y throughput: 1.120–1.360 tok/s en T=3 y 1.490–1.740 tok/s en T=2 sobre 1× H100 de 80 GB con las optimizaciones del motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B | 35B totales / 10,2B activos + 22,8 MB adaptador | no disponible | LCB v6 66,67%, AIME 2024 93,33% | MIT | Hugging Face + GitHub |
| Qwen4-35B-A3B (base) | 35B totales / 10,2B activos | no disponible | LCB v6 48,33%, AIME 2024 86,67% | no disponible | Hugging Face |
| Qwen4-35B-A3B-FP8 (base cuantizado) | 35B totales / 10,2B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- El adaptador depende de un runtime especifico (sushi v1.9.1/HEAD, Hibana v4, vLLM con soporte qwen4_moe); no funciona como un modelo autonomo en frameworks genericos sin el plugin correspondiente.
- El sidecar sushi/default_t3 no implementa aun delta_rms_match: true, por lo que la recurrencia s_hat dominante es bit-exacta pero los terminos delta gm/gamma no coinciden con mlx/default_t3 hasta aplicar el parche de ~25 lineas indicado.
- El checkpoint ganador esta en Fase A con lora_frozen = True, lo que implica que no hay ajuste fino de las capas Core/Coda; el margen de mejora adicional por esta via no esta cuantificado.
- Riesgo de alucinacion inherente al modelo base Qwen4-35B-A3B; el adaptador no incorpora mecanismos de verificacion factual.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue mas alla de la del modelo base.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener sus propias condiciones que deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es de 0,3 GB, por lo que la validacion externa es practicamente nula.
- Los benchmarks reportados provienen del propio autor y no se han replicado de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/emee-ai/Looped-Qwen4-35B-A3B
- GitHub trainer y benchmarks: https://github.com/jasontitus/loopedqwen
- GitHub loopedqwen-next: https://github.com/jasontitus/loopedqwen-next
- Especificacion sushi qwen4_moe: https://github.com/jasontitus/loopedqwen-next/blob/main/docs/SUSHI_QWEN4_35B.md
- Scorecard completo: https://github.com/jasontitus/loopedqwen/blob/main/runs/qwen4_35b_v41/SCORECARD_QWEN4_35B.md
- Optimizaciones del motor vLLM: https://github.com/jasontitus/loopedqwen/blob/main/docs/QWEN4_ENGINE_OPTIMIZATIONS.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
