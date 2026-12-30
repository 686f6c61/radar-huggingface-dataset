# GameAsset-dev/Qwen4-35B-A3B-NVFP4-QAT

## Resumen

GameAsset-dev/Qwen4-35B-A3B-NVFP4-QAT es una cuantización NVFP4 con entrenamiento consciente de la cuantización (QAT) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario GameAsset-dev (Estudio-Tech ApS). El modelo está pensado para servir inferencia de un MoE de 35B parámetros totales y 3B activos en hardware Blackwell (`sm_121a`), en particular en una NVIDIA DGX Spark (GB10), reduciendo el checkpoint activo a 18,81 GiB en modo W4A4 y 18,81 GiB en W4A16.

El interés del checkpoint reside en su metodología: MR-GPTQ con compensación de Hessian, escalas de entrada unificadas entre `gate_proj` y `up_proj` para aprovechar el kernel agrupado de Blackwell, y una etapa final de QAT W4A4 con adaptadores QA-LoRA de rango 16 plegados sobre los pesos NVFP4. El autor reporta la perplejidad más baja entre las cuantizaciones públicas NVFP4 de este modelo base (4,6912 en W4A16 y 4,7185 en W4A4 sobre `ninfer-ppl-1m-v1`), además de 99,0 % en GSM8K (100 ítems, W4A4) y un rendimiento de 280,21 tok/s en decodificación `tg128 @ d16384, c=2` sobre una única DGX Spark.

El repositorio se publica con licencia Apache 2.0 y ofrece doble formato: raíz en safetensors compatible con ModelOpt NVFP4 (vLLM, SGLang, TensorRT-LLM, GameAsset-Infer) y una subcarpeta `infernix/` con ficheros `.infernix` y `.infernix.ngram` preconvertidos para el motor GameAsset-Infer. El contexto de los benchmarks alcanza los 100 000 tokens, aunque la longitud de contexto oficial del modelo base no se detalla en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) Qwen4, 40 capas, 256 expertos enrutados por capa (según metodología QAT); tipo `qwen4_moe`, multimodal imagen-texto a texto según pipeline del repo |
| Parametros totales | 35B (nombre del modelo) |
| Parametros activos | 3B (nombre del modelo A3B) |
| Longitud de contexto | No disponible (los benchmarks evalúan hasta 100 000 tokens) |
| Tipos de cuantizacion | NVFP4, W4A16 y W4A4, `group_size=16`, pesos y escalas ModelOpt |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4 con shards BF16 exactos para PLE); carpeta `infernix/` con `.infernix` y `.infernix.ngram` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B: 40 capas con 256 expertos enrutados por capa (10 240 matrices de expertos en total), 35B parámetros totales y 3B activos. Sobre esta base se aplica una cuantización NVFP4 con `group_size=16` en dos fases principales. La primera es una calibración MR-GPTQ ponderada por Hessian sobre 131 000 tokens (128 × 1024 tokens de múltiples dominios, unos 4096 tokens por experto), con compensación de error mediante inversa de Hessian vía Cholesky para las 10 240 matrices de expertos. Además, se unifican las escalas de entrada de `gate_proj` y `up_proj` (`input_scale = max(g, u)`) en todos los expertos, lo que permite despachar al kernel `wide::grouped_kernel` de Blackwell y reporta una aceleración de prefill de 3,06× frente a escalas separadas.

La segunda fase es una QAT W4A4 de extremo a extremo con profesor BF16: se entrenan adaptadores QA-LoRA de rango 16 sobre los 256 expertos NVFP4, junto con proyecciones densas y routers, con STE W4A4 exacto frente a log-probabilidades top-64 del profesor BF16 en caché. La KL forward en held-out baja de 0,07596 a 0,06274 nats (−17,4 %). Los adaptadores se pliegan después en los pesos NVFP4 de ModelOpt sin coste de inferencia en tiempo de ejecución. La model card menciona también una protección empírica de 17 tensores contra picos, aunque el texto disponible queda truncado en ese punto. Los scripts de cuantización y QAT están publicados en `tools/qwen4_qat/` del repositorio GameAsset-Infer.

## Capacidades

- Generación de texto y conversación multiturna (pipeline `text-generation`, tag `conversational`).
- Procesamiento imagen-texto a texto según los tags del repositorio (`image-text-to-text`).
- Razonamiento matemático: 99,0 % en GSM8K (99/100, decodificación greedy en W4A4) y 90,0 % en MMLU-STEM (90/100).
- Generación de código y coherencia en dominios técnicos: perplejidad de 1,6584–1,6654 en el dominio Code del banco `ninfer-ppl-1m-v1`.
- Multilingüismo parcial evaluado con ZhWiki (perplejidad 5,6525 en W4A16), pero sin lista de idiomas oficial.
- Capacidad de servirse en vLLM, SGLang, TensorRT-LLM y GameAsset-Infer con el mismo checkpoint de raíz; la carpeta `infernix/` añade arranque sin conversión en Blackwell `sm_121a`.
- No se detallan capacidades de tool calling, agentes o modos de razonamiento extendido en la información disponible.

## Casos de uso

- Servicio de inferencia cuantizada en una DGX Spark: el checkpoint de 18,81 GiB en W4A4 cabe en una única GB10 y alcanza 280,21 tok/s de decodificación con 14 000 tokens de prefijo, por lo que es adecuado para asistente personal o servidor local de desarrollo en un equipo que no dispone de A100/H100.
- Atención al cliente con contexto largo: los benchmarks con `ctx_pp @ d100000` (9219,62 tok/s de prefill) y `tg128 @ d100000` (246,43 tok/s) muestran que el modelo mantiene rendimiento con ventanas de hasta 100 000 tokens, útil para bases de conocimiento y conversaciones extensas.
- Procesamiento por lotes de documentos y conversaciones (c=10): con 646,46 tok/s agregados en decodificación, el modelo es viable para resumir y clasificar lotes de tickets o correos en un único nodo.
- Servicio de código en pipelines internos: el dominio Code del banco de perplejidad (1,658–1,665) y la compatibilidad con vLLM y SGLang permiten montar un endpoint OpenAI-compatible para autocompletado o revisión de código en CI.
- Evaluación de cuantizaciones y reproducción de metodología QAT: los scripts en `tools/qwen4_qat/` y los bancos publicados permiten que equipos de investigación reproduzcan el pipeline MR-GPTQ + QA-LoRA y comparen contra RadixArk-NVFP4-Dense8, NVIDIA-NVFP4-Dense8 y FastQ-RHT16.
- Investigación de MoE en Blackwell: el modelo sirve para estudiar el efecto de escalas unificadas `gate_proj`/`up_proj`, el despacho a `wide::grouped_kernel` y la ganancia de prefill (3,06×) en arquitecturas GB10/GB200.
- Uso multimodal ligero: el tag `image-text-to-text` lo habilita para tareas de imagen-texto en aplicaciones de GameAsset.dev y TheNinja-RPG donde se requiere procesar capturas y texto, siempre que la implementación del servicio soporte esa modalidad.

## Benchmarks y rendimiento

Perplejidad (`ninfer-ppl-1m-v1 --quick --kv-dtype fp8`, 261 161 tokens, 4 dominios):

| Modelo | VRAM activa | Modo | PPL global ↓ | WikiText ↓ | PG-19 ↓ | ZhWiki ↓ | Code ↓ |
|---|---:|---|---:|---:|---:|---:|---:|
| GameAsset-dev/Qwen4-35B-A3B-NVFP4-QAT | 18,81 GiB | W4A16 | 4,6912 | 6,5480 | 7,8260 | 5,6525 | 1,6584 |
| GameAsset-dev/Qwen4-35B-A3B-NVFP4-QAT | 18,81 GiB | W4A4 | 4,7185 | 6,5943 | 7,8557 | 5,6983 | 1,6654 |
| RadixArk-NVFP4-Dense8 | 23,40 GiB | W4A16 | 4,7256 | 6,5863 | 7,8605 | 5,7617 | 1,6580 |
| NVIDIA-NVFP4-Dense8 | 23,40 GiB | W4A16 | 4,7318 | 6,5859 | 7,9075 | 5,7553 | 1,6587 |
| NVIDIA-NVFP4-Dense8 | 23,40 GiB | W4A4 | 4,7595 | 6,6306 | 7,9484 | 5,8081 | 1,6625 |
| RadixArk-NVFP4-Dense8 | 23,40 GiB | W4A4 | 4,7607 | 6,6397 | 7,9354 | 5,8132 | 1,6632 |
| FastQ-RHT16 (eugene-kamenev) | 18,68 GiB | W4A16 | 4,7896 | 6,6788 | 8,0173 | 5,8593 | 1,6633 |
| FastQ-RHT16 (eugene-kamenev) | 18,68 GiB | W4A4 | 4,8201 | 6,7323 | 8,0698 | 5,9043 | 1,6687 |

Precisión downstream (decodificación greedy, W4A4) y KL frente al profesor BF16:

| Modelo | GSM8K (100) ↑ | MMLU-STEM (100) ↑ | Coherencia (`llama-benchy`) |
|---|---:|---:|---:|
| GameAsset-dev/Qwen4-35B-A3B-NVFP4-QAT | 99,0 % (99/100) | 90,0 % (90/100) | PASSED |
| RadixArk-NVFP4-Dense8 | 98,0 % (98/100) | 95,0 % (95/100) | PASSED |
| FastQ-RHT16 | 97,0 % (97/100) | 91,0 % (91/100) | PASSED |

La KL forward top-64 frente al Qwen4-35B-A3B BF16 sin modificar pasa de 0,07596 a 0,06274 nats tras la etapa Stage-3B de QAT W4A4.

Rendimiento en 1× NVIDIA DGX Spark (GB10 `sm_121a`, `llama-benchy --runs 3`, GameAsset-Infer):

| Benchmark | Ours (35B NVFP4-QAT) | FastQ-RHT16 (V7) | NVIDIA-Dense8 | RadixArk-Dense8 |
|---|---:|---:|---:|---:|
| `tg128 @ d16384 (c2)` | 280,21 tok/s (pico 282,4) | 251,88 tok/s | 186,30 tok/s | 181,70 tok/s |
| `ctx_pp @ d16384 (c2)` | 9 082,73 tok/s | 8 728,19 tok/s | ~5 400 tok/s | ~5 400 tok/s |
| `pp2048 @ d16384 (c2)` | 7 648,83 tok/s | 7 054,95 tok/s | 5 368,50 tok/s | 5 425,50 tok/s |
| `tg128 (c10)` | 646,46 tok/s (pico 696,3) | 645,94 tok/s | 291,00 tok/s | 296,40 tok/s |
| `ctx_pp @ d100000 (c2)` | 9 219,62 tok/s | 9 012,88 tok/s | no disponible | no disponible |
| `tg128 @ d100000 (c2)` | 246,43 tok/s | 237,85 tok/s | no disponible | no disponible |
| `tg128 @ d100000 (c10)` | 473,84 tok/s (pico 550,7) | 467,04 tok/s | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: 18,81 GiB de pesos activos en W4A16 y W4A4 según la model card; hay que sumar la caché KV (FP8 en los benchmarks) y el overhead del motor, por lo que una GPU de 24 GiB es el mínimo práctico para prefijos cortos y conviene 32–48 GiB para contextos de 16 000–100 000 tokens.
- GPU objetivo declaradas: NVIDIA Blackwell `sm_121a`, en particular DGX Spark (GB10) y GB10/GB200; los kernels NVFP4 requieren arquitectura Blackwell.
- En GPU de consumo: no cabe en RTX 4090 (24 GiB) en la práctica, ya que apenas quedan 5 GiB tras los pesos y el contexto consume memoria; no se recomienda su uso en Ada Lovelace porque no soporta NVFP4 nativo.
- Opciones de despliegue: vLLM, SGLang, TensorRT-LLM y GameAsset-Infer (este último con la carpeta `infernix/`, 18,81 GiB `.infernix` más 20,48 GB `.infernix.ngram` para arranque sin conversión).
- Latencia y throughput en DGX Spark: 280,21 tok/s de decodificación `tg128 @ d16384, c=2`, 646,46 tok/s con `c=10`, 9082,73 tok/s de prefill `ctx_pp @ d16384, c=2` y 9219,62 tok/s con prefijo de 100 000 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | VRAM activa | PPL global ↓ | GSM8K ↑ | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| GameAsset-dev/Qwen4-35B-A3B-NVFP4-QAT | 35B / 3B activos | NVFP4 QAT W4A16/W4A4 | 18,81 GiB | 4,6912 (W4A16) / 4,7185 (W4A4) | 99,0 % | Apache 2.0 | Hugging Face, repo hoy sin descargas |
| RadixArk-NVFP4-Dense8 | 35B / 3B activos | NVFP4 W4A16/W4A4 | 23,40 GiB | 4,7256 / 4,7607 | 98,0 % | no disponible | públicos en Hugging Face |
| NVIDIA-NVFP4-Dense8 | 35B / 3B activos | NVFP4 W4A16/W4A4 | 23,40 GiB | 4,7318 / 4,7595 | no disponible | no disponible | públicos en Hugging Face |
| FastQ-RHT16 (eugene-kamenev) | 35B / 3B activos | NVFP4 W4A16/W4A4 | 18,68 GiB | 4,7896 / 4,8201 | 97,0 % | no disponible | público en Hugging Face |

El checkpoint propuesto ocupa hasta 4,59 GiB menos que las variantes Dense8 y mantiene la mejor PPL global en ambos modos, con 280,21 tok/s en decodificación frente a 251,88 tok/s de FastQ-RHT16 y 181,70–186,30 tok/s de las Dense8. En MMLU-STEM, la variante RadixArk (95,0 %) supera el 90,0 % reportado aquí, y en el dominio Code las Dense8 Dense8 W4A16 quedan ligeramente por delante (1,6580–1,6587 frente a 1,6584).

## Limitaciones y advertencias

- Requiere NVIDIA Blackwell (`sm_121a` o superior) para los kernels NVFP4; no es utilizable en Ampere, Ada o Hopper sin fallback a otro formato.
- Es una cuantización de 4 bits: la pérdida frente al BF16 existe (KL forward 0,06274 nats) y el rendimiento en MMLU-STEM (90 %) queda 5 puntos por debajo de RadixArk; en tareas sensibles a precisión conviene validar contra el modelo BF16.
- Los resultados se han medido con un conjunto pequeño de downstream (100 ítems de GSM8K y 100 de MMLU-STEM) y un banco de perplejidad propio (`ninfer-ppl-1m-v1`), no con suites estándar completas como MMLU de 14 000 ítems o HumanEval; conviene tratarlos como orientativos.
- La model card no declara idiomas soportados ni inventario de sesgos; el único dato multilingüe es la perplejidad en ZhWiki.
- La sección de la model card sobre protección de picos queda truncada en la información disponible, por lo que se desconoce el alcance real de esa medida.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de auditoría independiente.
- Apache 2.0 permite uso comercial, pero las etiquetas y el modo multimodal `image-text-to-text` no se describen con detalle; comprobar la compatibilidad real del motor elegido antes de desplegar en producción.
- El tag `base_model:Qwen/Qwen4-35B-A3B` implica que cualquier limitación del modelo base (alucinación, sesgo, contexto máximo) se hereda; la longitud de contexto oficial no figura en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/GameAsset-dev/Qwen4-35B-A3B-NVFP4-QAT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GameAsset-Infer y scripts QAT: https://github.com/studie-tech/GameAsset-Infer
- Scripts de cuantización y QAT: https://github.com/studie-tech/GameAsset-Infer/tree/main/tools/qwen4_qat
- Sitio del autor: https://www.gameasset.dev
- Aplicaciones asociadas: https://www.theninja-rpg.com y https://www.reviewduck.ai
- Artículo o paper específico: no disponible
