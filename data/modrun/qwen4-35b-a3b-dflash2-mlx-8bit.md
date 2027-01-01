# modrun/Qwen4-35B-A3B-Dflash2-MLX-8bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-8bit es una conversion cuantizada a 8 bits en formato MLX del modelo borrador (drafter) RadixArk/Qwen4-35B-A3B-Dflash2, disenada para decodificacion especulativa sin perdida junto con el modelo objetivo Qwen/Qwen4-35B-A3B en Apple Silicon. Lo publica el usuario modrun (TweakLabs) y se integra con el motor de inferencia `river` (v0.2.1+) sobre Metal.

El modelo resuelve el cuello de botella de latencia en la generacion autoregresiva en equipos con chips de la serie M de Apple: al actuar como borrador especulativo, propone varios tokens que el modelo objetivo verifica en paralelo, multiplicando el throughput efectivo. La cuantizacion 8-bit (group_size=64, escalas y sesgos en F16, alineacion a 16 bytes para carga zero-copy via `mmap` Metal) reduce el tamano del borrador a 524 MiB (-30% frente al BF16 de 754 MiB) manteniendo los mismos recuentos de aceptacion greedy.

La relevancia actual radica en que permite acelerar modelos MoE de 35B parametros totales y ~3B activos en hardware de consumo Apple, con ganancias medidas de hasta 2,81x en contextos largos (64K+) y +14-17 tok/s frente al borrador BF16 original. Es un componente especializado, no un modelo de proposito general: requiere emparejarse con el modelo objetivo compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y MLP convolucionales (`attention_conv`, `mlp_conv`) mas `candidate_selector` (proyeccion oculta y codebooks de predecesor/sucesor); borrador especulativo DFlash-2 |
| Parametros totales | no disponible (la model card no declara el recuento; el repo MLX-8bit ocupa 524 MiB) |
| Parametros activos | no disponible (no se declara; el modelo objetivo asociado es A3B, ~3B activos) |
| Longitud de contexto | no disponible (el benchmark cubre hasta 128K+ tokens de contexto en el modelo objetivo) |
| Tipos de cuantizacion | 8-bit affine, group_size=64, escalas y sesgos F16; RMSNorm y kernels de convolucion en BF16 nativo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX, un unico archivo alineado a 16 bytes |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo DFlash-2 derivado de RadixArk/Qwen4-35B-A3B-Dflash2, disenado para proponer candidatos de token que el modelo objetivo Qwen4-35B-A3B valida. La arquitectura incluye 36 proyecciones lineales grandes (proyecciones `fc`, `q/k/v/o` de atencion y `gate/up/down` de MLP) que se cuantizan a 8 bits, mientras que los pesos RMSNorm, los kernels base de `attention_conv` y `mlp_conv` y el `candidate_selector` (con `hidden_projection`, `predecessor_codebook` y `successor_codebook`) permanecen en BF16 nativo. Esta division busca preservar la exactitud de aceptacion greedy.

No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO. La innovacion tecnica principal es la cuantizacion 8-bit con alineacion a 16 bytes para carga zero-copy Metal `mmap`, documentada para mantener el 100% de los recuentos de aceptacion greedy del borrador BF16 en JSON (435/534), Python (383/897) y Matematicas (379/665). El soporte de decodificacion especulativa se implementa en `river` (Solo-DFlash2 con continuous batching).

## Capacidades

- Decodificacion especulativa: propone tokens candidatos que el modelo objetivo Qwen4-35B-A3B verifica en paralelo.
- Aceleracion de generacion en JSON, codigo Python y matematicas con recuentos de aceptacion greedy identicos al BF16.
- Soporte de serving via OpenAI-compatible HTTP/SSE con continuous batching (`--max-slots`).
- Escalado de contexto largo: medido en prompts reales Swift desde 4K hasta 128K+ tokens.
- Compatibilidad con chips Apple Silicon mediante MLX y Metal (carga `mmap` 16-byte alined).
- Modos de esfuerzo del objetivo (`--effort off` / `--effort low`) que condicionan el rendimiento del borrador.
- No es un modelo generativo independiente; no tiene capacidades de tool calling, agentes, vision ni audio documentadas.

## Casos de uso

- Aceleracion de asistencia de codigo en local en Apple Silicon: desplegar junto a Swift-Qwen4-35B-A3B-MLX-8bit con `river run --draft`, obteniendo 124,2 tok/s en Python LRU (42,7% aceptacion) en M5 Max.
- Generacion estructurada de JSON: en tareas de salida JSON con `--effort off` alcanza 193,2 tok/s (81,5% aceptacion), adecuado para pipelines que emiten respuestas JSON validas.
- Razonamiento matematico con modo `--effort low`: 151,5 tok/s (57,0% aceptacion) sobre el objetivo, util para resolver problemas paso a paso en local.
- Serving de baja latencia con batching: usar `river serve ... --port 8080 --max-slots 4` para exponer un endpoint OpenAI-compatible que atiende varias peticiones concurrentes.
- Procesamiento de repositorios con contexto largo: en prompts de 64K+ con recall reciente alcanza 133,6 tok/s (2,81x sobre generacion plain), apropiado para analizar bases de codigo extensas.
- Reduccion de huella en despliegue con cuantizacion: sustituir el borrador BF16 (754 MiB) por la version 8-bit (524 MiB) reduce RAM en ~230 MiB y añade +14-17 tok/s en hardware de 128 GB.
- Experimentacion con decodificacion especulativa: comparar recuentos de aceptacion y latencia entre borradores BF16, 8-bit y 4-bit en workloads de investigacion.

## Benchmarks y rendimiento

Rendimiento medido en M5 Max (128 GB) con `Swift-Qwen4-35B-A3B-MLX-8bit`, greedy `--temp 0`, `block=8`:

| Workload (512 tok) | Plain (M=1) | Q8-MTP (K=4) | DFlash-2 BF16 (754 MiB) | DFlash-2 8-bit MLX (524 MiB) |
|---|---:|---:|---:|---:|
| JSON (`--effort off`) | 90,7 tok/s | 177,9 tok/s (84,8%) | 177,9 tok/s (81,5%) | 193,2 tok/s (81,5%) |
| Python LRU (`--effort off`) | 85,6 tok/s | 88,5 tok/s (43,9%) | 106,9 tok/s (42,7%) | 124,2 tok/s (42,7%) |
| Math (`--effort low`) | 90,6 tok/s | 156,8 tok/s (74,2%) | 137,4 tok/s (57,0%) | 151,5 tok/s (57,0%) |

Escalado en contexto largo (peticiones reales de codigo Swift, `--temp 0 --effort off`, 256 tokens de salida, borrador 8-bit MLX):

| Contexto y tarea | Plain (M=1) | Q8-MTP (K=4) | DFlash-2 8-bit MLX | Prefill Q8-MTP vs DF2-Q8 |
|---|---:|---:|---:|---:|
| 4K (3.979 tok, recall distante) | 48,0 tok/s | 109,3 tok/s (70,4%) | 61,9 tok/s (25,6%) | 1.470 vs 1.459 tok/s |
| 16K (14.694 tok, resumen 2K reciente) | 47,6 tok/s | 106,3 tok/s (75,8%) | 93,6 tok/s (50,9%) | 1.353 vs 1.343 tok/s |
| 32K (29.913 tok, recall distante) | 48,5 tok/s | 105,1 tok/s (71,9%) | 84,0 tok/s (40,6%) | 1.444 vs 1.438 tok/s |
| 64K+ (68.422 tok, resumen 2K reciente) | 47,6 tok/s | 122,3 tok/s (92,2%) | 133,6 tok/s (77,4%, 2,81x) | 1.348 vs 1.350 tok/s |
| 128K+ (134.025 tok, resumen 2K reciente) | 42,0 tok/s | 47,3 tok/s (62,0%) | 62,5 tok/s (34,4%, 1,49x) | 890 vs 944 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores miden throughput y aceptacion, no precision de tareas.

## Requisitos de hardware

- VRAM/RAM: el repo 8-bit ocupa 524 MiB (borrador). Requiere ademas cargar el modelo objetivo; los benchmarks se realizaron en M5 Max con 128 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (chips de la serie M; medido en M5 Max). No hay soporte CUDA documentado.
- Cabe en consumer GPU: si, en equipos Apple Silicon; no se documenta compatibilidad con GPUs NVIDIA/AMD de consumo.
- Opciones de despliegue: `river` v0.2.1+ (`river run` y `river serve` con OpenAI-compatible HTTP/SSE y continuous batching).
- Latencia y throughput estimados: segun tabla anterior, 62,5-193,2 tok/s de generacion decodificada y 890-1.470 tok/s de prefill, en funcion del contexto y la tarea.

## Comparativa con modelos similares

| Modelo | Tamano repo | Cuantizacion | Licencia | Contexto | Throughput destacado |
|---|---|---|---|---|---|
| modrun/Qwen4-35B-A3B-Dflash2-MLX-8bit (este) | 524 MiB | 8-bit affine, group_size=64 | Apache 2.0 | hasta 128K+ (medido con el objetivo) | 193,2 tok/s JSON; 2,81x en 64K+ |
| RadixArk/Qwen4-35B-A3B-Dflash2 (BF16) | 754 MiB | BF16 | Apache 2.0 | no disponible | 177,9 tok/s JSON; 42,7% aceptacion |
| DFlash-2 4-bit MLX | 402 MiB | 4-bit | Apache 2.0 | no disponible | 194,6 tok/s JSON; 54,1% math |
| Q8-MTP (K=4) | no disponible | 8-bit | Apache 2.0 | no disponible | 177,9 tok/s JSON; 92,2% aceptacion 64K+ |

## Limitaciones y advertencias

- Es un borrador especulativo, no un modelo autonomo: requiere emparejarse con Qwen/Qwen4-35B-A3B (o su version MLX-8bit) y el motor `river` v0.2.1+.
- Rendimiento dependiente del contexto: la aceptacion cae drasticamente en 4K (25,6%) y 16K (50,9%) frente a Q8-MTP, por lo que no siempre es la opcion mas rapida.
- Solo Apple Silicon: usa MLX y Metal; no hay soporte documentado para CUDA ni para despliegues Linux con GPU.
- Riesgo de alucinacion: no se documenta; al ser un borrador verificado por el modelo objetivo, el riesgo recae en el objetivo.
- Idiomas soportados no disponibles: no se declara cobertura multilingue del drafter.
- Sin datos de entrenamiento ni de sesgos conocidos en la informacion disponible.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repo; la model card no declara parametros totales ni activos del drafter.
- Dependencia de version: requiere `river` v0.2.1+ para el soporte Solo-DFlash2 y continuous batching.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/modrun/Qwen4-35B-A3B-Dflash2-MLX-8bit
- Borrador BF16 original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo MLX-8bit: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-8bit
- Motor river (HF): https://huggingface.co/modrun/river
- Motor river (GitHub): https://github.com/tweak-labs/river
- TweakLabs: https://tweaklabs.org
