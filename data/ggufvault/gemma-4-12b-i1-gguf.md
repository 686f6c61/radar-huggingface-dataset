# ggufvault/gemma-4-12B-i1-GGUF

## Resumen

`ggufvault/gemma-4-12B-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo `google/gemma-4-12B`, publicado por ggufvault el 22 de diciembre de 2026. La quantizacion incluida es una única variante `IQ4_XS` generada con `llama.cpp` y ponderada mediante Importance Matrix (imatrix) con el corpus de calibración `bartowski_v6`, un mixto de chat multi-turno, tool calling, razonamiento matemático CoT y código. El objetivo es ofrecer una versión compacta (6,88 GB, ~4,25 bpw) del modelo base de 11,96B parámetros para ejecución local en GPU de consumo.

El modelo base pertenece a la familia Gemma 4 de Google y emplea la arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), con capacidades multimodales que abarcan texto, imagen y audio (etiquetas `image-text-to-text` y `any-to-any`). La ventana de contexto se extiende hasta 128k tokens según los benchmarks de long context reportados por Google (MRCR v2 con 8 agujas a 128k), y el modelo compite en la gama de 12B con resultados competitivos frente a Gemma 3 27B en MMLU Pro (77,2% frente a 67,6%) y LiveCodeBench v6 (72,0% frente a 29,1%).

Este repositorio resulta relevante para desarrolladores que quieren desplegar Gemma 4 12B en entornos con VRAM limitada (a partir de ~8,4 GB) sin recurrir a servicios en la nube, usando herramientas estándar del ecosistema GGUF como llama.cpp, Ollama, LM Studio, Jan u Open WebUI. La licencia es Apache 2.0, lo que permite uso comercial sin las restricciones adicionales de la Gemma Community License de modelos anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`), multimodal |
| Parametros totales | 11.907.350.576 (11,96B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 128k tokens (referencia de benchmarks del modelo base) |
| Tipos de cuantizacion | IQ4_XS (iMatrix); el autor remite a `ggufvault/gemma-4-12B-GGUF` para Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo más `imatrix.dat`) |

## Arquitectura y entrenamiento

El modelo base es `Gemma4UnifiedForConditionalGeneration`, una arquitectura unificada multimodal de Google que cubre texto, imagen y audio en un único stack de parámetros (tags `image-text-to-text` y `any-to-any`). El modelo cuenta con 11,96B parámetros sin evidencia de diseño MoE (no se reportan parámetros activos separados); pertenece a la misma generación que Gemma 4 31B, 26B A4B, E4B y E2B, donde únicamente el 26B A4B tiene nomenclatura de MoE. Los detalles internos del bloque (tipo de atención, número de capas, dimensión de embeddings) no se proporcionan en la información disponible.

Esta ficha corresponde a la cuantización, no al entrenamiento del modelo. La cuantización IQ4_XS se ha generado con `llama.cpp` usando una Importance Matrix calculada con el corpus `bartowski_v6` ("GGUFVault v6 Hybrid"), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada cubre chat multi-turno, function/tool calling, razonamiento matemático CoT y fragmentos de código, y se emplea para preservar las capas más sensibles del modelo en las regiones relevantes para esos dominios. El archivo `imatrix.dat` se incluye en el repositorio para trazabilidad y para permitir recalcular otras cuantizaciones sobre la misma matriz. No se describe el proceso de entrenamiento del modelo base (tokens, dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo "thinking" heredado de Gemma 4 (etiquetas think en la model card del base).
- Generación y comprensión de código, evaluada en LiveCodeBench v6 y Codeforces.
- Razonamiento matemático de competición (AIME 2026 no tools, 77,5% según benchmarks del base).
- Soporte multimodal: texto-imagen (MMMU Pro, MATH-Vision, OmniDocBench) y audio (CoVoST, FLEURS).
- Procesamiento de contexto largo con recuperación multi-aguja hasta 128k tokens (MRCR v2).
- Tool calling y function calling: el tag `Tau2` en los benchmarks del base mide exactamente ese comportamiento, y el corpus de calibración incluyó datos de herramientas.
- Capacidad multilingüe (MMMLU 83,4% del base), aunque la lista de idiomas concretos no está disponible en el repositorio de la cuantización.
- Inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todos los runtimes de GGUF estándar).

## Casos de uso

- Asistente de código en IDE o pipeline CI/CD: el modelo puede integrarse en herramientas que ya consumen GGUF mediante llama.cpp u Ollama y usarse para generación de código y revisión de diffs; sus resultados en LiveCodeBench v6 (72%) y Codeforces ELO 1659 lo sitúan por encima de modelos de su tamaño para tareas de programación.
- Atención al cliente multi-turno: con ventana de 128k y la fixture de formato turn de Gemma 4 (`<turn|>`, `<eos>`), permite conversaciones con historial largo o inclusión de documentación de producto sin resumir.
- Agentes con tool calling: dado que el corpus de calibración incluye fragmentos de function calling y el base reporta Tau2 69,0%, es adecuado para flujos de agente con llamadas encadenadas a APIs internas.
- Procesamiento de documentos con extracción visual: sus métricas en OmniDocBench 1.5 y MMMU Pro permiten usarlo para lectura de facturas, tablas o formularios escaneados mediante el pipeline multimodal del base (la cuantización IQ4_XS mantiene el stack multimodal, aunque conviene validar calidad frente al base).
- Transcripción y comprensión de audio en local: el modelo base reporta resultados de CoVoST 38,5 y FLEURS 0,069, útil para pipelines de subtitulado o análisis de llamadas en dispositivos con VRAM limitada.
- Copiloto de análisis matemático o financiero: combinando tool calling y el modo thinking, se puede emplear en calculadoras asistidas o pipelines de razonamiento numérico que requieren trazabilidad local.
- Despliegue offline en portátil con GPU de 12–16 GB: al caber en 8,4 GB de VRAM (IQ4_XS), permite prototipado rápido en un único equipo sin depender de servicios externos.

## Benchmarks y rendimiento

Los resultados siguientes proceden de la model card del repositorio y corresponden al modelo base **antes de la cuantización** (cifras de referencia de Google). No se han publicado resultados de benchmarks sobre la versión IQ4_XS específicamente.

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 3 27B (no think) |
|---|---:|---:|---:|---:|
| MMLU Pro | 77,2% | 82,6% | 85,2% | 67,6% |
| AIME 2026 no tools | 77,5% | 88,3% | 89,2% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% | 42,4% |
| Tau2 (media 3) | 69,0% | 68,2% | 76,9% | 16,2% |
| HLE no tools | 5,2% | 8,7% | 19,5% | – |
| BigBench Extra Hard | 53,0% | 64,8% | 74,4% | 19,3% |
| MMMLU | 83,4% | 86,3% | 88,4% | 70,7% |
| MMMU Pro | 69,1% | 73,8% | 76,9% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,131 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | – |
| CoVoST | 38,5 | – | – | – |
| FLEURS (menor es mejor) | 0,069 | – | – | – |
| MRCR v2 8 needle 128k | 43,4% | 44,1% | 66,4% | 13,5% |

## Requisitos de hardware

- VRAM mínima estimada para inferencia con IQ4_XS: ~8,4 GB (cifra que reporta el propio autor como "Min RAM / VRAM").
- GPU recomendadas: RTX 4070/4070 Ti/4080/4090 (16–24 GB) ofrecen margen para contexto largo; A100/H100 no son necesarios pero aceleran el serving en producción.
- Compatibilidad con GPU de consumo: sí, IQ4_XS cabe en RTX 3060 12 GB (con ventana reducida), RTX 4070 12 GB, RTX 4080 16 GB, RTX 4090 24 GB o GPUs con más de 12 GB de VRAM. En GPUs de 8 GB (RTX 3060 8 GB, RTX 4060) el modelo cabe pero deja poco margen para KV cache, por lo que se limita el contexto.
- Despliegue: llama.cpp (`llama serve -hf ...`), Ollama, LM Studio, Jan, Open WebUI, y cualquier stack compatible con GGUF.
- Latencia y throughput: no disponibles en la información del repositorio; dependen del hardware y del backend (llama.cpp CPU vs CUDA/Metal/Vulkan).
- En sistemas sin GPU dedicada, la ejecución CPU es posible pero con latencias altas; se recomienda al menos 12–16 GB de RAM del sistema y contexto reducido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento de referencia |
|---|---|---|---|---|---|
| Gemma 4 12B Unified (IQ4_XS, este repo) | 11,96B | hasta 128k | Apache 2.0 | GGUF, 6,9 GB | MMLU Pro 77,2% (base) |
| Gemma 4 12B Unified (GGUF estático Q4_K_M, mismo autor) | 11,96B | hasta 128k | Apache 2.0 | GGUF en otro repo | Mismo base, cuantización estándar |
| Gemma 4 26B A4B | no disponible (MoE, A4B activos ~4B) | hasta 128k | Apache 2.0 | pesos originales | MMLU Pro 82,6% |
| Gemma 4 31B | no disponible | hasta 128k | Apache 2.0 | pesos originales | MMLU Pro 85,2% |
| Gemma 4 E4B | no disponible | no disponible | Apache 2.0 | pesos originales | MMLU Pro 69,4% |
| Gemma 3 27B | 27B | 128k | Gemma Terms | GGUF y safetensors | MMLU Pro 67,6% |

Dentro de la propia familia Gemma 4, este repositorio es la puerta de entrada más ligera a los 12B unificados. Frente a Gemma 4 26B A4B y 31B, sacrifica 5–8 puntos en MMLU Pro y ~7 puntos en LiveCodeBench a cambio de poder ejecutarse en GPUs de 12–16 GB. Frente a Gemma 3 27B, ofrece mejor calidad por tamaño en todas las dimensiones evaluadas, además de una licencia Apache 2.0 más permisiva que la Gemma Terms.

## Limitaciones y advertencias

- La cuantización IQ4_XS introduce pérdida de precisión frente al base `bfloat16`; no se han publicado evaluaciones sobre la versión cuantizada, así que conviene medir la caída en las tareas críticas antes de producción.
- Riesgo de alucinación estándar en modelos de 12B (el base reporta HLE no tools 5,2% y HLE con búsqueda no disponible); en contextos largos el MRCR cae a 43,4%, por debajo de los modelos mayores de la familia.
- El repo no documenta qué idiomas están soportados explícitamente; aunque MMMLU del base es alto (83,4%), la calidad en idiomas distintos del inglés y los principales europeos puede variar.
- Restricciones de licencia: aunque este repositorio se publica como Apache 2.0, conviene revisar las condiciones de la licencia original de `google/gemma-4-12B` antes de redistribuir o de uso comercial, ya que los términos de la familia Gemma han variado entre generaciones.
- Aunque la cuantización mantiene el pipeline multimodal completo (texto, imagen, audio), la calidad de los encoders visuales y de audio no está calibrada específicamente en el corpus de imatrix; la degradación puede ser mayor en esas modalidades que en texto.
- El formato de prompt es específico de Gemma 4 (`<bos><|turn>system ... <turn|>`) y usa stop tokens `<turn|>` y `<eos>`; el incumplimiento del formato o el uso de EOS por defecto de otros modelos provoca degradación.
- El repositorio solo incluye una cuantización (IQ4_XS); si se necesita mayor calidad (Q5, Q6, Q8) hay que acudir al repositorio `ggufvault/gemma-4-12B-GGUF`.
- La carga de pesos en llama.cpp requiere usar shard `00001` si el modelo está troceado; descargas manuales incompletas se traducen en errores silenciosos.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/ggufvault/gemma-4-12B-i1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/google/gemma-4-12B
- Repositorio de cuantizaciones estándar del mismo autor: https://huggingface.co/ggufvault/gemma-4-12B-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo de cuantización principal: https://huggingface.co/ggufvault/gemma-4-12B-i1-GGUF/resolve/main/gemma-4-12B.i1-IQ4_XS.gguf
- Matriz de importancia (`imatrix.dat`): https://huggingface.co/ggufvault/gemma-4-12B-i1-GGUF/resolve/main/imatrix.dat
