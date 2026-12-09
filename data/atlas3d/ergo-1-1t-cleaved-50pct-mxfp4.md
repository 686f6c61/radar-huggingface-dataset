# Atlas3D/Ergo-1.1T-Cleaved-50pct-MXFP4

## Resumen
Ergo-1.1T-Cleaved-50pct-MXFP4 es una variante podada físicamente del modelo Amazon-FMR/Ergo, un transformer MoE de gran escala desarrollado originalmente por Amazon FMR. La modificación, publicada por Atlas3D, reduce el número de expertos enrutados por capa de 256 a 128 en las 63 capas MoE, eliminando 8.064 expertos y 541,2 mil millones de parámetros enrutados, mientras conserva intactos la capa densa, las capas de atención, los embeddings, la cabeza LM, el experto compartido y la cuantización MXFP4 original.

El resultado es un checkpoint de 564.250 millones de parámetros lógicos con unos 56.850 millones activos por token (52.550 millones sin embeddings con top_k = 8), que mantiene la misma carga computacional de expertos activos que el modelo base pero reduce el peso en disco un 45,99 por ciento, de 583 GiB a 314,88 GiB. Esta reducción permite desplegar el modelo en configuraciones de 4 GPU H200, B200 o B300, e incluso en 8 GPU H100 de 80 GB mediante el kernel Marlin MXFP4 de vLLM.

La relevancia actual del checkpoint radica en que hace viable el servicio de un modelo de escala billón de parámetros en hardware relativamente asequible sin reentrenamiento ni dequantización, y con paridad de logits bit a bit verificada frente al recorte en tiempo de ejecución sobre el modelo base. La licencia es la Amazon Ergo Open-Weights License, heredada sin cambios del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ErgoForCausalLM (transformer MoE, 64 capas: 1 densa + 63 MoE) |
| Parametros totales | 564.252.925.824 (564,25B) |
| Parametros activos | 56,85B por token (52,55B sin embeddings, top_k = 8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (uint8 E2M1 + escalas de bloque uint8 UE8M0), 8 bits |
| Idiomas soportados | en (inglés) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (MXFP4 empaquetado) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura ErgoForCausalLM: 64 capas en total, con una capa densa inicial (L0) y 63 capas MoE (L1 a L63). Cada capa MoE contiene un experto compartido con activación ReLU² e intermedio de 8192 en BF16, más un conjunto de expertos enrutados mediante un router de tipo sigmoid_topk plano y sin agrupación (num_expert_groups = 1). El checkpoint original tenía 256 expertos enrutados por capa con 8 activos por token; esta variante conserva 128 por capa manteniendo los mismos 8 activos.

No hubo reentrenamiento ni post-entrenamiento: la poda se realizó cortando directamente los tensores MXFP4 empaquetados, el gate_kernel, el router_bias y la escala de normalización de salida de experto, en orden estrictamente ascendente de índice, usando la herramienta Atlas3D/ergo-1t-cleave-atlas con la estrategia low_orth_cm (ranking de energía ortogonal al subespacio Código+Matemáticas). La única modificación en config.json es num_experts: 128. La verificación reporta una diferencia máxima absoluta de logits de 0,0 frente al recorte dinámico con mask_router al 50 por ciento sobre el checkpoint base de 256 expertos, lo que garantiza equivalencia bit a bit en tiempo de ejecución.

## Capacidades
- Generación de texto conversacional en inglés.
- Razonamiento y generación de código, con énfasis en el subespacio Código+Matemáticas conservado por la estrategia de poda.
- Razonamiento matemático, evaluado específicamente en el conjunto Code+Math del sondeo ciego.
- Capacidades MoE con enrutamiento top-8 sobre 128 expertos por capa.
- Compatibilidad directa con vLLM y SGLang sin parches de código.
- Soporte de expert parallelism (EP) en configuraciones de 1, 2, 4, 8, 16, 32, 64 y 128.
- Tool calling y capacidades de agente: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso
- Servicio de inferencia a gran escala en 4 GPU H200 de 141 GB: el checkpoint ocupa 78,72 GiB por GPU con TP4/EP4, dejando margen para caché KV y permitiendo atender cargas conversacionales con un modelo de 564B parámetros lógicos.
- Despliegue en clústeres de 8 GPU H100 de 80 GB: con 39,36 GiB de pesos por GPU vía TP8/EP8 y el kernel Marlin MXFP4 de vLLM, se puede servir el modelo en infraestructura Ampere/Hopper ampliamente disponible en entornos cloud.
- Generación de código en producción: la poda prioriza el subespacio Código+Matemáticas, con una precisión de siguiente token del 62,61 por ciento en el conjunto Code+Math, lo que lo hace adecuado para asistentes de programación y autocompletado en pipelines de CI/CD.
- Razonamiento matemático asistido: útil en entornos educativos o de verificación simbólica donde se requiere un modelo grande con buen rendimiento en tareas cuantitativas y baja huella de despliegue.
- Evaluación comparativa de técnicas de poda MoE: el checkpoint sirve como referencia reproducible para investigar el impacto del recorte de expertos en calidad, dado que incluye métricas auditadas de KLD y precisión frente al modelo base.
- Sustitución directa del modelo base en infraestructuras existentes: al mantener la misma arquitectura y solo cambiar num_experts a 128, cualquier despliegue vLLM o SGLang con Ergo puede migrar reduciendo requisitos de VRAM sin cambios de código.
- Experimentación en investigación sobre cuantización MXFP4: el formato empaquetado sin dequantización permite estudiar el comportamiento de kernels MXFP4 en hardware Blackwell y Hopper.

## Benchmarks y rendimiento

| Arm (mask_router al 50 por ciento) | KLD Code+Math | Precisión siguiente token Code+Math | KLD Prosa | Precisión siguiente token Prosa | Micro-eval greedy 24 prompts (CM / Prosa / Total) |
|---|---:|---:|---:|---:|---:|
| Base Amazon-FMR/Ergo (256 expertos, 0 por ciento) | 0,00000 | 63,43 por ciento | 0,00000 | 66,23 por ciento | 12/12 (100 por ciento) / 12/12 (100 por ciento) / 24/24 |
| low_orth_cm (este checkpoint, 128 expertos) | 0,08776 | 62,61 por ciento | 1,30393 | 43,59 por ciento | 11/12 (91,7 por ciento) / 12/12 (100 por ciento) / 23/24 (95,8 por ciento) |
| low_total_cm (128 expertos, ranking alternativo) | 0,08736 | 62,61 por ciento | 1,29946 | 43,26 por ciento | 10/12 (83,3 por ciento) / no disponible / no disponible |

Los datos provienen de un sondeo ciego auditado con 240 anclas retenidas (4.862 tokens Code+Math, 2.076 tokens de prosa) más una micro-evaluación disjunta de 24 prompts con 16 tokens greedy.

## Requisitos de hardware
- Pesos MXFP4 totales: 314,88 GiB (338,10 GB).
- TP4/EP4: 78,72 GiB por GPU; cabe en 4 GPU H200 de 141 GB, 4 GPU B200 de 180 GB y 4 GPU B300.
- TP8/EP8: 39,36 GiB por GPU; cabe en 8 GPU H100 de 80 GB con caché KV mediante vLLM Marlin W4A16 MXFP4, y en 8 GPU H200 o B200.
- El modelo base de 256 expertos requería 145,75 GiB por GPU en TP4/EP4, lo que no cabía en 4 GPU H200 o B200 con caché KV, y 72,88 GiB en TP8/EP8, que excedía 8 GPU H100 de 80 GB.
- No cabe en GPU de consumo (RTX 4090, etc.) por el tamaño del checkpoint.
- Opciones de despliegue: vLLM (imagen vllm/vllm-openai:amazon-fmr-ergo) y SGLang (Blackwell SM100+ con MXFP4 estático). En vLLM es obligatorio --enable-expert-parallel cuando --tensor-parallel-size > 1, porque Ergo aplica RMSNorm de salida por experto antes de la suma top-k.
- En SGLang, el kernel persistente de expertos Vera Rubin (sm_107) con SGLANG_OPT_ERGO_PERSISTENT_EXPERTS=1 requiere num_experts == 256 y cae automáticamente a la ruta MoE regular con una advertencia.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos por token | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas3D/Ergo-1.1T-Cleaved-50pct-MXFP4 | 564,25B | 56,85B | no disponible | amazon-ergo-open-weight-license | Hugging Face, 213 descargas |
| Amazon-FMR/Ergo (base) | 1.105,55B | 56,91B | no disponible | amazon-ergo-open-weight-license | Hugging Face |
| low_total_cm (variante hermana) | 564,25B | 56,85B | no disponible | amazon-ergo-open-weight-license | no disponible como checkpoint independiente en la información |

La comparativa con modelos de otros desarrolladores (por ejemplo, otros MoE de escala similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias
- El modelo solo declara soporte de inglés; no se garantiza calidad en otros idiomas.
- La poda degrada notablemente el rendimiento en prosa: la precisión de siguiente token cae del 66,23 al 43,59 por ciento y la KLD sube a 1,30393, frente a una degradación mucho menor en Code+Math (63,43 a 62,61 por ciento). No es recomendable para generación de texto general de alta calidad.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- Sesgos conocidos: no disponible en la información proporcionada.
- Longitud de contexto no especificada; no se puede garantizar el comportamiento en conversaciones de contexto largo.
- Licencia Amazon Ergo Open-Weights License: es necesario revisar LICENSE.md para conocer las restricciones de uso comercial, que no se detallan en la información disponible.
- El checkpoint no ha sido reentrenado ni ajustado; hereda cualquier limitación del modelo base Amazon-FMR/Ergo.
- El uso del kernel persistente de expertos en SGLang no está disponible para esta variante de 128 expertos y cae a la ruta regular.
- La licencia se distribuye byte a byte idéntica al modelo base, por lo que las obligaciones de atribución y uso se mantienen.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Ergo-1.1T-Cleaved-50pct-MXFP4
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Herramienta de poda: https://huggingface.co/Atlas3D/ergo-1t-cleave-atlas
- Licencia: LICENSE.md (incluido en el repositorio)
- vLLM PR #71117: no disponible como enlace directo en la información proporcionada
- SGLang PR #54467: no disponible como enlace directo en la información proporcionada
