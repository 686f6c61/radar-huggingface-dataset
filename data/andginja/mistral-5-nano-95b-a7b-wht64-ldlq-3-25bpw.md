# andginja/Mistral-5-Nano-95B-A7B-WHT64-LDLQ-3.25bpw

## Resumen

Mistral-5-Nano-95B-A7B-WHT64-LDLQ-3.25bpw es un artefacto de pesos cuantizados para los expertos enrutados (MoE) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario andginja. No es un modelo completo e independiente: es un fichero binario (`moe_wht64_ldlq_325.bin`) de 34,125 GiB que sustituye únicamente las 28 capas MoE enrutadas (512 expertos por capa, tensores w1, w3 y w2), mientras que las capas densas, el LM-head, MTP y la vision de Pixtral se cargan directamente del checkpoint oficial de Hugging Face.

La cuantizacion emplea transformada de Hadamard sesgada (WHT-64, semilla 0x8777788878887888ULL), un codebook no lineal Q3_NL a 3,25 bits por peso y cuantizacion Hessian-LDLQ con precision FP64 (esquema H1+D2). El objetivo es ejecutar el modelo en una unica NVIDIA DGX Spark (GB10 sm_121a, 273 GB/s de ancho de banda) mediante el motor spark.cu v6-crown, reduciendo el consumo de VRAM a unos 97,82 GiB con pool KV de 1M tokens y vision activada (o unos 45 GiB con SPARK_FREE_MXFP4_PREFILL=1).

Su relevancia radica en que demuestra que un MoE de 95B parametros totales y 7B activos puede servirse a velocidades interactivas (93,2 tok/s en C1, hasta 210,2 tok/s en C16) en hardware de borde con 273 GB/s, manteniendo una degradacion de perplejidad de solo +3,46% frente a la referencia nativa BF16+MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas enrutadas, 512 expertos por capa) |
| Parametros totales | 95B (segun nomenclatura del modelo base) |
| Parametros activos | 7B (segun nomenclatura del modelo base) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona un pool KV de 1M tokens en la configuracion de despliegue |
| Tipos de cuantizacion | 3,25 bpw no lineal (Q3_NL) con WHT-64 Bent-Hadamard y Hessian-LDLQ H1+D2; el resto del modelo usa BF16/INT4/FP8 segun configuracion |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other" en HF) |
| Formato de pesos | Binario propietario `moe_wht64_ldlq_325.bin` (36.641.470.272 bytes, 34,125 GiB); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto corresponde a un modelo base MoE de tipo Mistral/NemoChonk con 95B parametros totales y 7B activos, estructurado en 28 capas con 512 expertos enrutados por capa. La cuantizacion se aplica exclusivamente a los tensores de los expertos enrutados (w1, w3, w2); las capas densas GDP/DSA/Latent, el LM-head, MTP y la vision de Pixtral permanecen en el checkpoint oficial.

La tecnica de compresion combina tres elementos: una transformada de Hadamard sesgada de bloque 64 (WHT-64) para decorrelacionar los pesos antes de cuantizar, un codebook no lineal de 3,25 bits por peso (Q3_NL) y una cuantizacion Hessian-LDLQ en doble precision (H1+D2) calibrada con el script `tools/calibrate_v5_ldlq.py` del repositorio spark.cu. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base (numero de tokens, composicion, uso de RLHF/DPO), ya que esta ficha se centra en el artefacto cuantizado y no en el modelo preentrenado.

## Capacidades

- Generacion de texto y razonamiento de dominio general, heredadas del modelo base Mistral 5 Nano (95B-A7B).
- Razonamiento matematico y resolucion de problemas, evaluado en benchmarks tipo GPQA-Diamond y MMLU-Pro.
- Generacion de codigo, evaluada en HumanEval y LiveCodeBench.
- Capacidades de vision mediante Pixtral Vision, activada en el motor spark.cu (se reporta una prueba de QA de vision con 710 ms).
- Soporte de contexto largo: la configuracion de despliegue incluye un pool KV paginado de 1M tokens y una prueba de needle-in-a-haystack con 34.729 tokens a 4.124 tok/s.
- Compatibilidad con modelos derivados: Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked y Blackfrost-EAGLE3-V2, sin modificar los tensores MoE enrutados.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento (etiquetas think) en la informacion disponible.

## Casos de uso

- Inferencia local en DGX Spark: el artefacto esta disenado para ejecutarse en una unica NVIDIA DGX Spark (GB10 sm_121a, 273 GB/s) con spark.cu v6-crown, ofreciendo 93,2 tok/s en C1 y hasta 210,2 tok/s en C16, lo que permite servir un MoE de 95B en hardware de borde.
- Servicio de chat interactivo con contexto largo: el pool KV paginado de 1M tokens y el rendimiento de prefill (4.641,5 tok/s en frio, 141,1 ms en caliente a 8K) lo hacen adecuado para conversaciones multi-turno con documentos extensos.
- Procesamiento de documentos con vision: la integracion con Pixtral Vision permite tareas de QA sobre imagenes con latencia de 710 ms, util en pipelines de extraccion de informacion de PDFs escaneados o capturas.
- Generacion de codigo asistida: con HumanEval al 92,68% y LiveCodeBench al 61,0% en la configuracion spark.cu v6-crown, es viable como asistente de programacion en entornos con GPU de un solo nodo.
- Razonamiento cientifico y matematico: GPQA-Diamond al 79,29% y MMLU-Pro al 80,00% en la configuracion cuantizada, adecuado para asistencia en tareas de dominio tecnico con requisitos de privacidad local.
- Despliegue con restricciones de VRAM: la opcion SPARK_FREE_MXFP4_PREFILL=1 reduce el consumo a unos 45 GiB, permitiendo ejecutar el modelo en configuraciones con memoria limitada manteniendo el esquema de cuantizacion de 3,25 bpw.
- Evaluacion de tecnicas de cuantizacion: el artefacto sirve como referencia reproducible para investigar el impacto de WHT-64 y Hessian-LDLQ en modelos MoE, con metricas de KL y perplejidad publicadas frente a la referencia nativa.

## Benchmarks y rendimiento

| Configuracion | Mean KL (262K) | Median KL | PPL Delta | GPQA-Diamond (n=198) | MMLU-Pro (n=500) | HumanEval (n=164) | LiveCodeBench (n=100) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Native Reference (BF16 + MXFP4 k=10) | 0,0000 | 0,0000 | 0,00% | 78,79% | 79,60% | 92,68% | 67,3% |
| 3,25 bpw H1+D2 LDLQ (MoE-only w/ BF16) | 0,0483 | 0,0052 | +3,46% | — (Top-1 94,10%, Top-5 99,90%) | — | — | — |
| spark.cu v6-crown (3,25 bpw LDLQ k=8 + INT4/FP8 Non-MoE) | 0,0814 | 0,0178 | +6,00% | 79,29% | 80,00% | 92,68% | 61,0% |

Rendimiento en vivo en 1x DGX Spark (GB10 sm_121a, v6-crown + Pixtral Vision ON):

| Metrica | spark.cu v6-crown |
|---|---:|
| Tech2Wild C1 Median (temp=0, effort=low) | 93,2 tok/s (json 108,9; math 101,1; format 99,3; summary 98,4; coding 93,5; prose 90,4) |
| Tech2Wild C4 / C8 / C16 Aggregate | 137,1 / 173,6 / 210,2 tok/s (410,6 kernel) |
| Cold 8K / Warm 8K Prefill | 4.641,5 tok/s / 141,1 ms (54.272 eff) |
| Production Parity Suite | 7/7 PASS (710 ms Pixtral Vision QA; 34.729-tok Paged KV Needle a 4.124 tok/s) |
| VRAM Footprint (con pool KV de 1M tokens + Vision) | 97,82 GiB (~45 GiB con SPARK_FREE_MXFP4_PREFILL=1) |

## Requisitos de hardware

- VRAM estimada: 97,82 GiB con pool KV de 1M tokens y vision activada; aproximadamente 45 GiB con SPARK_FREE_MXFP4_PREFILL=1.
- GPU objetivo: 1x NVIDIA DGX Spark (GB10 sm_121a, 273 GB/s de ancho de banda).
- No se documenta compatibilidad con GPU consumer (RTX 4090, etc.) ni con A100/H100; el artefacto esta especificamente optimizado para spark.cu y la arquitectura GB10.
- Opciones de despliegue: motor spark.cu v6-crown (repositorio github.com/andginja/spark.cu). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato de pesos es un binario propietario.
- Latencia y throughput: 93,2 tok/s en C1, hasta 210,2 tok/s en C16; prefill de 4.641,5 tok/s en frio y 141,1 ms en caliente para 8K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-WHT64-LDLQ-3.25bpw (este) | 95B totales / 7B activos | Pool KV de 1M tokens en despliegue | GPQA 79,29%, MMLU-Pro 80,00%, HumanEval 92,68%, LiveCodeBench 61,0% | Mistral 5 Ecosystem Open-Weight License | Hugging Face (0 descargas, 0 likes) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | No disponible | GPQA 78,79%, MMLU-Pro 79,60%, HumanEval 92,68%, LiveCodeBench 67,3% (referencia nativa) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (modelo oficial) |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B totales / 7B activos (derivado) | No disponible | No disponible | No disponible | Hugging Face (compatible con este artefacto) |
| Blackfrost-EAGLE3-V2 | No disponible | No disponible | No disponible | No disponible | Hugging Face (compatible con este artefacto) |

## Limitaciones y advertencias

- El artefacto no es un modelo autonomo: requiere cargar el checkpoint oficial mistralai/NemoChonk-Nano-95B-A7B-Preview y el motor spark.cu; no funciona con frameworks estandar de inferencia (vLLM, llama.cpp, TGI).
- La cuantizacion introduce una degradacion medible: +3,46% de perplejidad en el modo MoE-only con BF16 y +6,00% en la configuracion completa spark.cu v6-crown; LiveCodeBench cae de 67,3% a 61,0%.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones de uso comercial que deben revisarse en LICENSE.md antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento en dominios fuera de los benchmarks publicados.
- El rendimiento reportado esta medido exclusivamente en 1x DGX Spark (GB10 sm_121a); no hay datos de latencia ni throughput en otras GPU.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin pipeline declarado ni validacion comunitaria; conviene verificar la integridad del binario mediante el SHA-256 publicado (98145a13fa3a1da4df34c1ae56e0668fc7ad1580fc7987adf4a77213c3e98b42).
- Riesgo de alucinacion no cuantificado en la informacion disponible; se recomienda evaluar en el dominio de aplicacion antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/andginja/Mistral-5-Nano-95B-A7B-WHT64-LDLQ-3.25bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio del motor: https://github.com/andginja/spark.cu
- Script de calibracion: https://github.com/andginja/spark.cu/blob/main/tools/calibrate_v5_ldlq.py
- Derivado compatible (Derisked): https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Derivado compatible (EAGLE3-V2): https://huggingface.co/Blackfrost-EAGLE3-V2
