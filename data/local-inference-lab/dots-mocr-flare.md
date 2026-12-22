# local-inference-lab/dots.mocr-FLARE

## Resumen

`dots.mocr-FLARE` es una exportación optimizada del checkpoint `dots-studio/dots.mocr` (arXiv:2603.13032v1), un modelo visión-lenguaje de 3B parámetros especializado en parsing de documentos y conversión de imágenes a SVG. Lo publica `local-inference-lab` como un core HyperFlare compilado en BF16 sin pérdida para GPUs NVIDIA Blackwell (SM120 `gb202` y SM121 `gb10` DGX Spark), con pesos firmados y grafos CUDA capturados.

El modelo resuelve dos problemas que los OCR sub-1B suelen dejar cojos: escaneos degradados o históricos con tablas densas anidadas, y la extracción de gráficos estructurados (charts, diagramas, layouts de UI, figuras científicas) directamente a código SVG limpio. Combina una torre de visión NaViT de 42 capas con un decoder causal Qwen2.5-1.5B de 28 capas, con 16.384 tokens de contexto de servicio y hasta 32.768 parches visuales.

Es relevante porque ofrece una alternativa MIT (frente a licencias más restrictivas de otros parsers) con precisión de clase 3B y un pipeline de serving optimizado para SM120 que alcanza 212,4 tok/s end-to-end en OCR y 484,6 tok/s en decodificación de texto en BF16 sin pérdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: torre NaViT de 42 capas (parches 14×14, merger 2×2) + decoder causal Qwen2.5-1.5B de 28 capas |
| Parametros totales | ~3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens de servicio; hasta 32.768 parches visuales; `prefill_chunk` de 6.144 |
| Tipos de cuantizacion | BF16 sin pérdida (principal); soporte opcional `--online-mxfp8` (FP8) al reconstruir desde receta; atención ViT FP8 en SM120 |
| Idiomas soportados | Multilingüe (lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | Core HyperFlare firmado con pesos BF16 (35 payloads, 56 grafos CUDA); repo de 6,2 GB |
| Precisión | 100% BF16 sin pérdida en pesos y KV cache |
| Concurrencia máxima | 64 (imagen: 32) |
| Huella del core | 5,7 GB |

## Arquitectura y entrenamiento

La arquitectura es un VLM de dos torres: un encoder visual NaViT de 42 capas que procesa la imagen en parches de 14×14 con un merger 2×2, y un decoder causal Qwen2.5-1.5B de 28 capas que genera el texto o el SVG. El total ronda los 3B parámetros. La ventana de servicio es de 16.384 tokens con un `prefill_chunk` de 6.144 y capacidad de hasta 32.768 parches visuales por imagen.

La exportación FLARE añade optimizaciones específicas para SM120: extracción de parches ViT con CuTe-DSL fusionada con RoPE 2D, split QKV de visión fusionado con RoPE, RMSNorm+LayerNorm post-trunk fusionado, escritura de KV paginada con bias+RoPE fusionados en el LLM, compilación Inductor con PDL para SM120 y un megakernel de decodificación MXFP8 de 28 capas con `min_compute_sms=2`. La verificación reporta 56/56 grafos bit-a-bit exactos bajo `qualify.disposable_replay` y 5/5 de paridad compilado vs. no compilado.

No se dispone de detalles sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF/DPO en la información proporcionada. El paper de referencia es arXiv:2603.13032v1.

## Capacidades

- Parsing de documentos: extracción de texto, layout, orden de lectura y tablas HTML/Markdown anidadas.
- OCR multilingüe sobre escaneos degradados, ruidosos o históricos.
- Conversión de imágenes a SVG: charts, diagramas, layouts de UI y figuras científicas a código SVG limpio.
- Grounding y localización de elementos en la página.
- Diálogo interactivo sobre documentos (document Q&A multi-turno).
- Razonamiento visual sobre layouts densos multi-columna.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de archivos históricos: el modelo está entrenado para escaneos degradados y ruidosos, donde los modelos sub-1B pierden caracteres; útil en bibliotecas y hemerotecas con material en mal estado.
- Extracción de tablas financieras y legales: su robustez en tablas densas anidadas permite convertir estados de cuenta o contratos a Markdown/HTML estructurado sin fusionar celdas.
- Generación de SVG desde gráficos: para pipelines de publicación o accesibilidad, convierte charts y diagramas de PDFs a SVG vectorial reutilizable.
- Q&A sobre documentos: con 16.384 tokens de contexto y soporte de diálogo interactivo, permite consultas multi-turno sobre un documento cargado.
- Parsing de layouts de UI y capturas: extrae estructura de interfaces para tareas de diseño, testing visual o migración de prototipos.
- Procesamiento por lotes en servidor Blackwell: con `max_concurrency=64` e `image_concurrency=32`, encaja en servicios de ingesta documental de alto volumen sobre RTX PRO 6000 o DGX Spark.
- Extracción de figuras científicas: convierte diagramas y figuras de papers a SVG para indexación o reutilización.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Elo Avg | 1124,7 |
| olmOCR-Bench | 1104,4 |
| OmniDocBench v1.5 | 1059,0 |
| XDocParse | 1210,7 |

Rendimiento de serving en SM120 (RTX PRO 6000 Blackwell, `C=1`, BF16 sin pérdida):

| Métrica | Valor |
|---|---|
| OCR end-to-end | 212,4 tok/s |
| Decodificación de texto | 484,6 tok/s |
| OCR con `--online-mxfp8` + megakernel 28L | 252–260 tok/s |
| Decodificación de texto con `--online-mxfp8` + megakernel 28L | 575,9 tok/s |

## Requisitos de hardware

- VRAM estimada: el core ocupa 5,7 GB en BF16; con KV cache y overhead de serving, se recomienda al menos 12–16 GB para uso cómodo.
- GPU recomendadas: NVIDIA Blackwell SM120 (`gb202`, p. ej. RTX PRO 6000) y SM121 (`gb10` DGX Spark). Las optimizaciones FLARE están compiladas específicamente para estas arquitecturas.
- ¿Cabe en consumer GPU? El tamaño de 5,7 GB permite en teoría GPUs de 12 GB o más, pero las optimizaciones SM120 solo aplican a Blackwell; en otras arquitecturas el core no está verificado.
- Opciones de despliegue: runtime `flare` (con `flare run --verify-weights`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta exportación. El modelo base `dots-studio/dots.mocr` puede servirse con stacks estándar de vision-language.
- Latencia y throughput: 212,4 tok/s OCR y 484,6 tok/s texto en BF16 con `C=1`; hasta 260/575,9 tok/s con MXFP8 y megakernel.

## Comparativa con modelos similares

| Modelo | Base y licencia | Arquitectura y tamaño | Velocidad SM120 (C=1 BF16) | Contexto / parches | Puntos fuertes |
|---|---|---|---|---|---|
| `dots.mocr-FLARE` | `dots-studio/dots.mocr` (MIT) | 42L NaViT + 28L Qwen2.5-1.5B (~3B, core 5,7 GB) | 212,4 tok/s OCR; 484,6 tok/s texto | 16.384 tok / 32.768 parches | Robustez 3B, SVG, licencia MIT |
| `Nemotron-3.5-Parse-FLARE` | `nvidia/Nemotron-3.5-Parse` (openmdw-1.1) | C-RADIOv4-SO400M + 10L NoPE GQA + MTP (1,3 GB) | 2.078,9 tok/s | 16.384 tok / 13.312 parches | Parsing estructurado más rápido con bounding boxes |
| `PaddleOCR-VL-1.8-FLARE` | `PaddlePaddle/PaddleOCR-VL-1.8` (apache-2.0) | 27L NaViT + 18L Ernie4.5-0.9B (1,8 GB) | 920–974 tok/s (C=1); ~2.670 tok/s (C=4) | 8.192 tok / 10.240 parches | Mejor 0.9B universal, mayor throughput en batch |
| `OvisOCR3-FLARE` | `ATH-MaaS/OvisOCR3` (apache-2.0) | 12L NaViT + 24L Qwen3.5-0.8B híbrido (1,7 GB) | 605,1 tok/s | 32.768 tok / 32.768 parches | Compacto 5-en-1 con contexto máximo |

`dots.mocr-FLARE` es el más grande y lento de la suite (~3× más memoria y 3–10× más lento que los sub-1B), pero ofrece mayor robustez en escaneos difíciles, extracción SVG y licencia MIT.

## Limitaciones y advertencias

- Huella de 5,7 GB y ~3B parámetros: consume ~3× más memoria y es 3–10× más lento que los modelos sub-1B de la misma suite.
- Optimizaciones FLARE compiladas solo para SM120/SM121 (Blackwell); en otras GPUs no está verificado el rendimiento ni la corrección.
- Riesgo de alucinación en documentos muy degradados o con texto ilegible: como todo VLM, puede inventar caracteres o celdas.
- Idiomas soportados no documentados explícitamente; aunque se describe como multilingüe, no hay lista oficial.
- Licencia MIT: permisiva para uso comercial, pero conviene revisar las condiciones del checkpoint base `dots-studio/dots.mocr`.
- El runtime `flare` es específico de esta exportación; no hay integración documentada con vLLM, llama.cpp u Ollama.
- Concurrencia limitada a 64 (32 para imagen): planificar el dimensionamiento para cargas de alto volumen.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/local-inference-lab/dots.mocr-FLARE
- Modelo base: https://huggingface.co/dots-studio/dots.mocr
- Paper: arXiv:2603.13032v1
- `Nemotron-3.5-Parse-FLARE`: https://huggingface.co/local-inference-lab/Nemotron-3.5-Parse-FLARE
- `PaddleOCR-VL-1.8-FLARE`: https://huggingface.co/local-inference-lab/PaddleOCR-VL-1.8-FLARE
- `OvisOCR3-FLARE`: https://huggingface.co/local-inference-lab/OvisOCR3-FLARE
- `nvidia/Nemotron-3.5-Parse`: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- `PaddlePaddle/PaddleOCR-VL-1.8`: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- `ATH-MaaS/OvisOCR3`: https://huggingface.co/ATH-MaaS/OvisOCR3
