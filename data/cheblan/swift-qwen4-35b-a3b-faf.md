# Cheblan/Swift-Qwen4-35B-A3B-faf

## Resumen

Swift Qwen4-35B-A3B-faf es un lanzamiento de pesos pre-cuantizados del modelo ukisai/Swift-Qwen4-35B-A3B, publicado por el usuario Cheblan. Se distribuye en el formato binario propietario `.faf` v6, diseñado específicamente para el motor de inferencia `faf` y optimizado para memoria unificada de AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395 con 128 GB de LPDDR5X-8533).

El modelo base es una arquitectura MoE híbrida de 35B de parámetros totales con aproximadamente 3B activos por token, 40 capas híbridas (30 GDN y 10 QSA), 256 expertos enrutados con top-8 y un experto compartido, y una ventana de contexto nativa de 1M de tokens. Incorpora pesos MTP (consulta prevision) para decodificación especulativa. Se ofrece en dos paquetes de pesos: `weights_speedy.faf` (24,22 GiB, GPTQ de 258k tokens en FP64 ActOrder) y `weights_near_native.faf` (36,05 GiB, Q8).

La relevancia de este lanzamiento reside en que expone una alternativa de cuantización de alta fidelidad para hardware AMD de consumo/concentrado con memoria unificada, con métricas de calidad (KLD, PPL, Top-1/Top-5) medidas frente al BF16 nativo, además de rendimiento medido en tok/s de prefill y decodificación en un equipo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (40 capas: 30 GDN + 10 QSA; 256 expertos enrutados top-8 + 1 compartido; MTP) |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | 1M tokens (nativo) |
| Tipos de cuantizacion | GPTQ (ActOrder, FP64, `static_groups=True`); packs `speedy` (q5g64/q6g64/q8g32/q8g64/bf16) y `near_native` (q8g64/q8g32/bf16) |
| Idiomas soportados | no disponible (corpus de calibración multilingüe: inglés, ruso, CJK, código, matemáticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.faf` v6 (binario), safetensors (tags del repo) |

## Arquitectura y entrenamiento

El modelo base combina capas GDN (atención lineal de estado recurrente) y QSA (atención de estado cuadrado) en una topología híbrida de 40 capas: 30 GDN y 10 QSA. Utiliza un esquema MoE con 256 expertos enrutados seleccionando los 8 más relevantes por token, más un experto compartido, lo que da 35B totales y ~3B activos. Incluye una cabeza MTP (`mtp.layers.0`) orientada a decodificación especulativa.

La cuantización se realizó con GPTQ sobre un corpus de calibración de 258.048 tokens dividido en 8 dominios (código, pensamiento agéntico/herramientas, matemáticas/STEM, prosa/wiki, ruso, ficción, multilingüe CJK y datos estructurados, sha256_16 `c1ac09333b37d3b5`). La acumulación de Hessianos se hizo estrictamente en FP64 con `damp = 0.05`, `static_groups=True` y disposición Panel16 en carga. Para `exp_down` se aplicó encogimiento bayesiano empírico normalizado sobre los 256 expertos (`tau = 384.0`). El pack `speedy` asigna `exp_gu/exp_down = q5g64`, `gdn_in/out = q6g64`, `attn_o = q6g64`, proyecciones densas en `q8g32`, `lm_head` en `q8g64` y embeddings en `bf16`. El pack `near_native` usa `q8g64` por defecto con `gdn_in`/`attn_qkv`/`sh_gu` en `q8g32` y embeddings `bf16`.

## Capacidades

- Generación de texto conversacional con pipeline `image-text-to-text`.
- Capacidad multimodal (texto e imágenes, según la etiqueta de pipeline).
- Pensamiento agéntico y uso de herramientas (`agentic`, `tool calling`, eficiencia de tokens).
- Razonamiento en múltiples pasos y tareas tipo Terminal-Bench (según tags del repositorio).
- Razonamiento y código: el corpus de calibración incluye dominios de código, sistemas y agentic reasoning.
- Multilingüe parcial: el corpus de calibración cubre inglés, ruso y CJK, aunque la model card no declara lista oficial de idiomas soportados.
- Decodificación especulativa mediante MTP y drafter de sufijo (`suffix-draft`).
- Modo de pensamiento implícito en tareas agénticas (etiquetas think en el modelo base, según la terminología de la familia Qwen).

## Casos de uso

- Inferencia local en AMD Strix Halo: despliegue del pack `speedy` (24,22 GiB) en Ryzen AI Max+ 395 con 128 GB de memoria unificada, aprovechando el formato `.faf` y el motor faf para obtener ~124,5 tok/s con MTP-7 + suffix-draft y ~3830 tok/s de prefill.
- Asistente de código agéntico: uso en flujos de terminal y reparación de sistemas (Terminal-Bench), con tool calling y razonamiento multi-paso, aprovechando los 1M de contexto para mantener historiales largos de comandos y ficheros.
- Atención al cliente multi-turno: conversaciones largas con ventana de 1M tokens y decodificación rápida en hardware único, adecuada para entornos on-premise.
- Análisis multimodal de documentos: el pipeline `image-text-to-text` permite procesar capturas, diagramas y páginas escaneadas junto con texto en una sola pasada.
- Evaluación y reproducción de cuantizaciones: los scripts de Pareto y las telemetrías JSON incluidas en `calibration/` permiten reproducir KLD/PPL frente a BF16 y comparar packs (`speedy` vs `near_native`).
- Despliegue con requisitos de calidad estricta: el pack `near_native` (97,22 % Top-1 y 99,98 % Top-5 en OOD-8K, dPPL +0,008) es adecuado cuando se necesita fidelidad casi nativa en estaciones de trabajo con 36 GiB disponibles.
- Generación de datos sintéticos multilingües: el corpus de calibración cubre ruso y CJK, útil para tareas de aumento de datos y clasificación ligera con bajo coste por token.

## Benchmarks y rendimiento

Evaluación de calidad frente a BF16 nativo (métricas KLD, Top-1/Top-5 y PPL en WT2-4K y OOD-8K):

| Pack | Tamano | Slice | Mean KLD | Median KLD | p95 KLD | Top-1 | Top-5 | PPL (BF16) | dPPL |
|---|---|---|---|---|---|---|---|---|---|
| `weights_speedy.faf` | 24,22 GiB | WT2-4K | 0,027289 | 0,010085 | 0,108806 | 92,63 % | 99,90 % | 6,113 (6,081) | +0,032 |
| `weights_speedy.faf` | 24,22 GiB | OOD-8K | 0,023568 | 0,000301 | 0,100645 | 96,18 % | 99,91 % | 2,042 (2,033) | +0,009 |
| `weights_near_native.faf` | 36,05 GiB | WT2-4K | 0,015650 | 0,005459 | 0,063938 | 94,87 % | 99,95 % | 6,090 (6,081) | +0,009 |
| `weights_near_native.faf` | 36,05 GiB | OOD-8K | 0,016367 | 0,000189 | 0,073079 | 97,22 % | 99,98 % | 2,041 (2,033) | +0,008 |

Rendimiento en AMD Ryzen AI Max+ 395 (`gfx1151`, 40 CU RDNA 3.5, 273 GB/s, KV cache q8, prompt-cache off, chunk 8192):

| Pack | AR (P1..P6) | MTP-7 (P1..P6) | MTP-7 + SFX (P1..P6) | E1..E11 (srv tok/s) | Prefill |
|---|---|---|---|---|---|
| `weights_speedy.faf` | no disponible en el extracto (solo variante E1..E11) | 124,53 tok/s (solo, en P1..P6) | 124,53 tok/s (solo) / 179,54 tok/s en E1..E11 | 179,54 tok/s (MTP-7 + SFX) | 3830,1–3837,3 tok/s (16K/32K) |
| `weights_near_native.faf` | no disponible en el extracto | 106,59 tok/s (solo, en P1..P6) | 106,59 tok/s (solo) | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: `weights_speedy.faf` requiere 24,22 GiB de pesos; `weights_near_native.faf` requiere 36,05 GiB. A ello hay que sumar KV cache y buffers de activación (KV cache cuantizada en q8, chunk de prefill hasta 8192).
- Hardware objetivo del autor: AMD Strix Halo (Ryzen AI Max+ 395, 40 CU RDNA 3.5 `gfx1151`, 128 GB de memoria unificada LPDDR5X-8533 a 273 GB/s). Es un APU de memoria unificada, no una GPU dedicada, por lo que no aplica directamente la lista de A100/H100/RTX 4090.
- Cabe en sistemas con >24 GiB de memoria unificada o VRAM en el pack `speedy`; el pack `near_native` exige al menos 36 GiB. No se ha verificado compatibilidad con GPUs de consumo NVIDIA a través de este formato.
- Opciones de despliegue: el repositorio indica el motor `faf` (GitHub Cheblan/faf) como único motor soportado explícitamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: hasta 124,53 tok/s (MTP-7 + suffix-draft, pack `speedy`), 179,54 tok/s en la serie E1..E11 y 3830–3837 tok/s de prefill con prompts de 16K/32K. El pack `near_native` alcanza 106,59 tok/s con MTP-7 + suffix-draft.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|---|
| Swift Qwen4-35B-A3B (base, ukisai) | 35B | ~3B | 1M | no disponible | BF16 (referencia) | Hugging Face |
| Swift Qwen4-35B-A3B-faf (este) | 35B | ~3B | 1M | Apache 2.0 | `.faf` v6 / faf | Hugging Face (8 descargas) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible otros modelos comparables de 35B con topología MoE híbrida GDN/QSA y contexto de 1M. La única comparación documentada es frente al propio modelo base en BF16 (ver tabla de KLD/PPL y rendimiento).

## Limitaciones y advertencias

- El formato `.faf` es propietario y solo está soportado por el motor `faf` del autor; no es compatible con ecosistemas estándar como llama.cpp, vLLM o Transformers.
- La optimización está dirigida específicamente a AMD Strix Halo (`gfx1151`); su funcionamiento en otras GPUs o aceleradores no está documentado.
- La model card no declara la lista oficial de idiomas soportados; el multilingüismo se infiere solo del corpus de calibración.
- El pack `speedy` introduce una degradación medible: dPPL +0,032 en WT2-4K (Top-1 92,63 %), mayor que `near_native` (dPPL +0,009, Top-1 94,87 %). Para tareas sensibles a la fidelidad, debe preferirse `near_native`.
- Al ser una cuantización, persiste riesgo de degradación en dominios fuera del corpus de calibración (OOD-8K sí está cubierto, pero otros dominios no).
- Al tratarse de un modelo de lenguaje, existe riesgo de alucinación en tareas factuales; no se documentan mitigaciones específicas.
- La licencia Apache 2.0 permite uso comercial, pero el autor debe verificarse que los pesos base `ukisai/Swift-Qwen4-35B-A3B` tienen licencia compatible (la model card no detalla la licencia del modelo base).
- El repositorio declara 8 descargas y 0 likes; no hay evidencia de amplia validación comunitaria.
- La compatibilidad detallada del pack `near_native` (AR, E1..E11, prefill) no está completa en el extracto disponible; conviene consultar la model card completa antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Cheblan/Swift-Qwen4-35B-A3B-faf
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Repositorio del motor: https://github.com/Cheblan/faf
- Colección de cuantizaciones faf: https://huggingface.co/collections/Cheblan/faf-quantizations
- Telemetrías y scripts de calibración: carpeta `calibration/` del repositorio en Hugging Face
- Scripts de cuantización: `tools/quantize_qwen4moe_pareto_gptq.py` y `tools/convert_qwen4moe.cpp` (GitHub Cheblan/faf)
