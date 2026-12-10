# kusuriya-labs/Qwen3.8-27B-DFlash2-EXL3-INT8-4bpw

## Resumen

Este repositorio contiene una cuantización EXL3-INT8 de 4.0 bits por peso del modelo borrador DFlash 2, derivado de `z-lab/Qwen3.8-27B-DFlash2` (publicado originalmente por inco.ai como `incoai/Qwen3.8-27B-DFlash2`). No es un modelo de lenguaje autónomo: es un draft model diseñado para decodificación especulativa junto al modelo objetivo `Qwen/Qwen3.8-27B`, que verifica cada propuesta de token generada por el borrador. Su función es acelerar la inferencia del modelo grande reduciendo el número de pasos de decodificación necesarios.

El interés técnico del artefacto es doble. Por un lado, aplica una cuantización EXL3-INT8 con codebook trellis (multiplicador `0x00DCD12D`) a las 36 capas lineales del borrador, reduciendo el peso del fichero `model.safetensors` de 3.58 GiB en BF16 a 1.06 GiB. Por otro, demuestra que esa compresión apenas degrada la tasa de aceptación (98.3% de la del borrador BF16 en la evaluación publicada) mientras mejora el throughput de decodificación un 6.1% sobre una AMD Radeon AI PRO R9700 con ROCm.

El resultado es un artefacto muy específico para despliegues en hardware AMD con el runtime `shelf`, no cargable por ExLlamaV3 upstream ni por Transformers, vLLM o SGLang estándar. Su relevancia actual radica en que permite ejecutar decodificación especulativa con un modelo de 27B en una GPU de consumo profesional AMD con un borrador que ocupa poco más de 1 GiB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash 2 (modelo borrador para decodificación especulativa, clase `DFlash2DraftModel`); no es un transformer estándar |
| Parámetros totales | 631.287.040 (según safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo objetivo Qwen3.8-27B, no especificada en la información) |
| Tipos de cuantización | EXL3-INT8 4.0 bpw en 36 lineales (fc, Q/K/V/O, gate/up/down); Int8W32 (`int8_w32_fp16_g32`, grupo 32) en codebooks del selector de candidatos; BF16 en normas, convoluciones dinámicas y proyección oculta |
| Idiomas soportados | no disponible (depende del modelo objetivo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato EXL3-INT8 propietario (tensores `.trellis`, `.suh`, `.svh`, `.mul1`); no compatible con ExLlamaV3 upstream |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa de la familia DFlash 2. En lugar de generar tokens de forma autorregresiva completa, propone varios tokens candidatos por ronda (la configuración evaluada usa 7 borradores por ronda) que el modelo objetivo Qwen3.8-27B verifica en paralelo. La arquitectura interna incluye un selector de candidatos con codebooks de predecesor y sucesor (127.1M parámetros), proyecciones lineales estándar y convoluciones dinámicas, además de un `fc` de entrada. Las embeddings y el LM head no forman parte del borrador: el runtime las toma prestadas del modelo objetivo.

La cuantización se realizó sin calibración. El `convert.py` estándar de ExLlamaV3 para ROCm no soporta esta arquitectura (la clase `DFlash2DraftModel` no está registrada y la calibración requeriría los estados ocultos del modelo objetivo), por lo que los pesos se cuantizaron con el cuantizador de bajo nivel directamente: K=4, escalas de salida activadas, búsqueda de escala global a partir de las muestras de pesos, trellis Viterbi y la ruta de respaldo cuando no hay Hessiano disponible. El autor indica que una conversión calibrada sería al menos igual de buena, pero no se ha realizado. Los codebooks del selector de candidatos se cuantizaron a Int8W32 con grupo 32, lo que redujo el fichero en 113.7 MiB adicionales.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Qwen3.8-27B; no genera texto de forma autónoma.
- Propuesta de hasta 7 borradores por ronda en la configuración evaluada, con una media de 2.884 borradores aceptados por ronda.
- Preservación de la salida greedy: en la evaluación publicada, los identificadores generados coinciden al 100% (16/16 prompts) con la decodificación greedy no especulativa.
- Soporte de verificación muestreada: en la auditoría de aceptación con distribución de verificación muestreada, la longitud aceptada esperada fue 4.253 frente a 4.249 del borrador BF16.
- Compatibilidad con el runtime `shelf` sobre ROCm en GPU AMD (gfx1201, Radeon AI PRO R9700).
- Capacidades multilingües: la evaluación incluye tareas en inglés y japonés, aunque el modelo hereda el comportamiento del objetivo, no dispone de capacidades propias declaradas.
- No soporta tool calling, agentes ni modos de razonamiento propios: esas capacidades residen en el modelo objetivo.

## Casos de uso

- Aceleración de inferencia de Qwen3.8-27B en producción sobre GPU AMD: el borrador se carga junto al objetivo en el runtime `shelf` y reduce el tiempo de decodificación por ronda de 8.48 ms (BF16) a 5.42 ms, con un throughput agregado de 88.39 tok/s a dos peticiones concurrentes y 152.93 tok/s a cuatro en una R9700.
- Servicio de chat multi-turno con latencia ajustada: al mantener la salida greedy idéntica, puede desplegarse como capa de aceleración transparente sin cambiar la semántica de las respuestas del modelo grande.
- Edición de código en pipelines de CI/CD: las mediciones del autor reportan 93.98 tok/s de media en seis tareas de edición de código en inglés y japonés con entradas de 2k, 8k y 16k tokens sobre el objetivo de 4 bpw.
- Generación de JSON estructurado y resúmenes: la evaluación cubre categorías BetterBench de json, summarization, prose y reasoning, lo que respalda su uso en tareas de extracción y formateo donde la verificación greedy es crítica.
- Despliegue en hardware de gama media-alta con presupuesto de VRAM ajustado: el borrador ocupa 1.06 GiB, de modo que el grueso de la memoria queda para el objetivo cuantizado (4 bpw o 3.05 bpw).
- Investigación en decodificación especulativa: sirve como referencia reproducible para estudiar el impacto de la cuantización del borrador en la tasa de aceptación y en el throughput, con auditorías publicadas de aceptación greedy y muestreada.
- Evaluación comparativa de runtimes ROCm: al estar integrado en `shelf`, permite comparar configuraciones de KV cache, número de borradores y concurrencia sobre una misma GPU.

## Benchmarks y rendimiento

Mediciones del autor con el runtime `shelf` en una AMD Radeon AI PRO R9700 (gfx1201), objetivo Qwen3.8-27B EXL3-INT8 4 bpw, decodificación greedy, `--dflash2-drafts 7`, 16 prompts BetterBench (chat, code, file edit, json, math, prose, reasoning, summarization) de hasta 512 tokens nuevos, una ejecución por prompt:

| Modelo borrador | Borradores aceptados / ronda | Decodificación (tok/s) | IDs generados vs greedy no especulativo |
|---|---:|---:|---|
| BF16 original | 2.933 | 69.13 | idénticos (16/16) |
| EXL3-INT8 4 bpw (este modelo) | 2.884 (98.3% de BF16) | 73.35 (+6.1%) | idénticos (16/16) |
| FP8 (repo hermano) | 2.939 | 73.19 (+5.9%) | idénticos (16/16) |

Tiempo de GPU del borrador por ronda: 8.48 ms (BF16) y 5.42 ms (este modelo). El autor advierte que la diferencia de velocidad procede de una sola ejecución por prompt y no se ha validado estadísticamente.

Mediciones posteriores con este borrador, KV en BF16 y una R9700 (ROCm 10.2):

| Configuración | Resultado |
|---|---|
| Objetivo 4 bpw, seis tareas de edición de código (2k, 8k, 16k) | 93.98 tok/s de media |
| Objetivo 3.05 bpw, misma batería (antes del fix de streaming) | 104.66 tok/s de media |
| Auditoría de aceptación, 54 prefijos, 7 tokens propuestos | Longitud aceptada greedy media 4.519 (BF16: 4.500); esperada muestreada 4.253 (BF16: 4.249) |
| Lote greedy en R9700 (ROCm 7.14, objetivo 4 bpw, 7 borradores, sin árbol) | 88.39 ± 0.92 tok/s a 2 peticiones concurrentes; 152.93 ± 5.80 tok/s a 4 (128 tokens de salida por petición, media ± DE de tres ejecuciones) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el artefacto no es un modelo de lenguaje evaluable de forma independiente.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 1.06 GiB para `model.safetensors` (1,135,453,408 bytes), más overhead del runtime; el total del despliegue lo domina el modelo objetivo.
- GPU validadas: AMD Radeon AI PRO R9700 (gfx1201) con ROCm 7.14, 10.2 y 7.14 según las distintas mediciones. No hay validación publicada en NVIDIA (A100, H100, RTX 4090) en la información disponible.
- GPU de consumo: cabe en una R9700 de 32 GB junto al objetivo de 27B cuantizado a 4 bpw; el borrador por sí solo es ligero, pero el requisito real lo impone el objetivo.
- Opciones de despliegue: exclusivamente el runtime `shelf` (público en GitHub). No es cargable por Transformers, vLLM, SGLang ni ExLlamaV3 upstream.
- Throughput y latencia: 5.42 ms de GPU por ronda para el borrador; 73.35 tok/s en decodificación individual; 88.39 tok/s a dos peticiones y 152.93 tok/s a cuatro en lote greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Aceptación / ronda | Tok/s (R9700, 4 bpw) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Este modelo (EXL3-INT8 4 bpw) | 631.287.040 | EXL3-INT8 4.0 bpw + Int8W32 | 2.884 | 73.35 | Apache 2.0 | Hugging Face, migrado a repo unificado |
| DFlash2 BF16 (`z-lab/Qwen3.8-27B-DFlash2`) | no disponible | BF16 | 2.933 | 69.13 | Apache 2.0 (según repo base) | Hugging Face |
| DFlash2 FP8 (`kusuriya-labs/Qwen3.8-27B-DFlash2-FP8`) | no disponible | FP8 | 2.939 | 73.19 | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros borradores de decodificación especulativa comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: requiere Qwen3.8-27B como verificador y un runtime de decodificación especulativa; no puede usarse con `pipeline("text-generation")` estándar.
- El campo `inference: false` de la model card y la ausencia de soporte en Transformers, vLLM, SGLang y ExLlamaV3 upstream limitan su uso a `shelf`.
- El repositorio está marcado para eliminación después del 2026-12-31; el contenido se ha consolidado en `kusuriya-labs/Qwen3.8-27B-EXL3-INT8` con la revisión `dflash2-4bpw`.
- La cuantización se hizo sin calibración (sin estados ocultos del objetivo ni entradas por lineal); el autor espera que una conversión calibrada sea al menos igual de buena, pero no lo ha verificado.
- Las diferencias de throughput (+6.1% frente a BF16) proceden de una sola ejecución por prompt y no han sido validadas estadísticamente; solo un subconjunto de prompts tuvo una segunda repetición.
- La evaluación se limita a 16 prompts y a una única GPU AMD; no hay datos publicados en NVIDIA ni en otros aceleradores.
- Riesgo de alucinación y sesgos: heredados íntegramente del modelo objetivo Qwen3.8-27B; el borrador no los mitiga ni los introduce por sí mismo, pero tampoco puede corregirlos.
- Idiomas soportados no declarados; la evidencia empírica cubre inglés y japonés en tareas de código.
- Licencia Apache 2.0 permite uso comercial, pero la licencia del modelo objetivo (Qwen3.8-27B) debe verificarse por separado antes de desplegar en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kusuriya-labs/Qwen3.8-27B-DFlash2-EXL3-INT8-4bpw
- Repositorio unificado de destino: https://huggingface.co/kusuriya-labs/Qwen3.8-27B-EXL3-INT8/tree/dflash2-4bpw
- Modelo base (borrador DFlash 2): https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
- Repo hermano en FP8: https://huggingface.co/kusuriya-labs/Qwen3.8-27B-DFlash2-FP8
- Referencia del formato EXL3-INT8: https://huggingface.co/kusuriya-labs/Qwen3.8-27B-EXL3-INT8-4bpw
- Runtime `shelf`: https://github.com/kusuriya-labs/shelf
- Informe de rendimiento en R9700: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/perf/engine-compare-qwen38-27b-r9700.en.md
- Auditoría de aceptación DFlash2: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/research/20261123/issue44_dflash2_acceptance.md
- Mediciones en lote: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/research/20261113/exl3_general/exl3_general.md
