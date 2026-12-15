# Grawnch/Hy4-Flash-WV-NVFP4-Hybrid-SM120

## Resumen

Hy4-Flash-WV-NVFP4-Hybrid-SM120 es un checkpoint cuantizado de forma híbrida del modelo multimodal tencent/Hy4-flash, publicado por el usuario Grawnch. Combina cuantización NVFP4 rotada de dos niveles con una técnica propietaria denominada WV-v6.7 (Weave) para comprimir el backbone MoE del modelo base (220,25B parámetros activos según la model card) hasta 3,9650 bpw en los expertos enrutados, manteniendo el tower de visión SigLIP2 en BF16 exacto y un componente Engram en fp8_exact mapeado en memoria del host.

El paquete está orientado exclusivamente a GPUs Blackwell con capacidad de cómputo SM120a (por ejemplo, RTX PRO 6000), e incluye un runtime universal propio (wv_runtime v1.5.24) con servidores compatibles con OpenAI y Open-WebUI, además de un drafter especulativo DFly2 de 0,85B parámetros recalibrado en bucle cerrado. Su relevancia radica en que reduce el peso en disco a 147,83 GB y el backbone en GPU a 83,15 GB, permitiendo ejecutar un modelo multimodal de gran tamaño en una única GPU de 96 GB con margen para KV cache, algo que las cuantizaciones NVFP4 estándar de la misma familia no consiguen.

La ficha se basa únicamente en la información de la model card y los metadatos de Hugging Face; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (modelo base tencent/Hy4-flash) con vision tower SigLIP2 ViT, modulo Engram y drafter especulativo DFly2 |
| Parametros totales | no disponible (la model card indica 220,25B activos y 0,85B del drafter DFly2) |
| Parametros activos | 220,25B (segun model card) |
| Longitud de contexto | Hasta 32.768 tokens verificados en prefill; max-seq configurable en runtime (ejemplo con 8192) |
| Tipos de cuantizacion | Hibrida: NVFP4 rotada de dos niveles (4,5000 bpw), 4D VQ-4096 MODE3 (3,3125 bpw), SWZ8_G32 (8,50 bpw) en capas densas MLA, shared-expert, embed_tokens y lm_head; BF16 exacto en SigLIP2 ViT; fp8_exact en Engram |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (license: other) |
| Formato de pesos | Formato propietario del runtime Weave (wv_runtime); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Tencent (familia Hunyuan) con un tower de visión SigLIP2 ViT. Sobre ese base, este checkpoint aplica una cuantizacion post-entrenamiento híbrida: los expertos enrutados usan NVFP4 rotada de dos niveles con escalas de bloque UE4M3/16 y escala de experto en FP32 dentro de dominio FWHT-128 con transformación Snake P_pi, mientras que proyecciones de alto Jacobiano y expertos calientes se complementan con 4D VQ-4096 (3,3125 bpw), parches SVD de rango 8 en down_proj (Top-32), Hessians secuenciales Gate/Up -> Down y SWZ8_G32 en capas densas. El objetivo declarado es evitar la degradación de activaciones en 4 bits (W-NVFP4 / A8) y reducir el error de salida de activación 27,4 veces respecto a NVFP4 sin datos.

El runtime aprovecha instrucciones nativas sm_120a QMMA.16832.F32.E4M3.E2M1 en prefill y verificación especulativa con M >= 16, y un kernel register nibble-LUT __dp4a sin SMEM para decodificación con M < 16. Incorpora además decodificación especulativa con DFly2 (0,85B, recalibrado en bucle cerrado) y paridad greedy verificada 96/96 frente a M=1. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text).
- Procesamiento de imagen y texto combinados mediante el tower SigLIP2 ViT en BF16 exacto.
- Razonamiento matemático y generación de código, con métricas específicas publicadas para ambos dominios.
- Decodificación especulativa integrada (DFly2 + SAM) con paridad greedy exacta.
- Recuperación de contexto largo: recall exacto 3/3 en prueba multi-needle de 21.606 tokens.
- Servidores compatibles con API OpenAI y Open-WebUI mediante wv-serve.
- Capacidades de tool calling, agentes y multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal en producción sobre una única GPU de 96 GB: el checkpoint cabe en una RTX PRO 6000 con unos 16 GiB de margen para KV cache, lo que permite servir imagen+texto sin infraestructura multi-GPU.
- Generación de código asistida: con 55,26 tok/s en decodificación especulativa para código y 95,09% Top-1 en Blind-Val Math/Code, es adecuado para autocompletado y revisión de código en IDE o pipelines de CI.
- Razonamiento matemático en lote: 65,44 tok/s en decodificación especulativa para matemáticas y prefill de 1.915 tok/s a 2K permiten procesar lotes de problemas con latencia controlada.
- Análisis de documentos largos: el recall exacto 3/3 a 21.606 tokens y el prefill de 1.327 tok/s a 32K lo hacen apto para resumen y QA sobre contratos o informes extensos.
- Atención al cliente multimodal: conversaciones multi-turno con entrada de imagen (capturas, fotos de producto) usando el tower SigLIP2 y contexto configurable hasta 8K o más.
- Servicio batch de alta concurrencia: con 233,8 tok/s a B=16 y 2K de contexto, es viable para tareas de clasificación, extracción JSON (63,79 tok/s) y generación de resúmenes en cola.
- Despliegue en estaciones de trabajo Windows o Linux: el runtime wv-serve es multiplataforma (Linux x86_64 y Windows amd64), útil para entornos de desarrollo locales con GPU Blackwell.

## Benchmarks y rendimiento

Calidad frente a referencia BF16 fp8_exact (Gate 1):

| Split Blind-Val | Tokens | PPL BF16 | PPL WV-v6.7 | KLD | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| 2K Overall (B=1) | 16376 | 13,4214 | 11,9456 | 0,22712 | 90,413% | 97,869% |
| 2K Overall (mb=8) | 16376 | 13,2992 | 11,9456 | 0,23359 | 90,223% | 97,869% |
| 2K WikiText-2 Prose | 4094 | 29,2581 | 24,7954 | 0,25598 | 87,396% | 97,875% |
| 2K Held-Out Code | 4094 | 40,1816 | 34,3671 | 0,53013 | 83,317% | 94,797% |
| 2K Self-Gen Math/Code | 8188 | 5,1584 | 4,8883 | 0,07413 | 95,09% | 99,402% |
| 8K Overall (WT2 test) | 16382 | 34,8908 | 30,8164 | 0,34514 | 84,538% | 97,168% |

Rendimiento medido en RTX PRO 6000 (sm_120a), runtime v1.5.2:

| Metrica | Contexto / Batch | Resultado |
|---|---|---|
| Paridad greedy DFly2 + SAM | B=1 | 96/96 (100%) + 64/64 CUDA Graph exacto |
| Decode M=1 plano | B=1 | 47,93 tok/s |
| Decode especulativo | B=1 | code 55,26; math 65,44; json 63,79; prose 55,16 tok/s |
| Decode batcheado | B=4 / B=8 / B=16 (2K) | 111,0 / 165,4 / 233,8 tok/s |
| Prefill S=512 | 512 tokens | 1983,1 tok/s (258,18 ms) |
| Prefill S=2048 | 2048 tokens | 1915,4 tok/s (1069,23 ms) |
| Prefill S=8192 | 8192 tokens | 1700,9 tok/s (4816,28 ms) |
| Prefill S=32768 | 32768 tokens | 1327,5 tok/s (24684,10 ms) |
| Multi-needle 21.606 tokens | — | recall 3/3 (100%), prefill 37,6369 s, decode 49,3 tok/s, mean tau 5,222 |

Comparativa de cuantizaciones (mismos pesos base):

| Checkpoint | BPW MoE | Backbone GPU | Disco total | Error rel-MSE MoE | Top-1 Math/Code |
|---|---:|---:|---:|---:|---:|
| NVFP4 estándar (AngelSlim/Avifenesh/atakans) | 4,500 | ~95-100 GB | 159,6-164,7 GB | 0,9023% | < 94% |
| Hy4-Flash-WV-NVFP4-Hybrid-SM120 | 3,9650 | 83,15 GB | 147,83 GB | 0,0329% | 95,09% |

## Requisitos de hardware

- VRAM estimada: backbone en GPU 83,15 GB (77,44 GiB) más KV cache; la model card indica ~16 GiB de margen en una GPU de 96 GB. El runtime admite --vram-budget-gb (ejemplo con 12,0 GB y --offload-cold).
- GPU recomendadas: RTX PRO 6000 (96 GB, sm_120a) es la plataforma verificada. El runtime declara soporte sm_70 y sm_75..sm_120a, pero las instrucciones QMMA nativas y el etiquetado SM120 apuntan a Blackwell como objetivo principal.
- GPU de consumo: no disponible; el tamaño del backbone (83,15 GB) impide su ejecución en GPUs de consumo actuales.
- Opciones de despliegue: runtime propietario wv-serve (wv_runtime v1.5.24) con servidores OpenAI y Open-WebUI; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no es GGUF ni safetensors estándar.
- Latencia y throughput: ver tabla de benchmarks (47,93 tok/s en decode M=1; hasta 233,8 tok/s en B=16; prefill de 1.983 tok/s a 512 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash-WV-NVFP4-Hybrid-SM120 | 220,25B activos (base) | hasta 32K verificado | Top-1 90,4% (2K overall), 95,09% math/code | tencent-hy-license | HF, runtime Weave |
| NVFP4 estándar de Hy4-flash (AngelSlim/Avifenesh/atakans) | mismos pesos base | no disponible | Top-1 < 94% math/code, rel-MSE 0,9023% | no disponible | HF |
| tencent/Hy4-flash (BF16 original) | 220,25B activos | no disponible | referencia de calidad (ceiling 93,03% Top-1 en 2K) | tencent-hy-license | HF |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Restricción de hardware severa: requiere GPU Blackwell sm_120a para el rendimiento declarado; el etiquetado "SASS-only" sugiere que no hay fallback portable a otras arquitecturas.
- Licencia tencent-hy-license (license: other): es necesario revisar los términos del archivo LICENSE antes de cualquier uso comercial.
- El formato de pesos y el runtime son propietarios (librería "custom", wv_runtime); no hay integración estándar con ecosistemas como transformers, vLLM o llama.cpp.
- La cuantizacion introduce pérdida medible: KLD de 0,227 en 2K overall y 0,530 en código, con Top-1 de 83,317% en código held-out; el rendimiento en código es notablemente inferior al de matemáticas.
- El modelo base está orientado a imagen-texto; no se documentan idiomas soportados ni capacidades de tool calling o agentes.
- Riesgo de alucinación no cuantificado en la información disponible; las métricas publicadas son de fidelidad logit frente a BF16, no de corrección factual.
- El repositorio ocupa 147,83 GB en disco, lo que exige almacenamiento y ancho de banda considerables.
- El modelo tiene 412 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado en noviembre de 2026) con validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Hy4-Flash-WV-NVFP4-Hybrid-SM120
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Logits de referencia BF16: https://huggingface.co/Grawnch/Hy4-Flash-BF16-Reference-Logits
- Binarios del runtime Weave: https://huggingface.co/Grawnch/wv-runtime-binaries
