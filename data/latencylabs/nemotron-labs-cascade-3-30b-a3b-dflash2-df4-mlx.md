# latencylabs/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-DF4-MLX

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-DF4-MLX es una cabeza de borrador (draft head) cuantizada a 4 bits en formato MLX, publicada por latencylabs, para acelerar la decodificacion especulativa del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B en Apple Silicon. No es un modelo autonomo: se carga junto al modelo base `nemotron_h` (30B parametros totales, 3B activos, arquitectura MoE con Mamba-2) y comparte con el los embeddings y la `lm_head`.

La pieza clave es una arquitectura DFlash2 de 5 capas con `block_size = 8`, 411,49M de parametros, 6 taps `[1, 5, 19, 29, 41, 51]` y 7 tokens de borrador por paso. Con un kernel Metal fusionado de seleccion de candidatos en 4 bits y rollback bit-exacto de Mamba-2, el paquete promete hasta 1,48x de velocidad de decodificacion en M5 (173,6 tok/s sobre MLX-4bit) con una perdida de precision declarada del 0% (36/36 tokens identicos en modo greedy) y solo 0,16-0,30 GiB de RAM adicional.

Es relevante porque NVIDIA publico Cascade-3 sin cabeza especulativa, y este pack cubre ese hueco para el ecosistema Apple Silicon/MLX (oMLX), donde la decodificacion especulativa es una de las pocas vias efectivas para mejorar el throughput en inferencia local de modelos MoE grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (draft head especulativa), 5 capas, `block_size = 8`, 6 taps `[1, 5, 19, 29, 41, 51]`, 7 tokens de borrador; base `nemotron_h` con Mamba-2 y MoE |
| Parametros totales | 411,49M (cabeza de borrador); modelo base: 30B totales |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (`group_size = 64`), 220,95 MiB (3,55x menor que BF16) |
| Idiomas soportados | en |
| Licencia | OpenMDW-1.1 (`license: other`) |
| Formato de pesos | safetensors (MLX), libreria `mlx` |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B, latencylabs/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2 |
| Tamano del repo | 0,2 GB |
| Pipeline | text-generation |
| Inferencia | `inference: false` (no es un modelo autonomo) |

## Arquitectura y entrenamiento

La cabeza de borrador emplea una arquitectura DFlash2 de 5 capas con `block_size = 8`, 411,49M de parametros y 6 taps en las posiciones `[1, 5, 19, 29, 41, 51]`, generando 7 tokens de borrador por paso de decodificacion especulativa. Se apoya en el modelo base `nemotron_h`, que combina Mamba-2 con mezcla de expertos (30B totales, 3B activos). La cuantizacion es 4-bit MLX con `group_size = 64`, lo que reduce el peso a 220,95 MiB frente a los 784,86 MiB de la variante BF16 para CUDA/DGX Spark.

El detalle tecnico destacable es el kernel Metal fusionado de seleccion de candidatos en 4 bits y el rollback bit-exacto de Mamba-2, que permiten mantener paridad exacta de tokens en modo greedy (36/36 tokens identicos entre BF16, MLX-8bit y MLX-4bit). La cabeza comparte `embed_tokens` y `lm_head` con el modelo base, de ahi que el incremento de RAM sea de solo 0,16-0,30 GiB en M5 y sin swap. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF/DPO para la cabeza de borrador.

## Capacidades

- Decodificacion especulativa: genera 7 tokens de borrador por paso para acelerar la inferencia del modelo base.
- Aceleracion en Apple Silicon: hasta 1,48x de velocidad de decodificacion en M5 Max con MLX-4bit (173,6 tok/s con `block_size = 5` y modo thinking activado).
- Compatibilidad con modos thinking: funciona tanto con `enable_thinking=false` como `enable_thinking=true`.
- Paridad exacta en greedy: 0% de perdida de precision declarada (36/36 tokens identicos).
- Integracion con oMLX 0.8.7 mediante script de configuracion automatico (`setup_omlx.py`).
- No es un modelo generativo autonomo: hereda las capacidades del modelo base `Cascade-3-30B-A3B` (texto, codigo, razonamiento), no capacidades propias.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: cargar la cabeza junto a Cascade-3 en MLX-4bit para reducir la latencia de decodificacion en tareas de codigo, aprovechando el incremento de 1,20x-1,35x en M5 Max.
- Servidores de desarrollo con oMLX: desplegar `omlx serve --headless` con `OMLX_PREFILL_STEP_SIZE=512` para servir Cascade-3 a equipos de desarrollo en Mac Studio o MacBook Pro M5.
- Evaluacion de modelos en modo thinking: acelerar la generacion de cadenas de razonamiento largas donde el modo thinking activado penaliza el throughput (de 128,7 a 173,6 tok/s en MLX-4bit).
- Pipelines de generacion de codigo en local: usar la cabeza para reducir el tiempo por token en tareas de autocompletado o generacion de funciones, donde el modo greedy con paridad exacta es aceptable.
- Prototipado de decodificacion especulativa: servir como referencia reproducible (arXiv:2602.06036) para investigar tecnicas DFlash2 sobre arquitecturas hibridas Mamba-2/MoE.
- Despliegue en DGX Spark o entornos CUDA: usar la variante companion BF16 (784,86 MiB) cuando el objetivo no es Apple Silicon sino GPUs NVIDIA.
- Benchmarking de cuantizacion: comparar MLX-4bit frente a MLX-8bit y BF16 en la misma tarea para medir el compromiso entre RAM y velocidad.

## Benchmarks y rendimiento

Datos de velocidad de decodificacion en Apple Silicon M5 (oMLX 0.8.7, mlx 0.32.5, macOS 27.2.1, KV `affine8`, greedy decode, tareas de codigo):

| Mac · Base Cascade-3 | Plain (Thinking Off / On) | DF4-MLX (220,95 MiB) | Incremento | RAM anadida |
|---|---|---|---|---|
| M5 Max (128 GB) · BF16 (58,8 GiB) | 65,8 / 62,2 tok/s | 96,2 / 92,3 tok/s | 1,46x / 1,48x | +0,19 GiB |
| M5 Max (128 GB) · MLX-8bit (31,3 GiB) | 103,9 / 98,3 tok/s | 123,6 / 121,8 tok/s | 1,19x / 1,24x | +0,30 GiB |
| M5 Max (128 GB) · MLX-4bit (16,6 GiB) | 135,8 / 128,7 tok/s | 163,5 / 173,6 tok/s¹ | 1,20x / 1,35x | +0,22 GiB |
| M5 Pro (64 GB) · MLX-8bit (31,3 GiB) | 63,3 / 59,8 tok/s | 79,4 / 72,8 tok/s | 1,25x / 1,22x | +0,16 GiB |
| M5 Pro (64 GB) · MLX-4bit (16,6 GiB) | 99,7 / 101,9 tok/s | 111,4 / 104,7 tok/s | 1,12x / 1,03x | +0,16 GiB |

¹ Con `dflash_block_size = 5` y Thinking On se alcanzan 173,6 tok/s (1,35x); con el `block_size = 8` por defecto, 154,1 tok/s (1,20x).

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la unica metrica de calidad es la paridad exacta de 36/36 tokens en modo greedy.

## Requisitos de hardware

- VRAM/RAM de la cabeza: 220,95 MiB en 4-bit MLX; incremento real medido de +0,16 a +0,30 GiB sobre el modelo base.
- Modelo base requerido: Cascade-3-30B-A3B en BF16 (58,8 GiB), MLX-8bit (31,3 GiB) o MLX-4bit (16,6 GiB).
- GPU recomendadas: Apple Silicon M5 Max (128 GB) y M5 Pro (64 GB) son los unicos medidos en la model card.
- No cabe en GPU consumer NVIDIA: el destino es Apple Silicon con MLX; para CUDA existe la variante BF16 companion (784,86 MiB) sobre DGX Spark.
- Opciones de despliegue: oMLX 0.8.7 (con `setup_omlx.py` y `omlx serve --headless`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 96,2-173,6 tok/s segun configuracion y chip (ver tabla de benchmarks).
- Latencia: no disponible de forma explicita; se deriva del throughput anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-DF4-MLX (este) | 411,49M (cabeza) + 30B/3B base | no disponible | 1,03x-1,48x en M5 | OpenMDW-1.1 | HF, MLX |
| latencylabs/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2 | 411,49M (cabeza, BF16, 784,86 MiB) | no disponible | Companion CUDA/DGX Spark | OpenMDW-1.1 | HF |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B total / 3B activos | no disponible | Base sin cabeza especulativa | no disponible | HF |
| Otras cabezas DFlash2 para nemotron_h | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: `inference: false`; debe cargarse junto a `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` o una base `nemotron_h` cuantizada compatible.
- Solo soporta ingles (`language: en`).
- Solo Apple Silicon/MLX: no hay soporte documentado para CUDA, ROCm ni CPU generica en este checkpoint (existe la variante BF16 companion para CUDA).
- La aceleracion depende del hardware: en M5 Pro con MLX-4bit el incremento baja a 1,03x-1,12x, muy lejos del 1,48x de M5 Max.
- La paridad exacta de 0% de perdida se declara solo para modo greedy y 36/36 tokens; no hay datos de calidad en decodificacion no greedy ni en tareas abiertas.
- Licencia OpenMDW-1.1: revisar las condiciones de uso comercial y la obligacion de conservar `LICENSE` y `NOTICE`.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; dependen del modelo base.
- El `block_size` optimo varia con el modo thinking (5 frente a 8), lo que anade un parametro de ajuste manual.
- Requiere oMLX 0.8.7 y un script de configuracion especifico (`setup_omlx.py`); no se documenta integracion con otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/latencylabs/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-DF4-MLX
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Companion BF16 CUDA/DGX Spark: https://huggingface.co/latencylabs/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Guia de configuracion de oMLX: https://huggingface.co/latencylabs/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-DF4-MLX/blob/main/omlx_patch/README.md
- Paper: https://arxiv.org/abs/2602.06036
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
