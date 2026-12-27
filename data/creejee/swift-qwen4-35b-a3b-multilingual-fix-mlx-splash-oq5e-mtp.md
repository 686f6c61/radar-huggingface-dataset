# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp es una fusión (merge) cuantizada en formato MLX de un modelo MoE de la familia Qwen4, publicada por el usuario CreeJee. El modelo parte de `mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp` como esqueleto de precisión mixta y transplanta pesos BF16 sin cuantizar desde `ukisai/Swift-Qwen4-35B-A3B`, aplicando además dos LoRA de corrección multilingüe (trunk y `lm_head`) en una sola pasada. El resultado es un checkpoint de unos 39,1 GiB en disco y unos 24,7 GiB residentes cuando se activa el offload SSD de la tabla N-gram.

La relevancia de esta ficha radica en que no es un modelo entrenado desde cero, sino un artefacto de ingeniería de cuantización y fusión orientado a ejecución local en Apple Silicon. Incorpora decodificación especulativa mediante MTP (Multi-Token Prediction) nativo, atención híbrida con DeltaNet y Gated DeltaNet, y un pipeline image-text-to-text, todo bajo licencia Apache 2.0.

El modelo está pensado para despliegues en Macs con 36-48 GB de memoria unificada, con especial énfasis en el idioma coreano y en cargas multilingües donde las versiones cuantizadas estándar presentan fugas de idioma. No se dispone de información sobre el número exacto de parámetros activos ni sobre el dataset de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida tipo Qwen4 (`qwen4_moe`), con atención DeltaNet/Gated DeltaNet, Hyper-Connections, Shared Expert, Sparse Indexer y MTP nativo |
| Parametros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B (aproximadamente 3B activos, según el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit (`group_size=64`, affine) en expertos MoE enrutados y PLE; 8-bit (`group_size=64`) en trunk, `lm_head`, QSA/GDN; 8-bit (`group_size=128`) en `shared_expert`; BF16 en visión; 8-bit en MTP (1207) |
| Idiomas soportados | no disponibles (tags indican coreano y "multilingual-fix") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, ~39,1 GiB en disco |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de la familia Qwen4 con mecanismos híbridos: capas de atención lineal basadas en DeltaNet y Gated DeltaNet (`linear_attn.{in_proj_qkv,in_proj_z,out_proj,in_proj_a,in_proj_b}`), atención estándar (`self_attn.{q,k,v,o}_proj`), Hyper-Connections, un Shared Expert y un Sparse Indexer. Incluye además un módulo MTP (Multi-Token Prediction) nativo de 1207 tensores en 8-bit, que habilita decodificación especulativa. El pipeline declarado es `image-text-to-text`, por lo que existe una torre de visión en BF16.

No se dispone de información sobre el dataset de entrenamiento original (número de tokens, composición, si hubo RLHF o DPO). Lo que sí está documentado es el proceso de construcción del checkpoint: se parte de `mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp` como esqueleto mixto (5-bit en expertos MoE y PLE, 8-bit en el resto), se transplantan 191 tensores en BF16 puro desde `ukisai/Swift-Qwen4-35B-A3B` (190 proyecciones de trunk más `lm_head`), y se fusionan dos LoRA en `float32`: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (`r=16, alpha=16`, `trunk_scale=1.0`) sobre el trunk y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (v3.2, `r=37, alpha=37`, `head_scale=0.80`) sobre `lm_head`. Todo el proceso evita la doble cuantización.

La fidelidad del merge está medida en `merged-hybrid.json`: para los 190 módulos de trunk, el ratio de proyección direccional tiene media 0,993436 y mínimo 0,951279; la similitud coseno de la subespacio activo de 16 dimensiones tiene media 0,982399 y mínimo 0,917876; y la similitud coseno del peso completo (FP32 vs 8-bit) tiene media 0,999946 y mínimo 0,999883. Para `lm_head`, con 223.789 filas de vocabulario activas, la similitud coseno media por fila del delta es 0,998790.

## Capacidades

- Generación de texto conversacional multi-turno con modo thinking (etiquetas think) y modo no-thinking.
- Razonamiento matemático y demostraciones (verificado con una prueba de demostración matemática en coreano que generó 1.647 caracteres de razonamiento).
- Tool calling y function calling, con soporte multi-herramienta (verificado con llamadas `search_code` y `read_file` en una misma respuesta).
- Razonamiento agéntico multi-paso con finalización por `tool_calls`.
- Capacidad image-text-to-text (torre de visión en BF16).
- Capacidades multilingües con corrección específica de fugas de idioma, orientada especialmente al coreano.
- Decodificación especulativa mediante MTP nativo.
- Generación de contenido largo (verificado con 4.126 tokens generados en una entrada de blog sobre Gated DeltaNet).

## Casos de uso

- Asistente de código local en Mac: el modelo soporta tool calling multi-herramienta (`search_code`, `read_file`) y puede integrarse en un IDE o CLI agéntico que ejecute búsquedas y lecturas de ficheros en cadena, aprovechando el modo thinking para planificar la edición.
- Atención al cliente multilingüe en coreano y otros idiomas: la corrección LoRA sobre trunk y `lm_head` reduce las fugas de idioma, lo que lo hace adecuado para conversaciones multi-turno donde la coherencia lingüística es crítica.
- Razonamiento matemático asistido: el modo thinking con 1.647 caracteres de cadena de razonamiento y finalización limpia (`stop`, sin caracteres de reemplazo) lo hace viable para tutoría o verificación de demostraciones.
- Generación de documentación técnica larga: con 4.126 tokens generados de forma estable en una sola pasada, sirve para redactar entradas de blog o documentación a partir de un esquema.
- Procesamiento de imágenes con texto asociado: el pipeline image-text-to-text permite describir capturas, extraer texto de diagramas o responder preguntas sobre imágenes en local.
- Prototipado de agentes en Apple Silicon: al caber en 36-48 GB de memoria unificada con offload SSD, es adecuado para desarrollar y depurar agentes antes de llevarlos a infraestructura GPU.
- Evaluación de técnicas de cuantización: el repositorio incluye scripts de reproducibilidad (`scripts/build_swift_oq4e_hybrid.py`) y métricas de fidelidad del merge, útil para investigadores que estudien el impacto de la cuantización mixta en modelos MoE.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de rendimiento en Apple M5 Max 64GB con oMLX 0.8.6rc1, Splash 1.7.6 y DFlash2, con `qwen4_ple_ssd_offload=true` y sampling anti-bucle (`temperature=0.75, top_p=0.90, top_k=20, repetition_penalty=1.05, presence_penalty=0.7`):

| Caso de prueba | Finalización | Tokens | Throughput | Han / U+FFFD |
|---|---|---|---|---|
| Demostración matemática en coreano (`seed=42, max_tokens=4096`) | `stop` | 1.691 (think=1.647 caracteres) | 246,79 tok/s | 0 / 0 |
| Multi-tool call (búsqueda de código + lectura) (`seed=45`) | `tool_calls` | 197 (`search_code`, `read_file`) | 120,01 tok/s | 0 / 0 |
| Blog en coreano sobre Gated DeltaNet (`seed=101, max_tokens=8192`) | `stop` | 4.126 (content=4.958 caracteres) | 121,04 tok/s | 0 / 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~39,1 GiB de checkpoint completo en disco; ~24,7 GiB residentes con SSD N-gram Offload activado (la tabla N-gram de ~16,7 GiB se transmite desde SSD).
- GPU recomendadas: Apple Silicon con 36-48 GB de memoria unificada (el autor cita el rango 36-48 GB como "sweet spot" y verifica en M5 Max 64GB). No hay datos para GPUs NVIDIA.
- Cabe en consumer GPU: no hay información sobre GPUs de consumo NVIDIA; el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: oMLX (versión verificada 0.8.6rc1) con Splash 1.7.6 y DFlash2; requiere `trust_remote_code: true` y, en Macs de 64 GB, `qwen4_ple_ssd_offload: true`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 246,79 tok/s en demostración matemática, 120,01 tok/s en tool calling y 121,04 tok/s en generación larga, según las mediciones del autor en M5 Max 64GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (`oQ5e-mtp`) | 35B totales / ~3B activos (sin verificar) | no disponible | 120-247 tok/s en M5 Max 64GB (3 casos) | Apache 2.0 | Hugging Face (MLX) |
| `CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp` | 35B totales / ~3B activos (sin verificar) | no disponible | no disponible | Apache 2.0 | Hugging Face (MLX) |
| `mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp` | 35B totales / ~3B activos (sin verificar) | no disponible | no disponible | Apache 2.0 (según base) | Hugging Face (MLX) |
| `ukisai/Swift-Qwen4-35B-A3B` | 35B totales / ~3B activos (sin verificar) | no disponible | no disponible | no disponible | Hugging Face (BF16) |

La variante oQ8e del mismo autor ocupa ~57,8 GiB en disco y ~36,3 GiB residentes, frente a ~39,1 GiB y ~24,7 GiB de esta versión oQ5e, a cambio de mayor precisión en los expertos MoE (8-bit frente a 5-bit).

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, A3B activos) procede del nombre del modelo y no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- No hay información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento original.
- Riesgo de alucinación no cuantificado: no se han publicado benchmarks estándar de precisión (MMLU, HumanEval, GSM8K).
- La longitud de contexto no está documentada; no se debe asumir un valor concreto.
- El modelo está optimizado para coreano y multilingüismo; el rendimiento en castellano no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero las licencias de los modelos base y LoRA fusionados (`Baguvics`, `LPFchan`, `ukisai`, `mlx-community`) no están detalladas en la información disponible y conviene verificarlas antes de producción.
- Requiere `trust_remote_code: true` en oMLX, lo que implica ejecutar código del repositorio.
- El despliegue está orientado exclusivamente a MLX/Apple Silicon; no hay soporte documentado para CUDA ni para motores como vLLM o llama.cpp.
- El autor recomienda parámetros de sampling anti-bucle específicos (`repetition_penalty=1.05`, `presence_penalty=0.7` en modo thinking); usarlos fuera de rango puede degradar la calidad.
- La cuantización 5-bit de los expertos MoE introduce pérdida de fidelidad (coseno ~0,9989-0,9990 en los expertos, según el autor), lo que puede afectar a tareas de precisión numérica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Variante oQ8e del mismo autor: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Modelo base de esqueleto: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp
- Modelo base BF16: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA de corrección de trunk: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de corrección de `lm_head`: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Script de construcción híbrida: `./scripts/build_swift_oq4e_hybrid.py` (incluido en el repositorio)
- Métricas de fidelidad del merge: `./merged-hybrid.json` (incluido en el repositorio)
