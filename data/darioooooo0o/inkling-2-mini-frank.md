# darioooooo0o/Inkling-2-Mini-Frank

## Resumen

Inkling-2-Mini-Frank es una release pre-cuantizada del modelo `thinkingmachines/Inkling-2-Mini` publicada por el usuario `darioooooo0o` en Hugging Face. El modelo es un MoE de tipo transformer con bucles ("looped-core") de aproximadamente 25.000 millones de parámetros (25B), con una arquitectura de 24 capas en las que las capas 6 a 17 se repiten tres veces, 128 expertos enrutados con Top-8, 20 capas de atención SWA y 4 de atención completa, además de un sidecar de visión de 23 capas y un sidecar MTP de 3 capas (`mtp.safetensors`).

La particularidad de esta release es el formato de cuantización propio **Frank (`FRK1`)**, que transcodifica el modelo base desde una mezcla de `NVFP4` (ModelOpt, L0-L19) y `MXFP8` (L20-L23) a un formato nativo con dos niveles estrictamente descendentes en un único repositorio: `nl/` (near-lossless, ~5,1 bpw, 17,52 GB) y `compact/` (Mode-C 0x3600, ~3,8 bpw, 13,15 GB). Incluye una "vram-ladder" documentada que cubre desde 32 GB hasta 8 GB de VRAM, con estrategias de offload de visión y caché MoE.

Es relevante ahora porque propone una alternativa de despliegue para brackets de memoria muy ajustados (12 y 8 GB) sobre GPUs de consumo y aceleradores Intel Arc (`xe-serve`), manteniendo la arquitectura MoE + looped transformer del modelo base y una calidad declarada por el autor en su métrica KIndex/KaiBrix de 98,3 (nl) y 97,5 (compact), frente a referencias de 63,2 para cuantizaciones tipo GGUF Q1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (looped-core MoE): 24 capas con capas 6-17 repetidas x3, 128 expertos enrutados Top-8, 20 SWA + 4 atención completa, sidecar de visión 23L y sidecar MTP 3L |
| Parametros totales | ~25B (25B 3x Looped-Core MoE); en `nl/` el desglose declarado suma ~24,96B entre `MODE_N_NVFP4` (23,44B), `FP8_fp8_row` (1,66B), spine BF16/FP32 (0,82B) y `lm_head` (0,46B) |
| Parametros activos | no disponible (Top-8 sobre 128 expertos, pero el número exacto de parámetros activos no se indica) |
| Longitud de contexto | 64K por defecto (bf16); hasta 1024K con `manifold_4b4b` en `nl/`, y 628K/110K/32K según tier y GPU en `compact/` |
| Tipos de cuantizacion | Frank `FRK1`: `MODE_N_NVFP4` (E2M1, G=16), `MODE_C_SLAB` (Mode-C 0x3600, slabs trellis alineados 4 KiB), `FP8_fp8_row`, spine BF16 y FP32, `ZIPF_MCKP_VOCAB` (`lm_head` FP8+N VFP4); también se menciona Marlin (kernel `marlin_100pct`) |
| Idiomas soportados | no disponible (campo `language` no presente en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.frk1` + `mtp.safetensors` + `config.json` + `export_receipt.json` (formato nativo Frank, requiere el paquete `frank`) |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` es un MoE de tipo transformer con una combinación de capas repetidas (looped-core: 24 capas lógicas con las capas 6 a 17 aplicadas tres veces) y 128 expertos enrutados con selección Top-8. La atención alterna 20 capas SWA con 4 capas de atención completa, compactación práctia para contextos largos a costa de precisión. La visión se implementa en un sidecar de 23 capas y hay un sidecar MTP (`mtp.safetensors`) para decodificación especulativa (`inkling2_dspark` en `xe-serve`).

La cuantización de esta release transcodifica el formato mixto original (ModelOpt `NVFP4` en las capas L0-L19 y `MXFP8` en L20-L23) a formato Frank `FRK1` con dos scaffolds: `nl/` con `MODE_N_NVFP4` en 46 tensores (23,44B parámetros lógicos) y `compact/` con `MODE_C_SLAB` en 42 tensores (21,40B parámetros lógicos) más 4 tensores `MODE_N_NVFP4`. Se mencionan técnicas de calibración `ScaleSearch`, `QUASAR` y `Schur-Replay Mode-C`, además de spine "Law-5" (BF16 y FP32) para routers, biases, normas y embeddings, y un `lm_head` con cuantización Zipf-MCKP a dos niveles (FP8 Tier-0, NVFP4 Tier-1). El autor no detalla tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO; no hay datos disponibles sobre el entrenamiento original de Inkling-2-Mini en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento (pipeline `text-generation`), con etiquetas "think" mencionadas indirectamente mediante el soporte de think mode en el ecosistema transformers.
- Procesamiento multimodal imagen-texto: pipeline tag `image-text-to-text`, sidecar de visión de 23 capas, y en tiers de 12 y 8 GB se puede deshabilitar la visión con `--language-model-only`.
- Contexto extendido por encima de 64K con ManifoldKV: hasta 1.024K tokens en `nl/` con `manifold_4b4b`, y hasta 628K en `compact/` para 16 GB.
- Decodificación especulativa MTP (`mtp.safetensors`, `inkling2_dspark`) para acelerar la generación.
- Cuantización adaptada por nivel de VRAM: `nl/` (casi sin pérdida) y `compact/` (Mode-C), con protectores SVD, top-K layers protegidas y `svh` norm folding.
- Compatibilidad con `vllm serve` (versión 0.36+, plugin de cuantización Frank), `xe-serve` en Intel Arc y un loader propio `FrankModel` para `transformers`.
- Soporte de endpoints compatible (`endpoints_compatible` en los tags).

## Casos de uso

- **Despliegue en GPU de 16 GB con contexto largo**: `compact/` en `xe-serve` o vLLM permite 100 % de residente en GPU con 64K bf16 de contexto por defecto y hasta 628K con `manifold_4b4b`; útil para asistentes de documentos que necesitan ventanas largas en tarjetas de gama media.
- **Atención al cliente multi-turno con presupuesto de VRAM limitado**: en 8 GB con visión deshabilitada y caché MoE al 60 % (77 slots), se puede ejecutar un servicio de chat de texto con 32K de contexto en una RTX 3060 o GPU consumer similar, según los requisitos declarados de `compact/`.
- **Asistencia visual en 24-32 GB**: con `nl/` 100 % residente en GPU (17,52 GB en disco) se mantiene la visión activa para tareas de descripción de imágenes, OCR razonado y preguntas sobre documentos escaneados.
- **Generación de código y razonamiento en pipelines de CI/CD**: el modelo es `text-generation` y admite `vllm serve` con `--max-model-len 65536`, lo que permite servir un endpoint de código en un nodo con una A100/H100 o una Arc Pro B70 (67,2 tok/s declarados en `nl/`).
- **Prototipado con `transformers`**: el loader `FrankModel.from_pretrained(..., subfolder="nl", device="cuda")` permite integrarlo en scripts de investigación sin levantar un servidor, por ejemplo para evaluar prompts de razonamiento o experimentos de cuantización comparada.
- **Servicio con decodificación especulativa en Intel Arc**: `xe-serve --model ./Inkling-2-Mini-Frank/nl --max-seq 65536` aprovecha el sidecar MTP (`mtp.safetensors`) para reducir latencia en tarjetas Arc Pro B70/B580.
- **Experimentación con contextos ultra largos**: la configuración `manifold_4b4b` lleva el contexto a 1.024K en `nl/`, adecuada para resumen de repositorios completos o análisis de libros en un solo prompt.
- **Benchmarking y caracterización de cuantizaciones**: el `export_receipt.json` y las tablas de la model card permiten reproducir comparativas `nl/` vs `compact/` vs GGUF kaiPTQ Q1_0_XS en métricas KIndex/KaiBrix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible sobre tareas estándar (MMLU, HumanEval, GSM8K, etc.). El autor sí publica métricas propias (KIndex/KaiBrix) y de rendimiento de inferencia en Arc Pro B70:

| Modelo | Formato | Tam. sin embeddings (GB) | bpw | Rendimiento declarado | KIndex / KaiBrix |
|---|---|---|---|---|---|
| Frank `nl/` (near-lossless) | frank-nl | 16,86 | 5,11 | B70 `xe-serve`: 67,2 tok/s | 98,3 (est. [95,4–100,0]) |
| Frank `compact/` (compact) | frank-compact | 12,49 | 3,79 | B70 `xe-serve`: 54,8 tok/s | 97,5 (est. [94,5–100,0]) |
| kaitchup/Inkling-2-Mini-chimachima-kaiPTQ · Q1_0_XS | kaiptq_gguf | 4,79 | 1,45 | (referencia KIndex BF16) | 63,2 |

Nota importante: KIndex/KaiBrix es una métrica propiedad del autor de la cuantización; no hay comparativas independientes frente a modelos de referencia (por ejemplo, el propio `Inkling-2-Mini` sin cuantizar) ni benchmarks de familia MMLU/HumanEval/GSM8K en la información disponible. Los valores son estimaciones con intervalos de confianza declarados por el autor.

## Requisitos de hardware

- **VRAM para inferencia**: según la ladder del autor:
  - 32 GB+ → `nl/` 100 % en GPU, 17,52 GB en disco.
  - 24 GB → `nl/` 100 % en GPU, 17,52 GB en disco.
  - 16 GB → `compact/` 100 % en GPU, 13,15 GB en disco.
  - 12 GB → `compact/` con visión en CPU (`--language-model-only`) y `embed_tokens` en CPU, 13,15 GB en disco.
  - 8 GB → `compact/` con visión offload, `embed_tokens` en CPU y caché MoE al 60 % (77 slots), 13,15 GB en disco.
- **GPU recomendadas**: Intel Arc Pro B70 (24 GB) y B580 (32 GB+ según card), NVIDIA CUDA con vLLM 0.36+ (A100/H100 y similares no cuantificados explícitamente), RTX 3060 verificado en `compact/` mediante `FrankModel`.
- **¿Cabe en GPU consumer?**: sí, se declara compatibilidad con RTX 3060 en 12 GB y con bracket de 8 GB mediante offload mixto. No se especifican otras tarjetas consumer.
- **Opciones de despliegue**: `xe-serve` (Intel Arc), `vllm serve` con `--quantization frank --load-format frank --gpu-memory-utilization 0.9 --max-model-len 65536`, y el loader `transformers` `FrankModel`. Se mencionan kernels Marlin y nvfp4, y el plugin Frank de vLLM (paquete `frank[hf,triton,vllm]` instalado desde GitHub).
- **Latencia y throughput**: 67,2 tok/s en `nl/` y 54,8 tok/s en `compact/` sobre Arc Pro B70 con `xe-serve` (dataset y contexto no especificados). No se publican latencias de primer token ni throughput en NVIDIA.
- **Parámetros de muestreo recomendados por el autor**: `temperature 0.7`, `top_p 0.9`, `top_k 40`, `max_new_tokens 4096`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Frank `nl/` | ~25B MoE (25B 3x Looped-Core), ~17,5 GB en disco, 5,11 bpw | 64K bf16 / 1024K ManifoldKV | 67,2 tok/s en Arc Pro B70; KIndex 98,3 | Apache-2.0 | Hugging Face, vLLM, xe-serve |
| Inkling-2-Mini-Frank `compact/` | ~25B MoE, ~13,15 GB en disco, 3,79 bpw | 64K / 628K (16 GB) | 54,8 tok/s en Arc Pro B70; KIndex 97,5 | Apache-2.0 | Hugging Face, vLLM, xe-serve, FrankModel en RTX 3060 |
| thinkingmachines/Inkling-2-Mini (base) | ~25B MoE 3x looped | no disponible | no disponible (referencia KIndex BF16) | no disponible en la información | Hugging Face (modelo base) |
| kaitchup/Inkling-2-Mini-chimachima-kaiPTQ · Q1_0_XS | ~25B (cuantización Q1_0_XS) | no disponible | KIndex 63,2 | no disponible en la información | Hugging Face |

El principal punto de comparación es el propio modelo base y la cuantización comunitaria Q1_0_XS, que ocupa solo 4,79 GB pero con KIndex 63,2 frente a 97,5 de `compact/`, a cambio de un tamaño ~2,6x mayor. No se dispone de datos de modelos externos de la misma categoría (por ejemplo, otros MoE de 25B) en la información proporcionada.

## Limitaciones y advertencias

- **Métricas no verificadas de forma independiente**: KIndex/KaiBrix y las cifras de tok/s son declaraciones del autor de la cuantización; no hay benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparación con el modelo sin cuantizar más allá de la referencia KIndex BF16.
- **Formato propietario**: cargar el modelo requiere instalar el paquete `frank` desde el repositorio `riceharvest/frank` (GitHub, GitHub URL con `#egg=frank[hf,triton,vllm]`). No es un GGUF estándar ni funciona con llama.cpp/Ollama/TGI sin conversión adicional.
- **Riesgo de alucinación**: no hay evaluación publicada de fiabilidad ni de tasa de alucinación del modelo base ni de esta cuantización.
- **Idiomas**: no se indica la lista de idiomas soportados; no hay información sobre el rendimiento en castellano.
- **Contexto**: los contextos de 628K-1.024K dependen de la configuración `manifold_4b4b` y de tier/GPU; el contexto por defecto es 64K en bf16 (32K en los tiers de 12/8 GB).
- **Restricciones de licencia**: el tag es `apache-2.0`, pero al ser una cuantización de un modelo base de `thinkingmachines`, el uso comercial depende de que la licencia del modelo base sea compatible (no se detalla su licencia en la información disponible); conviene verificarla antes de producción.
- **Caveats de ejecución**: en 8 GB se requiere desactivar visión, mover `embed_tokens` a CPU y limitar la caché MoE al 60 %; hay que conservar `mtp.safetensors` junto a `model.frk1` para la decodificación especulativa; los kernels Marlin/nvfp4/Mode-C dependen de la arquitectura de la GPU (Arc o CUDA Blackwell, etc.).
- **Disponibilidad**: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue publicado el 2027-01-01; no hay evidencia comunitaria de funcionamiento ni soporte.

## Enlaces

- [Hugging Face: darioooooo0o/Inkling-2-Mini-Frank](https://huggingface.co/darioooooo0o/Inkling-2-Mini-Frank)
- [Modelo base: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Repositorio del runtime Frank: riceharvest/frank](https://github.com/riceharvest/frank)
- [Cuantización comunitaria de referencia: kaitchup/Inkling-2-Mini-chimachima-kaiPTQ](https://huggingface.co/kaitchup/Inkling-2-Mini-chimachima-kaiPTQ)
- [Imagen de referencia Pareto y hardware (assets/inkling2_mini_pareto.png)](https://huggingface.co/darioooooo0o/Inkling-2-Mini-Frank/blob/main/assets/inkling2_mini_pareto.png)
