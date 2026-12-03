# anemll/anemll-forge-bonsai-2.5-27B-64K

## Resumen

anemll-forge-bonsai-2.5-27B-64K es una conversión optimizada para el Apple Neural Engine (ANE) del modelo ternario Bonsai 2.5 27B, desarrollada por anemll. Se trata de un bundle "Pure-ANE" que ejecuta el modelo íntegramente en la Neural Engine de los chips Apple M6, sin requerir memoria de GPU ni permisos especiales de `com.apple.aned`. El modelo base es prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit, a su vez una cuantización ternaria de Qwen/Qwen3.8-27B.

La propuesta principal es llevar un modelo de 27B parámetros a un Mac con 16 GB de RAM mediante cuantización vectorial de 2 bits (2,15 bits por peso) sobre el cuerpo de 24,35B parámetros y 64 capas. Incorpora un drafter especulativo DFlash2 de 3 bits que acelera la decodificación, y soporta una escalera de contexto de 8K, 16K, 32K y 64K desde una única descarga. La licencia es Apache 2.0.

El bundle resulta relevante porque demuestra inferencia de un modelo de gran tamaño en hardware de consumo Apple con velocidades de decodificación de 43 a 65 tok/s en contextos cortos y 24 a 32 tok/s en contextos largos, con un pico de RAM de aproximadamente 15,3 GiB para el modo de 64K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8), cuantización vectorial ternaria G4-8 2x16 + LoRA rank-32 |
| Parámetros totales | 27B (cuerpo de 24,35B en 64 capas) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8K, 16K, 32K y 64K (escalera configurable; entrenamiento QAT hasta 96K) |
| Tipos de cuantización | 2,15 bpw en el cuerpo (VQ 2 bits + LoRA rank-32); drafter de 3 bits; claves y valores KV en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle propietario anemll-forge / Core AI (`aimodel`), embeddings FP16 en `.npy` con mmap |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y se cuantiza mediante un esquema de cuantización vectorial ternaria G4-8 con bloques 2x16 y una corrección LoRA de rango 32, alcanzando 2,15 bits por peso sobre el cuerpo de 24,35B parámetros. El proceso de cuantización empleó un LoftQ Hessiano de 3 pasadas, seguido de un QAT suave de 0 a 8K y una continuación de QAT de contexto largo de 8K a 96K. El coste computacional declarado es de 7,32 horas GPU (unos 8,10 USD) para el cuerpo, y 8,16 horas GPU (unos 9,05 USD) incluyendo el drafter especulativo.

La innovación clave es la conversión a un formato ejecutable íntegramente en el Apple Neural Engine mediante Core AI en modo de compilación bonded. El bundle incluye un drafter especulativo DFlash2 de 3 bits (`dflash2_lut4_gptq_nohead.aimodel`, 685 MiB) que comparte la cabeza de salida del modelo objetivo (`head_T8.aimodel`), lo que permite decodificación especulativa sobre ANE. Los embeddings FP16 (2,37 GiB) se abren con `mmap_mode="r"` para que solo las filas de tokens tocadas se paginen en RAM. El bundle completo ocupa 9,82 GiB.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), con una longitud media de 230,5 tokens frente a los 234,1 del modelo nativo.
- Generación de código: verificado con 10/10 en la puerta de comportamiento de código.
- Uso de herramientas y function calling: 8/10 en la puerta de herramientas y 82,80% en bfcl_v3 sobre 500 casos.
- Razonamiento multi-paso y agentes: evaluación específica `holdout_agentic` con KL de 0,364.
- Seguimiento de instrucciones: 82,01% de media en ifeval (541 casos).
- Contexto largo: recuperación tipo needle en 8K-64K con 4/4 PASS; edición a 16K PASS.
- Capacidades multilingües: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Inferencia local en Mac con Neural Engine: ejecutar un modelo de 27B en un Mac M6 de 16 GB con `--ctx 32K` para mantener un consumo de RAM de unos 13,4 GiB, sin usar GPU ni memoria de vídeo.
- Asistentes de código en el escritorio: con 43-47 tok/s en tareas de código y soporte de tool calling, se puede integrar en editores o pipelines locales de generación y revisión de código.
- Procesamiento de documentos largos: la ventana de 64K con KV en INT8 permite resumir o consultar contratos, informes o bases de código extensas en una sola pasada.
- Agentes autónomos locales: el modo de razonamiento multi-paso y la evaluación agentic permiten construir flujos de agentes que planifican y ejecutan herramientas en local, sin depender de la nube.
- Extracción estructurada y JSON: con 45-65 tok/s en salida JSON, es adecuado para tareas de parseo, extracción de entidades y generación de estructuras de datos en producción.
- Despliegue en clúster de dos Macs: mediante TP2 sobre TB4 RDMA se alcanzan hasta 139,4 tok/s en decodificación a 8K, útil para servir a varios usuarios o para tareas de mayor latencia crítica.
- Evaluación y experimentación en investigación: el bundle permite reproducir evaluaciones de fidelidad (KL, top-1) frente al modelo nativo en hardware de consumo.

## Benchmarks y rendimiento

Rendimiento medido en un Mac mini M6 de 32 GB, modo Pure-ANE:

| Bundle | Compilación en frío | Decodificación 8K | Prefill / decodificación en contexto largo | RAM estimada |
|---|---:|---:|---|---:|
| 64K Pure-ANE | 15m55s | 43-65 tok/s | 302 → 203 tok/s prefill; 24-32 tok/s decode (8K-64K needle PASS) | ~11,9 → ~15,3 GiB |

Escalado por longitud de contexto (prefill / decode, tok/s): 8K (301,8 / 32,3), 16K (287,0 / 24,0), 32K (254,6 / 26,6), 64K (203,4 / 30,2). En TP2 con dos Macs: hasta 139,4 tok/s de decodificación en HumanEval 1 a 8K y 117,5 tok/s a 96K.

Calidad frente al modelo nativo (G4-8, paso 260):

| Métrica | Resultado |
|---|---:|
| Paridad de matriz de preparación | 401/401 bit-exact |
| KL software BF16 fold | 0,00531 (top-1 97,12%) |
| KL M6 ANE Gate 1 | 0,005120 (top-1 97,08%) |
| KL onpolicy_eval | 0,268 (top-1 89,06%) |
| KL holdout_agentic (0-8K) | 0,364 (top-1 87,28%) |
| KL dev_32k | 0,538 |
| KL eval_64k96k | 0,423 (top-1 86,80%) |
| bfcl_v3 (500 casos, think off) | 82,80% |
| ifeval (541 casos, think off) | 82,01% (media de 4) |

Comparativa de benchmarks con presupuesto limitado frente a la referencia completa de PrismML:

| Benchmark | Qwen3.8 FP16 | Bonsai 2.5 27B (xhigh) | ANEMLL G4-8 (2,15 bpw) |
|---|---:|---:|---:|
| MMLU-Redux (1.000) | 91,5 | 89,1 | 88,7 (think OFF) / 87,2 (think ON) |
| GPQA Diamond (198) | 90,5 | 87,7 | 86,4 (171/198, tope 24K) |

## Requisitos de hardware

- Hardware objetivo: Apple M6 con 16 GB o más de RAM; macOS 27+; Core AI en modo de compilación bonded 2.
- VRAM de GPU: 0 B, ejecución 100% en Neural Engine.
- RAM estimada: ~13,4 GiB con `--ctx 32K`; ~15,3 GiB de pico con `--ctx 64K` en un Mac de 16 GB.
- Compilación en frío en M6: 15m55s (8 fragmentos, 40 funciones por fragmento); carga en caliente de ~2,6s.
- Bundle: 9,82 GiB (6,23 GiB de 8 fragmentos objetivo + 0,30 GiB de cabeza + 0,67 GiB de drafter + 0,24 GiB de selector + 2,40 GiB de embeddings FP16).
- Despliegue: librería anemll-forge con Core AI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 43-65 tok/s en 8K estructurado; 24-32 tok/s en 8K-64K; prefill de 302 a 203 tok/s según contexto.
- Opción multi-dispositivo: TP2 sobre dos Macs M6 de 16 GB con TB4 RDMA, ~7,5 / ~6,4 GiB por Mac a 96K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anemll-forge-bonsai-2.5-27B-64K | 27B | 8K-64K | 2,15 bpw (VQ + LoRA) | Apache 2.0 | Hugging Face, Pure-ANE |
| prism-ml/Ternary-Bonsai-2.5-27B | 27B | hasta 96K | ternaria 2 bits | no disponible | Hugging Face (MLX) |
| Qwen/Qwen3.8-27B | 27B | no disponible | FP16 | no disponible | Hugging Face |

El bundle de anemll se distingue por su ejecución exclusiva en ANE y por el drafter especulativo integrado; el modelo de PrismML sirve como referencia de calidad nativa y el de Qwen como referencia de precisión completa.

## Limitaciones y advertencias

- La cuantización a 2,15 bpw introduce pérdida de fidelidad: KL de 0,268 a 0,538 en evaluaciones on-policy y de contexto largo, con top-1 de 86,80-89,06% frente al modelo nativo.
- Los benchmarks con presupuesto limitado (MMLU-Redux, GPQA) no son directamente comparables con la referencia completa `xhigh` de PrismML.
- La compilación en frío en ANE tarda casi 16 minutos, lo que complica despliegues efímeros o reinicios frecuentes.
- Requiere hardware Apple M6 y macOS 27+; no es ejecutable en GPU convencionales ni en versiones anteriores de Apple Silicon.
- El modo de 64K en Macs de 16 GB alcanza ~15,3 GiB de pico, muy cerca del límite de memoria del sistema.
- Idiomas soportados no disponibles; no se documentan capacidades multilingües ni de visión o audio.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero la información no detalla restricciones adicionales del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/anemll/anemll-forge-bonsai-2.5-27B-64K
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
