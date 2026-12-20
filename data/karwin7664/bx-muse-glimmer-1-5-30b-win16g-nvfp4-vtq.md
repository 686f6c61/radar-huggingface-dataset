# karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ

## Resumen

BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ es un paquete GGUF híbrido de cuantización (NVFP4 + VTQ) derivado del modelo meta-models/Muse-Glimmer-1.5-30B-NVFP4, publicado por el usuario karwin7664 y orientado a GPUs Blackwell de consumo (sm_120a) con 16 GB de VRAM bajo Windows WDDM. Su objetivo es permitir que un modelo de aproximadamente 27.850 millones de parámetros, junto con un drafter especulativo DFlash-2 en NVFP4 y una caché KV en INT8, quepa íntegramente en VRAM (13,90 GiB totales, sin desbordamiento a CPU ni PCIe) en tarjetas como la RTX 5060 Ti 16GB o la RTX 5080 16GB.

El paquete incluye tres ficheros GGUF: el modelo principal (12,50 GiB, con atención, LM head y embeddings en NVFP4 bit-exact y las capas FFN en VTQ_T3P5), un drafter especulativo DFlash-2 en NVFP4 (1,65 GiB) y un codificador de visión QAT en MXFP8/NVFP4 (1,61 GiB). Se distribuye bajo licencia Apache-2.0 y declara soporte para inglés, coreano y multilingüe, además de capacidades de visión.

Su relevancia actual radica en que resuelve un problema práctico de despliegue: la cuantización pura NVFP4 del modelo base (14,61 GiB) más el drafter (1,65 GiB) no cabe en una GPU de 16 GB bajo Windows, y este bundle reduce el peso combinado a 13,90 GiB mediante cuantización híbrida selectiva, manteniendo decodificación especulativa sin pérdidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (blackwellxceed-dense) con decodificación especulativa DFlash-2 y codificador de visión QAT de 50 capas |
| Parametros totales | 27.854.794.502 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096, 16.384 y 32.768 tokens medidos en prefill; configuración de ejemplo con --ctx 8192 |
| Tipos de cuantizacion | NVFP4 (bit-exact en atención, LM head, embeddings y drafter), VTQ_T3P5 (FFN, 3,85 bpw efectivos), MXFP8/NVFP4 (vision encoder), INT8 KV cache |
| Idiomas soportados | en, ko, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (bundle de 3 ficheros) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B (27,85B parámetros reales según metadatos) entrenado con QAT (quantization-aware training) por el autor original del modelo base, meta-models. Este bundle no es un reentrenamiento, sino una recuantización selectiva: las 52 capas de atención, el LM head y los embeddings se mantienen en NVFP4 bit-exact respecto a los safetensors oficiales de Meta, mientras que las 52 capas FFN se recuantizan a VTQ_T3P5 (3,85 bpw efectivos, SQNR medio de 18,93 dB). El codificador de visión, de 50 capas, se cuantiza en MXFP8/NVFP4.

La innovación técnica principal es la combinación de cuantización híbrida con decodificación especulativa DFlash-2 (drafter oficial de Meta en NVFP4, 5 capas, B=16) y caché KV en INT8, todo diseñado para caber en 13,90 GiB de VRAM. El paquete se ejecuta mediante el runtime BlackwellXceed-Dense (bxd), que soporta decodificación especulativa sin pérdidas, modo "Adaptive Relax" y prefill con VTQ convertido a MXFP8 para Tensor Cores más atención NVFP4 de dos términos. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en inglés y coreano, con soporte multilingüe declarado.
- Generación de código: los benchmarks incluyen tareas como binary search, con velocidades de decodificación específicas para código.
- Salida estructurada: soporte de JSON libre y JSON guiado por JSON Schema (schema-lossless).
- Capacidades de visión mediante el codificador QAT MXFP8/NVFP4 (procesamiento de imágenes 512x512 en 430 ms en RTX 5060 Ti).
- Decodificación especulativa sin pérdidas con el drafter DFlash-2 NVFP4.
- Servidor compatible con OpenAI y Web UI mediante `bxd serve`.
- Modo de visión en streaming para mantener 0 VRAM en reposo.
- No se menciona soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local en GPU de consumo de 16 GB: el bundle permite ejecutar un modelo de 30B con visión y decodificación especulativa en una RTX 5060 Ti 16GB o RTX 5080 16GB bajo Windows, sin desbordamiento a CPU ni PCIe, algo imposible con la cuantización NVFP4 pura.
- Generación de código en local: con velocidades de 255-257 tok/s en tareas de código en inglés (modo especulativo) y 194-250 tok/s en coreano, es adecuado para asistentes de programación en estación de trabajo.
- Salida JSON estructurada para integración con APIs: el soporte de JSON Schema guiado (133-186 tok/s según idioma) permite generar respuestas conformes a esquemas en pipelines de extracción de datos.
- Procesamiento de documentos con visión: el codificador de visión integrado (512x512 en 430 ms) habilita tareas de OCR, descripción de imágenes o extracción de información visual en local.
- Servidor OpenAI-compatible para equipos pequeños: `bxd serve` con Web UI y modo de visión en streaming permite desplegar un endpoint local multiusuario sin coste de nube.
- Razonamiento multilingüe inglés-coreano: útil para aplicaciones que requieran alternar entre ambos idiomas con rendimiento medido en benchmarks específicos (sparkDash EN y sparkDash-KO).
- Prefill de contexto largo: con 1.402-1.598 tok/s de prefill hasta 32.768 tokens, es viable para resúmenes y análisis de documentos extensos en local.

## Benchmarks y rendimiento

Medidos en una NVIDIA GeForce RTX 5060 Ti 16GB (448 GB/s), T=0.0, best-of-3, 13,90 GiB VRAM, 0% offload a CPU/PCIe:

| Benchmark | Idioma | Modo | Lossless (tok/s) | E[τ] | Adaptive Relax (tok/s) |
|---|---|---|---:|---:|---:|
| Pure AR (--drafter none) | EN | to=user | 27,34 | 1,00 | — |
| structured_c1 (1→200) | EN | to=user | 275,78 | 15,94 | — |
| code_c1 (binary_search) | EN | to=user | 255,01 | 14,50 | 257,16 |
| prose_c1 (hash map) | EN | to=self | 72,28 | 3,86 | 82,75 |
| json_c1 (free JSON) | EN | to=user | 131,09 | 7,29 | 137,34 |
| json_guided_c1 (JSON Schema) | EN | to=user | 133,68 | 7,73 | — (schema-lossless) |
| structured_c1 | KO | to=user | 272,74 | 15,94 | — |
| code_c1 | KO | to=user | 194,85 | 10,88 | 250,46 |
| prose_c1 | KO | to=self | 56,36 | 2,97 | 57,33 |
| json_c1 | KO | to=user | 152,78 | 8,79 | 142,46 |
| json_guided_c1 (JSON Schema) | KO | to=user | 186,84 | 11,09 | — (schema-lossless) |

Prefill puro (Win16G, VTQ → MXFP8 Tensor Core + atención NVFP4):

| Longitud de contexto | Latencia (best-of-3) | Throughput |
|---:|---:|---:|
| 4.096 tok | 2.563,27 ms | 1.598,0 tok/s |
| 16.384 tok | 10.934,78 ms | 1.498,3 tok/s |
| 32.768 tok | 23.362,07 ms | 1.402,6 tok/s |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM total del bundle: 13,90 GiB (modelo 11,78 GiB + drafter ~1,55 GiB + visión 1,61 GiB en modo stream o residente).
- GPU objetivo: RTX 5060 Ti 16GB y RTX 5080 16GB (Blackwell, sm_120a) bajo Windows WDDM (~14,0-14,5 GiB de VRAM utilizable).
- Cabe en GPU de consumo de 16 GB; no cabe en GPUs de 8 GB ni 12 GB.
- Alternativa de mayor VRAM: versión NVFP4 pura (14,61 GiB) para RTX 5090 32GB o GPUs de 16 GB en Linux (sin las restricciones de WDDM); se genera localmente en ~15 segundos con el script `convert_hf_muse_glimmer_blackwell.py --preset nvfp4` de BlackwellXceed-Dense.
- Despliegue: runtime `bxd` (BlackwellXceed-Dense); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (el formato es GGUF, pero el diseño depende de kernels NVFP4/VTQ para Blackwell).
- Throughput de decodificación: 27,34 tok/s en AR puro; hasta 275,78 tok/s con decodificación especulativa en salida estructurada (EN, RTX 5060 Ti 16GB).
- Throughput de prefill: 1.598 tok/s a 4K, 1.402 tok/s a 32K.
- Latencia de visión: 430 ms para 512x512 en RTX 5060 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decodificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ | 27,85B | hasta 32.768 tok | hasta 275,78 tok/s (especulativa, RTX 5060 Ti) | Apache-2.0 | GGUF en HF, runtime bxd |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 27,85B | no disponible | no disponible en la informacion | Apache-2.0 | safetensors en HF, 14,61 GiB |
| Versión NVFP4 pura generada localmente | 27,85B | no disponible | no disponible | Apache-2.0 | generación local con script |

No se dispone de información sobre otros modelos comparables de la misma categoría y tamaño en la documentación proporcionada.

## Limitaciones y advertencias

- El bundle está diseñado específicamente para GPUs Blackwell (sm_120a) y Windows WDDM; en otras arquitecturas o sistemas operativos puede no funcionar o requerir la variante NVFP4 pura.
- Depende del runtime propietario BlackwellXceed-Dense (`bxd`); no se declara compatibilidad con runtimes estándar como llama.cpp, vLLM u Ollama.
- La cuantización VTQ_T3P5 en las capas FFN introduce pérdida respecto a NVFP4 bit-exact (SQNR medio 18,93 dB); no es una cuantización sin pérdidas en su totalidad.
- Los benchmarks publicados son del propio autor y se limitan a una RTX 5060 Ti 16GB; no hay validación independiente ni resultados académicos (MMLU, HumanEval, GSM8K).
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos no documentados.
- Soporte de idiomas limitado a inglés y coreano según la model card; el resto de idiomas multilingües no está cuantificado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base pertenece a meta-models y conviene verificar los términos del modelo original.
- El repositorio tiene 337 descargas y 0 likes en el momento de la consulta; es un artefacto reciente con poca validación comunitaria.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en flujos agénticos sin capas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Repositorio BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- README en coreano: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ/blob/main/README.ko.md
