# fsn007fsn007/Muse-Glimmer-1.5-30B-Sculpt-solo-ExecuTorch

## Resumen

Muse-Glimmer-1.5-30B-Sculpt-solo-ExecuTorch es una exportación cuantizada a INT4 del modelo base meta-models/Muse-Glimmer-1.5-30B, preparada por el usuario fsn007fsn007 para el backend CUDA de ExecuTorch. El artefacto incorpora SculptAttention, una técnica de atención dispersa (sparse attention) aplicada únicamente en la fase de prefill de las 13 capas de atención global, mientras que la decodificación y las capas de ventana deslizante permanecen sin cambios. El objetivo es reducir el tiempo hasta el primer token (TTFT) en prompts muy largos sobre una única GPU de consumo.

La exportación está pensada para ejecutarse con `muse-inference` 0.1.0rc6 sobre una RTX 4090 de 24 GB, con caché KV en bf16 y una longitud máxima de secuencia de 270.336 tokens (dos secuencias KV). No emplea decodificación especulativa. El repositorio ocupa 14,5 GB y contiene dos ficheros: `model.pte` (62,4 MB) y `aoti_cuda_blob.ptd` (14,37 GB).

Su relevancia radica en que demuestra una vía práctica para acelerar el prefill de contexto largo en hardware de consumo, con mediciones reproducibles y una licencia Apache-2.0 heredada del modelo base. No obstante, el propio autor advierte de pérdidas de calidad en recuperación con múltiples agujas (multi-needle) en la configuración por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 13 capas de atención global y capas de ventana deslizante; atención dispersa SculptAttention en el prefill de las capas globales |
| Parametros totales | 30B (según el nombre del modelo base; no se detalla el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 270.336 tokens máximo en la caché KV (bf16, 2 secuencias KV); el ejemplo de servicio usa 135.000 |
| Tipos de cuantizacion | INT4 (pesos); caché KV en bf16; activaciones en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch (`model.pte` + `aoti_cuda_blob.ptd`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30B parámetros con una combinación de capas de atención global y capas de ventana deslizante. Esta exportación no modifica los pesos del modelo base, sino que los cuantiza a INT4 y los compila para el backend CUDA de ExecuTorch. La innovación principal es SculptAttention, una atención dispersa aplicada en el prefill de las 13 capas de atención global: selecciona un subconjunto de filas del prompt por cada paso de prefill de 512 filas, con un presupuesto de expansión por defecto (x=0,10) y una variante más densa (x=0,20) que no forma parte de esta tarjeta.

La exportación se realizó con el backend CUDA, activaciones bfloat16, caché KV fuera de grafo con layout por secuencia, `--max-seq-len 270336`, `--max-kv-seqs 2`, `--forward-sizes 1,2,4,8,16,32`, `--max-step-tokens 4096` y `--sculpt-scope prefill`. Se usó el commit `3c0b0e2a0cee5d5915c3f3c3ab3261b74d01d574` de ExecuTorch con el parche `integrate/sculpt_integration.patch`, torch 2.15.0+cu132 y CUDA 13.2. La receta de exportación usa PTX fallback (`TORCH_CUDA_ARCH_LIST=8.0`), por lo que compila JIT en el primer arranque en una RTX 4090. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto en modo solo texto (text-only).
- Procesamiento de contexto muy largo: hasta 270.336 tokens en la caché KV, con prefill acelerado mediante atención dispersa.
- Recuperación de información en contexto largo (single-needle retrieval) con calidad equivalente a la exportación densa publicada según el autor (100/100 entre 32K y 1M).
- Inferencia en una única GPU con una sola petición simultánea (concurrencia 1).
- No incluye decodificación especulativa (`--no-dflash`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Análisis de documentos extensos en local: el modelo permite cargar prompts de hasta 270.336 tokens en una RTX 4090, lo que habilita resumir o consultar contratos, informes o bases de código completas sin dividir el contexto.
- Recuperación de aguja única sobre corpus largos: con calidad 100/100 en single-needle entre 32K y 1M según el autor, es adecuado para preguntas puntuales sobre un documento muy extenso.
- Aceleración de prefill en estaciones de trabajo con GPU de consumo: el TTFT se reduce hasta un 33% a 129K tokens frente a la exportación densa (22,61 s frente a 33,59 s), útil en flujos interactivos de consulta sobre contexto largo.
- Prototipado de inferencia con ExecuTorch: sirve como referencia reproducible para integrar modelos cuantizados INT4 en el runtime de ExecuTorch con backend CUDA.
- Evaluación de técnicas de atención dispersa: el repositorio asociado y el paper permiten reproducir y comparar SculptAttention frente a atención densa en condiciones controladas.
- Despliegue de un servicio local de un solo usuario: con `muse-inference serve`, concurrencia 1 y sin decodificación especulativa, encaja en escenarios de asistente personal o investigación individual.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 4090 (24 GB), sin draft, 2 repeticiones, comparadas con una exportación densa gemela con los mismos flags:

| Tokens de prompt | Denso bf16 | Esta exportación | Ratio |
|---|---|---|---|
| 32.612 | 5,81 s | 5,45 s | 0,94 [0,91; 0,97] |
| 65.168 | 13,35 s | 11,08 s | 0,83 [0,79; 0,87] |
| 129.261 | 33,59 s | 22,61 s | 0,67 [0,67; 0,68] |

La velocidad de decodificación no cambia: 59 / 58 / 55 tokens/s a 32K / 65K / 130K para ambas exportaciones. Un prompt de 260K no cabe con caché KV en bf16 en una tarjeta de 24 GB, ni siquiera en la exportación densa; el autor recomienda la exportación q4 para esa longitud.

Calidad en recuperación: en single-needle, SculptAttention iguala a la exportación publicada (100/100 entre 32K y 1M). En casos más difíciles (claves distractor, agujas multi-valor y multi-consulta) la calidad se mantiene cerca de la densa pero es inferior: 71-94/100 en la configuración por defecto y 90,1/100 de media sobre los 36 casos entre 32K y 1M. La configuración más densa (x=0,20) alcanza 99,3/100 con una aceleración menor. En un conjunto pequeño autogenerado (n=6 fácil / 9 difícil por celda), las puntuaciones medias fueron 0,83 / 1,00 / 0,67 (fácil) y 0,93 / 0,73 / 0,89 (difícil) a 32K / 65K / 130K, frente a 1,00 en todos los casos para la gemela densa; las diferencias pareadas que excluyen cero son -0,27 a 65K difícil y -0,11 a 130K difícil.

## Requisitos de hardware

- VRAM estimada: el blob CUDA ocupa 14,37 GB; el autor lo ejecuta en una RTX 4090 de 24 GB con caché KV bf16 de hasta 270.336 tokens y 2 secuencias KV.
- GPU recomendadas: RTX 4090 (probado). No se han publicado pruebas en A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB; no hay datos para tarjetas con menos VRAM.
- Despliegue: `muse-inference` 0.1.0rc6 (`muse-inference serve --model sculpt_solo/model.pte --port 8765 --context 135000 --prefix-cache-entries 0 --concurrency 1 --no-dflash`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 5,45 s / 11,08 s / 22,61 s a 32K / 65K / 129K; decodificación de 59 / 58 / 55 tokens/s a 32K / 65K / 130K.
- Compilación JIT en el primer arranque en RTX 4090 por el uso de PTX fallback (`TORCH_CUDA_ARCH_LIST=8.0`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Prefill a 129K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Sculpt-solo-ExecuTorch (esta exportación) | 30B, INT4 | 270.336 tokens (KV bf16) | 22,61 s | Apache-2.0 | Hugging Face, ExecuTorch |
| Exportación densa gemela de Muse-Glimmer-1.5-30B (bf16) | 30B, bf16 | 270.336 tokens (KV bf16) | 33,59 s | Apache-2.0 | Referencia del autor |
| Exportación q4 de Muse-Glimmer-1.5-30B | 30B, INT4 | Hasta 260K según el autor | no disponible | Apache-2.0 | Mencionada en la tarjeta, no incluida |
| Exportación `solo_sculpt270_x200` (x=0,20) | 30B, INT4 | 270.336 tokens | 78% del TTFT denso a 130K | Apache-2.0 | No incluida en esta tarjeta |

No se dispone de comparativas con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad en la configuración por defecto: en recuperación multi-aguja se pierden valores individuales; diferencias pareadas significativas de -0,27 a 65K difícil y -0,11 a 130K difícil frente a la gemela densa.
- La configuración más densa (x=0,20) recupera calidad (0,98-1,00 en la misma prueba) pero es un único punto sin ajustar y no forma parte de esta tarjeta.
- Diferencias respecto al método SculptAttention publicado: sin enlazado de n-gramas, sin cola densa exacta de las últimas 2048 filas del prompt y selección por paso de prefill de 512 filas. La calidad a 260K no se midió.
- Solo texto; una GPU y una petición cada vez (concurrencia 1).
- Un prompt de 260K no cabe con caché KV bf16 en 24 GB; requiere la exportación q4.
- Compilación JIT en el primer arranque en RTX 4090; no hay datos de rendimiento en otras GPU.
- No se han documentado sesgos, idiomas soportados ni evaluaciones de alucinación.
- Licencia Apache-2.0 heredada del modelo base; el código de integración es Apache-2.0 y ExecuTorch es BSD-3-Clause. El autor declara no estar afiliado ni respaldado por Meta Platforms, Inc.
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/fsn007fsn007/Muse-Glimmer-1.5-30B-Sculpt-solo-ExecuTorch
- Repositorio de código, parche y receta de compilación: https://github.com/fsn007fsn007/sculptattention-executorch
- Método y paper: https://github.com/fsn007fsn007/sculptattention
- DOI del paper: https://doi.org/10.5281/zenodo.24794081
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
