# latencylabs/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-DFlash2 es una cabeza borrador (*draft head*) de decodificacion especulativa publicada por latencylabs para el modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, un transformer hibrido `nemotron_h` con arquitectura Mamba-2 y mezcla de expertos (MoE) de 30.000 millones de parametros totales y 3.000 millones activos. No es un modelo autonomo: se carga junto al modelo base en vLLM 0.36+ para acelerar la generacion mediante verificacion especulativa sin perdida de precision.

La cabeza DFlash2 tiene 5 capas, 411,49 millones de parametros en BF16 y un tamano de 784,86 MiB, compartiendo `embed_tokens` y `lm_head` con el modelo base, lo que supone solo entre 0,84 y 0,85 GiB de memoria adicional en DGX Spark. Segun la model card, acelera la decodificacion hasta 1,77x en BF16 y 1,64x en FP8 online sobre NVIDIA GB10, con 0 % de perdida de precision y rollback bit-exacto de Mamba-2 en `sm_121`.

Su relevancia actual radica en que permite exprimir el rendimiento de un MoE hibrido de 30B en hardware de escritorio o estaciones DGX Spark sin sacrificar calidad, algo critico cuando el cuello de botella es el ancho de banda de memoria en decodificacion autoregresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza borrador DFlash2 de 5 capas sobre base `nemotron_h` (Mamba-2 + MoE) |
| Parametros totales | 411.485.952 (cabeza borrador); modelo base: 30B totales |
| Parametros activos | 3B en el modelo base (MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (evaluado a 4K en los benchmarks) |
| Tipos de cuantizacion | BF16 (checkpoint principal); variante DF4-MLX de 4 bits para Apple Silicon |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (BF16, 81 tensores); MLX para la variante DF4 |

## Arquitectura y entrenamiento

DFlash2 es una cabeza de decodificacion especulativa de 5 capas con tamano de bloque 8, 6 taps en las posiciones `[1, 5, 19, 29, 41, 51]` y 7 tokens borrador por ronda. Comparte las matrices `embed_tokens` y `lm_head` del modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, de modo que los 411,49 millones de parametros adicionales solo anaden las capas de la cabeza. El modelo base emplea una arquitectura hibrida `nemotron_h` con capas Mamba-2 (SSM) combinadas con atencion y una mezcla de expertos de 30B totales y 3B activos.

El checkpoint esta disenado para verificacion especulativa sin perdida: la model card reporta 0 % de perdida de precision, rollback bit-exacto de Mamba-2 en 8 de 8 casos sobre `sm_121` y una tasa de aceptacion de 4,56 tokens por ronda en modo offline. No se detallan en la informacion disponible los datos de entrenamiento de la cabeza borrador (numero de tokens, composicion del dataset ni si se uso RLHF o DPO). El paper asociado es arXiv:2602.06036.

## Capacidades

- Aceleracion de decodificacion especulativa para el modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` en vLLM 0.36+ con backend `dflash`.
- Generacion de texto autoregresiva en ingles heredada del modelo base (no es un modelo autonomo).
- Verificacion sin perdida de precision: 0 % de degradacion respecto a la decodificacion sin borrador.
- Rollback bit-exacto del estado Mamba-2 en GPU `sm_121` (DGX Spark / GB10).
- Compatibilidad con modo de razonamiento (`enable_thinking=true/false`) del modelo base, con ganancias medidas en ambos modos.
- Compatibilidad con prefix caching y con cuantizacion FP8 online del modelo base.
- No dispone de capacidades propias de vision, audio, tool calling ni agentes; estas dependen exclusivamente del modelo base.

## Casos de uso

- Servicio de inferencia de codigo en DGX Spark: desplegar `Cascade-3` con DFlash2 en vLLM permite pasar de 28,6 a 50,8 tok/s en BF16 y de 53,8 a 88,1 tok/s en FP8, util para asistentes de programacion interactivos donde la latencia percibida importa.
- Generacion de codigo en produccion con FP8 online: la combinacion de cuantizacion FP8 del base (30,1 GiB) mas 0,84 GiB de la cabeza mantiene el modelo en 30,9 GiB y logra 88,1 tok/s, adecuado para pipelines de autocompletado en CI/CD.
- Razonamiento con modo thinking activado: con `enable_thinking=true` se obtienen 47,0 tok/s en BF16 y 73,4 tok/s en FP8, lo que hace viable el razonamiento multi-paso en entornos con presupuesto de latencia ajustado.
- Procesamiento por lotes con contexto de 4K: la agregacion a `c=4` alcanza 72,6 tok/s en BF16 y 118,2 tok/s en FP8, apropiado para tareas de resumen o extraccion sobre documentos medianos.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el checkpoint sirve como referencia reproducible para medir tasas de aceptacion y ganancias de throughput frente a decodificacion estandar.
- Despliegue en Apple Silicon: la variante DF4-MLX de 220,95 MiB permite acelerar el modelo base en Macs con MLX, cubriendo escenarios de desarrollo local sin GPU NVIDIA.
- Investigacion sobre rollback de SSM: los resultados de rollback bit-exacto de Mamba-2 en `sm_121` son utiles para validar tecnicas de verificacion especulativa en arquitecturas hibridas.

## Benchmarks y rendimiento

Rendimiento medido en NVIDIA DGX Spark (GB10, 128 GB) con vLLM 0.36.0rc1, atencion FLASHINFER, cache SSM float32, prefix cache activado y decodificacion greedy:

| Modelo base | Sin DFlash2 (Thinking Off / On) | Con DFlash2 BF16 (Off / On) | Agregado 4K c=4 (Plain / DFlash2) | Peso anadido |
|---|---|---|---|---|
| BF16 oficial (58,8 GiB) | 28,6 / 28,4 tok/s | 50,8 / 47,0 tok/s (1,77x / 1,66x) | 67,2 / 72,6 tok/s (1,08x) | +0,85 GiB |
| FP8 online (30,1 GiB) | 53,8 / 53,1 tok/s | 88,1 / 73,4 tok/s (1,64x / 1,38x) | 107,0 / 118,2 tok/s (1,11x) | +0,84 GiB |

Tasa de aceptacion offline: 4,56 tokens por ronda. Perdida de precision: 0 %. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM adicional de la cabeza borrador: 0,84 a 0,85 GiB en BF16 (784,86 MiB de pesos); 0,0 GiB de swap en DGX Spark.
- Memoria total del modelo base: 58,8 GiB en BF16 oficial; 30,1 GiB en FP8 online (30,9 GiB con la cabeza).
- GPU validadas: NVIDIA DGX Spark (GB10, 128 GB, `sm_121`). No se reportan pruebas en A100, H100 ni RTX 4090.
- No cabe en GPU de consumo de 24 GB en BF16; en FP8 el base requiere ~30 GiB, por encima de una RTX 4090 de 24 GB.
- Opciones de despliegue: vLLM 0.36+ (metodo `dflash`), con `--quantization fp8` para FP8 online; MLX para Apple Silicon con la variante DF4-MLX.
- Throughput estimado: hasta 88,1 tok/s en FP8 y 50,8 tok/s en BF16 en DGX Spark con Thinking Off; 118,2 tok/s agregado a c=4 en FP8.
- Latencia: no disponible de forma explicita; se deduce de las tasas de tokens por segundo reportadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-DFlash2 | 411,49M (cabeza) + 30B/3B base | No disponible (evaluado a 4K) | Hasta 1,77x sobre base en DGX Spark | OpenMDW-1.1 | Hugging Face (latencylabs) |
| Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B total / 3B activos | No disponible | 28,6 tok/s BF16 y 53,8 tok/s FP8 en DGX Spark | OpenMDW-1.1 | Hugging Face (nvidia) |
| Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-DF4-MLX | Cabeza en 4 bits (220,95 MiB) | No disponible | No disponible | OpenMDW-1.1 | Hugging Face (latencylabs) |

No se dispone de datos de otras cabezas borrador comparables (EAGLE, Medusa, MTP) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` o una version cuantizada compatible de `nemotron_h`.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Las ganancias de rendimiento solo estan verificadas en NVIDIA DGX Spark (GB10, `sm_121`) con vLLM 0.36+; no hay datos en otras GPU.
- El rollback bit-exacto de Mamba-2 esta validado en `sm_121`; en otras arquitecturas podria no ser bit-exacto.
- Licencia OpenMDW-1.1: es necesario conservar los ficheros `LICENSE` y `NOTICE` con los pesos; revisar los terminos antes de uso comercial.
- La model card no documenta sesgos, riesgo de alucinacion ni datos de entrenamiento de la cabeza borrador.
- El contexto maximo soportado no se especifica; los benchmarks solo cubren hasta 4K tokens.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo personalizado del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latencylabs/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Variante DF4-MLX: https://huggingface.co/latencylabs/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-DF4-MLX
- Paper: https://arxiv.org/abs/2602.06036
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Fichero de licencia del repo: https://huggingface.co/latencylabs/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2/blob/main/LICENSE
