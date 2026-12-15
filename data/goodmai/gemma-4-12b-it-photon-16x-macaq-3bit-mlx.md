# goodmai/gemma-4-12b-it-PHOTON-16x-MACaQ-3bit-MLX

## Resumen

`gemma-4-12b-it-PHOTON-16x-MACaQ-3bit-MLX` es un checkpoint cuantizado a 3 bits del modelo jerárquico PHOTONForCausalLM construido por el usuario goodmai sobre el modelo base `google/gemma-4-12b-it` (con `google/gemma-4-31B-it` como teacher). Se distribuye en formato MLX para Apple Silicon y emplea el pipeline nativo MACaQ (cuantización afín de 3 bits con group size 64) del proyecto Basalt, junto con capas de embedding y chunkers en 6 bits afín.

El modelo es una **preview de la Fase 7** de un proceso de destilación jerárquica con chunking recursivo 16x (`[4, 4]`). El checkpoint procede del commit `3a36228aae8b` del modelo `goodmai/gemma-4-12b-it-PHOTON-16x-MLX` tras 46M tokens vistos (`val_ppl = 92.39`), mientras continúa una destilación completa de 400M tokens. Su relevancia radica en que demuestra que una arquitectura PHOTON de 12B puede ejecutarse en 24 GB de memoria unificada de Apple Silicon con contexto de hasta 35K tokens (pico de 8.49 GB de VRAM) y velocidades de decodificación cercanas a 100-140 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PHOTONForCausalLM (transformer jerárquico con chunking recursivo 16x `[4, 4]`) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 35K tokens validados (35.117 tokens de prompt medidos) |
| Tipos de cuantizacion | MACaQ afín 3-bit (group size 64) en 382 capas lineales; embeddings, chunkers y `lm_head` en 6-bit afín (group size 64); Conv1d y norms en BF16 denso |
| Idiomas soportados | no disponible (el autor incluye prompts de prueba en inglés y ruso) |
| Licencia | gemma |
| Formato de pesos | safetensors (MLX, 2 shards, 6.91 GB) |

## Arquitectura y entrenamiento

El modelo emplea `PHOTONForCausalLM`, una variante jerárquica de transformer con chunking recursivo 16x en configuración `[4, 4]`, implementada en el framework Basalt. Los pesos provienen de un proceso de destilación desde `google/gemma-4-31B-it` (teacher) hacia `google/gemma-4-12b-it` (donor). El checkpoint cuantizado se obtuvo a partir del BF16 de `goodmai/gemma-4-12b-it-PHOTON-16x-MLX` (27.79 GB) mediante calibración Hessiana y cuantización MACaQ con la opción `--no-pv`. El proceso afectó a 382 capas lineales con 142.232.637 bit flips.

El entrenamiento se encuentra en fase temprana: 46M tokens vistos de un objetivo de 400M (`val_ppl = 92.39`). La conversión a 3 bits tardó 11 minutos 17 segundos en un M4 Pro de 24 GB. El autor señala que el checkpoint exhibe repetición de chunks de 4 tokens en generación libre, consecuencia de la fase temprana de destilación.

## Capacidades

- Generación de texto en inglés y ruso (según los prompts de prueba del autor).
- Razonamiento de contexto largo: validado hasta 35K tokens con degradación controlada de velocidad (96.8 tok/s en decode a 32K frente a 125.9 tok/s a 512).
- Ejecución nativa en Apple Silicon mediante MLX y kernels Metal (100% nativos, 0 fallbacks según el autor).
- Soporte de serving REST a través de `basalt serve --rest`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- **Desarrollo local en Mac con memoria unificada limitada**: el modelo cabe en 24 GB con contexto de 35K (pico 8.49 GB), permitiendo prototipar asistentes de contexto largo sin GPU dedicada.
- **Validación de la arquitectura PHOTON en Apple Silicon**: sirve para verificar el loader nativo de Basalt, los kernels Metal y la escalera de memoria a distintos contextos antes de desplegar versiones más maduras.
- **Evaluación de cuantización MACaQ 3-bit**: permite medir el impacto de la cuantización afín 3-bit (group size 64) sobre calidad y throughput en capas lineales de un modelo de 12B.
- **Benchmarking de throughput en hardware Apple**: con 139.4 tok/s en prompts cortos y 2.807 tok/s de prefill a 16K, es útil para comparar configuraciones de serving (`--no-model-probe`, cacheado, etc.).
- **Investigación en destilación jerárquica**: el checkpoint documenta el estado intermedio (46M/400M tokens, `val_ppl = 92.39`) de un pipeline de destilación desde un teacher de 31B.
- **Pruebas de contexto largo con prompts en inglés y ruso**: los ejemplos `en_t0.0`, `en_t0.7` y `ru_t0.7` del autor permiten reproducir mediciones de TTFT y decode.

## Benchmarks y rendimiento

Mediciones del autor en Apple M4 Pro (24 GB, 273 GB/s) con `basalt serve --no-model-probe`:

| Metrica / Prompt | Prompt Tok | TTFT | Decode (tok/s) |
|---|---:|---:|---:|
| Carga en frío | — | 3.20 s | — |
| `en_t0.0` (`T=0.0`) | 27 | 0.158 s | 139.4 |
| `en_t0.7` (`T=0.7`) | 24 | 0.143 s | 122.9 |
| `ru_t0.7` (`T=0.7`) | 29 | 0.130 s | 127.1 |

Escalera de contexto vectorizada (`max_tokens = 64`, `T = 0.0`, prefijos únicos en frío):

| Contexto objetivo | Prompt Tok reales | TTFT | Prefill (tok/s) | Decode (tok/s) | VRAM pico | Presión |
|---:|---:|---:|---:|---:|---:|---|
| 512 | 602 | 0.40 s | 1.503 | 125.9 | 7.15 GB | normal |
| 2K | 2.199 | 1.02 s | 2.146 | 131.8 | 7.44 GB | normal |
| 4K | 4.371 | 1.73 s | 2.534 | 130.4 | 7.50 GB | normal |
| 8K | 8.758 | 3.24 s | 2.704 | 116.5 | 7.74 GB | normal |
| 16K | 17.569 | 6.26 s | 2.807 | 113.0 | 8.10 GB | normal |
| 32K | 35.117 | 12.63 s | 2.781 | 96.8 | 8.49 GB | normal (0 warnings) |

Telemetría de serving: `memory_bound`, 68.3% de utilización de ancho de banda de memoria (186.3/273 GB/s), `decode_tps` medio de 117.3 (`p50 = 129.7 tok/s`), `itl_p50 = 5.88 ms`.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM/memoria unificada**: 6.91 GB de pesos en 2 shards; 7.15 GB de pico a 512 tokens de contexto y 8.49 GB a 35K. Cabe holgadamente en 24 GB de memoria unificada.
- **GPU recomendadas**: Apple Silicon con Metal (medido en M4 Pro 24 GB). Para GPU NVIDIA/AMD no hay datos en la información disponible.
- **Consumer GPU**: sí cabe en Apple Silicon de 24 GB. No se documenta compatibilidad con GPU consumer NVIDIA/AMD.
- **Despliegue**: `basalt serve --model goodmai/gemma-4-12b-it-PHOTON-16x-MACaQ-3bit-MLX --rest` (Basalt v0.20.0+). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: TTFT de 0.13-0.16 s en prompts cortos; 0.40 s a 512 tokens y 12.63 s a 35K. Decode entre 96.8 y 139.4 tok/s según contexto y temperatura; prefill hasta 2.807 tok/s a 16K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `goodmai/gemma-4-12b-it-PHOTON-16x-MACaQ-3bit-MLX` | no disponible (base 12B) | hasta 35K validados | MACaQ 3-bit + 6-bit emb | gemma | HF, MLX/Basalt |
| `goodmai/gemma-4-12b-it-PHOTON-16x-MLX` (BF16) | no disponible (base 12B) | no disponible | BF16 (27.79 GB) | gemma | HF, MLX |
| `google/gemma-4-12b-it` | 12B (según nombre) | no disponible | BF16 y cuantizaciones estándar | gemma | HF |

La comparativa de rendimiento frente a `google/gemma-4-12b-it` o el BF16 PHOTON no está disponible en la información proporcionada. La ventaja documentada del checkpoint MACaQ 3-bit es la reducción de tamaño (6.91 GB frente a 27.79 GB) manteniendo ejecución nativa en Apple Silicon.

## Limitaciones y advertencias

- **Estado preview**: checkpoint de Fase 7 con 46M de 400M tokens de destilación; el autor advierte repetición de chunks de 4 tokens en generación libre.
- **Calidad degradada**: `val_ppl = 92.39`, valor elevado que refleja el estado temprano del entrenamiento.
- **Cuantización agresiva**: 3 bits afín en 382 capas lineales puede introducir degradación adicional no cuantificada en benchmarks estándar.
- **Idiomas no documentados**: solo se confirman pruebas en inglés y ruso; el soporte multilingüe real no está verificado.
- **Licencia gemma**: restricciones de uso comercial según los términos de la licencia Gemma; revisar antes de producción.
- **Ecosistema limitado**: solo MLX/Basalt en Apple Silicon; sin soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- **Sin benchmarks estándar**: no hay datos de MMLU, HumanEval ni GSM8K que permitan comparar calidad frente a alternativas.
- **Riesgo de alucinación**: no evaluado en la información disponible; el estado temprano de entrenamiento aumenta el riesgo.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/gemma-4-12b-it-PHOTON-16x-MACaQ-3bit-MLX
- Modelo base BF16: https://huggingface.co/goodmai/gemma-4-12b-it-PHOTON-16x-MLX
- Modelo donor: https://huggingface.co/google/gemma-4-12b-it
- Repositorio Basalt: https://github.com/goodmai/basalt
