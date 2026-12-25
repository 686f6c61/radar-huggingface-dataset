# ciborro/CiLLM-XS-v2-50M

## Resumen

CiLLM-XS-v2-50M es un modelo de lenguaje base en inglés de 49.730.598 parámetros (41.341.990 sin contar los embeddings) desarrollado por el usuario ciborro y entrenado al 100 % desde cero bajo el límite estricto de 50 millones de parámetros para la Open SLM Leaderboard. Se distribuye como checkpoint continuo de gradiente descendente tras 20.250 millones de tokens, sin fusión de pesos ni destilación de logits de profesor, cumpliendo la norma RULE 03 del citado leaderboard en su rama `main`.

La arquitectura es un transformer híbrido denominado Canon-Transformer (`CiLLMV2ForCausalLM`), con 20 capas, `d_model = 512`, vocabulario de 16.384 tokens BPE byte-level y longitud de contexto de 2.048 tokens. Incorpora Grouped-Query Attention 8Q/2KV con salida con gate sigmoide por cabeza, convoluciones causales depthwise (kernel 4) antes de atención y MLP (Canon-A y Canon-C), normalización Peri-LN, FFN SwiGLU de ancho piramidal y optimizador Muon para matrices 2D junto con AdamW para el resto de parámetros.

Es relevante en el contexto de modelos pequeños de lenguaje (SLM) porque documenta con precisión un entrenamiento from-scratch de presupuesto inferior a 50 M de parámetros, con divulgación completa de fases de entrenamiento, datasets y resultados zero-shot oficiales. Las mejoras frente a versiones anteriores del mismo autor (CILLM-2XS y CILLM-3XS) se mueven entre +2 y +8 puntos porcentuales en evaluaciones como HellaSwag, ARC-Easy, ARC-Challenge y PIQA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Canon-Transformer (`CiLLMV2ForCausalLM`) con GQA, convoluciones causales depthwise, Peri-LN y FFN SwiGLU piramidal |
| Parámetros totales | 49.730.598 (41.341.990 no embeddings, 83,1 % del backbone) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (`rope_theta = 10.000`) |
| Tipos de cuantización | No disponible en la información proporcionada (se publica en FP32/BF16; repositorio servido como `model.safetensors`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (librería `transformers`, con `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un decoder-only transformer de 20 capas con `d_model = 512` y vocabulario de 16.384 tokens, embeddings entrada/salida atados (8.388.608 parámetros). La atención es Grouped-Query con 8 cabezas Q y 2 KV (`head_dim = 64`), un RMSNorm por cabeza sobre Q y K y un gate sigmoide aprendible de salida por cabeza. El FFN SwiGLU mantiene un ancho decreciente por bloques de cinco capas (`d_ff = 1344, 1344, 1344, 1344, 1344, 1024, ..., 768, ..., 512`), lo que concentra capacidad en las primeras capas. Además incluye convoluciones causales depthwise de kernel 4 con conexión residual antes de atención (Canon-A) y antes del MLP (Canon-C), Peri-LN (RMSNorm pre y post en cada rama residual), Layer-0 Value Residual y Block Attention Residuals cada 4 capas. La implementación es Python puro sobre `transformers` (compatible con 4.45+ y 5.x) y no requiere extensiones CUDA personalizadas.

El entrenamiento se realizó íntegramente desde cero en bfloat16 sobre 20.250 millones de tokens, divididos en tres fases: Phase 1 (hasta 15.000 millones) con WSD y ratio de aprendizaje plano usando Muon (LR 0,02 y 5 iteraciones de Newton-Schulz para matrices 2D) y AdamW (LR 6e-4) para embeddings, normalizaciones y conv1d, con lote global de 262.144 tokens; Phase 2 (15.000→20.000 millones) con cooldown `1-sqrt` hasta el 5 % del máximo, sobrerrepresentación de STEM/QA de alta calidad y 21 millones de tokens de aritmética procedural exacta (SynthArith, con operaciones de varios dígitos, decimales y precedencia); y Phase 3 (20.000→20.250 millones) con un cooldown final de bajo LR (Muon 0,003→0,00015) combinando replay de material educativo y 15 millones de SynthArith. Los datasets declarados son Nemotron-ClimbMix, FineWeb-Edu, FineMath-4plus y Cosmopedia-v2, además de TxT360-v2, UltraData-Math y código curado. Existe una rama experimental `soup-p3` que aplica un soup 35 %/65 % de fase 2 y 50 millones de tokens adicionales de pulido, pero no es la rama principal ni cumple RULE 03.

## Capacidades

- Generación de texto en inglés con contexto de 2.048 tokens; es un modelo base, no ajustado por instrucciones.
- Razonamiento aritmético sencillo a medio y resolución de problemas matemáticos elementales, reforzado con Salt y SynthArith.
- Comprensión de sentido común evaluada en benchmarks (ARC, PIQA, HellaSwag) con rendimiento propio de un SLM de menos de 50 millones de parámetros.
- Generación de código y texto técnico/STEM, dado el vocabulario y datos de entrenamiento (código, FineMath-4plus).
- Soporte de tool calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés (`language: en`).
- Capacidades especiales: etiquetas de think no mencionadas; no se documentan visión, audio ni modos de razonamiento explícito.

## Casos de uso

- Clasificación y extracción de información en documentos educativos en inglés: la ventana de 2.048 tokens encaja con resúmenes de elementos y permite fine-tuning de cabezas de clasificación sobre un backbone entrenado con FineWeb-Edu y Cosmopedia-v2.
- Prototipado de fine-tuning para tareas de comprensión en dispositivos de recursos limitados: con 41,3 millones de parámetros no embeddings y licencia Apache 2.0, es viable ajustarlo en una GPU de consumo para experimentos rápidos.
- Evaluación de técnicas de arquitectura en community de SLM: el checkpoint documenta hallazgos como Canon-A/Canon-C, Peri-LN y pyramid-FFN, útiles como punto de partida reproducible para académicos y desarrolladores que quieran comparar arquitecturas bajo 50M.
- Generación de respuestas cortas y completado de texto para asistentes de bajo coste con latencias de pocos milisegundos en CPUs modernas o GPUs integradas.
- Carga de datos y preanálisis offline de textos en inglés para tareas de anonimización o enmascarado en pipelines de datos, aprovechando el vocabulario BPE de 16.384 tokens.
- Investigación de entrenamiento from-scratch y replicación de recetas Muon+AdamW en presupuestos de cómputo reducidos, ya que el modelo es checkpoint continuo y no está fusionado.
- Educación y demos interactivas de conceptos de lenguaje natural, con memoria de contexto corta adecuada a fichas y explicaciones de hasta unos 1.500 palabras.

## Benchmarks y rendimiento

Evaluación zero-shot en `torch.float32` con `lm-evaluation-harness` y Arithmark-3.0 (diferencia de 1.000 elementos) según la model card:

| Modelo / Revisión | Params | Fusionado | HellaSwag (`acc_norm`) | ARC-Easy (`acc_norm` / `acc`) | ARC-Challenge (`acc_norm`) | PIQA (`acc_norm`) | ArithMark-3.0 (`acc_norm`) |
|---|---:|---|---:|---:|---:|---:|---:|
| **CiLLM-XS-v2-50M (`main`)** | 49,73 M | No (Rule 03) | 33,52 % (3366/10042) | 46,84 % (1113/2376) / 52,74 % | 27,99 % (328/1172) | 63,55 % (1168/1838) | 37,80 % (378/1000) |
| CiLLM-XS-v2-50M (`soup-p3`) | 49,73 M | Sí (soup + fase 3) | 33,62 % (3376/10042) | 47,18 % (1121/2376) / 52,90 % | 27,56 % (323/1172) | 65,02 % (1195/1838) | 37,60 % (376/1000) |
| ciborro/CILLM-2XS (v1.5) | 49,81 M | No | 31,52 % (3165/10042) | 41,54 % (987/2376) | 24,91 % (292/1172) | 59,90 % (1101/1838) | — |
| ciborro/CILLM-3XS (v1) | 29,78 M | No | 29,39 % (2951/10042) | 38,34 % (911/2376) | 24,15 % (283/1172) | 59,19 % (1088/1838) | 32,80 % (328/1000) |

Las mejoras frente a CILLM-2XS y CILLM-3XS son de entre +2,00 y +8,50 puntos porcentuales según la métrica, con avances notables en PIQA y ArithMark-3.0.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: ~200 MB (49,73 M × 4 bytes) más overhead de activaciones; cómodo en cualquier GPU comercial.
- En bf16/fp16: ~100 MB de pesos, por debajo de la memoria típica de una iGPU o de un raspberry con al menos 1 GB de RAM.
- GPU recomendadas: ninguna GPU de centro de datos es imprescindible; cabe en RTX 3050/3060/4060/4090, A100, H100, AMD MI250 o incluso CPU de escritorio con llama.cpp (cuantización GGUF no documentada en la información disponible).
- Modelo muy por debajo del umbral de memoria de consumer GPU: apto para GPUs integradas y TPUs de bajo presupuesto.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, `torch` en CPU o GPU; vLLM/TGI/llama.cpp/Ollama no están documentados para este modelo en la información proporcionada.
- Latencia y throughput estimados: no disponibles; por el tamaño, la generación en una CPU moderna o GPU de rango bajo debería situarse en decenas a centenares de tokens por segundo, sin cifra confirmada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag | ARC-Easy | PIQA | Licencia | Availability |
|---|---:|---:|---:|---:|---:|---|---|
| CiLLM-XS-v2-50M (`main`) | 49,73 M | 2.048 | 33,52 % | 46,84 % | 63,55 % | Apache 2.0 | Hugging Face (`ciborro/CiLLM-XS-v2-50M`) |
| CILLM-2XS (v1.5, mismo autor) | 49,81 M | no disponible | 31,52 % | 41,54 % | 59,90 % | Apache 2.0 | Hugging Face (`ciborro/CILLM-2XS`) |
| CILLM-3XS (v1, mismo autor) | 29,78 M | no disponible | 29,39 % | 38,34 % | 59,19 % | Apache 2.0 | Hugging Face (`ciborro/CILLM-3XS`) |
| Competidores SLM sub-50M de otros autores | — | — | — | — | — | — | No disponibles en la información proporcionada |

La comparativa se limita a las versiones anteriores del autor porque no se dispone de resultados de otros modelos sub-50M en la documentación suministrada.

## Limitaciones y advertencias

- Modelo base no ajustado con RLHF/DPO ni chat: no responde a instrucciones de forma fiable y no debe usarse directamente como asistente conversacional.
- Únicamente inglés: cualquier tarea en castellano o multilingüe tendrá rendimiento muy reducido.
- Contexto de 2.048 tokens: insuficiente para conversaciones largas, documentos extensos o tareas de razonamiento con muchos pasos.
- Riesgo de alucinación elevado, especialmente en hechos, fechas y datos numéricos, por el reducido tamaño y la naturaleza del entrenamiento; los resultados en ARC-Challenge (27,99 %) y HellaSwag (33,52 %) son propios de un modelo muy pequeño.
- Sesgos: no hay análisis documentado de sesgos en la información disponible; cualquier sesgo de los datos web (FineWeb-Edu, ClimbMix) estará presente.
- Licencia Apache 2.0: permite uso comercial con las obligaciones estándar de atribución y avisos.
- La rama experimental `soup-p3` no cumple la norma RULE 03 del leaderboard y no debe confundirse con el checkpoint principal; cambiar de revisión introduce diferencias en el hash de seguridad del archivo de pesos.
- Requiere `trust_remote_code=True` por el código personalizado `CiLLMV2ForCausalLM`, lo que implica ejecución de código remoto y conviene auditarlo antes del despliegue.
- No se documentan capacidades de tool calling ni de agentes; no asumir compatibilidad con funciones que no están probadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciborro/CiLLM-XS-v2-50M
- Versión anterior CILLM-2XS: https://huggingface.co/ciborro/CILLM-2XS
- Versión anterior CILLM-3XS: https://huggingface.co/ciborro/CILLM-3XS
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- ArithMark-3.0 (dataset): https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
