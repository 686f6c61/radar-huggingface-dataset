# local-inference-lab/OvisOCR3-FLARE

## Resumen

OvisOCR3-FLARE es una exportación optimizada del modelo vision-language ATH-MaaS/OvisOCR3, desarrollada por local-inference-lab, que empaqueta el checkpoint original en un núcleo HyperFlare firmado para GPUs NVIDIA Blackwell (SM120 y SM121). El modelo resuelve tareas de parsing de documentos, OCR general, extracción de información clave (KIE), generación de captions de figuras y reconstrucción de tablas entre páginas, todo con un único modelo compacto de 0,8B parámetros bajo licencia Apache 2.0.

La relevancia de esta variante radica en su eficiencia: mantiene los pesos en BF16 sin pérdida (100% lossless) y añade optimizaciones específicas para SM120, como un megakernel cooperativo de decodificación de 24 capas, kernels fusionados para ViT y GDN, y 64 grafos CUDA capturados. El resultado son 605,1 tok/s en decodificación end-to-end con concurrencia 1, y un contexto de 32.768 tokens con hasta 32.768 parches visuales (8,39M píxeles), suficiente para páginas A4 a ~300 DPI.

El modelo está pensado para despliegues en hardware Blackwell (RTX PRO 6000, DGX Spark) donde se necesite un VLM de documentos pequeño, rápido y de código abierto, con cinco tareas integradas y sin dependencias adicionales más allá del runtime estándar de HyperFlare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 12 capas NaViT (patch_size=16, merger 2×2) + 24 capas Qwen3.5-0.8B híbrido (18 GatedDeltaNet + 6 GQA completa, mRoPE 3D) |
| Parametros totales | 0,8B (según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (serving_context), prefill_chunk 6.144 |
| Tipos de cuantizacion | BF16 sin pérdida (principal); soporte opcional `--online-mxfp8` con scopes ortogonales llm/kv/vit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Núcleo HyperFlare firmado (31 payloads firmados, 64 grafos CUDA, 1.208 kernels); repositorio de 1,8 GB |

## Arquitectura y entrenamiento

El modelo combina un codificador visual NaViT de 12 capas con patch_size de 16 y un merger 2×2, seguido de un decodificador Qwen3.5-0.8B de 24 capas que alterna 18 capas de GatedDeltaNet (atención lineal) con 6 capas de GQA completa, usando mRoPE 3D para la codificación posicional. Esta arquitectura híbrida reduce el coste de atención en contextos largos y permite manejar 32.768 parches visuales sin degradación significativa.

La variante FLARE no reentrena el modelo: exporta el checkpoint original ATH-MaaS/OvisOCR3 (commit 5836ee09721235682afe7229595b688e7ba750bb) a un núcleo HyperFlare con optimizaciones para SM120, incluyendo un megakernel cooperativo de decodificación de 24 capas, kernels fusionados de QK-norm/mRoPE/KV-write, kernels fusionados de ViT (patch/RoPE/LayerNorm/GELU) y caché de prefijos de plantilla de chat fijada por SHA-256. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Parsing de documentos en una sola etapa: salida en JSON estructurado, Layout JSON o Markdown con fórmulas LaTeX y tablas HTML.
- OCR general y detección de regiones: texto, bounding boxes, LaTeX, datos de gráficos y VQA.
- Extracción de información clave (KIE) directamente a plantillas JSON proporcionadas por el usuario.
- Generación de captions de figuras de documentos con localización y diagramas Mermaid.
- Reconstrucción de tablas entre páginas consecutivas.
- Soporte de contexto largo (32.768 tokens) y alta resolución visual (hasta 32.768 parches, ~300 DPI A4).
- Procesamiento de imágenes y texto (pipeline image-text-to-text).
- No se menciona soporte explícito de tool calling, agentes o modo thinking en la información disponible.

## Casos de uso

- Digitalización de facturas y documentos financieros: el modelo extrae campos estructurados a plantillas JSON mediante KIE, con contexto de 32.768 tokens para documentos de varias páginas y alta resolución para capturar texto pequeño.
- Parsing de artículos científicos: convierte PDFs a Markdown con fórmulas LaTeX y tablas HTML, usando los 32.768 parches visuales para páginas densas a ~300 DPI.
- Reconstrucción de tablas multi-página: en informes anuales o estados financieros, el modelo enlaza tablas que continúan entre páginas consecutivas, tarea que otros OCR tratan como fragmentos independientes.
- Generación de diagramas Mermaid a partir de figuras: útil para documentación técnica donde se necesita convertir diagramas de flujo impresos en código editable.
- Procesamiento por lotes en DGX Spark: con concurrencia máxima de 64 y 32 imágenes simultáneas, adecuado para pipelines de digitalización masiva en hardware Blackwell de gama compacta.
- Asistente de accesibilidad documental: genera descripciones localizadas de figuras y tablas para convertir documentos escaneados en contenido accesible.
- Validación de calidad en pipelines de OCR: el modelo puede actuar como verificador de extracciones previas comparando regiones y bounding boxes con el texto detectado.

## Benchmarks y rendimiento

| Benchmark | OvisOCR3-FLARE | PaddleOCR-VL-1.8-FLARE | Nemotron-3.5-Parse-FLARE |
|---|---|---|---|
| OmniDocBench v1.6 | 96,74 | 97,44 | no disponible |
| Real5-OmniDocBench | 93,63 | 94,67 | no disponible |
| MDPBench | 88,80 | 91,02 | no disponible |
| PureDocBench | 82,31 | no disponible | no disponible |
| Wild | no disponible | 91,18 | no disponible |
| ParseBench | no disponible | no disponible | 75,20 |
| Tables | no disponible | no disponible | 84,67 |
| Charts | no disponible | no disponible | 64,40 |
| MOSCAR | no disponible | no disponible | 99,51 |
| Velocidad (C=1, BF16) | 605,1 tok/s | 920–974 tok/s | 2.078,9 tok/s |
| Contexto máximo | 32.768 tok | 8.192 tok | 16.384 tok |
| Parches máximos | 32.768 | 10.240 | 13.312 |

Los datos de velocidad y benchmarks provienen de la model card del autor y de la comparativa de la suite FLARE SM120, medida en una NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GB).

## Requisitos de hardware

- VRAM estimada: el núcleo ocupa 1,7 GB en disco; en inferencia BF16 con contexto de 32.768 tokens y KV cache, se estima un consumo de varios GB adicionales, aunque no se proporciona cifra exacta de VRAM en uso.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GB) es el hardware de referencia donde se validó; también soporta SM121 (DGX Spark, gb10) y gb202.
- GPU consumer: no se indica compatibilidad con GPUs consumer; las optimizaciones están dirigidas a SM120/SM121 (Blackwell profesional y DGX Spark).
- Despliegue: runtime HyperFlare (`NVIDIA/hyperflare-inference@main`), con `flare run --verify-weights` para verificación de pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Límites de serving: max_concurrency 64, image_concurrency 32, serving_context 32.768, prefill_chunk 6.144, 11 buckets de parches OCR (512..32.768).
- Latencia y throughput: 605,1 tok/s end-to-end con C=1 en BF16 sobre RTX PRO 6000 Blackwell.
- Verificación: 64/64 grafos pasan `qualify.disposable_replay` con sondas 0xA5/0x5A y 0xFF NaN, 3,63 GiB envenenados por pasada.

## Comparativa con modelos similares

| Modelo | Base y licencia | Arquitectura y tamaño | Velocidad (C=1 BF16) | Contexto / parches | Mejor para |
|---|---|---|---|---|---|
| OvisOCR3-FLARE | ATH-MaaS/OvisOCR3 (Apache 2.0) | 12L NaViT + 24L Qwen3.5-0.8B híbrido (18 GDN + 6 GQA), 1,7 GB | 605,1 tok/s | 32.768 / 32.768 | VLM de documentos 0,8B 5-en-1 con contexto y resolución máximos |
| PaddleOCR-VL-1.8-FLARE | PaddlePaddle/PaddleOCR-VL-1.8 (Apache 2.0) | 27L NaViT + 18L Ernie4.5-0.9B, 1,8 GB | 920–974 tok/s (C=1), ~2.670 tok/s (C=4) | 8.192 / 10.240 | Caballo de batalla universal 0,9B, mejor en escaneos color, capturas y páginas rotadas |
| Nemotron-3.5-Parse-FLARE | nvidia/Nemotron-3.5-Parse (openmdw-1.1) | C-RADIOv4-SO400M + 10L NoPE GQA + MTP 1 paso, 1,3 GB | 2.078,9 tok/s (94,4% aceptación MTP) | 16.384 / 13.312 | Parsing estructurado más rápido en PDFs legales, financieros y científicos limpios |

## Limitaciones y advertencias

- En diseños gráficos coloridos caóticos o capturas de baja resolución con ruido, PaddleOCR-VL-1.8-FLARE o dots.mocr-FLARE pueden ser más robustos según la propia model card.
- No se dispone de información sobre sesgos del modelo base ni sobre riesgos específicos de alucinación en OCR.
- Los idiomas soportados no están documentados en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue está atado al runtime HyperFlare y a hardware Blackwell (SM120/SM121); no hay soporte documentado para otras arquitecturas de GPU.
- Los benchmarks publicados provienen del autor y se midieron en un único hardware (RTX PRO 6000 Blackwell); no hay validación independiente disponible.
- El modelo requiere verificación de pesos firmados (`--verify-weights`) y depende de la plantilla de chat con caché de prefijo fijada por SHA-256, lo que puede complicar integraciones personalizadas.
- El contexto máximo de 32.768 tokens y 32.768 parches es el límite de serving; superarlo requiere truncado o división de páginas.

## Enlaces

- Hugging Face: https://huggingface.co/local-inference-lab/OvisOCR3-FLARE
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Paper: https://arxiv.org/abs/2610.33066
- PaddleOCR-VL-1.8-FLARE: https://huggingface.co/local-inference-lab/PaddleOCR-VL-1.8-FLARE
- dots.mocr-FLARE: https://huggingface.co/local-inference-lab/dots.mocr-FLARE
- Nemotron-3.5-Parse-FLARE: https://huggingface.co/local-inference-lab/Nemotron-3.5-Parse-FLARE
- Runtime HyperFlare: NVIDIA/hyperflare-inference@main (repositorio citado en la model card)
