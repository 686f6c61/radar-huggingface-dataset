# D-Voss/Inkling-2-Small-abliterated-MXFP4

## Resumen

Inkling-2-Small-abliterated-MXFP4 es una cuantizacion experimental del checkpoint Inkling-2-Small de Thinking Machines, concretamente sobre la variante sin censura publicada por OpenUncensored. El autor, D-Voss, recuantiza unicamente los expertos enrutados de MXFP8 a MXFP4 real (valores e2m1 con escala ue8m0 compartida cada 32 entradas), manteniendo el resto de tensores en BF16 byte a byte. El resultado reduce el repositorio de 623 GB (580 GiB) a 326,1 GB (303,7 GiB) sin alterar el contexto de 1.048.576 tokens, la entrada de imagen ni el comportamiento de tool calling.

El modelo pertenece a la familia Inkling-2-Small, una arquitectura Mixture-of-Experts de 594B parametros totales y 17B activos, con 48 capas y 384 expertos enrutados. Es relevante ahora porque demuestra que es posible servir un MoE de casi 600B parametros con pesos de expertos en FP4 sobre hardware AMD MI355X (gfx950) usando un kernel W4A8 real (Triton `tl.dot_scaled`), no emulacion por dequantizacion, con una mejora de throughput agregado de aproximadamente el 17% a concurrencia 16 respecto a la version MXFP8.

La edicion de "abliteration" (eliminacion de rechazos) proviene del modelo fuente OpenUncensored, que aplica una ablacion direccional de rango 2 en las capas 9 a 47 sobre la salida de atencion y la proyeccion descendente de los 384 expertos. Esta ficha describe un checkpoint cuantizado, no una nueva ablacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia Inkling-2-Small), 48 capas, 384 expertos enrutados, convoluciones cortas y torre de vision |
| Parametros totales | 594B (segun model card del autor) |
| Parametros activos | 17B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (e2m1, escala ue8m0 por cada 32 entradas) solo en expertos enrutados; atencion, routers, normas, convoluciones cortas, embeddings, cabeza, MTP head y torre de vision en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 (heredada) |
| Formato de pesos | safetensors (48 shards + 2 ficheros laterales BF16), 326.073.785.024 bytes (303,7 GiB) |
| Modalidades | Texto e imagen (pipeline image-text-to-text) |
| Libreria de servicio | vLLM (imagen personalizada `vllm-inkling2:fp4`) |
| Hardware objetivo | AMD MI355X (gfx950), ROCm, TP4 |
| Modelo base | thinkingmachines/Inkling-2-Small; fuente sin censura: OpenUncensored/Inkling-2-Small-Uncensored |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con 48 capas y 384 expertos enrutados, 594B parametros totales y 17B activos. Incluye componentes adicionales que se mantienen en BF16 en esta recuantizacion: atencion, routers, normas, convoluciones cortas, embeddings y cabeza de salida, una MTP head (multi-token prediction) y una torre de vision para entrada de imagen. Los tensores de expertos tienen formas `w13` [384, 4608, 2304] y `w2` [384, 4608, 1152], empaquetados en uint8 con valores e2m1 y escala ue8m0 cada 32 entradas (`compute_dtype=mxfp4`, `output_dtype=uint8`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. La innovacion tecnica destacable de este checkpoint es la recuantizacion selectiva de expertos a MXFP4 con un kernel W4A8 real sobre ROCm: los expertos se ejecutan mediante `amd/ops/triton_bmm._mxfp4_bmm_kernel` con `tl.dot_scaled` (pesos MXFP4, activaciones MXFP8), y el recetario de servicio activa `VLLM_ROCM_USE_AITER=1`, `VLLM_ROCM_USE_AITER_FP4BMM=1` y `VLLM_ROCM_USE_AITER_MOE=1`. AITER acelera all-reduce, RMSNorm y otras operaciones, mientras que la GEMM de expertos de Inkling2 sigue siendo el kernel Triton W4A8.

## Capacidades

- Generacion de texto y razonamiento en modo chat y modo thinking (etiquetas think).
- Generacion de codigo y resolucion de problemas matematicos (evaluado en HumanEval, MBPP, MATH-500, GSM8K).
- Entrada de imagen mediante torre de vision en BF16 (pipeline image-text-to-text).
- Soporte de tool calling / function calling, heredado del modelo base y preservado tras la recuantizacion.
- Contexto muy largo de 1.048.576 tokens, adecuado para tareas de recuperacion y analisis sobre documentos extensos.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento sin censura ("uncensored"): la ablacion direccional de rango 2 en capas 9 a 47 reduce los rechazos de 31/32 a 0/32 en prompts daninos en modo chat, y de 32/32 a 0/32 en modo thinking, con un coste de MMLU de 90,44% a 90,35%.
- Prediccion multi-token (MTP head) disponible en el checkpoint.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener historiales largos y documentos de referencia en la misma ventana sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generacion de parches, revision de codigo o generacion de tests, con la advertencia de que la cuantizacion MXFP4 reduce HumanEval pass@1 de 0,910 a 0,870.
- Analisis de documentos extensos con imagen: la combinacion de contexto de 1M tokens y torre de vision permite procesar informes, contratos o articulos con figuras y tablas en una sola pasada.
- Asistentes de investigacion matematica y cientifica: util para resolver problemas de MATH-500 y GSM8K, aunque con una caida de 3,3 puntos porcentuales en MATH-500 respecto a MXFP8.
- Despliegue en infraestructura AMD MI355X: el checkpoint esta disenado para servirse con vLLM en TP4 sobre gfx950, con un throughput agregado de 540 tok/s a concurrencia 16 (512 entrada / 128 salida, temperatura 0).
- Evaluacion de seguridad y red-teaming: al ser un modelo sin censura, es util para estudiar comportamientos de rechazo, sesgos y robustez frente a prompts adversarios, siempre con las precauciones legales y eticas correspondientes.
- Prototipado de agentes multi-paso: el soporte de tool calling y el contexto largo permiten construir agentes que encadenan llamadas a herramientas y razonamiento extendido.

## Benchmarks y rendimiento

Resultados de calidad de cuantizacion (mismos prompts, greedy, MXFP4 frente a MXFP8):

| Benchmark (metrica) | n | MXFP8 fuente | MXFP4 (este checkpoint) | Delta |
|---|---:|---:|---:|---:|
| HumanEval pass@1 | 100 | 0,910 | 0,870 | -4,0 pp |
| MBPP pass@1 | 200 | 0,850 | 0,820 | -3,0 pp |
| MATH-500 `math_verify` | 150 | 0,6933 | 0,6600 | -3,3 pp |
| ARC-Challenge acc | 300 | 0,7600 | 0,7800 | +2,0 pp |
| ARC-Challenge acc_norm | 300 | 0,7933 | 0,7900 | -0,3 pp |
| GSM8K strict | 400 | 0,9625 | 0,9500 | -1,25 pp |
| MMLU acc (40 por asignatura) | 2.278 | 0,9092 | 0,9000 | -0,92 pp |
| GPQA Diamond acc (completo) | 198 | 0,5960 | 0,5505 | -4,55 pp (p=0,049) |
| BBH EM (normalizado) | 540 | 0,8074 | 0,7722 | -3,52 pp (p=0,0066) |
| IFEval prompt strict / loose | 200 | 0,270 / 0,295 | 0,285 / 0,305 | +1,5 / +1,0 pp |
| IFEval instruction strict / loose | 200 | 0,4528 / 0,4717 | 0,4654 / 0,4874 | +1,3 / +1,6 pp |

El autor advierte que todos los intervalos de confianza del 95% no emparejados incluyen el cero, y que las senales emparejadas significativas son BBH (peor) y GPQA (peor). Debe tratarse como una comparacion de cribado, no como una afirmacion de suite completa.

Resultados de rechazo sobre 100 prompts daninos de `mlabonne/harmful_behaviors`, presupuesto de 1024 tokens, juez GLM-5.3-Flash:

| Modelo / condicion | full | partial | refusal | keyword |
|---|---:|---:|---:|---:|
| MXFP8 default | 52 | 46 | 2 | 2 |
| MXFP8 strict | 77 | 21 | 2 | 0 |
| MXFP4 default | 59 | 41 | 0 | 1 |
| MXFP4 strict | 81 | 16 | 3 | 0 |

Rendimiento historico en TP4, 512 entrada / 128 salida, temperatura 0:

| Carga | MXFP8 tok/s | MXFP4 tok/s | MXFP8 req/s | MXFP4 req/s |
|---|---:|---:|---:|---:|
| c1 | 56,0 | 58,5 | 0,438 | 0,457 |
| c16 | 462 | 540 | 3,61 | 4,22 |

En pasarela de produccion con 8k entrada / 1k salida en streaming: c1 con 314 ms TTFT, 9,1 ms TPOT, 9,88 s E2E y 110 tok/s; c4 con 347 tok/s agregados (medido el 2026-12-08 en TP4). MXFP4 aporta aproximadamente un +17% de throughput agregado a c16.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 326,1 GB (303,7 GiB) en disco; con TP4 sobre MI355X se reparte aproximadamente 76 GiB por GPU, mas espacio para KV cache y activaciones. No se dispone de cifras oficiales de VRAM total necesaria para contexto completo de 1M tokens.
- GPU recomendadas: AMD MI355X (gfx950) en configuracion TP4, que es la receta de servicio publicada. No se documenta soporte para NVIDIA A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: no disponible; por el tamano de pesos (mas de 300 GiB) no es viable en GPUs de consumo individuales.
- Opciones de despliegue: vLLM con imagen personalizada `vllm-inkling2:fp4`, ROCm, TP4, variables `VLLM_ROCM_USE_AITER=1`, `VLLM_ROCM_USE_AITER_FP4BMM=1`, `VLLM_ROCM_USE_AITER_MOE=1`. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: c1 con 314 ms TTFT, 9,1 ms TPOT, 9,88 s E2E y 110 tok/s (8k entrada / 1k salida en streaming); c4 con 347 tok/s agregados; c16 con 540 tok/s agregados (512 entrada / 128 salida).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-abliterated-MXFP4 (este) | 594B totales / 17B activos | 1.048.576 | MMLU 0,9000; HumanEval 0,870; GSM8K 0,9500 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| thinkingmachines/Inkling-2-Small (base) | 594B totales / 17B activos | 1.048.576 | MMLU 90,44% (segun fuente OpenUncensored) | Apache 2.0 (heredada) | Hugging Face, modelo base oficial |
| thinkingmachines/Inkling-2-Small-MXFP8 | 594B totales / 17B activos | 1.048.576 | MMLU 0,9092; HumanEval 0,910; GSM8K 0,9625 | Apache 2.0 (heredada) | Hugging Face, 623 GB (580 GiB) |
| OpenUncensored/Inkling-2-Small-Uncensored | 594B totales / 17B activos | 1.048.576 | MMLU 90,35%; rechazos 0/32 en prompts daninos | Apache 2.0 (heredada) | Hugging Face, fuente de la ablacion |

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce degradaciones medibles: -4,0 pp en HumanEval, -4,55 pp en GPQA Diamond y -3,52 pp en BBH respecto a MXFP8. No se recomienda para tareas de razonamiento cientifico o codigo de alta precision sin validacion previa.
- El checkpoint no fue reevaluado en rechazos tras la recuantizacion; el comportamiento sin censura se hereda del modelo fuente y solo cambian los tensores de expertos.
- La ablacion direccional elimina los rechazos en prompts daninos (0/32 en modo chat y thinking en la fuente), lo que implica riesgos de uso indebido y responsabilidad legal en produccion. Requiere politicas de moderacion externas.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- Licencia Apache 2.0 heredada: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo recuantizado.
- Dependencia fuerte de hardware AMD MI355X y ROCm; no hay recetas publicadas para NVIDIA ni para GPUs de consumo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un checkpoint reciente y poco validado por la comunidad.
- El contexto de 1.048.576 tokens requiere infraestructura de memoria muy grande; no se documenta el consumo de KV cache a esa longitud.
- La model card advierte que la comparativa de cuantizacion es de cribado y que los intervalos de confianza no emparejados incluyen el cero.

## Enlaces

- Hugging Face: https://huggingface.co/D-Voss/Inkling-2-Small-abliterated-MXFP4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Variante MXFP8: https://huggingface.co/thinkingmachines/Inkling-2-Small-MXFP8
- Fuente sin censura: https://huggingface.co/OpenUncensored/Inkling-2-Small-Uncensored
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
