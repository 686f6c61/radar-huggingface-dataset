# indiosingrasia/Muse-Spark-Open-SlimMoE-158B-A23.8B-v1

## Resumen

Muse-Spark-Open-SlimMoE-158B-A23.8B-v1 es una variante "adelgazada" (width-slimmed) y destilada del modelo MoE multimodal Muse-Spark-Open-816B-A42B-NVFP4 de Meta, publicada por el usuario indiosingrasia en formato GGUF. El objetivo declarado es comprimir un modelo de 816B parámetros hasta 158,43B totales con aproximadamente 23,8B parámetros activos por token, preservando los 256 expertos enrutados y el router Top-8 nativo en las 62 capas, para poder ejecutarlo en estaciones de trabajo de memoria unificada de 96-128 GB.

El modelo mantiene la arquitectura `muse-spark` original (GQA 128Q/16KV×64 con `attn_gate`, 46 capas SWA de 2048 y 16 capas Full NoPE, ventana máxima de 1.048.576 tokens), con expertos SwiGLU reducidos de 4.096 a 704 dimensiones (ratio 5,82:1) y empaquetados en MXFP4. Se publica junto con un `mmproj-Q8_0.gguf` externo de 2,03 GiB para visión zero-shot y es bilingüe inglés/español.

Es relevante porque documenta una metodología completa de compresión de modelos MoE masivos para hardware de consumo (pruning estructurado, destilación KL@2048, cuantización MXFP4, decodificación especulativa DFlash2 sobre Vulkan), con scripts reproducibles y parches de `llama.cpp` publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse-spark` (`LLM_ARCH_MUSE_SPARK`), MoE con 62 capas, todas MoE, 0 capas densas, 0 expertos compartidos |
| Parametros totales | 158,43B (5,18B dense + MoE); torre de texto; 5,18× menor que el modelo base de 820,0B |
| Parametros activos | ~23,8B por token (19,47B dense + 4,29B MoE) |
| Longitud de contexto | 1.048.576 tokens (NIAH 9/9 probado hasta 8K) |
| Tipos de cuantizacion | MXFP4 nativo para expertos MoE, Q8_0 para tensores críticos, Q5_K_M para proyecciones de atención y `token_embd`; `mmproj-Q8_0.gguf` para visión |
| Idiomas soportados | en, es |
| Licencia | `muse-model-license` (licencia `other`) |
| Formato de pesos | GGUF (librería `gguf`), más `mmproj` externo para visión |

Otros datos: 256 expertos enrutados SwiGLU Top-8 con dimensión 704 (frente a 4.096 del original), bottleneck latente MoE `pre/post_expert_proj` 8192↔4096, hidden 8.192, vocabulario 202.048, `softcap=20`, `output_multiplier`, `residual_gate` e `InputScaledRMSNorm` intactos.

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado del `meta-models/Muse-Spark-Open-816B-A42B-NVFP4`. Conserva las 62 capas MoE con 256 expertos enrutados y router Top-8 nativo, y aplica un adelgazamiento de anchura (width-slimming) de ratio 5,82:1 sobre cada experto (4.096 → 704) con compensación Ridge de Pre-RMSNorm en forma cerrada. Los expertos se empaquetan en MXFP4 nativo (OCP 4-bit), los 124 tensores `ffn_latent_{down,up}`, 62 `attn_gate` y `output.weight` se protegen en Q8_0, y las proyecciones de atención y embeddings se cuantizan a Q5_K_M con una imatrix bilingüe de 141 chunks (72,3K tokens, 0% solapamiento canary).

El proceso de curación (healing) consistió en una única época de 128 pasos de destilación on-policy `KL@2048` frente a logits Top-64 del profesor de 816B, incluyendo un 25% de trazas de razonamiento bilingües `to=self`/`to=user` sin truncado. La decodificación especulativa usa parches `DFlash2` sobre `llama.cpp` Vulkan, con un borrador `RadixArk Q4_0` (headroom de memoria de ~4 GiB). El proyecto incluye kernels HIP personalizados para RDNA 3.5.

## Capacidades

- Generación de texto conversacional con plantilla de chat `muse-spark.jinja` embebida (`--jinja`).
- Razonamiento multi-paso con trazas `to=self`/`to=user` (etiquetas think).
- Visión zero-shot mediante el `mmproj-Q8_0.gguf` externo (2,03 GiB, sin coste si se omite).
- Capacidad multimodal imagen-texto (`pipeline_tag: image-text-to-text`).
- Bilingüe inglés/español.
- Contexto largo de hasta 1.048.576 tokens, con patrón híbrido SWA (46 capas de 2048) + Full NoPE (16 capas).
- Decodificación especulativa compatible con parches `DFlash2` en `llama.cpp` Vulkan.
- Capacidad de audio heredada del modelo base, pero descrita como experimental/degradada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multilingüe: conversaciones multi-turno en inglés y español con contexto largo (hasta 1M tokens nominales), aprovechando la ventana SWA+NoPE para mantener coherencia en hilos extensos.
- Asistente multimodal de escritorio: análisis de capturas, diagramas o documentos escaneados mediante el `mmproj-Q8_0.gguf` en una estación de trabajo con 96-128 GB de memoria unificada.
- Generación y revisión de código en local: despliegue con `llama.cpp` en GPU consumer o iGPU RDNA 3.5, con prefill de 356 t/s a `pp2048 -ub 2048`, adecuado para autocompletado y revisión interactiva.
- Razonamiento documental de contexto largo: resumen y QA sobre contratos o informes extensos gracias a la ventana de 1M tokens y al patrón híbrido de atención.
- Investigación en compresión de modelos: base reproducible para estudiar width-slimming, destilación KL y cuantización MXFP4, con scripts y parches publicados.
- Despliegue en rigs híbridos GPU+RAM: escenarios donde no cabe un modelo de 158B en VRAM dedicada pero sí repartido entre GPU y RAM del sistema.
- Evaluación de decodificación especulativa: banco de pruebas para medir el impacto de `DFlash2` y borradores `RadixArk Q4_0` en throughput de decode.

## Benchmarks y rendimiento

Datos de calidad y rendimiento publicados en la model card (sin comparativa directa con otros modelos):

| Metrica | Q8_0 (512 / 2048) | Q5_K_M u otra variante | Notas |
|---|---|---|---|
| Cross-entropy | 2,6908 / 2,5187 | no disponible | Evaluado a 512 y 2048 tokens |
| Perplejidad | 14,74 / 12,41 | no disponible | Evaluado a 512 y 2048 tokens |
| Prefill (`pp2048 -ub 2048`) | 356,0 t/s | no disponible | Strix Halo Vulkan |
| Decode (solo) | 8,35 t/s | no disponible | Strix Halo Vulkan |
| NIAH | 9/9 hasta 8K | — | Contexto máximo nominal 1.048.576 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 85,40-89,22 GiB en disco (4,63-4,84 bpw); 90,2 GiB en GPU completa, 94,2 GiB con RadixArk, esqueleto de 21,27 GiB.
- GPU recomendadas: estaciones con 96-128 GB de memoria unificada (p. ej. Strix Halo con Vulkan) o rigs híbridos GPU + RAM; también GPUs consumer de gran VRAM combinadas con RAM del sistema.
- Cabe en GPU consumer: sí, en configuraciones de memoria unificada o híbridas; no en una RTX 4090 de 24 GB en solitario.
- Opciones de despliegue: `llama.cpp` (con parches Vulkan y `DFlash2`), kernels HIP para RDNA 3.5; vLLM, Ollama y TGI no están mencionados en la información disponible.
- Latencia y throughput: prefill 356,0 t/s y decode 8,35 t/s en Strix Halo Vulkan con `pp2048 -ub 2048`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Spark-Open-SlimMoE-158B-A23.8B-v1 | 158,43B / ~23,8B | 1.048.576 | muse-model-license | GGUF en HF |
| Muse-Spark-Open-816B-A42B-NVFP4 (base) | 820,0B / ~44,4B | 1.048.576 | muse-model-license | NVFP4 en HF |
| Ergo-158B-A27.5B-SlimMoE-v4.1 | 158B / 27,5B | no disponible | no disponible | GitHub |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La capacidad de audio del modelo base está degradada/experimental en esta variante.
- La visión depende de un `mmproj` externo no modificado; sin él, el modelo es solo texto.
- La licencia `muse-model-license` es `other`; deben revisarse las restricciones de uso comercial en `LICENSE.md` antes de producción.
- El modelo es un derivado destilado y adelgazado, por lo que su calidad puede ser inferior a la del profesor de 816B; no hay benchmarks estándar publicados que lo confirmen.
- El contexto máximo nominal es 1.048.576, pero la validación NIAH solo cubre hasta 8K; el rendimiento más allá no está verificado.
- El modelo está orientado a hardware de memoria unificada o híbrido; en GPUs dedicadas de menor VRAM requerirá partición con RAM y mayor latencia.
- El recuento de parámetros no está verificado por la plataforma y no debe usarse para inferir tamaño de pesos o VRAM.
- Solo se soportan inglés y español; otros idiomas pueden degradarse.
- Riesgo de alucinación y sesgos: no hay información específica publicada.

## Enlaces

- Hugging Face: https://huggingface.co/indiosingrasia/Muse-Spark-Open-SlimMoE-158B-A23.8B-v1
- Modelo base: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B-NVFP4
- Repositorio del proyecto: https://github.com/indiosingrasiaML/Muse-Spark-Open-158B-SlimMoE
- Metodología previa (Ergo-158B-SlimMoE): https://github.com/indiosingrasiaML/Ergo-158B-SlimMoE
