# lindend/franken-apple-silicon-engine

## Resumen

Franken-Frankenstein es un stack de inferencia para Apple Silicon que combina, en un unico motor, tecnicas de aceleracion extraidas de varios proyectos open source (Sushi, DankAttn, Splash, TensorFold, Jaynes y Frankenstein). No es un modelo de pesos: es un repositorio de codigo y binarios precompilados para macOS ARM64 que ejecuta modelos de terceros (DeepSeek V4.1 552B, Qwen4-35B-A3B y Mistral 5 NemoChonk-Nano 95B/7B) repartiendo el calculo entre GPU Metal 4, Neural Engine y CPU con AMX_FMA16.

Su propuesta central es la aceleracion sin perdida de calidad: el autor reporta mejoras verificadas bit a bit (0-ULP, greedy con hash SHA) sobre las lineas base, con incrementos de hasta el 48 % en prefill de DeepSeek V4.1 en un cluster de tres Mac por RDMA, 20,4x en el arranque del ANE para Qwen4-35B-A3B y un 37,5 % en decodificacion de Mistral 5 frente a la ejecucion plana. Incluye decodificacion especulativa con un drafter paralelo de 5 capas (DFlash-2) y un controlador de especulacion Beta-Binomial descontado.

El repositorio tiene 0,1 GB, licencia MIT y esta orientado a usuarios con hardware Apple de gama alta (M4 Pro y M5 Pro), no a despliegues en GPU NVIDIA ni a servidores x86.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia multi-fabric (Metal 4 NAX + Apple Neural Engine + CPU AMX_FMA16); no es un modelo con arquitectura propia |
| Parametros totales | No disponible (depende del modelo cargado: DeepSeek V4.1 552B, Qwen4-35B-A3B, Mistral 5 NemoChonk-Nano 95B/7B) |
| Parametros activos | No disponible (Qwen4-35B-A3B y Mistral 5 NemoChonk-Nano 95B/7B son MoE segun su nomenclatura) |
| Longitud de contexto | No disponible de forma generica; se reportan mediciones a 16K, 32K y 36K tokens |
| Tipos de cuantizacion | EXL3, MXFP4 (STQ-2.7bpw), mixed48, INT8 GEMM, E2M1 (LUT de 256 entradas half2) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repo contiene binarios macOS ARM64 `bin/sushi` y `bin/dankattn`, no pesos) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos; es una capa de ejecucion que orquesta tres tejidos de computo en paralelo sobre Apple Silicon. El reparto incluye GEMMs INT8 en Metal 4 NAX, offload de prefill denso y de expertos compartidos al Neural Engine (h17g/h16g) mediante `_ANEInMemoryModel` con `IOSurface` de copia cero y `MTLSharedEvent`, y GEMMs divididos en la CPU usando `AMX_FMA16` (op=15), con ajuste especifico para los 6 nucleos Super del M5 Pro y para el nodo rezagado M4 Pro en un cluster.

Las innovaciones tecnicas destacadas incluyen: cache persistente en disco para el ANE (reduccion del arranque de 7.863 ms a 358 ms), ventanas de eventos MTL3+ANE/AMX sin flush, prefill fusionado multi-banco `mm.in`/`mm.out`/`shared_ffn`, especulacion de buffer de prompt `burst_edit`, soporte de loop-adapter T=2, un drafter de bloques paralelo DFlash-2 de 5 capas, y un controlador de especulacion basado en Beta-Binomial descontado con enrutador de razonamiento asimetrico 2:1 y critico de log-odds en dB. No se documentan datos de entrenamiento, dataset ni procesos de RLHF/DPO porque el artefacto no entrena pesos.

## Capacidades

- Ejecucion de inferencia LLM de gran escala en Apple Silicon con reparto entre GPU, ANE y CPU.
- Decodificacion especulativa con drafter paralelo DFlash-2 y controlador adaptativo de longitud de especulacion.
- Aceleracion de prefill denso y de expertos compartidos en modelos MoE.
- Soporte de cuantizacion EXL3, MXFP4, mixed48 e INT8 con verificacion bit-exacta (0-ULP).
- Ejecucion distribuida en cluster de Mac mediante RDMA con tensor parallelism (TP3 reportado).
- Cache persistente del ANE para reducir el tiempo de arranque entre sesiones.
- Compatibilidad declarada con DeepSeek V4.1 552B, Qwen4-35B-A3B y Mistral 5 NemoChonk-Nano 95B/7B.
- Soporte de MTP (multi-token prediction) en Mistral 5 mediante flag `--mtp`.
- No se documentan capacidades de vision, audio, tool calling ni agentes propias del stack.

## Casos de uso

- Servicio de inferencia local de DeepSeek V4.1 552B en un cluster de tres Mac: el stack reparte el modelo por RDMA con TP3 y alcanza 1.194,3 tok/s de prefill a 16K y 1.183,9 tok/s a 32K, adecuado para equipos que quieren ejecutar modelos de 552B sin GPU NVIDIA.
- Asistente de codigo en Mac Mini M5 Pro con Qwen4-35B-A3B: con cuantizacion mixed48 y offload al ANE, el prefill alcanza 2.978-3.188 tok/s a 36K y la decodificacion 107,1-176,4 tok/s, suficiente para autocompletado y chat interactivo local.
- Generacion de texto en produccion sobre Mistral 5 NemoChonk-Nano 95B/7B: la decodificacion media de 75,5 tok/s (77,9 en dominio clinico) y el prefill de 1.687,3 tok/s a 5,7K permiten servir cargas de texto de forma local en un unico Mac Mini M5 Pro de 64 GB.
- Arranque rapido de sesiones de inferencia: la cache persistente del ANE reduce el arranque de 7.863 ms a 358 ms, lo que hace viable el despliegue efimero o el reinicio frecuente del proceso en pipelines automatizados.
- Experimentacion con decodificacion especulativa: el controlador Beta-Binomial y el drafter DFlash-2 permiten a investigadores medir el impacto de la especulacion sobre throughput y calidad sin perdida bit-exacta.
- Prototipado de cuantizacion de bajo bit: las rutas EXL3, MXFP4 y E2M1 con LUT permiten evaluar modelos a 2,7 bits por peso en hardware Apple antes de llevarlos a produccion.
- Reparto heterogeneo de cluster: la configuracion `SUSHI_TP_ATTN_SPLITS=5,2,1` y el ajuste de columnas AMX para el M4 Pro permiten combinar equipos de distinta generacion en un mismo cluster.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (verificacion bit-exacta declarada):

| Modelo | Hardware | Baseline | Franken-Frankenstein | Mejora |
|---|---|---|---|---|
| DeepSeek V4.1 552B (STQ-2.7bpw) | 3 Mac por RDMA (2x M5 Pro + 1x M4 Pro) | 807,1 tok/s (16K) / 804,0 (32K) | 1.194,3 tok/s (16K) / 1.183,9 (32K); 73 tok/s decode | +48 % (1,48x) en prefill en frio |
| Qwen4-35B-A3B (mixed48) | Mac Mini M5 Pro 64 GB | ~2.805 tok/s (36K); 7.863 ms arranque ANE; 104/166 dec | 2.978-3.188 tok/s; 358 ms arranque ANE; 107,1/176,4 tok/s dec | 20,4x en arranque ANE; +6-10 % prefill; +3-6 % decode |
| Mistral 5 NemoChonk-Nano 95B/7B | Mac Mini M5 Pro 64 GB | 54,9 tok/s plano (73,5 con MTP stock); 1.648,8 prefill | 75,5 tok/s medio (77,9 clinico); 1.687,3 tok/s prefill a 5,7K | +37,5 % (1,38x) frente a plano; +2,7 % frente a MTP stock |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory: no disponible de forma generica. Las mediciones se hicieron en un Mac Mini M5 Pro con 64 GB de memoria unificada para Qwen4-35B-A3B y Mistral 5 NemoChonk-Nano, y en un cluster de 2x M5 Pro + 1x M4 Pro por RDMA para DeepSeek V4.1 552B.
- GPU recomendadas: Apple Silicon de gama alta con Metal 4 NAX (M5 Pro, M4 Pro). No hay soporte documentado para NVIDIA, AMD ni x86.
- Cabe en consumer GPU: no aplica; el stack requiere Apple Silicon con Neural Engine h17g/h16g y CPU con AMX_FMA16.
- Opciones de despliegue: binarios precompilados `bin/sushi` (con `sushi.metallib` y manifiesto) y `bin/dankattn` para macOS ARM64. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun las cifras de la tabla de benchmarks; no se reportan latencias p50/p99 ni curvas de carga.
- Flags de entorno relevantes: `SUSHI_DSV41_ANE=1`, `SUSHI_DSV41_AMX_COLS=1024`, `SUSHI_TP_ATTN_SPLITS=5,2,1`, `DANKATTN_ANE=1`, `DANKATTN_ANE_SHARED_FULL=1`, `DANKATTN_AMX_IN_M=256`, `DANKATTN_AMX_OUT_M=256`, `SUSHI_M5_ANE=1`, `SUSHI_M5_ANE_TILE_M=2048`, `--mtp`.

## Comparativa con modelos similares

No disponible. El artefacto es un motor de inferencia, no un modelo, y no se han proporcionado comparativas con otros motores de inferencia para Apple Silicon (por ejemplo, MLX o llama.cpp) en la informacion disponible.

## Limitaciones y advertencias

- El repositorio contiene binarios precompilados (`bin/sushi`, `bin/dankattn`) sin pesos; su procedencia y reproducibilidad de compilacion no se detallan en la model card.
- Todas las cifras de rendimiento son autoinformadas por el autor; no hay benchmarks de terceros ni evaluaciones de calidad independientes.
- Dependencia estricta de hardware Apple Silicon de gama alta (M4 Pro, M5 Pro) con Neural Engine h17g/h16g y AMX_FMA16; no es portable a otras plataformas.
- No se documentan idiomas soportados, sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia MIT cubre el codigo del stack, pero los modelos ejecutados (DeepSeek V4.1, Qwen4, Mistral 5) tienen sus propias licencias que deben verificarse por separado antes de uso comercial.
- El soporte de modelos se limita a los tres citados en la model card; no hay garantia de compatibilidad con otros.
- No se documenta soporte de tool calling, agentes, vision ni audio; cualquier uso en esos escenarios requeriria capas adicionales.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-20), lo que sugiere un lanzamiento muy reciente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/lindend/franken-apple-silicon-engine
- Sushi Combo (DeepSeek V4.1 552B y Mistral 5): https://github.com/lindendoss/sushi-combo
- DankAttn Franken (Qwen4-35B-A3B): https://github.com/lindendoss/dankattn-franken
- Frankenstein Engine (referenciado en la model card): https://github.com/danveloper/frankenstein-engine
- Repositorio `qwen4-rs` (Jaynes): no disponible como URL en la informacion proporcionada
