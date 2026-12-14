# BobClawblaw/Qwen3.8-Flash-Next-EXL3-4bpw

## Resumen

Qwen3.8-Flash-Next-EXL3-4bpw es una cuantización EXL3 de 4.0 bits por peso del checkpoint oficial Qwen/Qwen3.8-Flash-Next, publicada por el usuario BobClawblaw. No se trata de un modelo original, sino de una conversión orientada a ejecución nativa en hardware Apple Silicon de gama alta (concretamente un Apple M5 Ultra de 256 GB), empleando el motor TensorFold con soporte de Metal 4 NAX y decodificación especulativa DFlash2. El modelo base es un transformer híbrido de tipo MoE con 48 capas (36 de atención lineal GDN y 12 de atención dispersa QSA), 512 expertos enrutados con top-10, `hidden_size` de 2560 y una torre de visión nativa.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo MoE de gran tamaño con contexto de 1M tokens en una única máquina de escritorio con memoria unificada, algo impensable hace pocos años. La cuantización preserva en BF16 el backbone, la cabeza MTP y la torre de visión, mantiene la tabla PLE en FP8 mapeada a disco y comprime únicamente los expertos enrutados a 4.0 bpw, lo que reduce el peso en GPU a unos 73 GB más 51,2 GB de PLE.

El modelo está pensado para desarrolladores e investigadores que trabajan en entornos Apple Silicon y necesitan un asistente local con capacidades de razonamiento, código, visión y contexto extremadamente largo, sin depender de infraestructura cloud. La licencia es qwen-community-1.0, lo que impone restricciones específicas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 48 capas (36 GDN linear + 12 QSA sparse attention), 512 expertos enrutados, top-10, torre de visión nativa, cabeza MTP |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no disponible (MoE con top-10 sobre 512 expertos, cifra exacta no publicada) |
| Longitud de contexto | 1.048.576 tokens (configurado; nativo 262.144 ampliado sin YaRN) |
| Tipos de cuantizacion | EXL3 4.0 bpw (`mul1`, `halves=8`) en expertos enrutados; BF16 en backbone, MTP y visión; FP8 en tabla PLE |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (`license: other`) |
| Formato de pesos | safetensors (shards: `experts-L00..L47`, `backbone-bf16-01/02`, `mtp-bf16`, `vision-bf16`, `ple-fp8-01..08`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura híbrida que combina 36 capas de atención lineal GDN (Gated DeltaNet) con 12 capas de atención dispersa QSA, lo que permite manejar contextos muy largos con coste computacional reducido en la mayoría de capas. La componente MoE cuenta con 512 expertos enrutados y activación top-10, con `hidden_size=2560` y `moe_intermediate_size=640`. Incluye una torre de visión nativa y una tabla PLE (Positional Language Embedding) de 20 millones de entradas en FP8, además de una cabeza MTP (Multi-Token Prediction).

La cuantización EXL3 se realizó con el cuantizador TensorFold EXL3 v3 en modo "Full-Hessian", con calibración mixta 48x1024 y un conjunto extenso de flags (`--exact`, `--per-group-g`, `--intra-tile-weights`, `--block-actorder`, `--swiglu-balance`, `--adaptive-eb`, `--lam-gu-eye 0.02`, `--dn-suh-alpha 0.10`). Se preservan verbatim en BF16 el backbone, la cabeza MTP y la torre de visión; la tabla PLE se mantiene en FP8 y se mapea a disco, calentándose en la caché de páginas de macOS al arrancar. La geometría RoPE nativa (`rope_theta=10.000.000`, `partial_rotary_factor=0.25`) generaliza a 1M sin necesidad de YaRN, verificado con NIAH multi-profundidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base, ya que la model card de esta cuantización no los detalla.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking activable y desactivable (`--no-thinking`).
- Razonamiento matemático: 49/50 en GSM8K-50 en modo thinking off.
- Conocimiento general: 49/57 en MMLU (57 asignaturas) en modo thinking off.
- Capacidades de visión nativa: torre de visión preservada en BF16, verificación 6/6 en pruebas integradas, soporte de hasta 4 imágenes y 4096 tokens de imagen por petición.
- Soporte de tool calling / function calling: 5/5 en pruebas de herramientas.
- Soporte de agentes multi-turno: 4/4 en pruebas agénticas Hermes.
- Salida estructurada: 18/18 en pruebas de structured output.
- Contexto extremadamente largo: 1M tokens con NIAH 12/12 a 358k, 418k, 611k y 997k tokens.
- Decodificación especulativa con DFlash2: paridad greedy exacta 4/4, 3,25 tokens por ronda.
- Multilingüe: no disponible (no se detallan idiomas soportados).

## Casos de uso

- Asistente local de código en Apple Silicon: el modelo puede ejecutarse en un M5 Ultra de 256 GB con contexto de 1M tokens, lo que permite cargar repositorios completos y mantener conversaciones multi-turno sobre ellos sin perder referencias. La velocidad de decodificación con DFlash2 (hasta 174,9 tok/s en modo estructurado) lo hace viable para uso interactivo.
- Análisis de documentos extensos: con 1M tokens de contexto y NIAH verificado al 100% hasta 997k, es adecuado para resumir, extraer y razonar sobre libros, expedientes o corpus legales completos en una sola pasada.
- Atención al cliente automatizada multi-turno: el TTFT de 0,099-0,155 s en caché caliente de 48k y la decodificación de 112-206,7 tok/s permiten conversaciones fluidas con historial largo, adecuadas para agentes de soporte con memoria de conversación.
- Automatización agéntica con herramientas: el soporte de tool calling (5/5) y de flujos Hermes (4/4) permite integrar el modelo en pipelines que consultan APIs, bases de datos o sistemas internos, con salida estructurada fiable (18/18).
- Procesamiento de documentos con imágenes: la torre de visión nativa permite extraer información de capturas, formularios o diagramas, útil en digitalización de archivos y verificación documental.
- Investigación en contextos largos: la combinación de GDN linear y QSA sparse con RoPE nativo a 1M sin YaRN lo convierte en una plataforma para estudiar degradación de atención, recuperación de agujas y razonamiento sobre corpus masivos.
- Generación de código en pipelines de CI/CD: la paridad greedy exacta con decodificación especulativa y la velocidad en modo estructurado permiten integrarlo en tareas de generación de tests, revisión de parches o documentación automática.

## Benchmarks y rendimiento

Resultados verificados por el autor en 1x 256 GB Apple M5 Ultra, `--context 1048576`, DFlash2 ON:

| Prueba | Resultado |
|---|---|
| Logic Gate 10 preguntas (thinking off / on) | 10/10 (100,0%) a 154,4 tok/s / 10/10 (100,0%) a 127,3 tok/s, 0 fugas |
| GSM8K-50 (thinking off) | 49/50 (98,0%) a 166,1 tok/s, 0 cortes |
| MMLU (57 asignaturas, thinking off) | 49/57 (86,0%) a 121,3 tok/s |
| Decodificación especulativa DFlash2 vs plain | 144,1 vs 81,0 tok/s (1,78x), hasta 174,9 tok/s estructurado (2,16x), paridad greedy exacta 4/4 |
| Visión integrada (6 casos) | 6/6 (100,0%) a 98,2 tok/s |
| Structured / tools / sampling / turns | 18/18 structured (12/12 drafted == plain), 5/5 tools, 9/9 seeded sampling, 4/4 Hermes agéntico (90,2% warm cache) |
| Prefill en frío (4K / 8K / 16K / 32K) | 3.383,3 / 3.246,1 / 3.150,8 / 3.064,9 tok/s |
| RULER c=1 a 1M (fresh / after) | Code 183,0 / 184,7; List 169,1 / 173,2; Structured 145,6 / 142,9; Prose 120,2 / 111,0 tok/s (TTFT 0,06-0,17 s) |
| NIAH 3 agujas multi-profundidad (358k / 418k / 611k / 997k) | 12/12 (100%), 127,5 tok/s de decodificación a 418k |
| Multi-turno 48k en caché (thinking=true, effort=low) | TTFT 0,099-0,155 s, decodificación 112-206,7 tok/s |

No se han publicado resultados de benchmarks del modelo base sin cuantizar en la información disponible, por lo que no es posible comparar directamente la pérdida de calidad introducida por la cuantización EXL3.

## Requisitos de hardware

- VRAM estimada: aproximadamente 73 GB de pesos en GPU (expertos EXL3 + backbone BF16 + visión + MTP) más 51,2 GB de tabla PLE mapeada a disco. El repo completo ocupa unos 128,2 GB en disco (~119 GiB según el autor).
- GPU recomendadas: Apple M5 Ultra de 256 GB de memoria unificada es el objetivo declarado y verificado. No se documenta soporte para NVIDIA, AMD ni otras GPU en esta cuantización, ya que el motor TensorFold con Metal 4 NAX es específico de Apple Silicon.
- Cabe en consumer GPU: no en el sentido convencional (RTX 4090 de 24 GB, etc.). Requiere una máquina Apple Silicon con 256 GB de memoria unificada; no se indica compatibilidad con configuraciones menores.
- Opciones de despliegue: TensorFold native serve (Metal 4), con flags `TF_METAL4=1`, `TF_QWEN4_Q8_BACKBONE=1`, `TF_PLE_READAHEAD=0`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,06-0,17 s en RULER a 1M; prefill en frío de 3.064,9-3.383,3 tok/s entre 4K y 32K; decodificación de 81,0 tok/s en modo plain y 144,1 tok/s con DFlash2 (hasta 174,9 tok/s estructurado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-EXL3-4bpw | no disponible (MoE top-10 sobre 512 expertos) | 1.048.576 | GSM8K-50 98,0%, MMLU 86,0%, NIAH 100% a 997k | qwen-community-1.0 | Hugging Face (BobClawblaw) |
| Qwen/Qwen3.8-Flash-Next (base BF16) | no disponible | 262.144 nativo | no disponible en esta ficha | qwen-community-1.0 | Hugging Face (Qwen) |
| incoai/Qwen3.8-Flash-Next-DFlash2 (drafter) | no disponible | no disponible | no disponible | no disponible | Hugging Face (incoai) |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada, por lo que la comparativa se limita a los artefactos del mismo ecosistema.

## Limitaciones y advertencias

- Cuantización agresiva a 4.0 bpw en los expertos enrutados: aunque se preservan backbone, MTP y visión en BF16, la pérdida de calidad frente al modelo base no está cuantificada en la información disponible.
- Dependencia total de Apple Silicon y del motor TensorFold: no hay soporte documentado para CUDA, ROCm ni para motores estándar como vLLM, llama.cpp u Ollama.
- Requisito de memoria muy elevado: 256 GB de memoria unificada para el contexto de 1M; no se documenta comportamiento en configuraciones menores.
- La tabla PLE en FP8 mapeada a disco (51,2 GB) requiere calentamiento en caché de páginas para evitar latencias de arranque; el autor recomienda precalentarla.
- Licencia qwen-community-1.0: impone restricciones específicas para uso comercial; es responsabilidad del usuario revisar los términos antes de desplegar en producción.
- Riesgo de alucinación inherente a modelos generativos; no se documentan evaluaciones específicas de factualidad ni de sesgos.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe fuera de los idiomas evaluados implícitamente en los benchmarks.
- El contexto de 1M se ha verificado con NIAH y RULER, pero no con tareas de razonamiento complejo a esa longitud; la degradación en tareas abiertas a 1M no está medida.
- Estado del repo: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-14; se trata de una publicación muy reciente y sin validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen3.8-Flash-Next-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter recomendado: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Dossier de telemetría y cualificación: https://recipes.c21r.com/target/qwen38-flashnext-exl3-4bpw-v3-m5/20261214-132018-quick/
- Logic Gate 10 preguntas: https://recipes.c21r.com/logic/qwen38-flashnext-exl3-4bpw-v3-m5/
- Repositorio de recetas y evidencias: https://github.com/BobClawblaw/qwen38-flashnext-exl3-4bpw-m5-ultra
- Motor TensorFold: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen38-exl3-metal4-decode
- PR de TensorFold #8049: https://github.com/ashhart/TensorFold/pull/8049
