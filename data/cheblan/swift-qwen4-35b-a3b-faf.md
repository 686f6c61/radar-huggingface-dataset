# Cheblan/Swift-Qwen4-35B-A3B-faf

## Resumen

Swift-Qwen4-35B-A3B-faf es una cuantización GPTQ de precisión mixta distribuida en el formato binario `.faf` (faf v6) por el autor Cheblan, derivada del modelo base ukisai/Swift-Qwen4-35B-A3B. Se trata de un modelo de arquitectura MoE híbrida de 35.000 millones de parámetros totales con aproximadamente 3.000 millones de parámetros activos por token, pensado para inferencia sobre memoria unificada AMD Strix Halo (gfx1151, Ryzen AI Max+ 395 con 128 GB de LPDDR5X-8533).

El objetivo de esta release es ofrecer un empaquetado listo para producción del modelo original en el motor de inferencia faf, con un paquete por defecto de 24,24 GiB que aplica GPTQ ActOrder en FP64 con calibración de 1.048.576 tokens. El pipeline declarado es image-text-to-text, por lo que el modelo combina capacidad multimodal de entrada de imagen y texto junto con generación de texto, razonamiento y soporte de herramientas.

Su relevancia actual radica en dos factores: la ventana nativa de 1M de tokens y la ingeniería específica de cuantización orientada a minimizar la deriva de logits en tokens especiales de razonamiento y de llamadas a herramientas, algo poco frecuente en cuantizaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida transformer con 40 capas (30 GDN + 10 QSA), 256 expertos enrutados top-8 y 1 experto compartido, con módulo MTP (`mtp.layers.0`) |
| Parametros totales | ~35B (según nombre del modelo) |
| Parametros activos | ~3B (según nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens (1M nativa; calibración a `256 x 4.096` tokens con QSA exacta a 4.096) |
| Tipos de cuantizacion | GPTQ ActOrder en FP64; esquemas por capa: `exp_gu=q5g64`, `exp_down=q5g64`, `gdn_in=q6g64`, `gdn_out=q6g64`, `attn_o=q8g64`, `attn_qkv=q8g32`, `sh_gu=q8g32`, `sh_down=q8g32`, `ple_kv=q8g32`, `mtp_fc=q8g32`, `hc_down=q8g64`, `hc_up=q8g64`, `lm_head=q8g64`; `embed=bf16`. Pack alternativo `weights_near_native.faf` en Q8 (`q8g64`/`q8g32`/`bf16`) |
| Idiomas soportados | No disponible (la mezcla de calibración indica 80,5% EN/código, 8,6% multilingüe, 7,8% ruso, 3,1% chino, pero no es una lista oficial de idiomas soportados) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.faf` (faf v6, `safetensors` listado como tag de repo); dos paquetes: `weights_speedy.faf` (24,24 GiB) y `weights_near_native.faf` (36,05 GiB) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE híbrida de 40 capas que combina 30 capas GDN (atención lineal del tipo estado en espacio) con 10 capas QSA (atención cuadrática selectiva), lo que permite extender la ventana a 1M de tokens con coste subcuadrático en la mayoría de las capas. Cada capa MoE dispone de 256 expertos enrutados con selección top-8 más un experto compartido, y se incluye una cabeza MTP (`mtp.layers.0`) que habilita decodificación especulativa multi-token. El pipeline declarado es image-text-to-text, de modo que el checkpoint recibe entradas de imagen y texto.

Esta release no entrena el modelo: lo cuantiza. El proceso usa GPTQ con ActOrder en FP64 sobre un corpus de calibración de 1.048.576 tokens (2.827 registros UTF-8, 9,77 MB, sha256_16 `9aa8e69cebdbfe58`), estrictamente compatible con AGPL-3.0 (contenidos Apache-2.0, CC-BY-4.0, ODC-By-1.0 y MIT), con un set de validación OOD (`ood_v3.jsonl`, 113 registros) sin solapamiento de 50 caracteres con la calibración. En los expertos se aplica GPTQ ActOrder con contracción Empirical Bayes (tau=384) y `static_groups=True`; en GDN, `damp=0.05`. El paquete por defecto elimina la columna de tokens `zero-EOT` en 72 de 256 secuencias y deja cero tensores por debajo de q8 en Static RTN, incluido el módulo MTP.

## Capacidades

- Generación de texto conversacional multi-turno con ventana nativa de 1M de tokens.
- Razonamiento con modo de pensamiento, delimitado por etiquetas think.
- Soporte de llamadas a herramientas (`<tool_call>`/`</tool_call>`) y flujos agénticos de varios pasos.
- Entrada multimodal image-text-to-text (el pipeline declarado acepta imágenes junto con texto).
- Eficiencia de tokens orientada a tareas agénticas y de terminal (tags `agentic`, `token-efficient`, `terminal-bench`).
- Decodificación especulativa mediante la cabeza MTP incluida en el checkpoint.
- Capacidad multilingüe parcial (la calibración incluye ruso y chino, además de inglés).
- Optimización específica para AMD Strix Halo (`gfx1151`, RDNA 3.5) en memoria unificada.

## Casos de uso

- Asistentes de terminal y agentes de automatización de shells: el modelo incluye soporte de tool calling y etiquetas de razonamiento, y su cabeza MTP acelera la generación de comandos repetitivos, lo que encaja con escenarios tipo terminal-bench.
- Análisis de código en repositorios grandes: la ventana nativa de 1M de tokens permite cargar ficheros extensos o varios módulos en una sola pasada sin troceado agresivo.
- Atención al cliente multi-turno en memoria unificada local: un despliegue sobre Ryzen AI Max+ 395 con 128 GB puede mantener conversaciones largas con historial extenso usando el paquete `weights_speedy.faf` de 24,24 GiB.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer y razonar sobre capturas de terminal, diagramas o capturas de pantalla junto al texto asociado.
- Generación asistida de código en pipelines CI/CD: con tool calling y contexto largo, el modelo puede revisar diffs completos y emitir parches estructurados.
- Investigación sobre cuantización: el repositorio documenta métricas de KLD, deriva de logits en tokens especiales y paquetes de referencia (`weights_near_native.faf` en Q8), lo que lo convierte en un caso de estudio reproducible para evaluar calidad post-cuantización.
- Despliegue en estaciones de trabajo sin GPU dedicada NVIDIA: el formato `.faf` y el motor homónimo están diseñados para memoria unificada AMD, cubriendo un nicho distinto al de las cuantizaciones GGUF habituales.

## Benchmarks y rendimiento

La model card del autor publica evaluaciones de calidad de cuantización frente al propio BF16 de referencia (`ukisai/Swift-Qwen4-35B-A3B`), no benchmarks de capacidades tipo MMLU o HumanEval. Los datos disponibles son:

| Suite | Arm | Mean KLD | p50 | p95 | max | Top-1 | ΔPPL | BF16 PPL |
|---|---|---|---|---|---|---|---|---|
| WT2-4K (4.095) | v2 | 0,02686 | 0,00908 | 0,11274 | 0,9317 | 93,28% | +0,0260 | 6,0634 |
| WT2-4K (4.095) | v3.1 | 0,02759 | 0,00940 | 0,10327 | 0,9628 | 93,68% | +0,0455 | 6,0634 |
| WT2-4K (4.095) | Q8 nn | 0,01496 | 0,00469 | 0,05830 | 2,2394 | 95,19% | +0,0279 | 6,0634 |
| OOD-v3-4K (4.095) | v2 | 0,13927 | 0,00629 | 0,64652 | 11,6832 | 92,04% | -0,1829 | 14,0802 |
| OOD-v3-4K (4.095) | v3.1 | 0,13564 | 0,00612 | 0,63076 | 13,3680 | 92,14% | -0,2244 | 14,0802 |
| OOD-v3-4K (4.095) | Q8 nn | 0,10554 | 0,00397 | 0,44941 | 11,0399 | 92,75% | -0,2697 | 14,0802 |
| S4K (297) | v2 | 0,02639 | 0,01475 | 0,08000 | 0,6286 | 91,25% | +0,0369 | 6,9594 |
| S4K (297) | v3.1 | 0,03527 | 0,01189 | 0,08813 | 2,7979 | 92,59% | -0,1145 | 6,9594 |
| S4K (297) | Q8 nn | 0,01895 | 0,00752 | 0,06260 | 0,5034 | 93,94% | +0,0050 | 6,9594 |
| WT2-32K tail (4.095) | v2 | 0,02366 | 0,00983 | 0,07899 | 2,8111 | 93,58% | +0,0061 | 6,8909 |
| WT2-32K tail (4.095) | v3.1 | 0,02269 | 0,00966 | 0,07894 | 1,7478 | 94,11% | -0,0233 | 6,8909 |
| WT2-32K tail (4.095) | Q8 nn | 0,01320 | 0,00558 | 0,04495 | 0,9559 | 95,24% | +0,0048 | 6,8909 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, TerminalBench) del checkpoint cuantizado.

## Requisitos de hardware

- VRAM o memoria unificada estimada: `weights_speedy.faf` ocupa 24,24 GiB (26.032.275.456 bytes); `weights_near_native.faf` ocupa 36,05 GiB (38.709.411.840 bytes). El repo completo mide 86,4 GB.
- Objetivo principal: AMD Strix Halo (Ryzen AI Max+ 395, `gfx1151`, RDNA 3.5) con 128 GB de LPDDR5X-8533 en memoria unificada.
- No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en esta release; el motor `faf` y los tags apuntan exclusivamente a AMD.
- Opciones de despliegue: motor `faf` (GitHub `Cheblan/faf`), con scripts de cuantización, conversión y calibración en `tools/`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; los tags mencionan decodificación especulativa y MTP, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| Cheblan/Swift-Qwen4-35B-A3B-faf | ~35B totales, ~3B activos | 1M | `.faf` | Apache 2.0 | AMD Strix Halo (memoria unificada) |
| ukisai/Swift-Qwen4-35B-A3B | ~35B totales, ~3B activos | 1M | no disponible (modelo base BF16) | no disponible en la información | multi-GPU o memoria unificada amplia |
| Q8 de referencia incluido (`weights_near_native.faf`) | ~35B totales, ~3B activos | 1M | `.faf` Q8 | Apache 2.0 | AMD Strix Halo |

No se dispone de datos en la información proporcionada sobre alternativas directas de otros autores con el mismo modelo base o cuantizaciones GGUF equivalentes.

## Limitaciones y advertencias

- La cuantización introduce degradación medible frente a BF16: en `WT2-4K`, Top-1 baja a 93,68% (vs. 95,19% del arm Q8) y se observa una deriva media de KLD de 0,02759 frente a 0,01496 del Q8.
- En el suite OOD los valores de KLD son sustancialmente mayores (media 0,13564, p95 0,63076, máximo 13,3680), indicando peor fidelidad fuera de la distribución de calibración.
- La mezcla de calibración está sesgada hacia inglés y código (80,5%); la cobertura de ruso (7,8%) y chino (3,1%) es limitada, por lo que la calidad en otros idiomas no está garantizada.
- Dependencia de un motor específico: el formato `.faf` (faf v6) no es interoperable con stacks convencionales hasta que exista conversión; no se declara soporte con vLLM, llama.cpp, Ollama ni TGI.
- El checkpoint está optimizado para AMD Strix Halo `gfx1151`; su rendimiento en otras plataformas no está verificado.
- Riesgo de alucinación: no hay datos publicados sobre tasas de alucinación en el modelo base ni en la versión cuantizada.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar las licencias de los datos de calibración (Apache-2.0, CC-BY-4.0, ODC-By-1.0, MIT) si se redistribuye el paquete.
- El modelo está en fase inicial de publicación (creado el 2026-12-26, 59 descargas, 0 likes), sin validación externa conocida.

## Enlaces

- [Hugging Face: Cheblan/Swift-Qwen4-35B-A3B-faf](https://huggingface.co/Cheblan/Swift-Qwen4-35B-A3B-faf)
- [Modelo base: ukisai/Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
- [Motor faf en GitHub](https://github.com/Cheblan/faf)
- [Colección de cuantizaciones faf](https://huggingface.co/collections/Cheblan/faf-quantizations)
- [Scripts de cuantización](https://github.com/Cheblan/faf/blob/main/tools/quantize_qwen4moe_pareto_gptq.py)
- [Conversor Qwen4MoE](https://github.com/Cheblan/faf/blob/main/tools/convert_qwen4moe.cpp)
- [Render de calibración](https://github.com/Cheblan/faf/blob/main/tools/calib/render_calib.py)
- [Buffer de streaming](https://github.com/Cheblan/faf/blob/main/tools/calib/stream_buf.py)
