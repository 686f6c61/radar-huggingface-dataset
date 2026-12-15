# hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw

## Resumen

Qwen4-35B-A3B-MLX-RCO-4.5bpw es una cuantización mixta de precisión (RCO, *mixed-precision affine*, group size 64) del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario hermitdave y empaquetada en el layout de runtime de oMLX (formato VLM). El modelo base es un transformer de tipo *mixture of experts* (MoE) con 35B parámetros totales y aproximadamente 3B activos por token (256 expertos enrutados, top-8), 40 capas más una capa de *multi-token prediction* (MTP), tamaño oculto 2048 y una torre de visión integrada, lo que lo convierte en un modelo de generación imagen-texto-a-texto.

La relevancia de este checkpoint es práctica: reduce el modelo a un promedio nominal de 4,5 bits por peso (promedio real de bits de peso 4,299, excluyendo escalas y sesgos) para que pueda ejecutarse en Apple Silicon con memoria unificada, con opciones de *offload* de las tablas PLE (n-gram embeddings) y de los expertos enrutados a SSD. El repositorio ocupa 119,6 GB e incluye pesos en safetensors, código de procesador personalizado (`processing_qwen4.py`, `qwen4_detector.py`) y configuración para cargarse como VLM en oMLX 0.8.5+ o como modelo de texto en mlx-lm (línea del PR #2140 de ml-explore/mlx-lm). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`qwen4_exp` VLM, `Qwen4MoeForConditionalGeneration`, `model_type: qwen4_moe`) con torre de visión y cabeza MTP de 1 capa |
| Parametros totales | 35B (40 capas + 1 capa MTP, hidden size 2048) |
| Parametros activos | ~3B (256 expertos enrutados, top-8 por token) |
| Longitud de contexto | No disponible de forma explícita; las estimaciones de RAM asumen hasta 32k tokens de KV cache |
| Tipos de cuantizacion | RCO mixed-precision affine, group size 64 (shards PLE con group size 32); promedio nominal 4,5 bpw (promedio real 4,299 bpw); proyecciones de atención a 8-bit/g64; `lm_head` a 8 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout oMLX runtime; compatible con mlx-lm) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo *mixture of experts* con 40 capas, tamaño oculto 2048, 256 expertos enrutados con activación top-8 y una cabeza de *multi-token prediction* (MTP) de una capa que actúa como borrador de tokens para decodificación especulativa (en oMLX, `mtp_enabled: true` con profundidad fija 1). Incluye además una torre de visión (`vision_tower.*`) y un procesador multimodal `Qwen4VLProcessor` para peticiones de imagen a través de la API compatible con OpenAI (`image_url`).

La cuantización se realizó en mlx-lm con el método RCO y después se convirtió al layout de runtime de oMLX: renombrado de módulos (`model.layers.*` a `language_model.model.layers.*`, `lm_head.*` a `language_model.lm_head.*`, `model.visual.*` a `vision_tower.*`), reorganización de los shards PLE (384 tensores), hiper-conexiones almacenadas en formato dividido (`down` [256] + `block_inject_weight` [4], 80 módulos), re-cuantización de proyecciones de atención a 8-bit/g64 con ponderación imatrix (205 tensores) y escalas/sesgos en BF16 nativo para habilitar la elegibilidad de `hc_fused`. La composición del checkpoint es 35,2 GB de tensores: 12,8 GB de tablas PLE n-gram, 18,6 GB de expertos enrutados y 3,8 GB del resto (atención, embeddings, hiper-conectores, visión y MTP). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Procesamiento multimodal imagen-texto-a-texto mediante `Qwen4VLProcessor` (entrada de imágenes por `image_url` en `/v1/chat/completions`).
- Decodificación especulativa con cabeza MTP (profundidad 1) en oMLX.
- Carga como modelo de texto en mlx-lm (línea PR #2140) con `trust_remote_code=True` para modelo y tokenizador.
- Offload de tablas PLE a SSD (`qwen4_ple_ssd_offload`) y de expertos enrutados (`moe_expert_offload_enabled`, fracción residente configurable).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo *thinking* o capacidades de audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local multimodal en Apple Silicon: el checkpoint está pensado para cargarse en oMLX 0.8.5+ como VLM con `model_type_override: vlm`, `trust_remote_code: true` y `mtp_enabled: true`, permitiendo consultas sobre imágenes desde un Mac con 32-48 GB de memoria unificada.
- Asistentes de análisis de documentos e imágenes: el soporte de `image_url` en la API compatible con OpenAI permite integrar el modelo en flujos que reciben capturas, diagramas o páginas escaneadas y devuelven texto descriptivo o extraído.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP de profundidad 1 reduce la latencia de generación en oMLX, útil en bucles de razonamiento multi-paso donde la latencia por token es crítica.
- Despliegue en equipos con memoria limitada mediante offload: con `qwen4_ple_ssd_offload` (22,4 GB residentes, ~32 GB de RAM mínima estimada) o con offload de expertos al 25% (8,5 GB residentes, ~16 GB de RAM mínima estimada), el modelo puede ejecutarse en Macs de gama media a costa de rendimiento ligado al almacenamiento.
- Evaluación de cuantizaciones para investigación: el repositorio incluye comparativas KL/top-1/PPL frente al profesor BF16 en varios niveles de bitwidth (3,5 / 4,5 / 5,5 / 6,5 bpw), lo que lo hace útil como referencia para estudiar el impacto de la cuantización mixta en modelos MoE.
- Integración en pipelines de texto con mlx-lm: la carga mediante `mlx_lm.load(..., trust_remote_code=True)` permite usar el modelo como generador de texto en scripts Python sobre Apple Silicon, sin necesidad de servidor.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de cuantizaciones (3,5 / 4,5 / 5,5 / 6,5 bpw) frente al profesor BF16 con métricas KL, top-1 y PPL sobre sondas de 4×511 tokens (n=2040) y, para el nivel 3,5, de 8×510 tokens (n=4080). La información disponible está truncada: solo se muestra la fila del nivel 3,5 con KL 0,2785 y top-1 de 7 (valor incompleto). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Modelo | KL / top-1 / PPL (nuevo) | KL / top-1 / PPL (antiguo) | Resultado |
|---|---|---|---|
| 3.5 bpw | 0,2785 / 7 (truncado) / no disponible | no disponible | Re-medición 2026-12-15 sobre 8×510 tokens |
| 4.5 bpw | no disponible (truncado) | no disponible | Parche dirigido 2026-12-14 |
| 5.5 bpw | no disponible | no disponible | Build actualizado |
| 6.5 bpw | no disponible | no disponible | Build actualizado |

## Requisitos de hardware

- VRAM/RAM estimada (memoria unificada en Apple Silicon, incluye ~6 GB de margen para KV cache de hasta 32k y workspace):
  - Totalmente residente: 35,2 GB de pesos, mínimo estimado 48 GB de RAM.
  - Offload de PLE a SSD: 22,4 GB residentes, mínimo estimado 32 GB de RAM.
  - Offload de PLE y expertos (25% residentes): 8,5 GB residentes, mínimo estimado 16 GB de RAM.
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o más para el modo residente (por ejemplo, Mac Studio o MacBook Pro de gama alta); 32 GB para el modo con offload de PLE; 16 GB solo con offload completo de expertos. No hay soporte CUDA documentado: el runtime es mlx-lm/oMLX.
- Cabe en GPU de consumo: sí, en Apple Silicon de 16-48 GB según el modo de offload; no aplica a GPU NVIDIA consumer porque el formato es MLX.
- Opciones de despliegue: oMLX 0.8.5+ (layout VLM por defecto, con MTP y offload), mlx-lm (línea PR #2140 de ml-explore/mlx-lm, ruta de texto, carga totalmente residente). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: con offload de expertos el decode queda limitado por almacenamiento, con estimaciones de un dígito a decenas bajas de tok/s en NVMe interno (no medido) y más lento en discos externos; con offload de PLE se estima una penalización de decode inferior al 10-20% con caché de página caliente. No hay cifras medidas de throughput para el modo totalmente residente en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-RCO-4.5bpw (este) | 35B totales, ~3B activos | Hasta 32k asumido en estimaciones | KL 0,2785 en nivel 3,5 bpw (4,5 bpw truncado) | Apache 2.0 | Hugging Face, runtime MLX/oMLX |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B totales, ~3B activos | No disponible | Profesor de referencia de la cuantización | Apache 2.0 | Hugging Face |
| Otras cuantizaciones RCO del mismo base (3,5 / 5,5 / 6,5 bpw) | 35B totales, ~3B activos | No disponible | Comparadas en la tabla de la model card (valores truncados) | Apache 2.0 | Hugging Face |
| Alternativas de otros laboratorios | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El contenido de la model card está truncado en la información disponible: faltan las filas de 4,5, 5,5 y 6,5 bpw de la tabla de fidelidad, así como cualquier dato de benchmarks estándar.
- Los requisitos de memoria son estimaciones derivadas del tamaño de los tensores, no mínimos medidos; contextos superiores a 32k requieren más memoria.
- El rendimiento con offload de expertos depende críticamente del almacenamiento: en discos externos o caché fría el decode puede degradarse severamente.
- El checkpoint usa código personalizado (`processing_qwen4.py`, `qwen4_detector.py`) y requiere `trust_remote_code=True` para modelo y tokenizador, lo que implica ejecutar código del repositorio.
- La ruta de texto en mlx-lm requiere una build con soporte Qwen4 MoE (línea PR #2140) y carga por shards indexados; no funciona en versiones estándar de mlx-lm.
- El modelo está empaquetado en layout oMLX runtime; cargarlo en otros runtimes MLX puede requerir conversión de nombres y configuración.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplican los del modelo base Qwen4-35B-A3B.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe sin consultar la model card del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el código de procesador prestado de Qwen4VLProcessor debe verificarse contra la licencia del repositorio base.

## Enlaces

- Hugging Face: https://huggingface.co/hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ml-explore/mlx-lm (PR #2140, soporte Qwen4 MoE): https://github.com/ml-explore/mlx-lm/pull/2140
