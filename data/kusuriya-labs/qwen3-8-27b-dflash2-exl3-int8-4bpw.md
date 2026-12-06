# kusuriya-labs/Qwen3.8-27B-DFlash2-EXL3-INT8-4bpw

## Resumen

Qwen3.8-27B-DFlash2-EXL3-INT8-4bpw es una cuantizacion del modelo borrador (draft model) DFlash 2 de z-lab, publicado originalmente por inco.ai como `incoai/Qwen3.8-27B-DFlash2`. No es un modelo de lenguaje autonomo: actua como drafter dentro de un runtime de decodificacion especulativa para el modelo objetivo Qwen/Qwen3.8-27B, que verifica cada propuesta de token. Su funcion es acelerar la inferencia del modelo grande generando candidatos que el modelo objetivo valida en paralelo.

La relevancia de esta version concreta reside en la cuantizacion EXL3-INT8 a 4.0 bits por peso, orientada a GPUs AMD con ROCm. El autor reporta una reduccion del peso en disco de 3.58 GiB (BF16 original) a 1.06 GiB, manteniendo una tasa de aceptacion del 98.3% respecto al drafter BF16 y una mejora del 6.1% en velocidad de decodificacion. El modelo usa una arquitectura especifica de drafter (DFlash2DraftModel) con un selector de candidatos pre-cuantizado en Int8W32.

El modelo tiene 631.287.040 parametros totales segun los safetensors reales (etiquetado como "27B" por herencia del modelo objetivo, no por su propio tamano), un repositorio de 2.4 GB y licencia Apache-2.0. Requiere el runtime `shelf` del mismo autor; no es cargable por Transformers, vLLM, SGLang ni ExLlamaV3 upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (modelo borrador para decodificacion especulativa) |
| Parametros totales | 631.287.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo objetivo Qwen3.8-27B) |
| Tipos de cuantizacion | EXL3-INT8 4.0 bpw (trellis, codebook multiplier 0x00DCD12D); Int8W32 para el selector de candidatos; BF16 para normas y tensores pequenos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1,135,453,408 bytes; no compatible con Transformers/vLLM/SGLang/ExLlamaV3 upstream) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en DFlash 2, con una arquitectura `DFlash2DraftModel` que incluye una capa `fc`, cinco capas con proyecciones Q/K/V/O y gate/up/down (36 lineales en total), normas, convoluciones dinamicas y un `candidate_selector` con codebooks de predecesor y sucesor. Las 36 lineales principales estan cuantizadas en EXL3-INT8 4.0 bpw (tensores `.trellis`, `.suh`, `.svh`, `.mul1`), mientras que los codebooks del selector (127.1M parametros) estan pre-cuantizados en Int8W32 (`int8_w32_fp16_g32`, con escalas F16 y grupo de 32). Los embeddings y el LM head no forman parte del drafter: el runtime los toma del modelo objetivo.

La cuantizacion se realizo sin calibracion. El `convert.py` estandar de la build ROCm de ExLlamaV3 no puede convertir esta arquitectura (DFlash2DraftModel no esta registrado y la calibracion requeriria los hidden states del modelo objetivo). Los pesos se cuantizaron con el cuantizador de bajo nivel: K=4, escalas de salida activadas, busqueda de escala global a partir de las muestras de pesos, trellis Viterbi y la ruta de fallback usada cuando no hay Hessiano disponible. El autor indica que una conversion calibrada (recolectando hidden states reales del objetivo) seria al menos igual de buena, pero no se ha realizado.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen3.8-27B, con verificacion por el modelo objetivo.
- Aceleracion de inferencia: reduce el tiempo de GPU del drafter por ronda de 8.48 ms (BF16) a 5.42 ms.
- Preservacion de la salida greedy: el autor reporta ids generados identicos al greedy no especulativo en 16/16 prompts.
- Soporte de decodificacion greedy y muestreada (auditoria de aceptacion bajo distribucion de verificacion muestreada).
- Compatibilidad con lotes concurrentes (mediciones a 2 y 4 peticiones simultaneas).
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues propias: es un componente de runtime, no un modelo conversacional.

## Casos de uso

- Aceleracion de inferencia de Qwen3.8-27B en produccion: el drafter propone hasta 7 tokens por ronda que el modelo objetivo verifica, logrando 73.35 tok/s de decodificacion frente a 69.13 tok/s con el drafter BF16 en una R9700.
- Despliegue en GPUs AMD con ROCm: el formato EXL3-INT8 y las mediciones en gfx1201 (Radeon AI PRO R9700) lo hacen adecuado para entornos ROCm donde no se dispone de CUDA.
- Reduccion de huella de memoria en servidores: el peso de 1.06 GiB frente a 3.58 GiB del BF16 libera VRAM para el modelo objetivo y la cache KV.
- Edicion de codigo asistida a contexto largo: con el objetivo de 4 bpw promedia 93.98 tok/s en tareas de edicion de codigo en ingles y japones a 2k, 8k y 16k tokens de entrada.
- Servicio por lotes de baja latencia: con 4 peticiones concurrentes alcanza 152.93 ± 5.80 tok/s agregados (incluyendo prefill y stdio) en una R9700.
- Investigacion en decodificacion especulativa: sirve como referencia para comparar tasas de aceptacion entre drafters BF16, FP8 y EXL3-INT8 bajo el mismo runtime.

## Benchmarks y rendimiento

Mediciones con el runtime `shelf` en una AMD Radeon AI PRO R9700 (gfx1201), objetivo Qwen3.8-27B EXL3-INT8 4 bpw, decodificacion greedy, `--dflash2-drafts 7`, 16 prompts (BetterBench: chat, code, file edit, json, math, prose, reasoning, summarization) hasta 512 tokens nuevos, una ejecucion por prompt:

| Draft model | Borradores aceptados / ronda | Decode tok/s | Ids generados vs greedy no especulativo |
|---|---:|---:|---|
| BF16 original | 2.933 | 69.13 | identicos (16/16) |
| EXL3-INT8 4 bpw (este modelo) | 2.884 (98.3% de BF16) | 73.35 (+6.1%) | identicos (16/16) |
| FP8 (repo hermano) | 2.939 | 73.19 (+5.9%) | identicos (16/16) |

Mediciones posteriores con este drafter, KV en BF16 y una R9700 (ROCm 10.2):

| Objetivo | Throughput | Condiciones |
|---|---:|---|
| 4 bpw | 93.98 tok/s | 6 tareas de edicion de codigo (ingles y japones) a 2k, 8k y 16k de entrada |
| 3.05 bpw | 104.66 tok/s | misma prueba antes del arreglo de streaming que excluyo un ensayo bloqueado |

Auditoria de aceptacion con objetivo de 3.05 bpw (54 prefijos fijos, 7 tokens propuestos por prefijo): longitud aceptada media greedy de 4.519 (BF16: 4.500) y longitud aceptada esperada bajo verificacion muestreada de 4.253 (BF16: 4.249).

Prueba por lotes greedy en una R9700 (ROCm 7.14, objetivo 4 bpw, KV BF16, 7 borradores, arbol desactivado): 88.39 ± 0.92 tok/s con 2 peticiones concurrentes y 152.93 ± 5.80 tok/s con 4, para 128 tokens de salida por peticion (media ± desviacion tipica muestral, tres ejecuciones).

## Requisitos de hardware

- VRAM estimada: el peso del drafter ocupa 1.06 GiB; hay que sumar el modelo objetivo Qwen3.8-27B (4 bpw o 3.05 bpw) y la cache KV en BF16.
- GPU validadas: AMD Radeon AI PRO R9700 (gfx1201) con ROCm 7.14, 10.2 y posteriores; el autor no reporta validacion en otras GPU.
- No se reporta compatibilidad con GPUs consumer NVIDIA ni con CUDA.
- Despliegue: exclusivamente mediante el runtime `shelf` (soporte de drafter cuantizado desde el PR #20; soporte de codebooks Int8W32 requiere `main` 5c02bb36 o posterior). No funciona en ExLlamaV3 upstream, SGLang ni vLLM.
- Latencia: 5.42 ms de GPU por ronda del drafter (frente a 8.48 ms en BF16).
- Throughput: 73.35 tok/s en decodificacion individual; 88.39 ± 0.92 tok/s a 2 peticiones y 152.93 ± 5.80 tok/s a 4 peticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Aceptacion / ronda | Decode tok/s | Licencia | Runtime |
|---|---:|---|---:|---:|---|---|
| Este modelo (EXL3-INT8 4 bpw) | 631.287.040 | 4.0 bpw | 2.884 | 73.35 | Apache-2.0 | shelf |
| Qwen3.8-27B-DFlash2 (BF16) | no disponible (3.58 GiB) | BF16 | 2.933 | 69.13 | Apache-2.0 | shelf |
| Qwen3.8-27B-DFlash2-FP8 | no disponible | FP8 | 2.939 | 73.19 | Apache-2.0 | shelf |

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: sin el modelo objetivo Qwen3.8-27B y el runtime `shelf` no produce salida util.
- No es cargable por Transformers, vLLM, SGLang ni ExLlamaV3 upstream; el formato EXL3-INT8 con codebook `0x00DCD12D` es especifico de esta build.
- La cuantizacion se hizo sin calibracion; el autor espera que una conversion calibrada mejore la calidad, pero no se ha verificado.
- Las diferencias de velocidad (+6.1% frente a BF16) provienen de una sola ejecucion por prompt y no se han validado estadisticamente.
- La tasa de aceptacion cae al 98.3% respecto al BF16 (2.884 frente a 2.933 borradores aceptados por ronda).
- Solo se ha validado en una GPU AMD R9700 con ROCm; no hay datos de otros aceleradores.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un drafter, la verificacion del objetivo mitiga parte del riesgo, pero la auditoria solo cubre 54 prefijos.
- Idiomas soportados no documentados; las pruebas cubren ingles y japones.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia del runtime `shelf` y del modelo objetivo anade restricciones practicas de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/kusuriya-labs/Qwen3.8-27B-DFlash2-EXL3-INT8-4bpw
- Modelo base: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
- Referencia del formato EXL3-INT8: https://huggingface.co/kusuriya-labs/Qwen3.8-27B-EXL3-INT8-4bpw
- Repo hermano FP8: https://huggingface.co/kusuriya-labs/Qwen3.8-27B-DFlash2-FP8
- Runtime shelf: https://github.com/kusuriya-labs/shelf
- PR de soporte de drafter cuantizado: https://github.com/kusuriya-labs/shelf/pull/20
- Informe de rendimiento en R9700: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/perf/engine-compare-qwen38-27b-r9700.en.md
- Auditoria de aceptacion: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/research/20261123/issue44_dflash2_acceptance.md
- Mediciones por lotes: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/research/20261113/exl3_general/exl3_general.md
