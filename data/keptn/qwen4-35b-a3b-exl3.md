# keptn/qwen4-35b-a3b-exl3

## Resumen

`keptn/qwen4-35b-a3b-exl3` es una colección de contenedores cuantizados de precisión mixta para el modelo base `Qwen/Qwen4-35B-A3B`, un modelo MoE multimodal de 35.000 millones de parámetros totales con aproximadamente 3.000 millones de parámetros activos (según la nomenclatura A3B). La cuantización emplea el formato propietario KTQ-v1 (Knapsack Trellis Quant, variante EXL3-V3 con codebook `mad`) y está diseñada específicamente para el motor de inferencia Radiance mediante el plugin fuera de árbol `radiance-ktq`, con soporte para ROCm y GPUs RDNA4.

El modelo resuelve el problema de desplegar un MoE multimodal de 35B en GPUs de consumo o en configuraciones multi-GPU modestas, ofreciendo múltiples niveles de compresión (desde 7,000 bpw hasta 3,250 bpw en los expertos enrutados) que permiten ajustar el compromiso calidad-tamaño. Cada nivel se distribuye en dos ediciones de decodificación especulativa con pesos objetivo idénticos bit a bit: una con el cabezal MTP nativo de Alibaba (revisión 1207) y otra con el drafter DFlash2 de RadixArk.

Es relevante ahora porque combina tres tendencias activas: cuantización trellis de precisión mixta con asignación óptima por capa, decodificación especulativa nativa para reducir la latencia en contextos largos y soporte explícito para el stack ROCm/RDNA4, una alternativa poco común frente al ecosistema dominado por CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (visión + vídeo), con Hyper-Connections y Per-Layer Embeddings (PLE) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | Hasta 1M tokens (medido en configuración TP2 con KV `i8`; 256K en TP1) |
| Tipos de cuantizacion | KTQ-v1 (EXL3-V3, codebook `mad`), GPTQ `i8a8h` rotado (fwht128), BF16, FP8 E4M3, 4-bit affine `w4nl` (grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (Radiance), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 40 capas y 256 expertos enrutados por capa, además de un tronco denso y expertos compartidos. Incorpora Hyper-Connections (`mix_down`, `mix_up`, `inject_w`), Per-Layer Embeddings (tabla PLE / n-gram) y torres multimodales de visión y vídeo con pesos temporales de parches, `video_token_id` y `mrope_section`. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

La innovación principal de esta ficha es el esquema de cuantización KTQ (Knapsack Trellis Quant): combina cuantización trellis con pasos fraccionarios de 1/8 bpw sobre el codebook `mad` y un solver exacto de programación dinámica tipo knapsack que asigna bitrates por capa y de forma asimétrica entre `gate_up` y `down_proj` a lo largo de la frontera de Pareto calidad-tamaño. En los niveles `m594..m325` se aplica +0,75 bpw adicionales en `down_proj` respecto a `gate_up`; en `m700` los expertos usan K7.0 uniforme. El tronco denso y los expertos compartidos usan GPTQ `i8a8h` rotado con `fwht128` (o BF16 íntegro en `m700`), el LM head usa GPTQ `int8` sin rotar con grupo 128, y las torres multimodales se mantienen en BF16 completo (852 MiB). El PLE se almacena en host RAM (FP8 E4M3, 19,07 GiB; BF16, 38,15 GiB; o `w4nl` 4-bit, 10,73 GiB en la variante `ple4`).

## Capacidades

- Generación de texto y razonamiento multi-paso con modo agéntico.
- Capacidades multimodales: visión y vídeo (torres en BF16 con pesos temporales de parches).
- Soporte de contexto largo: hasta 1M tokens en configuraciones multi-GPU.
- Decodificación especulativa nativa mediante cabezal MTP (revisión 1207 de Alibaba) o drafter DFlash2 de difusión de bloques.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.
- Per-Layer Embeddings (PLE / n-gram) para memoria de contexto eficiente en RAM de host.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a la ventana extendida y a la caché KV `i8` que reduce el consumo de VRAM por token.
- Análisis de vídeo y documentos visuales: las torres de visión y vídeo en BF16 permiten procesar flujos de vídeo con pesos temporales de parches sin cuantización adicional, adecuado para pipelines de inspección o moderación de contenido.
- Agentes autónomos con razonamiento multi-paso: el modo agéntico y el cabezal MTP reducen la latencia de generación en contextos largos (hasta 3x más rápido en TTFT con caché de prefijo caliente a 32K/64K).
- Despliegue en hardware ROCm/RDNA4: es una de las pocas cuantizaciones optimizadas para GPUs AMD RDNA4, útil en entornos sin acceso a CUDA.
- Investigación en cuantización: los múltiples niveles (m700 a m325) con recetas reproducibles permiten estudiar la frontera calidad-tamaño de MoE multimodales.
- Inferencia en estaciones de trabajo con 32 GiB de VRAM: la variante `m464-ple4-mtp` (33,65 GiB en disco, 11,68 GiB de host RAM) cabe en una GPU de 32 GiB con contexto reducido.
- Generación de código y matemáticas: el modelo base Qwen4-35B-A3B está orientado a tareas de razonamiento y código, aunque no hay benchmarks publicados en esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~17,02 GiB por tarjeta en TP2 para `m700-bf16ple-dflash2` hasta ~36-42 GiB en disco según nivel; los pesos en GPU dependen de la edición y del número de tarjetas.
- GPU recomendadas: configuraciones de 32 GiB por tarjeta (TP1 o TP2); el modelo está optimizado para ROCm y RDNA4, aunque no se especifican modelos concretos de GPU.
- Cabe en consumer GPU: sí en GPUs de 32 GiB (por ejemplo, Radeon RX 7900 XTX en RDNA4) con los niveles más comprimidos (`m464-ple4-mtp`, `m325-mtp`); en 16 GiB solo con TP2 y contexto reducido.
- Opciones de despliegue: motor Radiance con plugin `radiance-ktq` (versiones `ktq-2.6.0-r0.6.2+` para `-dflash2`, `r0.6.3+` para `-mtp`, `r0.6.5+` para `-ple4-mtp`). No hay soporte en vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: el cabezal MTP ofrece hasta +25% de mejora sobre DFlash2 en contexto frío de 2K a 200K+ y casi 3x más rápido en TTFT con caché de prefijo caliente a 32K/64K. No se proporcionan cifras absolutas de tokens/segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| keptn/qwen4-35b-a3b-exl3 | 35B (3B activos) | hasta 1M | Apache 2.0 | `.rad` (Radiance) | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | Apache 2.0 | safetensors (BF16) | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B (3B activos) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo base y al drafter DFlash2, ambos referenciados en la model card. No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Formato propietario `.rad`: solo funciona con el motor Radiance y el plugin `radiance-ktq`, lo que limita la portabilidad frente a GGUF o safetensors.
- Dependencia de versiones específicas del plugin (`r0.6.2+`, `r0.6.3+`, `r0.6.5+`): versiones antiguas no cargarán las ediciones `-mtp` o `-ple4-mtp`.
- Tamaño del repositorio: 889,3 GB, lo que exige espacio de almacenamiento considerable para descargar todos los contenedores.
- El PLE se fija en RAM de host (entre 10,73 y 38,15 GiB según variante), por lo que el requisito real de memoria del sistema es mayor que la VRAM.
- La cuantización de expertos enrutados a 3,250 bpw (`m325`) puede degradar la calidad respecto a BF16; no hay benchmarks publicados para cuantificar la pérdida.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el drafter DFlash2 tienen sus propias condiciones que deben verificarse por separado.
- TP2 no es equivalente a TP1 con el doble de VRAM: la replicación de arena de activaciones, contexto del driver, torre de visión, normas y pesos del drafter en ambas tarjetas reduce el presupuesto efectivo de caché KV.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/qwen4-35b-a3b-exl3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
