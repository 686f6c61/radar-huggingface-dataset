# Grawnch/Hy4-Flash-NVFP4-Hybrid-Weave

## Resumen

Hy4-Flash-NVFP4-Hybrid-Weave es una cuantización híbrida del modelo multimodal tencent/Hy4-flash, publicada por el usuario Grawnch. Combina NVFP4 rotado de dos niveles para los expertos enrutados del MoE con una técnica propietaria denominada WV-v6.7 (cuantización vectorial 4D VQ-4096 en espacio de salida) y mantiene en BF16 exacto la torre de visión SigLIP2, además de un drafter especulativo DFly2 recalibrado. El resultado es un checkpoint de 147,8 GB que cabe en una única GPU Blackwell de 96 GB (RTX PRO 6000, sm_120a) con margen para KV cache, algo que las cuantizaciones NVFP4 estándar no logran sin OOM.

El modelo base es un MoE de 220,25B parámetros activos con capacidades image-text-to-text, y esta versión añade decodificación especulativa cerrada y servidores OpenAI/Open-WebUI empaquetados para Linux x86_64 y Windows amd64 mediante el runtime universal wv_runtime. La relevancia actual reside en que demuestra que una cuantización por debajo de 4 bpw puede reducir el error de salida del MoE un 27,4x respecto a NVFP4 data-free, manteniendo paridad greedy del 100% frente a la referencia BF16.

La licencia es tencent-hy-license (no comercial estándar, requiere revisión), y el pipeline declarado es image-text-to-text. No se dispone de información sobre idiomas soportados ni de benchmarks estándar tipo MMLU o HumanEval en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (base tencent/Hy4-flash) con torre de visión SigLIP2 y drafter especulativo DFly2 |
| Parametros totales | no disponible (el modelo base se describe como 220,25B activos) |
| Parametros activos | 220,25B (modelo base) + 0,85B drafter DFly2 |
| Longitud de contexto | 32.768 tokens verificados en prefill; servidor configurable (ejemplo con --max-seq 8192) |
| Tipos de cuantizacion | NVFP4 rotado de dos niveles (4,5 bpw) + VQ-4096 4D (3,3125 bpw) + SWZ8_G32 (8,5 bpw) en capas densas; BF16 en ViT; fp8_exact en Engram |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | custom (runtime wv_runtime v1.5.11+, wheel universal sm_80–sm_120a) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento, no un modelo entrenado desde cero. Sobre la arquitectura MoE del base Hy4-flash se aplican tres esquemas de compresión según la sensibilidad de cada capa: los expertos enrutados en caliente y las proyecciones de alto jacobiano usan NVFP4 rotado de dos niveles con escalas de bloque UE4M3/16 y escala de experto FP32 potencia de 2 exacta en dominio FWHT-128, lo que elimina subnormales UE4M3 y reduce el error de activación; el resto de expertos emplea VQ-4096 4D (3,3125 bpw) con Hessians secuenciales Gate/Up -> Down y parches SVD rank-8 en down_proj; y las capas densas MLA, shared-expert, embed_tokens y lm_head se mantienen en SWZ8_G32 (8,5 bpw). La torre de visión SigLIP2 permanece en BF16 exacto y el módulo Engram en fp8_exact con mmap en host.

El runtime usa instrucciones nativas Blackwell QMMA.16832.F32.E4M3.E2M1 en TensorCores para prefill y verificación especulativa (M >= 16), y un decodificador de nibble LUT con __dp4a en registros sin SMEM para buckets de decode M < 16, logrando paridad de 0 ULP. El drafter DFly2 de 0,85B se recalibra en bucle cerrado junto con SAM (speculative acceptance matching) para garantizar paridad greedy 96/96 y 64/64 con CUDA Graph. No se documentan datos de entrenamiento del modelo base ni composición del dataset en la información disponible.

## Capacidades

- Generación de texto multimodal imagen-texto según el pipeline declarado (image-text-to-text).
- Razonamiento y código: la model card reporta top-1 del 95,09% en Blind-Val 2K math/code y 83,317% en código held-out.
- Decodificación especulativa con drafter DFly2 y verificación SAM, con paridad greedy exacta frente a la referencia BF16.
- Soporte de contexto largo verificado hasta 32.768 tokens en prefill, con prueba multi-needle de 21.606 tokens con recall 3/3.
- Servidores OpenAI-compatible y Open-WebUI empaquetados para Linux y Windows.
- Capacidades de tool calling, agentes o multilingüismo: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue en una única GPU Blackwell de 96 GB: el checkpoint de 83,15 GB de backbone permite servir el MoE completo con KV cache y drafter en una RTX PRO 6000, evitando configuraciones multi-GPU para prototipos y entornos de investigación.
- Inferencia de código en producción: con 55,26 tok/s en decodificación especulativa para código y top-1 del 83,317% en código held-out, es adecuado para autocompletado y generación en pipelines CI/CD donde la fidelidad frente a BF16 importa.
- Razonamiento matemático interactivo: 65,44 tok/s en decodificación especulativa para matemáticas y 95,09% top-1 en math/code permiten asistentes de resolución paso a paso con latencia baja.
- Análisis de documentos largos con imagen: la ventana de 32K verificada y la torre SigLIP2 en BF16 exacto permiten procesar informes escaneados, tablas y capturas junto con texto extenso en una sola pasada.
- Atención al cliente multi-turno: el prefill de 1.983 tok/s a 512 tokens y 1.700 tok/s a 8K soporta conversaciones con historial largo sin degradación severa de latencia.
- Evaluación de cuantizaciones: sirve como referencia práctica para comparar NVFP4 estándar frente a esquemas híbridos, con métricas de KLD y rel-MSE publicadas frente a logits BF16.
- Generación de JSON estructurado: 63,79 tok/s en decodificación especulativa para JSON lo hace viable para extracción de datos y APIs con salida estructurada.

## Benchmarks y rendimiento

Rendimiento medido en RTX PRO 6000 (sm_120a), runtime v1.5.2:

| Metrica | Contexto / lote | Resultado |
|---|---|---|
| Paridad greedy DFly2 + SAM | B=1 | 96/96 (100%) + 64/64 CUDA Graph exacto |
| Decode simple M=1 | B=1 | 47,93 tok/s |
| Decode especulativo (código) | B=1 | 55,26 tok/s |
| Decode especulativo (matemáticas) | B=1 | 65,44 tok/s |
| Decode especulativo (JSON) | B=1 | 63,79 tok/s |
| Decode especulativo (prosa) | B=1 | 55,16 tok/s |
| Decode batcheado | B=4 / B=8 / B=16 (2K ctx) | 111,0 / 165,4 / 233,8 tok/s |
| Prefill S=512 | 512 tokens | 1.983,1 tok/s (258,18 ms) |
| Prefill S=2048 | 2.048 tokens | 1.915,4 tok/s (1.069,23 ms) |
| Prefill S=8192 | 8.192 tokens | 1.700,9 tok/s (4.816,28 ms) |
| Prefill S=32768 | 32.768 tokens | 1.327,5 tok/s (24.684,10 ms) |
| Multi-needle 21.606 tokens | recall exacto | 3/3 (100%), decode 49,3 tok/s, tau medio 5,222 |

Calidad frente a referencia BF16 fp8_exact (Blind-Val 2K, 16.376 tokens): PPL 11,9456 frente a 13,4214 BF16, KLD 0,22712, top-1 90,413%, top-5 97,869%. En math/code autogenerado: PPL 4,8883, KLD 0,07413, top-1 95,09%. En 8K: PPL 30,8164, KLD 0,34514, top-1 84,538%. Error rel-MSE del MoE 0,0329% frente a 0,9023% de NVFP4 data-free (27,4x menor).

## Requisitos de hardware

- VRAM: backbone de 83,15 GB (77,44 GiB); disco total 147,83 GB incluyendo Engram; margen de KV de aproximadamente 16 GiB en GPU de 96 GB.
- GPU recomendada: RTX PRO 6000 Blackwell (sm_120a) de 96 GB, único hardware verificado.
- El runtime declara soporte sm_80–sm_120a, pero las métricas publicadas solo cubren sm_120a; en consumer GPU (RTX 4090, 24 GB) no cabe el backbone completo.
- Despliegue: runtime wv_runtime v1.5.11+ vía pip, servidores OpenAI y Open-WebUI integrados; opción --offload-cold y --vram-budget-gb 12.0 para presupuestos reducidos.
- Latencia y throughput: ver tabla de benchmarks; prefill de 1.327 tok/s a 32K y decode especulativo de 55-65 tok/s según dominio.

## Comparativa con modelos similares

| Checkpoint | BPW MoE | Backbone GPU | Disco total | Cabe en 96 GB | Rel-MSE MoE | Top-1 math/code 2K |
|---|---|---|---|---|---|---|
| AngelSlim / Avifenesh / atakans NVFP4 | 4,500 | ~95-100 GB | 159,6-164,7 GB | Ajustado / OOM con KV y drafter | 0,9023% | < 94% |
| Hy4-Flash-WV-NVFP4-Hybrid-SM120 (este) | 3,965 | 83,15 GB | 147,83 GB | Sí, ~16 GiB KV | 0,0329% | 95,09% |

No se dispone de comparación con otros modelos base de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo verificado en sm_120a (Blackwell); el resto de arquitecturas del runtime no tienen métricas publicadas, por lo que el rendimiento en sm_80-sm_100 es incierto.
- Licencia tencent-hy-license: requiere revisión legal antes de uso comercial; no es una licencia open source estándar.
- El checkpoint depende de un runtime propietario (wv_runtime) y de pesos en formato custom, lo que limita la portabilidad frente a safetensors o GGUF.
- El modelo base es un MoE de 220B activos: no cabe en GPU de consumo y exige hardware de centro de datos.
- No se documentan idiomas soportados ni evaluación multilingüe, por lo que el comportamiento fuera de inglés es desconocido.
- Riesgo de alucinación inherente al modelo base; la cuantización introduce KLD de 0,227 en 2K y 0,345 en 8K frente a BF16, con degradación creciente en contextos largos (top-1 baja a 84,538% en 8K).
- La paridad greedy del 100% se mide con el drafter DFly2 y SAM activos; desactivarlos puede alterar la fidelidad.
- No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Hy4-Flash-NVFP4-Hybrid-Weave
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Logits de referencia BF16: https://huggingface.co/Grawnch/Hy4-Flash-BF16-Reference-Logits
- Runtime universal: https://huggingface.co/Grawnch/wv-runtime-binaries
