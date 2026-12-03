# Atlas3D/Ergo-1.1T-Cleaved-50pct-MXFP4

## Resumen

Ergo-1.1T-Cleaved-50pct-MXFP4 es una variante podada fisicamente del modelo Amazon-FMR/Ergo, publicada por Atlas3D. Se trata de un transformer MoE de 64 capas (1 densa y 63 MoE) en el que se han eliminado la mitad de los expertos enrutados de cada capa MoE, pasando de 256 a 128 expertos por capa. Esto reduce el numero total de parametros logicos de 1.105,55B a 564,25B, manteniendo intactos el experto compartido, las capas de atencion, los embeddings, el LM head y la cuantizacion MXFP4 original.

La relevancia practica del modelo reside en su huella de memoria: el payload MXFP4 pasa de 583,00 GiB (625,99 GB) a 314,88 GiB (338,10 GB), lo que permite desplegarlo en configuraciones de 4 GPU H200 o B200 (78,72 GiB por GPU con TP4/EP4) y en 8 GPU H100 de 80 GB (39,36 GiB por GPU con TP8/EP8), escenarios en los que el modelo base no cabia junto con la cache KV.

El autor declara equivalencia bit-exacta (max_abs_diff de 0.0) entre el podado fisico y el enmascaramiento en tiempo de ejecucion del router sobre el checkpoint original de 256 expertos, lo que implica que las metricas de evaluacion del proceso de podado se transfieren de forma identica a este checkpoint. La licencia es la Amazon Ergo Open-Weights License, heredada sin modificaciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ErgoForCausalLM (transformer MoE: 64 capas, 1 densa + 63 MoE) |
| Parametros totales | 564.252.925.824 (564,25B logicos) |
| Parametros activos | 56,85B por token (52,55B sin embeddings, con top_k = 8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (uint8 E2M1 + escalas de bloque uint8 UE8M0); pesos empaquetados de 4 bits |
| Idiomas soportados | en (ingles) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ErgoForCausalLM del base Amazon-FMR/Ergo: 64 capas, de las cuales la primera (L0) es densa y las 63 restantes son capas MoE. Cada capa MoE dispone de un experto compartido con activacion ReLU al cuadrado e intermedio de 8192 en BF16, que se mantiene intacto, mas los expertos enrutados. El enrutamiento es un sigmoid_topk plano sin grupos (num_expert_groups = 1, sin campos n_group ni topk_group), con 8 expertos activos por token. Cada experto aplica un RMSNorm de salida antes de la suma top-k.

Este checkpoint no ha sido reentrenado: es un podado fisico del base en el que se eliminan 8.064 expertos enrutados (541,2B parametros) seleccionando los 128 expertos conservados en orden estrictamente ascendente de indice, segun una estrategia de ranking de energia subespacio-ortogonal sobre Code+Math (low_orth_cm). Los pesos MXFP4 empaquetados, gate_kernel, router_bias y expert_output_norm.scale se copian sin desquantizar. No se dispone de informacion sobre el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y generacion de codigo y matematicas: el podado se optimizo explicitamente para preservar el subespacio Code+Math, con una perdida de precision en next-token accuracy de solo 0,82 puntos (63,43% a 62,61%) en ese dominio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: no se documentan modos thinking, vision ni audio.

## Casos de uso

- Generacion de codigo en produccion: el podado preserva el 62,61% de next-token accuracy en Code+Math frente al 63,43% del base, con una ventana de contexto no especificada; es adecuado para autocompletado y sintesis de funciones en pipelines de desarrollo donde el coste por GPU es determinante.
- Asistencia matematica y razonamiento simbolico: al haberse seleccionado los expertos por energia en el subespacio Code+Math, el modelo mantiene capacidad de resolucion de problemas cuantitativos con una degradacion minima medida en ese dominio.
- Servicio de chat en ingles a gran escala: el modelo se sirve con vLLM o SGLang en configuraciones TP4/EP4 sobre 4x H200 o B200, lo que permite atender conversaciones multi-turno en ingles con un coste de hardware muy inferior al del base de 1,1T.
- Despliegue en clusters de 8x H100 80GB: con TP8/EP8 los pesos ocupan 39,36 GiB por GPU (Marlin W4A16 MXFP4 en vLLM), habilitando inferencia de un MoE de 564B en hardware ampliamente disponible en centros de datos.
- Sustitucion directa del modelo base en infraestructura existente: al cambiar unicamente num_experts a 128 en config.json, los servicios vLLM (imagen amazon-fmr-ergo) y SGLang lo cargan sin parches de codigo, lo que simplifica migraciones.
- Investigacion sobre podado de MoE: el checkpoint sirve como referencia reproducible de una estrategia de seleccion de expertos con verificacion bit-exacta frente al enmascaramiento en runtime, util para estudiar el impacto del podado en distintos dominios.
- Prototipado con presupuesto de VRAM reducido: la reduccion del 45,99% en el payload MXFP4 (268,12 GiB menos) permite experimentar con un modelo de escala 564B en nodos de 4 GPU en lugar de requerir configuraciones mayores.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la evaluacion del proceso de podado (240 anclas held-out: 4.862 tokens Code+Math y 2.076 tokens de prosa, mas un micro-eval greedy disjunto de 24 prompts y 16 tokens), que el autor declara transferibles de forma identica a este checkpoint por la equivalencia bit-exacta.

| Metrica | Base Ergo (256 expertos) | low_orth_cm (este checkpoint, 128 expertos) | low_total_cm (128 expertos, ranking hermano) |
|---|---|---|---|
| KLD Code+Math (held-out) | 0,00000 | 0,08776 | 0,08736 |
| Next-Tok Acc Code+Math | 63,43% | 62,61% | 62,61% |
| KLD prosa (held-out) | 0,00000 | 1,30393 | 1,29946 |
| Next-Tok Acc prosa | 66,23% | 43,59% | 43,26% |
| Micro-eval greedy Code+Math | 12/12 (100%) | 11/12 (91,7%) | 10/12 (83,3%) |
| Micro-eval greedy prosa | 12/12 (100%) | 12/12 (100%) | no disponible en el extracto |
| Micro-eval greedy total | 24/24 (100%) | 23/24 (95,8%) | no disponible en el extracto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: payload de pesos MXFP4 de 314,88 GiB (338,10 GB); 78,72 GiB por GPU con TP4/EP4 y 39,36 GiB por GPU con TP8/EP8, antes de cache KV.
- GPU recomendadas: 4x H200 141GB, 4x B200 180GB o 4x B300 con TP4/EP4; 8x H100 80GB con TP8/EP8 mediante vLLM Marlin W4A16 MXFP4; tambien 8x H200 o B200.
- Cabe en consumer GPU: no; el modelo no es viable en GPUs de consumo individuales.
- Opciones de despliegue: vLLM (imagen vllm/vllm-openai:amazon-fmr-ergo, con --enable-expert-parallel obligatorio cuando tensor-parallel-size > 1) y SGLang (MXFP4 estatico en Blackwell SM100+, con tp-size y ep-size). El kernel opcional de expertos persistentes Vera Rubin (sm_107) requiere num_experts == 256 y cae automaticamente a la ruta MoE regular con este checkpoint.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Expertos por capa MoE | Payload MXFP4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas3D/Ergo-1.1T-Cleaved-50pct-MXFP4 | 564,25B / 56,85B | 128 (top_k 8) | 314,88 GiB | amazon-ergo-open-weight-license | Hugging Face, 117 descargas |
| Amazon-FMR/Ergo (base) | 1.105,55B / 56,91B | 256 (top_k 8) | 583,00 GiB | amazon-ergo-open-weight-license | Hugging Face |
| low_total_cm (variante hermana de podado) | 564,25B / 56,85B | 128 (top_k 8) | no disponible | amazon-ergo-open-weight-license | no disponible como checkpoint independiente en la informacion |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion severa en prosa: la next-token accuracy en texto general cae del 66,23% al 43,59% y el KLD sube a 1,30393, frente a 0,08776 en Code+Math; el modelo no es adecuado para generacion de prosa de calidad sin asumir esa perdida.
- Solo ingles: la model card declara unicamente el idioma en.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible; al derivar del base sin reentrenamiento, hereda los del modelo Amazon-FMR/Ergo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el podado puede incrementarlo en dominios fuera de Code+Math.
- Longitud de contexto: no disponible; debe consultarse la configuracion del modelo base antes de disenar aplicaciones con contexto largo.
- Licencia: Amazon Ergo Open-Weights License (license: other); es necesario revisar LICENSE.md para conocer las restricciones de uso comercial, que no se detallan en la informacion proporcionada.
- Restricciones de despliegue: vLLM exige --enable-expert-parallel con tensor-parallel-size > 1; el kernel de expertos persistentes de SGLang para sm_107 no se activa con 128 expertos.
- Verificacion limitada: la equivalencia bit-exacta se valido en tests sinteticos multi-shard y en un shard MoE del base, no en el modelo completo segun el extracto disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Ergo-1.1T-Cleaved-50pct-MXFP4
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Herramienta de podado: https://huggingface.co/Atlas3D/ergo-1t-cleave-atlas
- Licencia (LICENSE.md en el repo del modelo): https://huggingface.co/Atlas3D/Ergo-1.1T-Cleaved-50pct-MXFP4/blob/main/LICENSE.md
- vLLM PR #71117: no disponible como enlace directo en la informacion proporcionada
- SGLang PR #54467: no disponible como enlace directo en la informacion proporcionada
