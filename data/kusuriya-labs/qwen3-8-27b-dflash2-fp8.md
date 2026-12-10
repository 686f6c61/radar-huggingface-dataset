# kusuriya-labs/Qwen3.8-27B-DFlash2-FP8

## Resumen

Qwen3.8-27B-DFlash2-FP8 es una cuantización en FP8 (E4M3) del modelo borrador (draft model) DFlash 2 publicado por inco.ai como `incoai/Qwen3.8-27B-DFlash2` y alojado en `z-lab/Qwen3.8-27B-DFlash2`. No es un modelo de lenguaje autónomo: se trata de un drafter para decodificación especulativa que propone tokens que el modelo objetivo Qwen/Qwen3.8-27B verifica después. La cuantización la firma kusuriya-labs y está pensada para ejecutarse en el runtime `shelf`.

El modelo tiene 1.924.404.480 parámetros reales según los safetensors, muy por debajo de los 27B que sugiere el nombre (que hace referencia al modelo objetivo, no al drafter). El repositorio ocupa 2,1 GB, con un `model.safetensors` de 1,97 GiB frente a los 3,58 GiB de la versión BF16 original. La cuantización reduce el tiempo de GPU del drafter por ronda de 8,48 ms a 6,23 ms, con una tasa de aceptación de borradores del 100,2 % respecto a BF16 y un incremento de velocidad de decodificación del 5,9 %.

Su relevancia actual es práctica: permite acelerar la inferencia de Qwen3.8-27B en hardware AMD (Radeon AI PRO R9700, gfx1201) con ROCm, manteniendo la salida idéntica a la decodificación greedy no especulativa en las 16 peticiones evaluadas. La licencia es Apache-2.0 y el repositorio está previsto para eliminación después del 2026-12-31, migrado a `kusuriya-labs/Qwen3.8-27B-EXL3-INT8` con la revisión `dflash2-fp8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 5 capas, cabezal de propuesta optimizado y convoluciones dinámicas (draft model para decodificación especulativa) |
| Parametros totales | 1.924.404.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (hereda del modelo objetivo Qwen3.8-27B) |
| Tipos de cuantizacion | FP8 E4M3 con escalas BF16 por bloques de 128x128; tensores pequeños en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 E4M3 con `.weight_scale_inv` en BF16) |

## Arquitectura y entrenamiento

El drafter consta de un `fc` de proyección y 5 capas con proyecciones Q/K/V/O y gate/up/down (36 lineales en total), más normas, convoluciones dinámicas y un selector de candidatos. En esta versión FP8, esas 36 lineales se almacenan como `.weight` en FP8 E4M3 con `.weight_scale_inv` en BF16 por bloques de 128x128; los otros 45 tensores (normas, convoluciones, selector y tensores auxiliares) permanecen en BF16. Los embeddings y el LM head no forman parte del drafter: el runtime los toma prestados del modelo objetivo.

La cuantización se realizó sin calibración: la escala de cada bloque 128x128 se calcula como `amax / 448`, se almacena en BF16 y el bloque se redondea a E4M3 con esa escala. El esquema de activaciones es dinámico (se cuantizan a FP8 en tiempo de ejecución). El layout sigue la convención FP8 del checkpoint Qwen3.8-27B. No se dispone de información sobre el dataset de entrenamiento del modelo original ni sobre si hubo RLHF/DPO; la model card solo documenta el proceso de cuantización.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa sobre Qwen/Qwen3.8-27B; no genera texto de forma autónoma.
- Verificación delegada: cada propuesta la valida el modelo objetivo, de modo que la salida final coincide con la decodificación greedy no especulativa (16/16 peticiones idénticas en la evaluación).
- Aceptación media de 2,939 borradores por ronda con `--dflash2-drafts 7`.
- Compatibilidad con decodificación greedy y con temperatura 0,7 (probado en seis peticiones secuenciales de JSON, código y prosa).
- Soporte de caché de prefijo: en una prueba con dos GPU en tensor parallel se restauraron 4.096 tokens de prefijo en la segunda petición, con identificadores generados idénticos a la ejecución sin caché.
- Cabezal de propuesta optimizado que alcanzó 114,10 tok/s frente a 112,42 tok/s del cabezal original, con la misma aceptación (3,395 borradores por ronda).
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento propios; esas capacidades dependen del modelo objetivo.

## Casos de uso

- Aceleración de inferencia de Qwen3.8-27B en producción: desplegar este drafter junto al modelo objetivo en el runtime `shelf` para reducir el tiempo de decodificación un 5,9 % respecto al drafter BF16, con salida idéntica.
- Servicio de chat de baja latencia en hardware AMD: usar una Radeon AI PRO R9700 (gfx1201) con ROCm para servir peticiones de chat, código o JSON con decodificación especulativa y 7 borradores por ronda.
- Generación de código en pipelines: las pruebas cubren categorías de código, edición de ficheros y JSON, por lo que el drafter es adecuado para asistentes de programación que necesiten throughput sostenido con verificación exacta del objetivo.
- Procesamiento por lotes de documentos largos: la restauración de 4.096 tokens de prefijo en la segunda petición (prueba en tensor parallel) lo hace útil para cargas con prefijos compartidos o prompts repetidos.
- Evaluación comparativa de cuantizaciones: sirve como referencia FP8 frente a BF16 y EXL3-INT8 4 bpw para medir aceptación de borradores y tok/s en un mismo hardware.
- Investigación en decodificación especulativa: al ser un drafter pequeño (1,9B parámetros) y con licencia Apache-2.0, es un banco de pruebas asequible para experimentar con número de borradores, cabezales de propuesta y caché de prefijo.
- Despliegue en clústeres multi-GPU: la prueba de tensor parallel con dos GPU y caché de prefijo valida su uso en configuraciones escaladas, aunque no se reporta tasa de decodificación paralela.

## Benchmarks y rendimiento

Evaluación con el runtime `shelf` en una AMD Radeon AI PRO R9700 (gfx1201), objetivo Qwen3.8-27B EXL3-INT8 4 bpw, decodificación greedy, `--dflash2-drafts 7`, 16 prompts de BetterBench (chat, código, edición de ficheros, JSON, matemáticas, prosa, razonamiento y resumen), hasta 512 tokens nuevos, una ejecución por prompt:

| Modelo borrador | Borradores aceptados / ronda | tok/s de decodificación | IDs generados vs greedy no especulativo |
|---|---:|---:|---|
| BF16 original | 2,933 | 69,13 | idénticos (16/16) |
| FP8 (este modelo) | 2,939 (100,2 % de BF16) | 73,19 (+5,9 %) | idénticos (16/16) |
| EXL3-INT8 4 bpw (repo hermano) | 2,884 | 73,35 (+6,1 %) | idénticos (16/16) |

Tiempo de GPU del drafter por ronda: 8,48 ms (BF16) frente a 6,23 ms (este modelo). El autor advierte que la diferencia de velocidad procede de una sola ejecución por prompt y no se ha validado estadísticamente.

Mediciones posteriores de `shelf` con este drafter FP8, objetivo EXL3-INT8 3,05 bpw y KV en BF16, en una R9700 con ROCm 10.2, seis peticiones secuenciales (JSON, código y prosa), greedy y temperatura 0,7, siete borradores, sin árbol y con caché de prefijo caliente: 114,10 tok/s con el cabezal de propuesta optimizado frente a 112,42 tok/s con el original; ambos aceptaron 3,395 borradores por ronda e idénticos IDs en las seis peticiones (384 tokens generados, una medición por configuración).

## Requisitos de hardware

- VRAM para el drafter: aproximadamente 1,97 GiB en FP8 (frente a 3,58 GiB en BF16), más los embeddings y el LM head que se toman prestados del modelo objetivo.
- VRAM total: la del modelo objetivo Qwen3.8-27B (en la evaluación, EXL3-INT8 4 bpw o 3,05 bpw) más el drafter y la caché KV.
- GPU validadas: AMD Radeon AI PRO R9700 (gfx1201) con ROCm 10.2; también probado en configuración tensor parallel de dos GPU con objetivo FP8 de 27B.
- GPU recomendadas: al menos una R9700 para el drafter y el objetivo cuantizado; para el objetivo en FP8 se documenta una prueba con dos GPU en tensor parallel. No se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: el drafter por sí solo sí (2 GB), pero el modelo objetivo de 27B requiere cuantización agresiva o múltiples GPU.
- Opciones de despliegue: únicamente el runtime `shelf` (soporte de drafter cuantizado fusionado en el PR #20); el autor indica que no se ha probado con otros runtimes aunque el layout FP8 es un formato común con escalas por bloques.
- Latencia y throughput: 6,23 ms de GPU del drafter por ronda; 73,19 tok/s de decodificación con objetivo 4 bpw y 114,10 tok/s con objetivo 3,05 bpw y cabezal optimizado en las condiciones descritas.

## Comparativa con modelos similares

| Modelo | Parámetros | Precisión | Aceptación / ronda | tok/s | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen3.8-27B-DFlash2-FP8 (este) | 1,92B | FP8 E4M3 | 2,939 | 73,19 | Apache-2.0 | Hugging Face (migración a `dflash2-fp8` el 2026-12-31) |
| Qwen3.8-27B-DFlash2 (BF16) | 1,92B | BF16 | 2,933 | 69,13 | Apache-2.0 | Hugging Face (`z-lab` / `incoai`) |
| Qwen3.8-27B-DFlash2-EXL3-INT8-4bpw | 1,92B | EXL3-INT8 4 bpw | 2,884 | 73,35 | Apache-2.0 | Hugging Face (repo hermano de kusuriya-labs) |

Los tres son variantes del mismo drafter; no se dispone de comparación con drafters de otras familias en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje independiente: sin el modelo objetivo Qwen3.8-27B y un runtime de decodificación especulativa no produce salida útil.
- Solo se ha probado con el runtime `shelf`; otros runtimes no están validados aunque el formato FP8 sea estándar.
- Las cifras de velocidad provienen de una única ejecución por prompt y no se han validado estadísticamente; el autor lo advierte explícitamente.
- El repositorio se eliminará después del 2026-12-31; las descargas nuevas deben usar `kusuriya-labs/Qwen3.8-27B-EXL3-INT8` con `--revision dflash2-fp8`.
- La cuantización se hizo sin calibración (escala por bloque `amax / 448`), lo que puede afectar la fidelidad en distribuciones alejadas de las de evaluación.
- La evaluación se limita a 16 prompts de BetterBench y a seis peticiones adicionales; no hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de idiomas soportados.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe del drafter; la calidad final depende del modelo objetivo.
- El rendimiento en GPU NVIDIA no está documentado; las pruebas son exclusivamente en AMD con ROCm.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kusuriya-labs/Qwen3.8-27B-DFlash2-FP8
- Modelo base: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio unificado (revisión `dflash2-fp8`): https://huggingface.co/kusuriya-labs/Qwen3.8-27B-EXL3-INT8/tree/dflash2-fp8
- Repo hermano EXL3-INT8 4 bpw: https://huggingface.co/kusuriya-labs/Qwen3.8-27B-DFlash2-EXL3-INT8-4bpw
- Runtime shelf: https://github.com/kusuriya-labs/shelf
- PR de soporte de drafter cuantizado: https://github.com/kusuriya-labs/shelf/pull/20
- Comparativa de cabezales DFlash2: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/research/20261122/dflash2_phase3a/README.md
- Prueba de caché de prefijo en tensor parallel: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/research/20261116/prefix_cache_radix_checkpoints.md
