# austindixson/Edge0-120B-MLX

## Resumen

Edge0-120B-MLX es un port de inferencia para Apple Silicon del modelo Edge0/Edge0-120B-q3k, un modelo de lenguaje de tipo mezcla de expertos (MoE) con 120 mil millones de parametros totales y 8,64 mil millones activos por token, derivado a su vez de Qwen/Qwen3.8-Flash-Next. Lo desarrolla el autor independiente austindixson y se publica tambien bajo la organizacion mlx-community. El repositorio no redistribuye los pesos oficiales (un pack de 86,8 GiB); en su lugar contiene el codigo del loader, kernels Metal personalizados, tests, resultados medidos y un informe HTML autocontenido que lee el pack oficial en su lugar.

El problema que resuelve es permitir ejecutar un modelo de 120B en hardware de consumo Apple Silicon (un MacBook Pro con M3 Max y 128 GB de memoria unificada) mediante repacking sin perdida de tensores Q8_0/Q4_0/Q2_0 a cuantizaciones afines de MLX en tiempo de carga, junto con decodificacion especulativa MTP (multi-token prediction) que duplica el throughput de decodificacion en modo agente.

Es relevante ahora porque demuestra que arquitecturas hibridas complejas (GatedDeltaNet + atencion QSA, MoE latente de 512 expertos, Hyper-Connections de 4 flujos) pueden portarse a MLX con kernels Metal propios y alcanzar velocidades practicas (54,27 tok/s en decodificacion agente con MTP) en un portatil, con una degradacion de perplejidad de solo +1,48% al pasar de Q8_0 a Q4_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 48 capas GatedDeltaNet + QSA, MoE latente de 512 expertos, Hyper-Connections de 4 flujos, MTP draft head |
| Parametros totales | 120B (120 mil millones) |
| Parametros activos | 8,64B por token |
| Longitud de contexto | no disponible (los benchmarks usan ventanas de 2048 tokens y prefill hasta 16K) |
| Tipos de cuantizacion | Q8_0, Q4_0, Q2_0, Q3_K, IQ4_NL (repacking a afines MLX); latent dense por defecto Q4_0, opcion Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Edge0 Community Model License 1.0 (pesos) + Qwen Community License 1.0 (material upstream); codigo del port Apache 2.0 |
| Formato de pesos | GGUF/Strata (model-skeleton.gguf, experts.bin, latent_dense_q{4,8}.bin, ple-fp8.gguf, MTP, tokenizer); repacking a MLX en carga |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con 48 capas que combinan GatedDeltaNet (un mecanismo de estado recurrente lineal) y atencion QSA, organizadas con Hyper-Connections de 4 flujos. La capa de mezcla de expertos es latente y contiene 512 expertos, de los cuales se activan 8,64B parametros por token sobre los 120B totales. Incluye ademas una PLE (probabilistic lookup embedding) n-gram en FP8 E4M3 mapeada en memoria y una cabeza draft MTP de 1,26B parametros en Q2_0 para decodificacion especulativa.

El modelo base Edge0/Edge0-120B-q3k deriva de Qwen/Qwen3.8-Flash-Next, por lo que hereda el entrenamiento de Qwen y el post-entrenamiento de Edge0. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable del port es el repacking sin perdida en tiempo de carga (error absoluto maximo 0,0 en los tests de dequantizacion para Q3_K, IQ4_NL, Q8_0, Q4_0 y Q2_0) y los kernels Metal fusionados para el MoE latente, con error relativo maximo de 2,06e-7 en gate+up+SiLU y 3,05e-7 en down-proj.

## Capacidades

- Generacion de texto autoregresiva con modo chat y modo agente.
- Razonamiento multi-paso y decodificacion especulativa MTP con rollback de cache (k=3 y k=4).
- Prefill por trozos (chunked prefill) con cache KV en BF16 o INT8.
- Coherencia codiciosa verificada: 7/8 prompts pasaron la comprobacion estricta de subcadena y los 8 fueron factualmente correctos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo agente con MTP, MoE latente con 512 expertos, PLE n-gram en FP8.

## Casos de uso

- Inferencia local en portatil Apple Silicon: ejecutar un modelo de 120B en un MacBook Pro M3 Max de 128 GB con un pico de memoria MLX de 46,30 GB, adecuado para desarrolladores que quieren privacidad sin depender de la nube.
- Generacion de codigo asistida en local: el modelo deriva de Qwen y el port incluye modo chat y agente; se puede integrar en editores o terminales que invoquen `run_generate.py --chat` para autocompletado y explicacion de codigo sin enviar datos a terceros.
- Agentes autonomos de multiples pasos: la decodificacion MTP con k=3 alcanza 54,27 tok/s en modo agente (2,00x frente a 27,08 tok/s sin MTP), lo que lo hace viable para bucles de razonamiento y llamadas a herramientas en local.
- Procesamiento de documentos largos: el prefill de 16K tokens a 348,2 tok/s con TTFT de 47,069 s permite resumir o extraer informacion de documentos extensos en una sola pasada.
- Evaluacion e investigacion de arquitecturas hibridas: el repositorio incluye tests de dequantizacion, verificacion de capas finitas (48/48 sin NaN/Inf) y scripts de perplejidad, util para investigadores que estudien MoE latente y GatedDeltaNet.
- Servicio de chat de baja latencia en local: 39,67 tok/s en modo chat con MTP (k=4) y pico de 46,30 GB, suficiente para asistentes conversacionales en un unico equipo.
- Prototipado de decodificacion especulativa: los scripts `bench_speed.py` y `eval_coherence.py` permiten medir el impacto de MTP y de la precision latente (Q4_0 frente a Q8_0) antes de desplegar.

## Benchmarks y rendimiento

Hardware: M3 Max MacBook Pro, 128 GB de memoria unificada (400 GB/s). Software: MLX 0.32.5, Python 3.13.15. Proyecciones densas latentes en Q4_0 salvo indicacion contraria.

| Metrica | Resultado |
|---|---|
| Perplejidad WikiText-2 (Q8_0) | 5,9392 |
| Perplejidad WikiText-2 (Q4_0) | 6,0271 |
| Delta de perplejidad Q4_0 vs Q8_0 | +0,0879 (+1,48%) |
| Tests de dequantizacion | 8/8 pasados, error absoluto maximo 0,0 |
| Error relativo kernel MoE fusionado | 2,06e-7 (gate+up+SiLU), 3,05e-7 (down-proj) |
| Capas finitas tras carga | 48/48 (0 NaN/Inf), carga en 22,7 s |
| Coherencia codiciosa | 7/8 prompts con subcadena estricta, 8/8 factualmente correctos |
| Decodificacion agente, 512 tokens, sin MTP | 27,08 tok/s |
| Decodificacion agente, 512 tokens, MTP k=3 | 54,27 tok/s (2,00x, +100,4%) |
| Decodificacion chat, 512 tokens, sin MTP | 24,46 tok/s |
| Decodificacion chat, 512 tokens, MTP k=4 | 39,67 tok/s (+62,2%) |
| Prefill 4K tokens | 413,7 tok/s, TTFT 9,901 s, pico 46,30 GB |
| Prefill 16K tokens | 348,2 tok/s, TTFT 47,069 s, pico 46,18 GB |

Comparacion entre hardware (no es una linea base en la misma maquina): frente a las cifras publicadas por Edge0 en un M2 Ultra (800 GB/s, 2,0x el ancho de banda de esta maquina, motor y suite de prompts distintos), la decodificacion agente alcanza el 86,1% (54,27 / 63,0) y el prefill a 4K el 47,7% (413,7 / 867,6).

## Requisitos de hardware

- VRAM/memoria unificada: pico de 46,30 GB en MLX con Q4_0; el pack oficial de pesos ocupa 86,8 GiB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; medido en M3 Max de 128 GB. No hay datos para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: si, en Apple Silicon de gama alta con 128 GB de memoria unificada; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: MLX 0.32.5 con `mlx-lm` (commit `0c4c991`, modulo `mlx_lm.models.qwen4_exp`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion agente 54,27 tok/s con MTP k=3; chat 39,67 tok/s con MTP k=4; prefill 413,7 tok/s a 4K y 348,2 tok/s a 16K; TTFT de 9,901 s y 47,069 s respectivamente.
- Requisito de plataforma: Apple Silicon obligatorio.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Edge0-120B-MLX (este) | 120B | 8,64B | no disponible | Edge0 Community 1.0 + Qwen Community 1.0 | MLX, Apple Silicon |
| Edge0/Edge0-120B-q3k (base) | 120B | 8,64B | no disponible | Edge0 Community 1.0 + Qwen Community 1.0 | Pack GGUF/Strata oficial |
| Qwen/Qwen3.8-Flash-Next (upstream) | no disponible | no disponible | no disponible | Qwen Community 1.0 | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento cuantitativa.

## Limitaciones y advertencias

- Requiere Apple Silicon; no es ejecutable en GPUs NVIDIA ni en CPU convencional segun la informacion disponible.
- El repositorio no incluye los pesos: hay que descargar el pack oficial de 86,8 GiB por separado.
- La licencia Edge0 Community Model License 1.0 prohibe vender el modelo, ofrecer inferencia o fine-tuning de pago como servicio, u ofrecer un asistente comercial de codigo u ofimatica independiente sin licencia escrita de Edge0 y de Qwen; ambas licencias deben cumplirse.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la evaluacion de coherencia es de 8 prompts, muestra muy reducida.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica y los benchmarks solo cubren ventanas de 2048 tokens y prefill hasta 16K; los idiomas soportados no se detallan.
- El prefill rinde solo el 47,7% de la cifra publicada en M2 Ultra, lo que limita cargas con prompts largos.
- La comparacion cross-hardware con M2 Ultra no es una linea base en la misma maquina.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; es un port comunitario reciente (creado el 2026-12-01) sin validacion externa amplia.
- El rendimiento medido depende de versiones fijadas (MLX 0.32.5 y commit concreto de mlx-lm); otras versiones pueden alterar los resultados.

## Enlaces

- Hugging Face (port): https://huggingface.co/austindixson/Edge0-120B-MLX
- Hugging Face (mlx-community): https://huggingface.co/mlx-community/Edge0-120B-MLX
- Modelo base: https://huggingface.co/Edge0/Edge0-120B-q3k
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- MLX: https://github.com/ml-explore/mlx
