# Grawnch/Hy4-Flash-NVFP4-Hybrid-Weave

## Resumen

Hy4-Flash-NVFP4-Hybrid-Weave es una cuantización híbrida de precisión mixta del modelo multimodal tencent/Hy4-flash, publicada por el usuario Grawnch. Combina NVFP4 rotado de dos niveles para los expertos enrutados del backbone MoE con una cuantización vectorial 4D VQ-4096 (3.3125 bpw) en el espacio de salida, además de capas densas MLA, shared-expert, embeddings y lm_head en SWZ8_G32 (8.50 bpw). El resultado ocupa 147.83 GB en disco y 83.15 GB en GPU, lo que permite encajar el modelo completo en una única GPU Blackwell RTX PRO 6000 de 96 GB con margen para KV cache y drafter especulativo.

El paquete incluye un drafter especulativo DFly2 recalibrado de 0.85B parámetros, una torre de visión SigLIP2 ViT en BF16 exacto y un componente Engram en fp8_exact mapeado en host. Se distribuye con un runtime universal propietario (wv_universal_runtime 1.5.2) que expone servidores compatibles con OpenAI y Open-WebUI para Linux x86_64 y Windows amd64, con kernels SASS-only para sm_120a.

La relevancia del modelo reside en su estrategia de cuantización: según las métricas del autor, reduce el error de salida del MoE a 0.0329% de Rel-MSE frente al 0.9023% de las cuantizaciones NVFP4 data-free, manteniendo un Top-1 del 95.09% en matemáticas y código sobre el conjunto Blind-Val. Es, por tanto, una propuesta orientada a despliegue de un modelo de 220B activos en hardware Blackwell de gama profesional, no una versión oficial de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (backbone transformer con MLA, shared-expert y vision tower SigLIP2 ViT); cuantizacion hibrida NVFP4 + WV-v6.7 |
| Parametros totales | no disponible (el modelo base tencent/Hy4-flash no detalla el total en la informacion; se indica 220.25B activos) |
| Parametros activos | 220.25B (backbone) + 0.85B (drafter DFly2) |
| Longitud de contexto | no disponible como limite oficial; el runtime se sirve con --max-seq configurable (ejemplo de 8192); se han validado secuencias de 21.606 tokens y prefill hasta 32.768 |
| Tipos de cuantizacion | NVFP4 rotado de dos niveles (4.5000 bpw), 4D VQ-4096 (3.3125 bpw), SWZ8_G32 (8.50 bpw) en capas densas, ViT en BF16 exacto, Engram en fp8_exact; media ponderada 3.9650 bpw en el MoE enrutado |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | no disponible (runtime propietario wv_runtime; repo de 147.8 GB; no se mencionan safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente, tencent/Hy4-flash, es un transformer multimodal con mezcla de expertos (MoE) que emplea atención multi-cabeza latente (MLA) y shared experts, e incorpora una torre de visión SigLIP2 ViT para entrada image-text-to-text. Esta ficha corresponde a una cuantización, no a un reentrenamiento: no se aportan datos sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO del modelo base, por lo que esos datos deben consultarse en la model card de Tencent.

La innovación técnica está en el esquema de compresión. Los expertos "calientes" y las proyecciones de alto jacobiano usan NVFP4 rotado de dos niveles con escalas de bloque UE4M3/16 óptimas en MSE y una escala de experto FP32 potencia de dos exacta dentro de una transformada FWHT-128, lo que elimina subnormales UE4M3 y reduce el error de activación 27.4 veces frente a NVFP4 data-free. Los expertos restantes usan VQ-4096 4D con 16 KB de SMEM, y las capas densas, shared-expert, embeddings y lm_head se mantienen en SWZ8_G32. A esto se añaden parches SVD Top-32 Rank-8 en down_proj y Hessians secuenciales Gate/Up -> Down. El runtime usa TensorCore MMA QMMA.16832.F32.E4M3.E2M1 en sm_120a para prefill y lotes grandes, y una LUT de nibbles en registros con __dp4a (cero SMEM) para decodificación M < 16. Incluye decodificación especulativa con drafter DFly2 y verificación SAM con paridad greedy 96/96.

## Capacidades

- Generación de texto conversacional multi-turno a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Razonamiento matemático y generación de código, con métricas medidas específicas en los conjuntos Blind-Val de matemáticas y código.
- Comprensión de imágenes mediante la torre SigLIP2 ViT en BF16 exacto.
- Decodificación especulativa integrada (DFly2) con verificación SAM, que acelera la generación sin degradar la paridad greedy.
- Recuperación de información en contextos largos: se reporta un 100% (3/3) en una prueba multi-needle de 21.606 tokens.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo de 220B activos en una sola GPU: gracias a sus 83.15 GB en GPU y 147.83 GB en disco, encaja en una RTX PRO 6000 de 96 GB con unos 16 GiB de margen para KV cache, lo que permite servir un modelo de gran escala sin clúster multi-GPU.
- Asistentes con entrada visual: la torre SigLIP2 ViT en BF16 exacto permite construir interfaces de chat que acepten capturas, diagramas o documentos escaneados junto con texto, manteniendo la calidad de percepción sin cuantizar.
- Generación de código asistida en producción: el modelo alcanza 95.09% de Top-1 en el conjunto de matemáticas y código y 55.26 tok/s en decodificación especulativa para código, adecuado para autocompletado o revisión en pipelines de CI/CD con latencia interactiva.
- Procesamiento de documentos largos: con prefill sostenido de 1700.9 tok/s a 8192 tokens y 1327.5 tok/s a 32768, es viable resumir o extraer información de expedientes extensos en una sola pasada.
- Análisis de código y matemáticas en lote: con decodificación batcheada de 111.0 tok/s a B=4, 165.4 a B=8 y 233.8 a B=16, resulta adecuado para tareas de evaluación masiva, generación de tests o resolución de problemas en cola.
- Servicio compatible con OpenAI y Open-WebUI: el runtime qfn_sm120_unified expone una API compatible con OpenAI, lo que facilita integrarlo como backend en herramientas existentes sin adaptadores propios.
- Investigación en cuantización: el paquete incluye logits de referencia BF16 y métricas de KLD y Top-1 sobre Blind-Val, lo que lo convierte en un banco de pruebas reproducible para estudiar el impacto de esquemas NVFP4 híbridos.

## Benchmarks y rendimiento

Calidad frente a la referencia BF16 fp8_exact (medida por el autor sobre Blind-Val):

| Split | Tokens | PPL BF16 | PPL WV-v6.7 (delta) | KLD | Top-1 | Top-5 |
|---|---|---|---|---|---|---|
| Blind-Val 2K overall | 16376 | 13.4214 | 11.9456 (-1.4758) | 0.22712 | 90.413% | 97.869% |
| 2K WikiText-2 prose | 4094 | 29.2581 | 24.7954 (-4.4627) | 0.25598 | 87.396% | 97.875% |
| 2K código held-out | 4094 | 40.1816 | 34.3671 (-5.8146) | 0.53013 | 83.317% | 94.797% |
| 2K matemáticas/código autogenerado | 8188 | 5.1584 | 4.8883 (-0.2701) | 0.07413 | 95.09% | 99.402% |
| Blind-Val 8K overall | 16382 | 34.8908 | 30.8164 (-4.0744) | 0.34514 | 84.538% | 97.168% |

Rendimiento medido en RTX PRO 6000 (sm_120a) con runtime v1.5.2:

| Métrica | Contexto / lote | Resultado |
|---|---|---|
| Paridad greedy DFly2 + SAM | B=1 | 96/96 (100%) + 64/64 CUDA Graph exacto |
| Decodificación simple M=1 | B=1 | 47.93 tok/s |
| Decodificación especulativa | B=1 | código 55.26, matemáticas 65.44, json 63.79, prosa 55.16 tok/s |
| Decodificación batcheada | B=4 / B=8 / B=16, 2K ctx | 111.0 / 165.4 / 233.8 tok/s |
| Prefill S=512 | 512 tokens | 1983.1 tok/s (258.18 ms) |
| Prefill S=2048 | 2048 tokens | 1915.4 tok/s (1069.23 ms) |
| Prefill S=8192 | 8192 tokens | 1700.9 tok/s (4816.28 ms) |
| Prefill S=32768 | 32768 tokens | 1327.5 tok/s (24684.10 ms) |
| Multi-needle 21.606 tokens | — | 3/3 (100%); prefill 37.6369 s, decode 49.3 (dato truncado en la fuente) |

Comparativa de esquemas de cuantización (según el autor):

| Checkpoint | BPW MoE | Backbone GPU | Disco total | Encaje en 96 GB | Rel-MSE MoE | Top-1 Blind-Val 2K |
|---|---|---|---|---|---|---|
| NVFP4 data-free (AngelSlim/Avifenesh/atakans) | 4.500 | ~95-100 GB | 159.6-164.7 GB | Ajustado / OOM con KV y drafter | 0.9023% | < 94% |
| Hy4-Flash-WV-NVFP4-Hybrid-SM120 (este) | 3.9650 | 83.15 GB | 147.83 GB | Sí, ~16+ GiB libres | 0.0329% | 95.09% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 83.15 GB para el backbone en GPU, más KV cache y drafter; el autor indica unos 16 GiB de margen en una GPU de 96 GB con --max-seq 8192. El ejemplo de CLI permite fijar --vram-budget-gb 12.0 con --offload-cold, lo que sugiere modos con descarga parcial a host.
- GPU recomendadas: RTX PRO 6000 (Blackwell, sm_120a) es el objetivo validado. El runtime declara soporte sm_80 a sm_120a, pero los kernels SASS-only de esta cuantización están compilados para sm_120a.
- GPU de consumo: no cabe en tarjetas consumer de 24-48 GB en configuración completa; el repo ocupa 147.8 GB en disco y el backbone 83.15 GB en GPU.
- Opciones de despliegue: runtime propietario wv_universal_runtime 1.5.2 (pip install desde Grawnch/wv-runtime-binaries, luego python -m wv_runtime.serve), con servidores compatibles con OpenAI y Open-WebUI en Linux x86_64 y Windows amd64. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1983.1 tok/s a 512 tokens y 1327.5 tok/s a 32768; decodificación de 47.93 tok/s en modo simple y hasta 65.44 tok/s en matemáticas con especulación; 233.8 tok/s en lote de 16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash-NVFP4-Hybrid-Weave (este) | 220.25B activos + 0.85B drafter | configurable en runtime; validado hasta 32K en prefill | NVFP4 + VQ-4096 + SWZ8_G32 (3.9650 bpw MoE) | tencent-hy-license | Hugging Face, runtime propietario |
| NVFP4 data-free de AngelSlim / Avifenesh / atakans | mismo modelo base | no disponible | NVFP4 4.5000 bpw | según autor original | Hugging Face |
| tencent/Hy4-flash (BF16) | 220.25B activos | no disponible | BF16 | tencent-hy-license | Hugging Face |

La comparación con alternativas de otros fabricantes (por ejemplo, modelos MoE de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización no oficial: no la publica Tencent y no cuenta con validación del equipo del modelo base.
- Dependencia de hardware muy específica: los kernels son SASS-only para sm_120a (Blackwell). En GPUs anteriores el rendimiento o la compatibilidad no están garantizados pese a la horquilla sm_80-sm_120a del runtime.
- Runtime propietario y de un solo autor: no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integración en infraestructuras estándar.
- Licencia tencent-hy-license: es necesario revisar el archivo LICENSE del repo para confirmar condiciones de uso comercial, redistribución y obligaciones de atribución.
- Riesgo de alucinación: inherente al modelo base; las métricas de KLD (0.07413 en matemáticas/código, 0.53013 en código held-out) indican divergencia respecto a BF16 que puede acumularse en generaciones largas.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe ni sobre calidad fuera del inglés.
- Contexto máximo oficial no declarado: las pruebas llegan a 21.606 tokens y 32.768 en prefill, pero el límite de entrenamiento del modelo base no se especifica.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Madurez: el repo tiene 363 descargas y 0 likes, creado en noviembre de 2026 y actualizado en diciembre de 2026; conviene tratarlo como artefacto experimental y validar en el caso de uso concreto antes de producción.
- El dato de latencia de decodificación en la prueba multi-needle aparece truncado en la fuente ("decode = 49.3"), por lo que no puede citarse con unidad fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Hy4-Flash-NVFP4-Hybrid-Weave
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Logits de referencia BF16: https://huggingface.co/Grawnch/Hy4-Flash-BF16-Reference-Logits
- Binarios del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries
- Licencia: LICENSE dentro del repositorio del modelo
