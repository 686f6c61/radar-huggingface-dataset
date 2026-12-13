# asf0/Qwen4-35B-A3B-Strix-Mixed16

## Resumen

Qwen4-35B-A3B-Strix-Mixed16 es una cuantizacion mixta de precision del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario asf0. Se trata de un checkpoint derivado que combina GPTQ de 4 bits (W4A16 con grupo de 16, transformada de Hadamard H128 y tabla de busqueda LUT16) en 24 de las capas MoE con int8 calibrado por canal (W8A16/W8A8) en las 16 capas MoE de mayor error de reconstruccion, seleccionadas mediante la metrica `down_rel_mse` de GPTQ. Las capas de atencion y GDN permanecen en bf16 fuera de las capas promovidas.

La relevancia de este checkpoint es su orientacion especifica a hardware: esta disenado para AMD Strix Halo (arquitectura `gfx1151`) y depende de `libstrix` (`strix-vllm`), una variante de vLLM con kernels y despacho MoE mixto propios. Segun la model card, no funciona en CUDA estandar ni en ROCm upstream, lo que lo convierte en una pieza de infraestructura muy especializada mas que en un modelo de proposito general.

El modelo base es un MoE de 35B de parametros totales con 3B activos (segun el identificador), con capacidad multimodal image-text-to-text y licencia Apache 2.0. El objetivo declarado es preservar la calidad del BF16 oficial reduciendo el uso de memoria para liberar cache KV en un unico nodo Strix Halo con `GPU_UTIL=0.80`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y capas GDN; cuantizacion mixta GPTQ + int8 |
| Parametros totales | 35B (segun identificador; recuento sin verificar) |
| Parametros activos | 3B (segun identificador; recuento sin verificar) |
| Longitud de contexto | no disponible (la model card evalua NIAH hasta 120k) |
| Tipos de cuantizacion | W4A16-G16-H128-LUT16 (24 capas MoE), int8 W8A16/W8A8 con H128 (16 capas MoE), bf16 en atencion/GDN, PLE en float8_e4m3fn, KV cache fp8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vllm |
| Tamano del repo | 53.8 GB |
| Hardware objetivo | AMD Strix Halo (`gfx1151`), requiere `libstrix` / `strix-vllm` |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) que alterna capas de atencion y capas GDN (Gated DeltaNet, segun la nomenclatura de la model card). El proceso de cuantizacion es el elemento diferencial: se aplica GPTQ calibrado con transformada de Hadamard de 128 y tabla LUT16 con grupo de 16 sobre 24 capas MoE, y se promueven a int8 calibrado por canal las 16 capas MoE con mayor error de reconstruccion (`down_rel_mse`), identificadas como `{15, 16, 20, 21, 23, 25, 27-34, 36, 37}`. Las capas de atencion y GDN se mantienen en bf16, y los embeddings PLE n-gram se toman en `float8_e4m3fn` de los shards oficiales del modelo FP8.

El despacho MoE mixto y los kernels W8A16/W8A8 son aportados por `libstrix`, lo que implica que la inferencia correcta depende de esa implementacion concreta. No se documentan en la informacion disponible los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO), ni innovaciones de decodificacion mas alla del soporte de decodificacion especulativa MTP con 2 tokens.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text, heredadas del modelo base.
- Razonamiento matematico con modo thinking (evaluado en MATH-500 con 4096 tokens de pensamiento).
- Generacion de codigo (evaluado en HumanEval).
- Seguimiento de instrucciones (evaluado en IFEval con 541 prompts y 834 instrucciones).
- Recuperacion en contexto largo: NIAH superado al 100% en 32k, 64k y 120k.
- Decodificacion especulativa MTP con 2 tokens, con throughput medido de 78.2 / 139.9 / 178.0 tok/s para n=1/4/8.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en un unico nodo AMD Strix Halo: el checkpoint libera 35.52 GiB de cache KV con `GPU_UTIL=0.80` (2.40M tokens, factor 18.30x a 131k), lo que permite servir contextos muy largos en hardware de clase consumer sin multi-GPU.
- Analisis de documentos extensos con imagen y texto: al mantener NIAH al 100% hasta 120k y disponer de una cache KV amplia, es adecuado para resumir o consultar corpus largos con referencias visuales.
- Razonamiento matematico asistido: con el modo thinking activado y 4096 tokens de presupuesto, mantiene un 68.0% en MATH-500, apto para tutoria o verificacion de derivaciones paso a paso.
- Generacion de codigo en entornos de desarrollo locales: el 91.5% en HumanEval permite usarlo como asistente de autocompletado y generacion de funciones en un equipo de sobremesa con GPU integrada AMD.
- Evaluacion de tecnicas de cuantizacion: su mezcla por capas y las metricas KLD/PPL publicadas lo convierten en un banco de pruebas para investigar el impacto de la precision mixta en MoE.
- Servicio de inferencia de baja concurrencia en el borde: el throughput de 78-178 tok/s con MTP=2 es suficiente para asistentes personales o prototipos con un solo usuario.
- Investigacion sobre kernels ROCm: sirve como caso de referencia para validar `libstrix` y el despacho MoE mixto frente a implementaciones upstream.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando BF16 oficial, FP8 oficial y Mixed-16 sobre Strix Halo con KV cache fp8:

| Metrica | BF16 oficial | FP8 oficial | Mixed-16 |
|---|---|---|---|
| WikiText-2 8k KLD / PPL (delta) | Ref / 3.166 | 0.01939 / +0.70% | 0.02294 / +0.22% (3.173) |
| WikiText-2 32k KLD / PPL (delta) | Ref / 3.334 | 0.01555 / +0.29% | 0.01930 / -1.00% (3.301) |
| Multi-Domain 8k KLD / PPL | Ref / 1.460 | 0.01088 / -0.23% | 0.01401 / -0.22% (97.83% Top-1) |
| GSM8K (n=250, greedy) | 240/250 (96.0%) | 239/250 (95.6%) | 245/250 (98.0%) |
| HumanEval (n=164) | 151/164 (92.1%) | 152/164 (92.7%) | 150/164 (91.5%) |
| IFEval (541 prompts / 834 inst) | 78.7% / 85.5% | 80.4% / 86.6% | 78.4% / 84.8% |
| MATH-500 (thinking, 4096 tok) | 343/500 (68.6%) | 344/500 (68.8%) | 340/500 (68.0%) |
| NIAH (32k/64k/120k x 5) | 15/15 (100%) | 15/15 (100%) | 15/15 (100%) |
| Cache KV libre (GPU_UTIL=0.80) | no disponible | no disponible | 35.52 GiB (2.40M tok, 18.30x a 131k) |
| Decode MTP=2 (n=1/4/8) | no disponible | no disponible | 78.2 / 139.9 / 178.0 tok/s |

## Requisitos de hardware

- GPU: exclusivamente AMD Strix Halo (`gfx1151`); no funciona en CUDA estandar ni en ROCm upstream.
- Software: requiere `libstrix` / `strix-vllm` con soporte de despacho MoE mixto y kernels W8A16/W8A8.
- VRAM: el checkpoint ocupa 53.8 GB en disco; la model card reporta 35.52 GiB de cache KV libre con `GPU_UTIL=0.80`, pero no se detalla el consumo total de pesos en memoria.
- Cabe en GPU consumer: si, en el caso concreto de Strix Halo (memoria unificada); no se garantiza en otras GPU de consumo.
- Despliegue: vLLM con la variante `strix-vllm`; no se mencionan llama.cpp, Ollama ni TGI.
- Flags recomendados: `STRIX_MOE_INT8_W8A16=1`, `STRIX_LM_HEAD_W8=w4rescore`, `MTP=2`, `--kv-cache-dtype=fp8 --trust-remote-code --engram-config={"disk_offload": false, "cpu_offload": false}`.
- Latencia y throughput: 78.2 tok/s con n=1, 139.9 tok/s con n=4 y 178.0 tok/s con n=8 en decodificacion MTP=2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 oficial) | 35B totales / 3B activos | no disponible | bf16 | Apache 2.0 | GPU generica |
| Qwen4-35B-A3B-FP8 oficial | 35B totales / 3B activos | no disponible | float8 | Apache 2.0 | GPU generica |
| Qwen4-35B-A3B-Strix-Mixed16 | 35B totales / 3B activos | no disponible | mixta W4/W8 + bf16 | Apache 2.0 | AMD Strix Halo con libstrix |

La ventaja de Mixed-16 frente a las variantes oficiales es la reduccion de memoria que permite una cache KV de 35.52 GiB, con una degradacion de calidad medida muy contenida (delta de PPL de +0.22% en WikiText-2 8k). El coste es la dependencia total de un stack de software no estandar y de un unico tipo de hardware.

## Limitaciones y advertencias

- No es ejecutable en CUDA estandar ni en ROCm upstream: requiere `libstrix` (`strix-vllm`) y kernels propios.
- Dependencia de hardware unico (AMD Strix Halo, `gfx1151`), lo que limita portabilidad y reproducibilidad.
- El recuento de parametros del identificador no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- Los resultados de benchmarks son del autor y estan medidos sobre un unico hardware y configuracion; no hay validacion independiente.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero la viabilidad practica queda condicionada por la dependencia de `libstrix`.
- Las capas de atencion y GDN permanecen en bf16, por lo que el ahorro de memoria no es homogeneo en toda la red.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-Mixed16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Shards FP8 oficiales (PLE): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio `libstrix` / `strix-vllm`: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
