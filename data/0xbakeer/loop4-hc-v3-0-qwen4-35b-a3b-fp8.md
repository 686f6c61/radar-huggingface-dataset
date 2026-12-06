# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-FP8

## Resumen

Loop4-HC v3.0 (FP8 Bundle) es un paquete de pesos publicado por el desarrollador independiente 0xBakeer que combina los pesos base oficiales de Qwen/Qwen4-35B-A3B-FP8 con un adaptador de profundidad recurrente denominado Loop4-HC v3.0. El adaptador es un sidecar de 17,41 millones de parametros (34,82 MB en BF16 o 69,64 MB en FP32) que no modifica ni re-cuantiza ningun peso del modelo base: implementa un bucle recurrente sobre las capas centrales del transformer y puentes de atencion en profundidad sobre un flujo residual de cuatro vias.

El modelo base es un transformer MoE de tipo qwen4_moe con 40 capas, hidden_size de 2048 y 256 expertos enrutados, con un total de 56.823.261.843 parametros reales segun los safetensors del repositorio y un tamano de repo de 60,3 GB. El pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidades multimodales de entrada de imagen y texto heredadas del base. La innovacion del bundle es que el mismo sidecar BF16/FP32 sin cuantizar se transfiere de forma zero-shot entre cuantizaciones del base (BF16, FP8 y NVFP4) sin reentrenamiento.

La relevancia de esta publicacion radica en que demuestra una via de incremento de capacidad en inferencia sin tocar los pesos base: el autor reporta una macro de 81,02% en una evaluacion de 8 suites con vLLM sobre 1 GPU H200 en modo Uniform T=3, frente a 80,29% del base con T=1, con un throughput de entre 1.000 y 1.453 tokens por segundo. La licencia es Apache 2.0 y el bundle esta pensado para motores de inferencia con soporte de bucle (vllm-loop4hc, SGLang y ExLlamaV3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con adaptador de profundidad recurrente zero-LoRA (looped-transformer, depth-attnres) |
| Parametros totales | 56.823.261.843 (pesos base FP8); sidecar adicional de 17,41 M de parametros |
| Parametros activos | no disponible (el base es MoE con 256 expertos enrutados, pero no se detalla el numero de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos base); sidecar en BF16 y FP32 sin cuantizar; transferible a bases BF16, FP8 y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (base FP8 y sidecar BF16/FP32) |
| Capas | 40 (prelude L0-11, nucleo bucleado L12-27, coda L28-39) |
| Hidden size | 2048 |
| Expertos enrutados | 256 |
| Flujo residual | 4 vias, [N, 8192] |
| Modos de inferencia | Uniform T=3 y Prompt-Split T=3 (T_prompt=1 a T_gen=3) |
| Motores soportados | vllm-loop4hc, SGLang, ExLlamaV3 |

## Arquitectura y entrenamiento

El base es un transformer MoE de 40 capas con 2048 dimensiones ocultas y 256 expertos enrutados, que combina atencion clasica con capas Gated DeltaNet (GDN) y Qwen Sparse Attention (QSA). El adaptador Loop4-HC v3.0 anade un mecanismo de profundidad recurrente sin editar ningun peso del base: las capas L0-11 (prelude, incluida una busqueda PLE de 3-gramas) y L28-39 (coda) se ejecutan una vez por token, mientras que las 16 capas centrales L12-27, organizadas como 4 bloques de [3 GDN + 1 QSA], se iteran T=2 o T=3 veces con estados KV y GDN independientes por pasada.

El sidecar se compone de 76 tensores de puente que operan exclusivamente sobre el flujo residual de 4 vias en BF16, con computo interno en FP32. Incluye un DepthAttnResWorkspaceEntry (rank 128, query_dim 64) que aplica atencion softmax en profundidad sobre [anchor, s_hat_0, ..., s_hat_{p-1}] con un puente residual cruzado entre vias RMS-matched antes de cada pasada recurrente p >= 1, y un DepthAttnResCrossPassMixer en las cuatro salidas QSA (L15, 19, 23 y 27) con gating convexo acotado para evitar la explosion de norma multiplicativa. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO para el adaptador.

## Capacidades

- Generacion de texto y razonamiento con profundidad latente configurable mediante el numero de pasadas del bucle (T=2 o T=3).
- Razonamiento matematico y resolucion de problemas de competicion (AIME 2024, MATH-500) con modo de pensamiento y etiquetas think.
- Razonamiento logico y planificacion multi-paso (BBH State & Logic, ZebraLogic, agentic_state_planner).
- Generacion y correccion de codigo (HumanEval+, HumanEvalFix).
- Tool calling y function calling (evaluado en bfcl_tool_calling).
- Seguimiento de instrucciones (IFEval).
- Entrada multimodal imagen-texto segun el pipeline declarado image-text-to-text.
- Dos modos de inferencia: Uniform T=3, que aplica recurrencia plena a prompt y generacion, y Prompt-Split T=3, que conserva las caches KV/GDN del prompt en T=1 y aplica T=3 solo en generacion.
- Transferencia zero-shot del sidecar entre cuantizaciones del base (BF16, FP8, NVFP4) sin reentrenar.

## Casos de uso

- Razonamiento cientifico y tecnico asistido: el modo Uniform T=3 mejora GPQA Diamond No-Think en 7,1 puntos porcentuales frente al base (51,0% frente a 43,9%), por lo que resulta adecuado para preguntas de nivel posgrado en fisica, quimica y biologia donde se busca profundidad de razonamiento sin cadena de pensamiento explicita.
- Planificacion agentica multi-paso: en agentic_state_planner alcanza 98,75% con Prompt-Split T=3 y 100,00% con Uniform T=3 mas CD, lo que lo hace util para orquestadores de agentes que necesitan descomponer tareas y mantener estado entre pasos.
- Integracion de herramientas en produccion: con 92,50% en bfcl_tool_calling y soporte de function calling, puede conectarse a APIs externas en pipelines de automatizacion donde el modelo decide que herramienta invocar y con que argumentos.
- Generacion de codigo con verificacion: HumanEval+ se mantiene en 80,5% con Uniform T=3 y 82,9% con Prompt-Split T=3, adecuado para asistentes de codigo que priorizan correccion sobre velocidad y pueden tolerar el coste del bucle.
- Resolucion de problemas matematicos con presupuesto de tokens: en MATH-500 a 512 y 1024 tokens, el modo Prompt-Split T=3 mejora al base (65,0% y 66,0% frente a 63,0% y 64,0%), util para tutoria matematica o generacion de soluciones paso a paso con limite de longitud.
- Razonamiento logico y rompecabezas: ZebraLogic a 512 sube a 58,0% con Uniform T=3 frente a 54,0% del base, apropiado para tareas de constraint satisfaction y generacion de puzzles verificables.
- Despliegue en infraestructura existente: al no requerir re-cuantizacion del base y mantener el config.json compatible, puede servirse con vllm-loop4hc sobre los pesos FP8 oficiales en una sola GPU H200 a 1.000-1.453 tokens por segundo, lo que facilita su adopcion en clusters ya preparados para Qwen4.

## Benchmarks y rendimiento

Evaluacion greedy BF16 multi-benchmark (temp=0.0, 1.192 problemas):

| Benchmark (N, ajuste) | Stock T=1 | Uniform T=3 | PS T=3 + CD 0.15 |
|---|---:|---:|---:|
| AIME 2024 (30, max=6144) | 76,7% | 80,0% (+3,3 pp) | 76,7% (+0,0 pp) |
| GPQA Diamond (198, No-Think) | 43,9% | 51,0% (+7,1 pp) | 47,5% (+3,5 pp) |
| MATH-500 No-Think (200, L3-5) | 46,5% | 47,0% (+0,5 pp) | 47,0% (+0,5 pp) |
| MATH-500 @ 512 tok (100, L4-5) | 63,0% | 60,0% (-3,0 pp) | 65,0% (+2,0 pp) |
| MATH-500 @ 1024 tok (100, L4-5) | 64,0% | 59,0% (-5,0 pp) | 66,0% (+2,0 pp) |
| BBH State & Logic (200, No-Think) | 63,5% | 68,5% (+5,0 pp) | 65,0% (+1,5 pp) |
| ZebraLogic @ 512 (100) | 54,0% | 58,0% (+4,0 pp) | 57,0% (+3,0 pp) |
| HumanEval+ (164, No-Think) | 83,5% | 80,5% (-3,1 pp) | 82,9% (-0,6 pp) |
| IFEval (200, No-Think) | 58,5% | 54,0% (-4,5 pp) | 58,0% (-0,5 pp) |
| Macro 8 benchmarks | 61,20% | 62,38% (+1,18 pp) | 62,39% (+1,19 pp) |

Evaluacion vLLM sobre Qwen/Qwen4-35B-A3B-FP8 (1x H200, vllm/vllm-openai:qwen4, think-cap 32768, 681 problemas):

| Suite (n, protocolo) | Stock T=1 | Uniform T=3 | Unif T=3 + CD | Prompt-Split T=3 | PS T=3 + CD |
|---|---:|---:|---:|---:|---:|
| bfcl_tool_calling (120, det) | 91,67% (156t) | 92,50% (160t) | 91,67% (153t) | 92,50% (160t) | 91,67% (153t) |
| agentic_state_planner (80) | 96,25% (2229t) | 96,25% (2147t) | 100,00% (2369t) | 98,75% (2638t) | 97,50% (2474t) |
| humanevalfix_think (164) | no disponible (dato truncado en la model card) | no disponible | no disponible | no disponible | no disponible |

Macro de las 8 suites en vLLM: 80,29% con Stock T=1, 81,02% con Uniform T=3 y 80,86% con Prompt-Split T=3. El autor reporta ademas 42,42% en LCB Hard 33 determinista con Prompt-Split T=3.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,3 GB en FP8; se requiere al menos una GPU con 80 GB de memoria para cargar los pesos FP8 completos mas el sidecar y las caches. No se dispone de estimaciones de VRAM para cuantizaciones inferiores.
- GPU recomendadas: el autor valida el despliegue en 1x NVIDIA H200. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el tamano del repo (60,3 GB) hace inviable su carga completa en GPUs consumer de 24 GB sin cuantizacion adicional del base, no documentada.
- Opciones de despliegue: vllm-loop4hc (paquete propio instalado con pip --no-deps), SGLang y ExLlamaV3, con auto-descubrimiento del directorio loop4hc/ y soporte de CPU offload del engram via --engram-config.
- Latencia y throughput: 1.000-1.453 tokens por segundo en 1x H200 con FULL_DECODE_ONLY CUDA Graphs, segun la receta verificada del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop4-HC v3.0 Qwen4-35B-A3B FP8 | 56,82 mM (base) + 17,41 M (sidecar) | no disponible | 81,02% macro 8 suites vLLM | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56,82 mM | no disponible | 80,29% macro 8 suites vLLM | no disponible en la informacion | Hugging Face |
| Qwen/Qwen4-35B-A3B (base BF16) | 56,82 mM | no disponible | 61,20% macro 8 benchmarks BF16 | no disponible en la informacion | Hugging Face |

La comparativa se limita al propio base y a sus variantes de cuantizacion porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria. No disponible para alternativas de terceros.

## Limitaciones y advertencias

- El adaptador requiere motores de inferencia con soporte de bucle (vllm-loop4hc, SGLang, ExLlamaV3); un servidor vLLM estandar no aplicara la recurrencia y el modelo se comportara como el base.
- El sidecar no debe cuantizarse ni fusionarse con los pesos base: hacerlo rompe la premisa de transferencia zero-shot y puede degradar los puentes de atencion en profundidad.
- El modo Uniform T=3 mejora el razonamiento pero empeora tareas de instrucciones y codigo: IFEval cae 4,5 pp y HumanEval+ 3,1 pp frente al base, por lo que no es adecuado como configuracion universal.
- El modo Prompt-Split T=3 con CD 0.15 reduce el uso de etiquetas think en AIME 2024 un 14,3% sin ganancia de precision, lo que puede afectar a flujos que dependen de la cadena de pensamiento explicita.
- No se han publicado datos sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del adaptador; se heredan los del base Qwen4, no documentados en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un desarrollador independiente: no hay validacion externa de los resultados reportados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener condiciones adicionales no detalladas en la informacion proporcionada; conviene verificar la licencia del base antes de desplegar en produccion.
- El rendimiento reportado se ha medido exclusivamente en 1x H200 con la imagen vllm/vllm-openai:qwen4; no hay datos de latencia ni throughput en otras GPUs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-FP8
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo base BF16: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version previa del adaptador: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de SGLang: https://github.com/sgl-project/sglang
- Repositorio de ExLlamaV3: https://github.com/turboderp-org/exllamav3
