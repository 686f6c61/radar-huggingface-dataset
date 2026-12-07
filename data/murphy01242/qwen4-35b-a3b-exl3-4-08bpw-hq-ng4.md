# murphy01242/Qwen4-35B-A3B-EXL3-4.08bpw-hq-ng4

## Resumen

Qwen4-35B-A3B-EXL3-4.08bpw-hq-ng4 es una cuantización EXL3 de 4,08 bits por peso del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario murphy01242. Se trata de una conversión directa desde el checkpoint original en BF16 (113,7 GB) mediante ExLlamaV3, evitando la doble cuantización FP8→EXL3 y reduciendo así el error acumulado. El resultado es un artefacto de 29,2 GiB que cabe en una GPU de 32 GB con contexto completo de 1.048.576 tokens.

El modelo base es un transformer MoE bilingüe (chino/inglés) con visión nativa, atención lineal GatedDeltaNet combinada con atención completa QSA, y una cabeza MTP (multi-token prediction) para decodificación especulativa. Incorpora además una tabla N-gram/PLE de 20B parámetros cuantizada a 4 bits que se transmite desde NVMe sin ocupar VRAM.

La relevancia de esta ficha radica en que demuestra que un MoE de 35B con visión y contexto de 1M puede desplegarse en hardware de consumo (RTX 5090 de 32 GB) o en plataformas unificadas como DGX Spark GB10, manteniendo velocidades de decodificación estables (~45 tok/s) incluso a longitud máxima de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida QSA (full attention) + GatedDeltaNet (linear attention), torre de visión nativa de 27 capas y cabeza MTP |
| Parametros totales | 35B (modelo base); 10.265.124.480 parámetros en safetensors del trunk cuantizado |
| Parametros activos | 3B (MoE, según nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) nativo |
| Tipos de cuantizacion | EXL3 4,08 bpw promedio: expertos enrutados a 4,0 bpw; QSA, GDN, expertos compartidos, lm_head y torre de visión a 6,0 bpw; cabeza MTP a 4,0 bpw; tabla N-gram a 4 bits (trellis K=4, dim=128) |
| Idiomas soportados | Bilingüe chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parámetros totales y 3B activos por token. Combina capas de atención completa QSA con capas de atención lineal GatedDeltaNet (GDN), lo que permite escalar el contexto hasta 1M tokens sin degradación del throughput de decodificación. Incluye una torre de visión nativa de 27 capas y una cabeza MTP para decodificación especulativa. La cuantización EXL3 se realizó desde el checkpoint BF16 original con `-b 4.0 -hq 1`, promoviendo a 6,0 bpw todas las capas sensibles a la precisión (QSA, GDN, expertos compartidos, lm_head, visión) y manteniendo los expertos enrutados a 4,0 bpw. El SQNR medido oscila entre 41,7 y 58,1 dB en las 40 capas.

La calibración se realizó con un dataset bilingüe equilibrado al 50% (inglés/código/técnico) y 50% chino universal (ChatML y razonamiento con etiquetas think), aplicando `--moe_affinity_eps 0.01` para que los expertos enrutados de ambos idiomas reciban cobertura Hessiana dedicada. La tabla N-gram/PLE de 20B parámetros se cuantizó a 4 bits con trellis tail-biting y se almacena en disco (`trellis_disk`), transmitiéndose desde NVMe con 0 GB de VRAM. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF/DPO.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think nativas).
- Generación de código en Python, Rust y otros lenguajes.
- Razonamiento matemático.
- Tool calling / function calling (tareas EN_Tool y CN_Tool verificadas).
- Comprensión de imágenes: OCR de gráficos de barras múltiples, verificación de colores y valores máximos (torre de visión a 6 bpw, PASS 100%).
- Contexto largo nativo de hasta 1M tokens con recuperación tipo NIAH verificada en 6/6 longitudes (16K, 64K, 128K, 256K, 512K, 1M).
- Decodificación especulativa mediante cabeza MTP nativa (factor de aceptación de longitud media 2,29).
- Capacidades bilingües equilibradas (perplejidad EN 7,16; CN 12,71).

## Casos de uso

- **Atención al cliente bilingüe automatizada**: el modelo gestiona conversaciones multi-turno en chino e inglés con contexto de hasta 1M tokens, lo que permite mantener historiales completos de cliente sin truncamiento y con velocidad de decodificación estable (~45 tok/s a 1M).
- **Análisis de documentos extensos con OCR**: la torre de visión a 6 bpw permite procesar gráficos, tablas e imágenes dentro de documentos largos, combinando comprensión visual y contexto masivo para auditoría de informes financieros o técnicos.
- **Generación de código en producción**: soporta tool calling y puede integrarse en pipelines de CI/CD para generación y revisión de código en Python y Rust, con velocidades de 62,2 y 59,5 tok/s respectivamente usando MTP.
- **Agentes autónomos multi-paso**: la combinación de tool calling, razonamiento con etiquetas think y contexto de 1M permite construir agentes que mantienen estado a largo plazo y ejecutan cadenas de herramientas sin perder el hilo.
- **Asistente de investigación bilingüe**: investigadores que trabajan con fuentes en chino e inglés pueden usar el modelo para resumir, traducir y razonar sobre corpus extensos, aprovechando la calibración bilingüe de los expertos enrutados.
- **Despliegue en hardware de consumo**: con 17,9-21,5 GiB de VRAM en una RTX 3090/4090 (contexto 16K-256K) o ~29,5 GiB en una RTX 5090 (1M completo), es viable ejecutar un MoE de 35B con visión en estaciones de trabajo individuales.
- **Verificación de gráficos y datos visuales**: el modo de verificación de gráficos de barras múltiples con OCR, color y valor máximo permite automatizar la extracción y validación de datos en informes visuales.
- **Procesamiento de código y matemáticas en modo batch**: el throughput de 68,0 tok/s en matemáticas y 78,0 tok/s en tool calling con MTP lo hace adecuado para tareas de generación masiva en servidor.

## Benchmarks y rendimiento

| Metrica | Dataset / Test | Resultado |
|---|---|---|
| Perplejidad inglesa | WikiText-2 (64 x 2048 = 131.072 tokens) | 7,1609 |
| Perplejidad china | Universal CN held-out (48 x 2048 = 98.304 tokens) | 12,7146 |
| Torre de visión 6 bpw | OCR de gráfico multi-barra + color + valor máximo | PASS 100% (VRAM pico 18,27 GiB, +0,36 GiB) |
| NIAH 16K→1M | Passkey al 35% de profundidad en 6 longitudes | 6/6 PASS (100%) |
| Tiempo de carga en frío | Carga completa desde NVMe (trellis_disk) | ~5,0 s |

Throughput bilingüe en 12 tareas (NVIDIA GB10, 16K K8V4, T=0.0):

| Modo | VRAM | Decode medio (tok/s) | EN/Code/Math (tok/s) | CN universal (tok/s) | AL agrupado | TTFT medio |
|---|---:|---:|---:|---:|---:|---:|
| Baseline sin decodificación especulativa | 17,91 GiB | 55,70 | 55,27 | 56,12 | 1,00 | 104,3 ms |
| MTP nativo Qwen4 (4 bpw, incluido) | 18,48 GiB | 62,41 | 64,52 | 60,30 | 2,29 | 126,9 ms |

Escalado de contexto largo (K8V4):

| Contexto | VRAM total | Prefill | Decode baseline | NIAH |
|---|---:|---:|---:|---|
| 16K | 29,49 GiB | 2339 tok/s (7,0 s) | 36,86 tok/s | PASS |
| 64K | 29,49 GiB | 2802 tok/s (23,4 s) | 38,70 tok/s | PASS |
| 128K | 29,49 GiB | 2719 tok/s (48,2 s) | 42,54 tok/s | PASS |
| 256K | 29,49 GiB | 2628 tok/s (99,7 s) | 43,06 tok/s | PASS |
| 512K | 29,49 GiB | 2459 tok/s (213,2 s) | 41,34 tok/s | PASS |
| 1M | 29,49 GiB | 2223 tok/s (449,9 s) | 45,46 tok/s | PASS |

## Requisitos de hardware

- **VRAM estimada**: 17,9-21,5 GiB para contexto 16K-256K en GPU de 24 GB; ~29,1-29,5 GiB para contexto completo de 1M en GPU de 32 GB o memoria unificada.
- **GPU recomendadas**: RTX 3090/4090 (24 GB) para hasta 256K; RTX 5090 (32 GB) para 1M completo; DGX Spark GB10 (128 GB unificada) o Mac para 1M sin swap; RTX 5080 Laptop (16 GB) + 32 GB RAM para 16K-64K con `gpu_split`.
- **Cabe en GPU de consumo**: sí, en RTX 3090/4090/5090 y en plataformas unificadas. La tabla N-gram se transmite desde NVMe sin ocupar VRAM.
- **Opciones de despliegue**: ExLlamaV3 (librería nativa, `exllamav3`), con soporte de `gpu_split` para reparto entre GPU y RAM. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: TTFT medio de 104,3 ms (baseline) y 126,9 ms (MTP) a 16K; decode de 55,7 tok/s baseline y 62,4 tok/s con MTP; prefill de 2223-2802 tok/s según longitud de contexto; carga en frío ~5,0 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4.08bpw-hq-ng4 (este) | 35B totales / 3B activos | 1M | Sí (27 capas) | Apache 2.0 | safetensors EXL3 | Cuantización 4,08 bpw con MTP y tabla N-gram en disco |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Sí | Apache 2.0 | BF16 (113,7 GB) | Checkpoint original sin cuantizar; requiere ~114 GB |
| Otras cuantizaciones EXL3 del mismo base | 35B totales / 3B activos | 1M | Sí | Apache 2.0 | safetensors EXL3 | No disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- **Idiomas**: el modelo está calibrado y orientado a chino e inglés; el rendimiento en castellano u otros idiomas no está verificado y probablemente sea inferior.
- **Sesgos**: no se documentan sesgos específicos en la información disponible; al ser un modelo bilingüe EN/ZH, puede reflejar sesgos culturales de esos corpus.
- **Alucinación**: no se han publicado métricas de tasa de alucinación; como todo modelo generativo, requiere verificación en producción, especialmente en tool calling y matemáticas.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir sus propios términos; verificar la licencia del base antes de desplegar comercialmente.
- **Hardware**: la tabla N-gram requiere almacenamiento NVMe con latencia adecuada; en discos lentos el rendimiento puede degradarse. El modo `trellis_disk` asume acceso a SSD.
- **Cuantización**: aunque el SQNR es alto (41,7-58,1 dB), la cuantización a 4,08 bpw introduce pérdida respecto al BF16; las tareas de precisión extrema (cálculo numérico fino) pueden verse afectadas.
- **Dependencia de ExLlamaV3**: el formato EXL3 solo es compatible con la librería `exllamav3`; no es portable a vLLM, llama.cpp u otros runners sin reconversión.
- **Contexto de 1M**: el prefill a 1M tarda ~450 s; para aplicaciones interactivas conviene limitar el contexto o usar prefill por chunks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/murphy01242/Qwen4-35B-A3B-EXL3-4.08bpw-hq-ng4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
