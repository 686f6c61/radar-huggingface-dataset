# edwixx/diff-dsa-diffusiongemma-26b-a4b

## Resumen

Diff-DSA es un adaptador de atencion dispersa para el modelo de difusion de bloques `google/diffusiongemma-26B-A4B-it`, publicado por el usuario `edwixx`. No es un modelo autonomo: se compone de cinco indexadores de pagina (*page indexers*) ligeros, con 64 dimensiones y activacion ReLU, que se acoplan a las cinco capas de atencion global completa (D=512) del modelo base. El conjunto suma 3,28 millones de parametros (6,25 MB en BF16, 3,13 MB en FP8), con los pesos del modelo base completamente congelados durante el entrenamiento.

El problema que resuelve es doble en un modelo de difusion de bloques: por un lado, la cache KV global a 128K ocupa 2.560 MB en cinco capas; por otro, la atencion global completa sobre 128K tokens consume 3.799,9 ms en 48 pasos de denoising. El adaptador aprovecha que la seleccion de las paginas KV mas relevantes (top-10 % de paginas de 64 tokens) permanece entre el 87,5 % y el 95,6 % identica durante 6 a 12 pasos consecutivos, de modo que puede refrescarse cada K=6 pasos y descartarse el resto.

Es relevante ahora porque permite ejecutar contexto largo en el modelo base con una reduccion de VRAM de 9,89x y una aceleracion de 9,76x en GPU (3,99x con descarga a RAM de CPU), manteniendo o mejorando la precision en tareas de recuperacion con aguja en un pajar (NIAH) y GSM8K. El adaptador es compatible con el contrato de paginas logicas de 64 tokens que exigen los kernels de atencion block-sparse de vLLM (PR #72415) y SGLang (PR #55951).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de bloques (base) + indexadores de pagina post-RoPE d_idx=64 con ReLU sobre 5 capas globales D=512; GQA 16 Q : 2 KV; 25 capas de ventana deslizante |
| Parametros totales | 3,28 M en el adaptador (el modelo base tiene 26 B, con A4B de parametros activos) |
| Parametros activos | 4 B en el modelo base (MoE); el adaptador es denso y se activa por completo |
| Longitud de contexto | Evaluado hasta 128K (modelo base de difusion de bloques de 256 tokens de canvas) |
| Tipos de cuantizacion | BF16, FP8 (float8_e4m3fn con escalas por tensor), FP32 como pesos maestro del adaptador; en el base se recomienda GGUF Q4, Unsloth Q4 o NVIDIA NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`diff_dsa_indexers_bf16.safetensors`, `_fp8.safetensors`, `_master_fp32.safetensors`), mas `diff_dsa_config.json` y `release_summary.json` |

## Arquitectura y entrenamiento

El modelo base `google/diffusiongemma-26B-A4B-it` combina 5 capas de atencion global completa (indices `[5, 11, 17, 23, 29]`, con GQA 16 cabezas de query y 2 de key/value) con 25 capas de ventana deslizante. La generacion funciona por difusion de bloques: un canvas de 256 tokens se desruida contra una cache KV pasada congelada. Diff-DSA anade a cada capa global un indexador de pagina post-RoPE de 64 dimensiones con ReLU que puntua paginas de 64 tokens, selecciona el top-10 % (90 % restante se descarga a RAM de CPU si se activa `diff_dsa_cpu_offload`) y emite IDs de pagina logicos ordenados compatibles con los kernels block-sparse de vLLM y SGLang. La seleccion se refresca cada K=6 pasos de denoising. El repositorio incluye tambien una tecnica de entrenamiento gratis llamada `JumpCast` que permite reducir entre el 45 % y el 64 % de los FLOPs del MoE.

El entrenamiento destila la masa de atencion exacta por pagina post-RoPE (con `scaling=1.0`): la perdida es una KL divergence que preserva aguja, ponderada como `0.5 * mean + 0.5 * max` sobre tokens dentro de cada pagina de 64 tokens. El conjunto de datos fueron 350 documentos largos de `HuggingFaceFW/fineweb-edu` con prompts de recuperacion multi-profundidad. Se realizaron 13.565 actualizaciones con AdamW, LR coseno de 1e-3 a 1e-4, durante 8,28 minutos en una sola NVIDIA H200. El modelo base permanecio congelado al 100 % en BF16.

## Capacidades

- Generacion de texto autoregresiva por difusion de bloques sobre canvas de 256 tokens, con denoising iterativo.
- Atencion global de contexto largo con seleccion dispersa de paginas KV, permitiendo 128K con huella reducida.
- Capacidad de recuperacion con aguja en un pajar (NIAH) entre 4K y 32K con un 90 % de dispersion y K=6, superando ligeramente al modelo base (7/12 frente a 6/12) y empatando con el oraculo.
- Razonamiento aritmetico en GSM8K (85 %-95 % con JumpCast, frente al 85 % del base) con menor coste computacional.
- Uso de memoria hibrida GPU/CPU: el adaptador mantiene en GPU un indice de 2,50 MB y descarga el 90 % de las paginas globales a RAM fijada.
- Integracion con backends de inferencia mediante contrato de paginas logicas de 64 tokens (vLLM #72415, SGLang #55951).
- Capacidades de tool calling, agentes, vision, audio y multilingue: no disponibles en la informacion proporcionada (dependen del modelo base, no documentado en este adaptador).

## Casos de uso

- Recuperacion sobre documentos largos en produccion: el adaptador mantiene la precision NIAH (7/12 en 4K-32K) con un 90 % de dispersion y K=6, permitiendo procesar 128K tokens con 258,75 MB de KV global en lugar de 2.560 MB, lo que baja el requisito de GPU.
- Despliegue de contexto 128K en GPU de gama media: con `diff_dsa_cpu_offload` activado, el 90 % de las paginas KV vive en RAM de CPU y solo 2,50 MB de indice permanecen en GPU, reduciendo el coste de atencion global a 953,4 ms (3,99x frente al base) aun con descarga.
- Servidores de inferencia con vLLM o SGLang: el adaptador emite IDs de pagina compatibles con los kernels block-sparse ya integrados en ambos motores, de modo que se puede enchufar sin modificar el pipeline de servido.
- Razonamiento aritmetico con presupuesto de computo limitado: en GSM8K-20, JumpCast alcanza 17-19/20 (85 %-95 %) usando solo el 45 %-64 % de los FLOPs del MoE, util para desplegar tareas de matematicas con latencia acotada.
- Evaluacion y ajuste de politicas de dispersión: el adaptador expone `keep_ratio` (por defecto 0,10) y `refresh_interval` (por defecto 6), facilitando experimentos de calidad frente a coste en benchmarks NIAH y GSM8K.
- Investigacion en atencion dispersa para modelos de difusion: el codigo y benchmarks publicos en `anurag12-webster/diff-dsa` permiten reproducir el training (8,28 min en una H200) y extender el metodo a otras arquitecturas con GQA.
- Prototipado de asistentes sobre corpus largos en local: en equipos de 16-24 GB se recomienda combinar este adaptador con pesos del base pre-cuantizados a 4 bits (GGUF Q4, Unsloth Q4 o NVFP4), dejando la atencion dispersa como palanca para el contexto extendido.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en NVIDIA H200:

| Metrica | Base (`DiffusionGemma-26B-A4B`) | Diff-DSA + JumpCast |
|---|---|---|
| VRAM de KV global a 128K (5 capas) | 2.560 MB | 258,75 MB (9,89x menos) |
| Atencion global 128K en 48 pasos | 3.799,9 ms | 389,2 ms en GPU (9,76x) / 953,4 ms con descarga a CPU (3,99x) |
| NIAH 4K-32K (12 tareas, 90 % dispersion, K=6) | 6/12 (50,0 %) | 7/12 (58,3 %) (igual que el oraculo 7/12) |
| NIAH con descarga a CPU en vivo (`v1`, 8K-32K) | 2/4 | 3/4 (90 % de KV en RAM) |
| GSM8K-20 con JumpCast | 17/20 (85 %) | 17-19/20 (85 %-95 %) con 45 %-64 % de FLOPs del MoE |

No hay cifras publicadas de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Adaptador: 6,25 MB en BF16 (3,28 M de parametros) o 3,13 MB en FP8; cabe en cualquier GPU.
- Modelo base: 26 B de parametros totales con A4B activos. La model card advierte de que el modelo base necesita pesos pre-cuantizados a 4 bits para 16-24 GB de VRAM (GGUF Q4, Unsloth Q4 o NVIDIA NVFP4); `bitsandbytes` NF4 no es compatible porque omite los tensores MoE 3D fusionados de `DiffusionGemma` (~22 B de parametros).
- KV global a 128K: 258,75 MB con Diff-DSA (frente a 2.560 MB en el base) o descarga del 90 % a RAM de CPU con `diff_dsa_cpu_offload`, dejando 2,50 MB de indice en GPU.
- GPU de referencia para medidas: NVIDIA H200. GPU concretas adicionales recomendadas: no disponibles en la documentacion.
- Despliegue: `transformers` con `DiffusionGemmaForBlockDiffusion` mas el paquete `diff-dsa`; kernels block-sparse en vLLM (PR #72415) y SGLang (PR #55951); no se documenta compatibilidad con llama.cpp u Ollama.
- Latencia: atencion global a 128K en 48 pasos, 389,2 ms (GPU) y 953,4 ms (descarga a CPU); 5,26x de aceleracion a 32K.
- Throughput: no disponible.

## Comparativa con modelos similares

No hay otros adaptadores de atencion dispersa para modelos de difusion de bloques en la informacion disponible. La comparacion relevante es frente al modelo base:

| Modelo | Parametros | Contexto | NIAH 4K-32K | KV 128K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `google/diffusiongemma-26B-A4B-it` (base) | 26 B totales, 4 B activos | 128K en evaluacion | 6/12 | 2.560 MB | no disponible en la informacion | Hugging Face |
| Diff-DSA sobre el base | 26 B + 3,28 M del adaptador | 128K | 7/12 | 258,75 MB | Apache-2.0 | Hugging Face (`edwixx/diff-dsa-diffusiongemma-26b-a4b`) |

## Limitaciones y advertencias

- El adaptador solo acelera la atencion global D=512 y reduce la cache KV; los pesos de 26 B del base son identicos y no se modifican.
- `bitsandbytes` NF4 no funciona con los tensores MoE 3D fusionados del base: hay que usar cuantizaciones de 4 bits pre-empaquetadas (GGUF Q4, Unsloth Q4, NVFP4).
- No hay informacion sobre sesgos del adaptador; los sesgos del modelo de difusion base no se detallan en la model card.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; persiste el del modelo base.
- Los resultados NIAH se miden con 90 % de dispersion y K=6; otras configuraciones de `keep_ratio` o `refresh_interval` no estan documentadas.
- El adaptador requiere el paquete `diff-dsa` desde GitHub y los kernels block-sparse de vLLM/SGLang para aprovechar el contrato de paginas; sin ellos, la seleccion dispersa no se materializa en aceleracion.
- La licencia Apache-2.0 aplica al adaptador; la del modelo base debe verificarse antes de uso comercial.
- No hay informacion sobre rendimiento multilingue, tool calling, agentes ni capacidades multimodales en esta publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/edwixx/diff-dsa-diffusiongemma-26b-a4b
- Modelo base: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Repositorio del proyecto: https://github.com/anurag12-webster/diff-dsa
- PR de vLLM con kernel block-sparse: `vllm#72415` (referenciado en la model card)
- PR de SGLang con kernel block-sparse: `sglang#55951` (referenciado en la model card)
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
