# LogicBombaklot/NemoChonk-Flash-422B-A24B-PIMP-Q-RCO-140GB-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-PIMP-Q-RCO es una cuantización GGUF publicada por LogicBombaklot sobre el modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, desarrollado conjuntamente por Mistral AI y NVIDIA. El modelo original es un híbrido de atención lineal SSM (bloques Gated DeltaProduct) y atención dispersa multi-query con indizador Lightning (top_k = 2048), con arquitectura Mixture-of-Experts latente de 512 expertos y bloques de predicción multi-token (MTP) integrados para decodificación especulativa. El modelo activa 24B parámetros sobre un total de aproximadamente 433,8B (422,2B en el tronco de 52 capas más un bloque MTP en línea de 11,5B).

La versión PIMP-Q-RCO comprime el checkpoint oficial MXFP4 (254,9 GB) un factor 1,83× hasta 139,4 GB (2,57 bits por peso), manteniendo el 100% de los 512 expertos enrutados y el bloque MTP íntegro. Está pensada para ejecutarse en llama.cpp dentro de un sobre de memoria de 192 GB junto con una caché KV de 160k tokens, lo que la hace relevante para equipos que quieren desplegar un MoE de gran tamaño con contexto largo y razonamiento escalable en hardware de gama alta pero no de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida SSM/MoE: 40 grupos Gated DeltaProduct (atención lineal), atención dispersa multi-query con Lightning Indexer, 52 capas, 512 expertos latentes (10 activos + 1 compartido ReLU²), MTP en línea |
| Parametros totales | 433.775.134.547 (~433,8B) |
| Parametros activos | 24B |
| Longitud de contexto | 1M nativo; validado en NIAH hasta 92,7K tokens |
| Tipos de cuantizacion | GGUF PIMP-Q-RCO a 2,57 bpw; el checkpoint oficial es MXFP4 + BF16 |
| Idiomas soportados | en, fr, de, es, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (5 shards, 139,38 GB / 129,81 GiB); base MXFP4/BF16 |

## Arquitectura y entrenamiento

El modelo base combina 40 bloques de atención lineal SSM Gated DeltaProduct con atención dispersa multi-query e indizador Lightning (top_k = 2048), más conexiones residuales anchas de 3 flujos (hyper-connections) y un trunk MoE latente de 512 expertos con tamaño latente 1536. Emplea un bloque de predicción multi-token (MTP) en línea de 11,5B parámetros que actúa como borrador especulativo de 3 tokens, con tasas de aceptación reportadas del 45–83%. Esta versión GGUF conserva el MTP en MXFP4 exacto (6,28 GB) y fusiona la plantilla de chat nativa Tekken y la calibración de esfuerzo de razonamiento, sin need de sidecars externos.

Los datos de entrenamiento del modelo base no están disponibles en la información proporcionada: no se especifica el número de tokens, la composición del dataset ni si se aplicaron RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones de entrenamiento más allá de las arquitectónicas descritas.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat nativa Tekken integrada.
- Razonamiento matemático de alto nivel (nivel L1–L5 en MATH-500) con presupuesto de razonamiento configurable (reasoning_effort: low, high, max).
- Generación de código ejecutable con soporte para problemas HumanEval y pruebas unitarias reales.
- Conocimiento científico de nivel doctorado (GPQA Diamond) con escalado de esfuerzo de razonamiento.
- Recuperación en contexto largo (NIAH) hasta 92,7K tokens validado; contexto nativo de 1M.
- Multilingüe en en, fr, de, es, zh, ja.
- Decodificación especulativa mediante el bloque MTP en línea integrado.
- No se confirma soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Razonamiento matemático asistido: resolución de problemas de competición y cálculo avanzado aprovechando el modo reasoning_effort configurable y la ventana de contexto larga para incluir demostraciones previas.
- Generación de código en producción con verificación automática: el modelo alcanza 98,78% en HumanEval, lo que permite integrarlo en pipelines que ejecutan pruebas unitarias reales sobre la salida.
- Análisis de documentación técnica extensa: la ventana nativa de 1M tokens y el NIAH validado hasta 92,7K permiten consultar manuales, normativas o repositorios completos sin truncar.
- Asistente científico y Q&A STEM: el rendimiento en GPQA Diamond (84,34% en esfuerzo low, hasta 91,92% combinando high y max) lo hace adecuado para consultas de dominio experto donde se puede escalar el razonamiento.
- Despliegue en servidor con memoria limitada: gracias a la compresión a 2,57 bpw cabe en una máquina de 192 GB de memoria junto con caché KV de 160k, permitiendo servir el modelo en hardware de gama alta no data-center.
- Evaluación y benchmarking reproducible: el formato GGUF con MTP integrado y calibración fusionada simplifica la reproducibilidad de experimentos en llama.cpp.
- Aplicaciones multilingües europeas y asiáticas: el soporte de en, fr, de, es, zh y ja permite desplegar el mismo modelo en varias regiones sin fine-tuning adicional.

## Benchmarks y rendimiento

Todas las pruebas se realizaron en llama.cpp b13523 con MTP en línea de 3 tokens, temperature = 1.0, top_p = 1.0, top_k = 0, min_p = 0.005, repeat_penalty = 1.0 y max_tokens = 32768, con reasoning_effort = "low", sin truncamientos en ninguna suite.

| Benchmark | Alcance | Resultado | Referencia oficial 255 GB | Aceptación MTP |
|---|---|---|---|---|
| HumanEval | 164/164 prob. | 162/164 (98,78%) | ~98,2% | 58,8% |
| MATH-500 | 500/500 prob. | 495/500 (99,00%) | no disponible | 55,8% |
| GPQA Diamond | 198/198 prob. | 167/198 (84,34%) | ~88,4% (en max) | 44,9% |
| NIAH | 5 passkeys, 749–92.736 tok | 5/5 (100%) | no disponible | 67,7% |
| WikiText-2 PPL | 80 × 512 chunks, -fa on | 5,4661 ± 0,0878 | no disponible | no aplica |

Escalado de esfuerzo sobre los 38 ítems fallados en low: 2/2 de HumanEval recuperados (100%), 5/5 de MATH-500 (100%), y +12 con high / +15 con high ∪ max en GPQA Diamond (90,40% / 91,92% combinado). Fidelidad al profesor: perplejidad en validación disjunta de 5,6145 frente a 5,3903 del profesor oficial (+4,16%, retención 96,01%) y 88,33% de coincidencia top-1 exacta.

## Requisitos de hardware

- VRAM/RAM estimada: 139,38 GB (129,81 GiB) de pesos, más caché KV para el contexto; el autor indica que cabe en un sobre de memoria de 192 GB con caché KV de 160k.
- GPU recomendadas: no especificadas en la información; por el tamaño, el despliegue requiere múltiples GPU de alta memoria (H100 80GB × 2, A100 80GB × 2 o configuraciones equivalentes). El autor menciona un servidor dual-GPU para las evaluaciones.
- Consumer GPU: no cabe en GPUs consumer convencionales (RTX 4090 24GB, RTX 5090 ~32GB).
- Opciones de despliegue: llama.cpp, con soporte de -fa on y llama-perplexity; no se confirma soporte de vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles de forma explícita; el MTP en línea con aceptación del 45–83% reduce el número de pasos de decodificación en 3 tokens por paso cuando se acierta.

## Comparativa con modelos similares

| Modelo | Parámetros totales/activos | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-PIMP-Q-RCO (GGUF) | 433,8B / 24B | 1M nativo | HumanEval 98,78%, MATH-500 99,00%, GPQA 84,34% | mistral-5-ecosystem-open-weight | Hugging Face, 1.422 descargas |
| NemoChonk-Flash-422B-A24B-Preview (MXFP4 oficial) | 433,8B / 24B | 1M nativo | HumanEval ~98,2%, GPQA ~88,4% (max) | mistral-5-ecosystem-open-weight | Hugging Face, base oficial |
| IQ2_XS GGUF de referencia (sin MTP) | 422,2B | no disponible | no disponible | no disponible | referencia del autor, 138,2 GB |
| Otros MoE de gran tamaño comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La versión PIMP-Q-RCO se mantiene dentro de ~4 puntos porcentuales de HumanEval frente al checkpoint oficial y recupera hasta 91,92% en GPQA Diamond al escalar el esfuerzo, a cambio de una reducción de 1,83× en huella de memoria.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la información proporcionada; al heredar del modelo base Mistral/NVIDIA deben evaluarse en producción caso por caso.
- Alucinación: no se aportan métricas específicas de tasa de alucinación; la perplejidad de 5,6145 frente a 5,3903 del profesor indica una degradación moderada pero real.
- Contexto e idioma: aunque el contexto nativo es de 1M, la validación NIAH solo cubre hasta 92.736 tokens; el soporte multilingüe se limita a en, fr, de, es, zh, ja.
- Licencia: mistral-5-ecosystem-open-weight-license (etiquetada como "other"); es necesario revisar sus términos antes de uso comercial, ya que no es una licencia abierta estándar tipo Apache o MIT.
- Caveats de producción: el modelo requiere memoria muy elevada (192 GB de sobre recomendado), no cabe en GPUs consumer y el despliegue validado es con llama.cpp b13523; la calibración de esfuerzo de razonamiento es específica de esta cuantización y no debe asumirse equivalente en otras.
- El MTP en línea está en MXFP4 y las tasas de aceptación varían según tarea (44,9% en GPQA, 67,7% en NIAH), afectando la ganancia real de velocidad.

## Enlaces

- Hugging Face: https://huggingface.co/LogicBombaklot/NemoChonk-Flash-422B-A24B-PIMP-Q-RCO-140GB-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Paper referenciado (arXiv 2605.00649): https://arxiv.org/abs/2605.00649
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Imagen de benchmarks (referenciada en la model card): ./assets/pimpq_rco_nemochonk_422b_compression_retention.png (relativa al repositorio de Hugging Face)
