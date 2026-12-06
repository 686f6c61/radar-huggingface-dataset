# anemll/anemll-forge-bonsai-2.5-27B-64K

## Resumen

anemll-forge-bonsai-2.5-27B-64K es una conversión optimizada para el Apple Neural Engine (ANE) del modelo ternario Bonsai 2.5 de 27B, desarrollada por anemll. Se trata de un bundle de pesos cuantizados a 2 bits (2,15 bpw) empaquetados en formato Core AI para ejecutarse íntegramente en la NPU de los chips Apple M6, sin requerir memoria de GPU. El modelo base es Qwen/Qwen3.8-27B, sobre el que prism-ml aplicó cuantización ternaria y QAT de contexto largo, y que anemll ha recompilado para el hardware de Apple.

La propuesta de valor es ejecutar un modelo de 24,35B parámetros efectivos en un Mac mini M6 de 16 GB con ventanas de contexto de hasta 64K tokens, manteniendo velocidades de decodificación de 43-65 tok/s en contextos cortos y 30 tok/s a 64K. Incorpora un drafter especulativo DFlash2 de 3 bits (685 MiB) que comparte la cabeza de salida con el modelo objetivo, lo que permite decodificación especulativa en el propio ANE.

Es relevante porque demuestra que es viable servir un modelo de razonamiento de escala 27B en hardware de consumo Apple con fidelidad verificada frente al original (KL de 0,005 en logits, top-1 del 97% en la comprobación de paridad), abriendo la puerta a despliegues locales de agentes y código sin infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8-27B) con cuantizacion ternaria VQ G4-8 2x16 + LoRA rank-32; drafter especulativo DFlash2 G4-9 3-bit 2x64 |
| Parametros totales | 24,35B en el cuerpo (64 capas); 27B nominales del modelo base |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8K, 16K, 32K, 48K y 64K (escalera de contexto; segmentos [8K, 8K, 16K, 16K, 16K]); entrenado con QAT de 8K a 96K |
| Tipos de cuantizacion | Cuerpo a 2,15 bpw (VQ ternario 2x16 + LoRA r=32); drafter a 3 bits (VQ 2x64); cabezas lm_head y embeddings en FP16; claves y valores KV en INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core AI (.aimodel), bundle de 9,83 GiB; embeddings FP16 en .npy con mmap; no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 64 capas derivado de Qwen3.8-27B. La cuantizacion ternaria se realizó mediante LoftQ con Hessian en tres pasadas (matrices 2x16 de cuantizacion vectorial) más adaptadores LoRA de rango 32, alcanzando 2,15 bits por peso sobre los 24,35B parámetros del cuerpo: 6,08 GiB en bruto (5,67 GiB de VQ más 0,41 GiB de LoRA). El proceso de QAT incluyó una fase suave de 0 a 8K tokens y una continuación de contexto largo de 8K a 96K, con un coste de cómputo de 7,32 GPU-horas (unos 8,10 dólares). Añadiendo el drafter DFlash2 de 3 bits, el coste total asciende a 8,16 GPU-horas.

La innovación principal es la conversión completa al Apple Neural Engine mediante Core AI en modo de compilación bonded 2, con cero memoria de GPU requerida. El drafter especulativo DFlash2 (685 MiB) comparte la cabeza de salida head_T8 con el modelo objetivo y opera también en el ANE, lo que permite decodificación especulativa nativa. El bundle soporta compilación para 32K, 48K y 64K desde una sola descarga, con compilación en frío de 3m31s para 48K y 16-24 minutos para 64K completo, y carga en caliente de aproximadamente 2,6 segundos.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think), verificado con 8/8 cierres limpios y una media de 230,5 tokens frente a los 234,1 del modelo nativo.
- Generación de código: verificado en HumanEval y en pruebas de código a 8K con 44-47 tok/s.
- Tool calling y function calling: puntuación de 82,80% en bfcl_v3 (500/500 problemas) en modo no-thinking.
- Seguimiento de instrucciones: 82,01% de media en ifeval (541/541) en modo no-thinking.
- Razonamiento multi-paso y agentes: evaluación holdout_agentic con KL de 0,364 y top-1 del 87,28%.
- Contexto largo con recuperación de aguja en pajar: 2/2 needle PASS a 42K y 55,5K tokens en los cinco segmentos.
- Capacidades multilingües: no disponible en la información proporcionada.
- Decodificación especulativa en dispositivo mediante drafter DFlash2 integrado.

## Casos de uso

- Asistente de código local en Mac: el modelo genera código a 44-47 tok/s en contexto de 8K y soporta tool calling, por lo que puede integrarse en editores o terminales que invoquen herramientas de compilación y test sin salir del dispositivo.
- Agente autónomo con contexto largo: gracias a la ventana de 64K y a la recuperación verificada de agujas a 55K, puede mantener el estado de una tarea multi-paso con historial extenso de herramientas y resultados intermedios.
- Análisis de documentación extensa: la escalera de contexto de 8K a 64K permite procesar contratos, informes o bases de código completas en un Mac mini M6 de 16 GB, con 234 tok/s de prefill a 42K.
- Servicio de atención al cliente en local: conversaciones multi-turno con contexto largo y modo thinking desactivable (82,80% en bfcl_v3 sin thinking) para respuestas rápidas y con menor latencia.
- Procesamiento por lotes en clúster de dos Macs: con tensor paralelo TP2 sobre TB4 RDMA alcanza 139,4 tok/s en HumanEval a 8K y 117,5 tok/s a 96K, adecuado para generación masiva de código o datos sintéticos.
- Evaluación de instrucciones y cumplimiento: el rendimiento verificado en ifeval (82,01%) lo hace apto para validar prompts y flujos de instrucciones estrictas antes de desplegarlos en producción.
- Prototipado de agentes con herramientas en investigación: la combinación de tool calling, thinking mode y contexto de 64K permite experimentar con pipelines agénticos en hardware de consumo sin coste de GPU en la nube.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Paridad de matriz de preparación | 401/401 bit-exact | Peor error relativo denso 3,72e-05 |
| KL software BF16 vs Bonsai 2.5 | 0,00531 | Top-1 97,12%, ppl 2,3886 |
| KL M6 ANE Gate 1 | 0,005120 | Top-1 97,08%, p99 0,04698 |
| KL onpolicy_eval | 0,268 | Top-1 89,06% |
| KL holdout_agentic (0-8K) | 0,364 | Top-1 87,28% |
| KL dev_32k (0-32K) | 0,538 | Mediana 0,00780 |
| KL eval_64k96k | 0,423 | Top-1 86,80% |
| KL M6 ANE Gate 2 (24K) | 1,1790 | Mejora del 9,2% frente a G4-7 |
| bfcl_v3 (500/500, think=off) | 82,80% | 83,64% excluyendo 5 errores de harness |
| ifeval (541/541, think=off) | 82,01% | P-strict 77,26%, I-strict 83,93% |
| Decodificación 8K (corta) | 43-65 tok/s | JSON 45-65, copy-edit 59, think 43-48, code 44-47 |
| Prefill 8K / 16K / 32K / 48K / 64K | 301,8 / 287,0 / 254,6 / 234 / 203,4 tok/s | Escalera 5/5 PASS |
| Decodificación 64K | 30,2 tok/s | 55,5K 2/2 needle PASS |
| TP2 dos Macs (HumanEval 8K) | 139,4 tok/s | 117,5 tok/s a 96K |

## Requisitos de hardware

- Hardware objetivo: Apple M6 con 16 GB o más de RAM unificada; macOS 27+ y Core AI en modo de compilación bonded 2.
- Memoria: delta de RAM de +12,43 GiB con --ctx 48K; +12,45 GiB con 64K completo y pico de ~15,3 GiB. El bundle ocupa 9,83 GiB en disco.
- GPU: no se requiere memoria de GPU (0 B); ejecución 100% en el Neural Engine, sin permisos especiales de com.apple.aned.
- Cabe en Mac mini M6 de 16 GB (verificado a 48K y 64K). Para tensor paralelo TP2 se necesitan dos Macs M6 de 16 GB con TB4 RDMA, con ~7,5 GiB por máquina a 96K.
- Despliegue: exclusivamente mediante la librería anemll-forge y Core AI; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: compilación en frío de 3m31s para 48K y 16-24 minutos para 64K; carga en caliente de ~2,6s. Throughput de prefill de 302 a 203 tok/s en 64K y decodificación de 43-65 tok/s en contexto corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| anemll-forge-bonsai-2.5-27B-64K | 24,35B cuerpo (27B nominal) | 8K-64K | 2,15 bpw VQ + LoRA | Apache 2.0 | Apple M6 ANE |
| prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit | 27B | 8K-96K | 2 bits MLX | No disponible | Apple Silicon GPU (MLX) |
| Qwen/Qwen3.8-27B (modelo base) | 27B | No disponible | FP16/BF16 original | No disponible | GPU convencional |

La comparativa directa con el modelo base Qwen3.8-27B en precisión completa no está disponible en la información proporcionada, más allá de las métricas de fidelidad KL y top-1 frente a Bonsai 2.5. El modelo de prism-ml es el antecesor directo y comparte pesos, pero se ejecuta en GPU de Apple Silicon mediante MLX en lugar del ANE puro.

## Limitaciones y advertencias

- La cuantización ternaria a 2,15 bpw introduce degradación medible: KL de 0,268 en onpolicy y top-1 de 89,06% frente al modelo nativo, con pérdida adicional en contextos largos (KL 0,538 en 32K).
- El modo thinking puede producir cierres incompletos de las etiquetas think; aunque la verificación reporta 8/8 limpios, es un riesgo a monitorizar en producción.
- El rendimiento en bfcl_v3 e ifeval se midió con thinking desactivado y no es directamente comparable con las cifras nativas xhigh de PrismML.
- Dependencia total del ecosistema Apple: requiere M6, macOS 27+ y Core AI; no hay rutas de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI).
- La compilación en frío de 64K tarda 16-24 minutos, lo que afecta al arranque en entornos efímeros.
- Idiomas soportados no disponibles en la información; no se puede confirmar cobertura multilingüe.
- Riesgo de alucinación inherente a modelos de 27B cuantizados, agravado por la pérdida de fidelidad en contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B y el intermedio de prism-ml deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/anemll/anemll-forge-bonsai-2.5-27B-64K
- Modelo base intermedio: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Documentación de cuantización citada en la model card: docs/QUANTIZATION.md (referencia interna del repositorio, no se proporciona URL directa)
