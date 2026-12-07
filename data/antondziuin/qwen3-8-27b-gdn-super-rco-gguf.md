# AntonDziuin/Qwen3.8-27B-GDN-Super-RCO-GGUF

## Resumen

Qwen3.8-27B-GDN-Super-RCO-GGUF es una cuantización GGUF de precisión mixta del modelo Qwen/Qwen3.8-27B (26.900 millones de parámetros), publicada por el desarrollador independiente AntonDziuin. El paquete combina tres piezas: el modelo base Qwen3.8-27B, un adaptador LoRA entrenado con aprendizaje por refuerzo on-policy sobre las capas Gated DeltaNet (GDN) del transformer, y un esquema de cuantización mixta de 1.251 bloques optimizado mediante programación dinámica. El resultado es una build de 11,20 GiB (3,57 bits por peso) que cabe en GPU de consumo con 16 GB de VRAM.

La innovación principal es el adaptador GDN-only: 74,07 millones de parámetros (0,275% del total) entrenados durante 28 ciclos de RL on-policy con una combinación de REINFORCE, TIS/MIS, Dr. GRPO, DAPO, Self-OPD y DRE. Según el autor, este adaptador eleva la precisión en GPQA Diamond de 68,18% a 74,24% respecto a la build cuantizada sin RL, y HumanEval+ hasta 91,46%. El adaptador se distribuye también como fichero GGUF independiente (141,31 MiB, F16) que puede acoplarse a builds Q8_0 o BF16 sin fusionar mediante `--lora`.

El modelo está pensado para despliegue local en llama.cpp con decodificación especulativa (DFlash), soporte de agentes y generación de código. La licencia es Apache 2.0. Es relevante ahora porque demuestra que el post-entrenamiento selectivo sobre un subconjunto mínimo de capas puede recuperar y superar el rendimiento de cuantizaciones mucho mayores (Q8_0 de 26,70 GiB) a una fracción del coste de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención Gated DeltaNet (GDN) en 48 capas; etiquetas qwen35/qwen3.8 |
| Parametros totales | 26.895.998.464 (26,90B) |
| Parametros activos | No es MoE; adaptador LoRA GDN de 74,07M (0,275%) |
| Longitud de contexto | Hasta 32K verificado (NIAH 4K–32K, 60/60); contexto máximo nativo no disponible |
| Tipos de cuantizacion | GGUF mixta DP-optimal de 1.251 bloques a 3,5737 bpw (11,20 GiB); sin tensores de 1 o 2 bits; 449 tensores F32; también Q8_0 y BF16 del base |
| Idiomas soportados | Inglés y multilingüe (según tags; lista completa no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA en GGUF F16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida de atención con capas Gated DeltaNet (GDN), una variante de atención lineal con compuertas que reduce el coste computacional en contextos largos. Sobre este base se aplica un adaptador LoRA ortogonal de 48 capas que afecta exclusivamente a los módulos GDN (240/240 módulos cubiertos), con 74,07M parámetros entrenables. El adaptador se entrena con RL on-policy durante 28 ciclos usando REINFORCE con corrección TIS/MIS, Dr. GRPO, DAPO, Self-OPD y DRE; el código liberado también soporta SAPO con multi-minibatch. El adaptador se fusiona en BF16 (merge-first) antes de la cuantización.

La cuantización usa un esquema de precisión mixta de 1.251 bloques optimizado por programación dinámica bajo una restricción de presupuesto de bits, inspirado en el framework RCO (Riemannian Constrained Optimization) de ISTA-DASLab. Se incluye una ablación de fijación de compuertas en F32 que afecta a 449 tensores. El autor reporta cero pérdida de cuantización en razonamiento, código y recuperación a 32K respecto al padre Q8_0. El despliegue recomendado es llama.cpp con decodificación especulativa DFlash.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 32K tokens.
- Razonamiento matemático y científico (evaluado en GPQA Diamond).
- Generación de código (evaluado en HumanEval+), con soporte para pipelines de agentes.
- Modo thinking (etiquetas think) y modo no-thinking, ambos evaluados en IFBench.
- Seguimiento de instrucciones complejas (IFBench Think-ON y No-Think).
- Recuperación de información en contexto largo (Multi-Needle NIAH 4K–32K).
- Soporte multilingüe (inglés y otros idiomas; lista no detallada).
- Compatible con endpoints y con decodificación especulativa DFlash en llama.cpp.
- Tool calling y function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Asistente de código en local: con HumanEval+ de 91,46% y 175–217 tok/s en generación de código sobre RTX 5080, es adecuado para autocompletado y generación de funciones en entornos sin GPU de datacenter.
- Razonamiento científico y QA técnico: GPQA Diamond de 74,24% permite usarlo como asistente de preguntas de dominio experto en física, química y biología a nivel de posgrado.
- Análisis de documentos largos: la ventana de 32K con 100% de recall en NIAH permite resumir y consultar contratos, informes o bases de código extensas en una sola pasada.
- Agentes autónomos de múltiples pasos: el modo thinking y el seguimiento de instrucciones (IFBench 75,33%) lo hacen apto para bucles de razonamiento con planificación.
- Despliegue en estación de trabajo con 16 GB: al ocupar 11,20 GiB, cabe en una RTX 5080/4080 y deja margen para el contexto KV, permitiendo inferencia privada sin enviar datos a la nube.
- Evaluación e investigación de cuantización: el adaptador LoRA independiente y el harness de evaluación reproducible permiten reproducir las ablaciones y estudiar el efecto del RL selectivo sobre capas GDN.
- Servicio de atención al cliente multi-turno: el contexto de 32K y el soporte multilingüe permiten mantener historiales largos de conversación con recuperación fiable de datos previos.

## Benchmarks y rendimiento

| Benchmark | RCOv4 11,20 GiB | Base+Super Q8_0 (26,70 GiB) | Padre Q8_0 + gdn_s3_final | Base 11,2G (sin RL) |
|---|---|---|---|---|
| GPQA Diamond (198) | 74,24% (147/198) | 67,17% | 73,74% | 68,18% |
| HumanEval+ (164) | 91,46% (150/164) | 90,24% (aprox., +1,22 pp) | 89,63% | no disponible |
| IFBench Think-ON (300) | 75,33% / 78,33% | no disponible | no disponible | no disponible |
| Multi-Needle NIAH 4K–32K | 60/60 (100,0%) | no disponible | no disponible | no disponible |
| Truncación GPQA | 22,22% | no disponible | no disponible | 37,37% |

Rendimiento en RTX 5080 16GB con DFlash: 133,25 tok/s de media y 175,46 tok/s en código a 8K; 155,6 tok/s de media y 217,4 tok/s en código a 32K. El autor reporta que la build 11,20 GiB es 13,0×–46,6× más rápida que el baseline Q8_0. Significancia estadística: McNemar p=0,0227 (GPQA vs Base 11,2G) y p=0,0161 (GPQA vs Q8_0).

## Requisitos de hardware

- VRAM para la build insignia: 11,20 GiB de pesos; con contexto de 32K hay que sumar la caché KV, por lo que se recomienda 16 GB para uso cómodo.
- GPU de consumo: cabe en RTX 5080, RTX 4080, RTX 4090 (16–24 GB); en 12 GB solo con contextos reducidos o la edición v3 de 9,20 GiB.
- GPU de datacenter: A100, H100 y L40S sin problema; permiten contextos largos y mayor throughput.
- Despliegue: llama.cpp (recomendado, con DFlash y `--lora` para el adaptador), Ollama y otros frontends compatibles con GGUF. vLLM y TGI no se mencionan en la información disponible.
- Throughput medido: 133–217 tok/s en RTX 5080 según longitud de contexto y tipo de tarea.
- El adaptador LoRA GDN (141,31 MiB) puede añadirse a builds Q8_0/BF16 sin fusionar mediante `--lora`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | HumanEval+ | Licencia | VRAM |
|---|---|---|---|---|---|---|
| Qwen3.8-27B GDN-Super-RCO v4 (11,20 GiB) | 26,90B | 32K verificado | 74,24% | 91,46% | Apache 2.0 | 11,20 GiB |
| Qwen3.8-27B Base+Super Q8_0 | 26,90B | no disponible | 67,17% | 90,24% (aprox.) | Apache 2.0 | 26,70 GiB |
| Qwen3.8-27B Base 11,2G (sin RL) | 26,90B | no disponible | 68,18% | no disponible | Apache 2.0 | 11,20 GiB |
| Qwen3.8-27B GDN-Super-RCO v4.1 Abliterated noIQ2 | 26,90B | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

La comparativa se limita a variantes del mismo modelo base porque la información proporcionada no incluye datos de modelos de otros autores. No se dispone de comparación con Llama, Mistral u otros modelos de tamaño similar.

## Limitaciones y advertencias

- El adaptador RL se entrena solo sobre capas GDN; el resto de pesos permanece en el estado del base más el super-adapter, por lo que las mejoras están acotadas a ese subconjunto.
- Los benchmarks provienen del propio autor y del harness liberado; no hay validación independiente en la información disponible.
- La truncación en GPQA sigue siendo del 22,22%, lo que indica que el modelo aún corta respuestas largas en razonamiento complejo.
- La lista completa de idiomas no está detallada; el soporte multilingüe se declara pero no se cuantifica.
- La cuantización a 3,57 bpw, aunque el autor reporta cero pérdida frente a Q8_0, puede degradar tareas no evaluadas (por ejemplo, tool calling o matemáticas simbólicas).
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del super-adapter de harness-hub por si añaden restricciones.
- Riesgo de alucinación inherente a modelos de 27B; no se reportan evaluaciones de factualidad.
- El autor es un desarrollador independiente; no hay garantía de mantenimiento ni soporte a largo plazo.
- El nombre "RCO" hace referencia al framework de ISTA-DASLab, pero esta build no es un producto oficial de dicho laboratorio.

## Enlaces

- Hugging Face: https://huggingface.co/AntonDziuin/Qwen3.8-27B-GDN-Super-RCO-GGUF
- Repositorio de código, pipelines y harness de evaluación: https://github.com/antondziuin/Qwen3.8-27B-GDN-Super-RCO
- Edición Abliterated: https://huggingface.co/AntonDziuin/Qwen3.8-27B-GDN-Super-RCO-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Adaptador LoRA GDN: https://huggingface.co/AntonDziuin/Qwen3.8-27B-GDN-Super-RCO-GGUF/resolve/main/adapters/gdn_s3_final.gguf
- Builds v3 archivadas: https://huggingface.co/AntonDziuin/Qwen3.8-27B-GDN-Super-RCO-GGUF/tree/main/archive/v3
- Framework RCO de ISTA-DASLab: https://github.com/IST-DASLab/RCO
