# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B

## Resumen

Loop4-HC v3.0 es un adaptador de profundidad recurrente (recurrent-depth sidecar) de tipo "zero-LoRA" para el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario 0xBakeer. No es un modelo completo, sino un conjunto de 76 tensores de puente (bridges) que se acoplan al modelo base congelado sin modificar ninguno de sus pesos. El sidecar pesa 34,82 MB en BF16 o 69,64 MB en FP32 y contiene 17,41 millones de parametros, una fraccion minima frente a los 35.000 millones del modelo base.

La innovacion consiste en iterar las 16 capas centrales del transformer (L12..27) dos o tres veces por token, mientras las capas iniciales (prelude) y finales (coda) se ejecutan una sola vez. Esto incrementa la "profundidad latente" del razonamiento sin anadir parametros al modelo base ni reentrenarlo. El adaptador se distribuye como plugin para vLLM (`vllm-loop4hc`) y es compatible de forma zero-shot con las cuantizaciones BF16, FP8 y NVFP4 del modelo base.

Es relevante porque demuestra una via de mejora del razonamiento con un coste de almacenamiento minimo (decenas de MB) y sin necesidad de reentrenar ni re-cuantizar el modelo subyacente. Los benchmarks publicados por el autor muestran mejoras moderadas pero consistentes en tareas de razonamiento (GPQA Diamond +7,1 pp, BBH +5,0 pp en modo Uniform T=3) a cambio de un mayor coste computacional por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de profundidad recurrente (looped-transformer) sobre Qwen4-MoE; puentes Depth-AttnRes de 4 flujos |
| Parametros totales | 17,41 M (sidecar); modelo base Qwen4-35B-A3B: 35 000 M |
| Parametros activos | No disponible para el sidecar; el modelo base es MoE con 256 expertos enrutados |
| Longitud de contexto | No disponible (depende del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | Sidecar en BF16 y FP32 (no debe cuantizarse); base compatible en BF16, FP8 y NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16: 34,82 MB; FP32: 69,64 MB) |

## Arquitectura y entrenamiento

El adaptador opera sobre la arquitectura `qwen4_moe` del modelo base: 40 capas, `hc_count = 4`, `hidden_size = 2048`, 256 expertos enrutados y un mecanismo PLE de 3-gramas en la capa L2. La estructura se divide en prelude (L0..11, incluida la consulta PLE), nucleo recurrente (L12..27, compuesto por 4 bloques de [3 GDN + 1 QSA]) y coda (L28..39). Solo el nucleo se itera T = 2 o T = 3 veces, con estados KV y Gated DeltaNet independientes por pasada.

Los puentes Depth-AttnRes se organizan en dos componentes: `DepthAttnResWorkspaceEntry` (rank 128, query_dim 64), que aplica atencion softmax de profundidad por flujo sobre [anchor, s_hat_0, ..., s_hat_{p-1}] mas un puente residual entre flujos con RMS emparejado antes de cada pasada p >= 1; y `DepthAttnResCrossPassMixer` en las cuatro salidas QSA (L15, 19, 23, 27), que aplica atencion de profundidad post-capa sobre los taps de pasadas anteriores con compuerta convexa acotada. Los 76 tensores operan en FP32 internamente sobre el flujo residual BF16 de 8192 dimensiones y 4 flujos, sin editar ni un solo peso del modelo base.

El autor no detalla en la informacion disponible el dataset de entrenamiento, el numero de tokens ni si se empleo RLHF o DPO. Se mencionan dos modos de inferencia: Uniform T=3 (recurrencia sobre prompt y generacion) y Prompt-Split T=3 (T_prompt=1 -> T_gen=3, preservando las caches KV/GDN estandar del prompt), con una extrapolacion opcional LoopCD-Hidden (omega = 0,15) para cargas de razonamiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso con profundidad latente incrementada mediante recurrencia (T=2 o T=3).
- Razonamiento matematico (AIME 2024, MATH-500) y logica formal (BBH, ZebraLogic).
- Generacion y correccion de codigo (HumanEval+, HumanEvalFix, LiveCodeBench).
- Tool calling / function calling, evaluado con BFCL (92,50 % en modo Uniform T=3).
- Planificacion agentica multi-paso (`agentic_state_planner`, hasta 100,00 % con Uniform T=3 + CD).
- Modo thinking con etiquetas think, con reduccion del numero de tokens de pensamiento en algunos benchmarks (AIME 2024: -11,3 % de tokens en Uniform T=3).
- Compatibilidad zero-shot con cuantizaciones FP8 y NVFP4 del modelo base sin reentrenamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico de competicion: el modelo mejora AIME 2024 de 76,7 % a 80,0 % en modo Uniform T=3, por lo que resulta adecuado para pipelines de resolucion de problemas matematicos donde prima la precision sobre la latencia.
- Planificacion agentica: con `agentic_state_planner` alcanzando 100,00 % en modo Uniform T=3 + CD, el adaptador encaja en sistemas de agentes que requieren descomposicion de tareas y mantenimiento de estado a lo largo de multiples pasos.
- Tool calling en produccion: el 92,50 % en BFCL con 160 tokens de media permite integrar el modelo en asistentes que invocan APIs externas con esquemas JSON bien definidos.
- Razonamiento cientifico sin thinking: GPQA Diamond sube de 43,9 % a 51,0 % en modo No-Think, util para entornos donde el presupuesto de tokens de pensamiento es limitado o la latencia es critica.
- Correccion de codigo: HumanEvalFix alcanza 99,39 % en modo Prompt-Split T=3 + CD, adecuado para pipelines de CI/CD que detectan y reparan errores en parches generados automaticamente.
- Investigacion sobre profundidad recurrente: al ser un sidecar de 34,82 MB con pesos congelados, sirve como banco de pruebas reproducible para estudiar el efecto de la recurrencia en el razonamiento sin reentrenar el modelo base.
- Despliegue en infraestructura existente: al no modificar los pesos base, el adaptador se puede anadir a un despliegue vLLM ya operativo de Qwen4-35B-A3B en FP8 o NVFP4 sin re-cuantizar ni duplicar el modelo.

## Benchmarks y rendimiento

Suite greedy BF16 (temp=0,0, 1.192 problemas):

| Benchmark (N, ajuste) | Stock T=1 | Uniform T=3 | PS T=3 + CD 0,15 |
|---|---:|---:|---:|
| AIME 2024 (30, max=6144) | 76,7 % | 80,0 % (+3,3 pp) | 76,7 % (+0,0 pp) |
| GPQA Diamond (198, No-Think) | 43,9 % | 51,0 % (+7,1 pp) | 47,5 % (+3,5 pp) |
| MATH-500 No-Think (200, L3-5) | 46,5 % | 47,0 % (+0,5 pp) | 47,0 % (+0,5 pp) |
| MATH-500 @ 512 tok (100, L4-5) | 63,0 % | 60,0 % (-3,0 pp) | 65,0 % (+2,0 pp) |
| MATH-500 @ 1024 tok (100, L4-5) | 64,0 % | 59,0 % (-5,0 pp) | 66,0 % (+2,0 pp) |
| BBH State & Logic (200, No-Think) | 63,5 % | 68,5 % (+5,0 pp) | 65,0 % (+1,5 pp) |
| ZebraLogic @ 512 (100) | 54,0 % | 58,0 % (+4,0 pp) | 57,0 % (+3,0 pp) |
| HumanEval+ (164, No-Think) | 83,5 % | 80,5 % (-3,1 pp) | 82,9 % (-0,6 pp) |
| IFEval (200, No-Think) | 58,5 % | 54,0 % (-4,5 pp) | 58,0 % (-0,5 pp) |
| Macro 8 benchmarks | 61,20 % | 62,38 % (+1,18 pp) | 62,39 % (+1,19 pp) |

Suite vLLM de 8 conjuntos (681 problemas) sobre Qwen4-35B-A3B-FP8, 1x H200, `--think-cap 32768`:

| Suite (n, protocolo) | Stock T=1 | Uniform T=3 | Unif T=3 + CD | Prompt-Split T=3 | PS T=3 + CD |
|---|---:|---:|---:|---:|---:|
| bfcl_tool_calling (120, det) | 91,67 % | 92,50 % | 91,67 % | 92,50 % | 91,67 % |
| agentic_state_planner (80) | 96,25 % | 96,25 % | 100,00 % | 98,75 % | 97,50 % |
| humanevalfix_think (164) | 98,17 % | 98,17 % | 97,56 % | 96,34 % | 99,39 % |
| livecodebench_v6 (60) | 66,67 % | 61,67 % | 63,33 % | 63,33 % | 61,67 % |
| lcb_dsv41_all33 (33, det) | 39,39 % | 39,39 % | 33,33 % | 42,42 % | 36,36 % |
| aime_2024 (30) | 86,67 % | 93,33 % | 86,67 % | 90,00 % | 90,00 % |
| aime_2025 (30) | 86,67 % | 90,00 % | 83,33 % (dato parcial) | No disponible | No disponible |

Los datos de la ultima fila estan incompletos en la informacion proporcionada.

## Requisitos de hardware

- VRAM: el sidecar anade solo 34,82 MB (BF16) o 69,64 MB (FP32), por lo que el requisito dominante es el del modelo base Qwen4-35B-A3B. La VRAM total depende de la cuantizacion del base (BF16, FP8 o NVFP4); no se especifican cifras concretas en la informacion disponible.
- GPU recomendadas: la evaluacion vLLM se realizo en 1x H200 con la imagen `vllm/vllm-openai:qwen4`. Para el modelo base de 35B se requieren GPUs de datacenter (H100, H200, A100 80 GB) salvo que se use cuantizacion agresiva.
- GPU de consumo: no disponible; el tamano del modelo base hace improbable su ajuste en GPUs de consumo sin cuantizacion adicional.
- Despliegue: vLLM con el plugin `vllm-loop4hc` (`pip install --no-deps ./vllm-loop4hc`), usando `--trust-remote-code`, `--hf-overrides` para la arquitectura `Loop4HCQwen4MoeForCausalLM`, `--engram-config '{"cpu_offload": true}'` y `--attention-config '{"indexer_kv_dtype": "fp8"}'`. No se mencionan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de latencia ni throughput. El coste computacional aumenta con T (hasta 3 pasadas por las 16 capas centrales), aunque en AIME 2024 Uniform T=3 se observo una reduccion del 11,3 % en tokens generados y en AIME 2025 del 26,2 % (dato parcial).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Loop4-HC v3.0 (este) | 17,41 M (sidecar) + 35 000 M (base) | No disponible | Apache 2.0 | Adaptador recurrente zero-LoRA; requiere vLLM y el base Qwen4-35B-A3B |
| Qwen4-35B-A3B (stock T=1) | 35 000 M | No disponible | Apache 2.0 | Modelo base sin adaptador; referencia de los benchmarks |
| Qwen4-35B-A3B-FP8 | 35 000 M | No disponible | Apache 2.0 | Cuantizacion FP8 del base; compatible con el sidecar |
| Qwen4-35B-A3B-NVFP4 | 35 000 M | No disponible | Apache 2.0 | Cuantizacion NVFP4 del base; compatible con el sidecar |

No se dispone de informacion sobre otros adaptadores de profundidad recurrente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen4-35B-A3B y el plugin `vllm-loop4hc`; no funciona en llama.cpp, Ollama ni TGI segun la informacion disponible.
- El sidecar no debe cuantizarse ni fusionarse con el modelo base; hacerlo invalida el diseno zero-LoRA y los checksums publicados.
- El coste computacional crece con T: hasta tres pasadas por las 16 capas centrales incrementan el tiempo de inferencia, aunque en algunos benchmarks se compensa con menos tokens de salida.
- Rendimiento desigual: HumanEval+ (-3,1 pp), IFEval (-4,5 pp) y LiveCodeBench v6 (-5,0 pp) empeoran en modo Uniform T=3; no es una mejora universal.
- Riesgo de alucinacion: no se documenta en la informacion disponible; aplican los riesgos inherentes al modelo base.
- Sesgos: no documentados en la informacion proporcionada.
- Idiomas: no se especifican los idiomas soportados por el adaptador ni por el base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no detalla restricciones adicionales ni condiciones de atribucion mas alla de la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion muy reciente (diciembre de 2026) sin validacion independiente.
- Los benchmarks son autoinformados por el autor; no se han replicado de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
