# local-inference-lab/Nemotron-3.5-Parse-FLARE

## Resumen

Nemotron-3.5-Parse-FLARE es una exportación optimizada del checkpoint `nvidia/Nemotron-3.5-Parse`, publicada por `local-inference-lab`, que empaqueta el modelo original en un núcleo de ejecución HyperFlare de 1,3 GB con pesos BF16 sin pérdida y un cabezal nativo de predicción multi-token (MTP) de un paso. El modelo resuelve el problema del parseo estructurado de documentos: a partir de una imagen de página (PDF, escaneo, captura) emite en una sola pasada Markdown, tablas en LaTeX, cajas delimitadoras normalizadas, clases semánticas de layout y orden de lectura, sin necesidad de un modelo de layout externo.

Su relevancia reside en el rendimiento en un único GPU: según la model card alcanza 2.078,9 tok/s de extremo a extremo (incluido el prefill visual con C-RADIOv4-SO400M) con una aceptación de borrador MTP del 94,4 % (1,944 tok por ronda), lo que se traduce en unos 0,128 s por factura y unos 0,30 s por página completa de OmniDocBench. Está compilado específicamente para NVIDIA Blackwell SM120 (RTX PRO 6000 Blackwell, RTX 5090) y SM121 (DGX Spark GB10), con 69 grafos CUDA capturados y 1.633 kernels.

La arquitectura combina un codificador visual C-RADIOv4-SO400M con NaViT dinámico, un cuello horizontal 4× y un decodificador de 10 capas NoPE GQA con cabezal MTP. La licencia es OpenMDW 1.1 y el pipeline declarado es `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: C-RADIOv4-SO400M (NaViT dinámico) + cuello horizontal 4× + decodificador de 10 capas NoPE GQA + cabezal MTP de 1 paso |
| Parametros totales | no disponible (núcleo exportado de 1,3 GB en BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens de servicio (`serving_context`); hasta 13.312 parches (2048×1664) |
| Tipos de cuantizacion | BF16 sin pérdida (principal); receta con `--online-mxfp8` para atención FP8 del ViT en SM120 |
| Idiomas soportados | no disponible de forma explícita; la model card cita MOSCAR 99,51 "across 163 languages/scripts" |
| Licencia | openmdw-1.1 |
| Formato de pesos | Núcleo HyperFlare firmado (17 payloads, 69 grafos CUDA, 1.633 kernels); no se indica GGUF ni safetensors en la información disponible |

## Arquitectura y entrenamiento

El modelo es un vision-language encoder-decoder: un codificador visual C-RADIOv4-SO400M con procesado dinámico de parches NaViT, seguido de un cuello horizontal de 4× que proyecta las características visuales al espacio del decodificador. El decodificador tiene 10 capas con atención GQA y sin codificación posicional rotatoria (NoPE), y se acompaña de un cabezal nativo de predicción multi-token (MTP) de un paso que actúa como decodificación especulativa interna: la model card reporta un 94,4 % de aceptación de borrador (1,944 tokens por ronda).

La exportación FLARE no modifica los pesos del checkpoint original (`c06ae3d0360b0c7ad02dd2c8ca678eb8d379f423` de `nvidia/Nemotron-3.5-Parse`), sino que los compila en un núcleo con grafos CUDA capturados, un megakernel cooperativo CuTe-DSL para decodificación y verificación MTP (con `min_compute_sms=1`), kernels fusionados para posicional/CLS/LayerNorm/GELU/QKV/cuello del C-RADIOv4 y planificación PDL en SM120. La verificación se realizó con `qualify.disposable_replay` (envenenamiento de sentinelas 0xA5/0x5A, 1,74 GiB por pasada) con 69/69 grafos superados, además de una ejecución en vivo en RTX PRO 6000 Blackwell. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Parseo de documentos en una sola pasada: salida Markdown con tablas en LaTeX (`\begin{tabular}`), cajas delimitadoras normalizadas con etiquetas `<x_...><y_...>`, clases semánticas de layout (`<class_Title>`, `<class_Table>`, `<class_Chart>`, `<class_Text>`, etc.) y orden de lectura.
- OCR multilingüe: la model card reporta MOSCAR 99,51 sobre 163 idiomas y sistemas de escritura.
- Comprensión de gráficos y tablas: puntuaciones declaradas de 84,67 en tablas y 64,40 en gráficos (ParseBench).
- Procesamiento de imágenes de alta resolución: hasta 13.312 parches, equivalente a 2048×1664.
- Decodificación especulativa nativa mediante MTP de un paso, con 94,4 % de aceptación.
- Servicio concurrente: `max_concurrency = 64`, `image_concurrency = 32`, `prefill_chunk = 6.144`.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, modo de razonamiento con etiquetas think, audio ni generación de texto general fuera del dominio de documentos.

## Casos de uso

- Digitalización de facturas y recibos: el modelo emite en una pasada los campos, las cajas delimitadoras y el orden de lectura; con 0,128 s por factura según la model card, es adecuado para lotes de miles de documentos en un solo GPU.
- Extracción de tablas financieras a LaTeX: la puntuación declarada de 84,67 en tablas permite convertir balances y estados de resultados en `\begin{tabular}` directamente consumible por pipelines de análisis o publicación.
- Procesamiento de PDF legales y técnicos: el rendimiento en documentos blancos (ParseBench 75,20, fidelidad de contenido 87,96) lo hace apto para contratos, normativas y documentación científica con maquetación limpia.
- Construcción de corpus para RAG: la salida estructurada con clases de layout y orden de lectura facilita trocear documentos por secciones y tablas antes de indexarlos en un almacén vectorial.
- Interpretación de gráficos en informes: la clase `<class_Chart>` y la puntuación de 64,40 en gráficos permiten extraer descripciones de figuras en informes anuales o artículos.
- Servicio de OCR de alta concurrencia: con `max_concurrency = 64` e `image_concurrency = 32`, puede atender una cola compartida de digitalización departamental en un único RTX PRO 6000 Blackwell.
- Digitalización multilingüe: MOSCAR 99,51 sobre 163 idiomas y escrituras lo hace adecuado para archivos con mezcla de alfabetos.

## Benchmarks y rendimiento

| Benchmark | Nemotron-3.5-Parse-FLARE |
|---|---|
| ParseBench | 75,20 |
| Tables | 84,67 |
| Charts | 64,40 |
| Content Faithfulness | 87,96 |
| IndicVisionBench OCR | 83,73 |
| MOSCAR (163 idiomas/escrituras) | 99,51 |
| Rendimiento SM120 (C=1, BF16) | 2.078,9 tok/s |
| Aceptación MTP | 94,4 % (1,944 tok/ronda) |
| Latencia factura / página OmniDocBench | 0,128 s / ~0,30 s |

No se han publicado en la información disponible resultados de benchmarks de propósito general como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el núcleo ocupa 1,3 GB en BF16; la model card no detalla el consumo total en ejecución con KV cache y estado del codificador visual.
- GPU objetivo: NVIDIA Blackwell SM120 (RTX PRO 6000 Blackwell, RTX 5090) y SM121 (DGX Spark GB10). La verificación en vivo se realizó en una RTX PRO 6000 Blackwell de 96 GB.
- Cabe en GPU de consumo: sí, en RTX 5090 (SM120), según los tags y la model card; no se indica compatibilidad con generaciones anteriores (Ampere, Ada) en la información disponible.
- Despliegue: runtime HyperFlare (`flare run`), con núcleos y grafos CUDA precompilados; se menciona la opción `--online-mxfp8` al reconstruir desde código fuente. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2.078,9 tok/s a concurrencia 1 en BF16; 0,128 s por factura y ~0,30 s por página completa de OmniDocBench.

## Comparativa con modelos similares

| Modelo | Base y licencia | Arquitectura y tamano | Velocidad SM120 (C=1, BF16) | Contexto / parches | Mejor para |
|---|---|---|---|---|---|
| Nemotron-3.5-Parse-FLARE | nvidia/Nemotron-3.5-Parse (openmdw-1.1) | C-RADIOv4-SO400M + 10L NoPE GQA + MTP 1 paso (1,3 GB) | 2.078,9 tok/s | 16.384 tok / 13.312 parches | Parseo estructurado más rápido con cajas, layout y LaTeX |
| PaddleOCR-VL-1.8-FLARE | PaddlePaddle/PaddleOCR-VL-1.8 (apache-2.0) | 27L NaViT + 18L Ernie4.5-0.9B (1,8 GB) | 920–974 tok/s (C=1); ~2.670 tok/s (C=4) | 8.192 tok / 10.240 parches | Caballo de batalla universal 0,9B y mayor throughput en lote |
| OvisOCR3-FLARE | ATH-MaaS/OvisOCR3 (apache-2.0) | 12L NaViT + 24L Qwen3.5-0.8B híbrido (1,7 GB) | 605,1 tok/s | 32.768 tok / 32.768 parches | VLM de documentos 5-en-1 con contexto largo |
| dots.mocr-FLARE | dots-studio/dots.mocr (mit) | 42L NaViT + 28L Qwen2.5-1.5B (3B totales, 5,7 GB) | 212,4 tok/s OCR / 484,6 tok/s texto | 16.384 tok / 32.768 parches | Mayor calidad en casos difíciles a costa de velocidad |

## Limitaciones y advertencias

- La propia model card advierte de un peor comportamiento en tarjetas decorativas muy coloreadas y fondos gráficos oscuros densos, donde PaddleOCR-VL-1.8-FLARE o dots.mocr-FLARE pueden retener más texto.
- El núcleo está compilado exclusivamente para SM120 y SM121; no hay evidencia en la información disponible de funcionamiento en otras arquitecturas NVIDIA.
- Riesgo de alucinación en texto pequeño o degradado: no se documentan tasas de error por tipo de documento; las puntuaciones de gráficos (64,40) son notablemente inferiores a las de tablas (84,67).
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; la model card no detalla restricciones concretas.
- El contexto de servicio es de 16.384 tokens, inferior al de OvisOCR3-FLARE (32.768) y dots.mocr-FLARE (32.768 parches), lo que limita páginas extremadamente densas.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento; el modelo está orientado exclusivamente al parseo de documentos.
- La información de idiomas es indirecta (MOSCAR sobre 163 idiomas); no hay lista oficial de idiomas soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/local-inference-lab/Nemotron-3.5-Parse-FLARE
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- PaddleOCR-VL-1.8-FLARE: https://huggingface.co/local-inference-lab/PaddleOCR-VL-1.8-FLARE
- dots.mocr-FLARE: https://huggingface.co/local-inference-lab/dots.mocr-FLARE
- Repositorio de PaddleOCR-VL-1.8: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio de OvisOCR3: https://huggingface.co/ATH-MaaS/OvisOCR3
- Repositorio de dots.mocr: https://huggingface.co/dots-studio/dots.mocr
