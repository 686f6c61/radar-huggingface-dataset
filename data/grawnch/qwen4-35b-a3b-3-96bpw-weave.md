# Grawnch/Qwen4-35B-A3B-3.96bpw-Weave

## Resumen

Qwen4-35B-A3B-3.96bpw-Weave es una cuantizacion vectorial de alta fidelidad del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch bajo el esquema propietario Weave (WV-v6.5). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 56,82 mil millones de parametros totales, de los cuales 20,5 mil millones corresponden a una tabla de embeddings N-gram por capa (PLE), e incluye una torre de vision de 27 bloques y una capa nativa de prediccion multi-token (MTP). La cuantizacion reduce el peso en VRAM a 18,55 GiB para los pesos activos residentes en GPU, manteniendo la tabla PLE en SSD mediante lectura directa O_DIRECT.

El objetivo del autor es permitir que un modelo de esta categoria se ejecute integramente en GPUs de consumo con 24 GB o mas de VRAM (denominadas "TokenWing" en la model card), conservando una fidelidad medida en KLD de 0,05187 frente a los logits del profesor en BF16 puro, con un 90,57% de acuerdo top-1. La cuantizacion combina codecs WV6_4B38 para las proyecciones down y gate_up del MoE enrutado, SWZ8_G32 a 8,5 bits para el nucleo denso y la torre de vision, y una destilacion STE global de una epoca sobre 524.000 tokens sin fuga de datos.

El modelo es relevante porque demuestra que es posible comprimir un MoE multimodal de casi 57.000 millones de parametros hasta 18,55 GiB de VRAM sin degradar de forma apreciable el rendimiento frente a cuantizaciones GGUF de referencia como UD-Q3_K_XL, y superando a alternativas como RadixArk NVFP4 en KLD combinado. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con torre de vision (27 bloques ViT), nucleo denso GDN (30 capas) + QSA (10 capas), SharedExp, lm_head y capa MTP nativa de 1 nivel |
| Parametros totales | 56,82 mil millones (incluye 20,5 mil millones de tabla PLE N-gram, 32,21 mil millones de MoE enrutado y 0,51 mil millones de embed_tokens) |
| Parametros activos | 3 mil millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WV6_4B38 (4,375 bits) en down_proj y 4B38/VQ4096 en gate_up (media 3,959 bpw); SWZ8_G32 (8,5 bits) en nucleo denso, vision y embed_tokens; ple_q8_0 (8,5 bits) en tabla PLE; variantes WV-v6.5-Ultra, WV-v6.5-16GB y WV-v6.5-12GB con PLE-Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repackeados, con codecs WV6, SWZ8_G32 y ple_q8_0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 40 capas y 256 expertos enrutados, top-32 en el enrutamiento, mas una torre de vision de 27 bloques ViT con merger. El nucleo denso combina 30 capas GDN (Gated DeltaNet) y 10 capas QSA, con SharedExp y lm_head. Incluye una capa MTP nativa que permite decodificacion especulativa. La tabla PLE N-gram de 20,5 mil millones de parametros se divide en 128 shards y se almacena en disco.

La cuantizacion Weave WV-v6.5 aplica un pipeline PTQ multi-etapa: reweighting de kernel estacionario de Mercer, cirugia de router con datos retenidos, asignacion de tiers por knapsack de ganancia marginal exacta, GPTQ Mahalanobis con BM-SDP y WhH 8x5 para regimen sub-2-bit, y SVD Rank-8 en dominio rotado sobre down_proj. Posteriormente se ejecuta una co-destilacion STE global end-to-end sobre las 40 capas con LoRA Rank-32 en QSA/GDN y Rank-64 en lm_head, durante 1,00 epoca con 524.000 tokens sin fuga, contra logits top-128 del profesor en BF16 puro, manteniendo congelados mHC, RMSNorm y PLE. La verificacion de repack muestra una brecha de 0,00e+00 KLD entre la STE en memoria y la recarga desde disco.

## Capacidades

- Generacion de texto y razonamiento multimodal, incluyendo respuesta a preguntas visuales (VQA) verificada mediante smoke check con 100 tokens visuales.
- Razonamiento matematico evaluado en AIME 2025 (30 problemas, modo xhigh) a traves del runtime wv-serve.
- Generacion de codigo evaluada en HumanEval y MBPP-Test con KLD medido de 0,0339.
- Capacidades de vision nativas mediante la torre ViT de 27 bloques, con coseno end-to-end de 0,99965 tras cuantizacion SWZ8_G32.
- Decodificacion especulativa mediante la capa MTP nativa de 1 nivel, cuantizada con WV6_4B38 y VQ4096.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking con etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo de 24 GB: el modelo cabe integramente en una RTX 4090 o RTX 5090 con 18,55 GiB de pesos residentes en VRAM y margen para cache KV, lo que permite ejecutar un MoE multimodal de 57.000 millones de parametros en hardware de escritorio.
- Atencion al cliente multimodal: la torre de vision permite procesar capturas de pantalla o imagenes enviadas por el usuario junto con texto multi-turno, manteniendo la tabla PLE en SSD para no consumir VRAM adicional.
- Asistencia en programacion: con KLD de 0,0339 en HumanEval/MBPP-Test, el modelo es adecuado para autocompletado y generacion de codigo en entornos de desarrollo integrado, siempre que se disponga de una GPU con 24 GB o mas.
- Razonamiento matematico asistido: el modelo ha sido evaluado en AIME 2025 con el runtime wv-serve y batching continuo, lo que lo hace util para tutoria o resolucion de problemas matematicos en produccion.
- Procesamiento de documentos con imagenes: la torre de vision cuantizada a 8,5 bits permite extraer informacion de facturas, formularios o graficos sin sacrificar VRAM para el modelo de lenguaje.
- Servidor de inferencia con batching continuo: el runtime wv-serve v1.5.9 soporta batching continuo (B=30 en la evaluacion AIME) sobre una sola GPU RTX PRO 6000 Blackwell, adecuado para desplegar el modelo como servicio interno.
- Prototipado e investigacion: la licencia Apache 2.0 y el formato safetensors permiten integrar el modelo en pipelines de evaluacion y experimentacion sin restricciones comerciales.

## Benchmarks y rendimiento

Validacion ciega sobre All_Val_32768 (16 x 2048 tokens disjuntos de WT2-Test y C4-Val), comparando contra logits del profesor en BF16 puro:

| Etapa | KLD ciego | PPL estudiante | PPL profesor BF16 | Delta PPL | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|
| WV-v6.5 PTQ (BEFORE_ARM_B3) | 0,05365 | 8,3069 | 8,2908 | +0,0161 | 90,55% |
| Post Arm B3 v3-STE (AFTER_MERGED_REPACKED) | 0,05187 | 8,0916 | 8,2908 | -0,1992 | 90,57% |

Evaluacion ciega en 4 dominios (49.120 tokens puntuados):

| Modelo / cuantizacion | VRAM | KLD combinado | Top-1 | WT2 KLD | C4 KLD | Math KLD | Code KLD |
|---|---:|---:|---:|---:|---:|---:|---:|
| RadixArk NVFP4 (FP8 PLE) | 25,32 GiB | 0,07762 | 90,24% | - | - | - | - |
| UD-Q3_K_XL (IQ4_NL / Q8_0) | 18,87 GiB | 0,05116 / 0,04952 | 91,54% / 91,77% | 0,0675 | 0,0431 | 0,0480 | 0,0376 |
| WV-v6.5-Ultra (PLE-Q8_0) | 18,49 GiB | 0,05069 | 91,95% | 0,0674 | 0,0424 | 0,0505 | 0,0339 |
| UD-IQ2_S (IQ4_NL / Q8_0) | 13,90 GiB | 0,11390 / 0,11346 | 87,94% / 87,77% | 0,1500 | 0,1011 | 0,0950 | 0,0861 |
| WV-v6.5-16GB (PLE-Q4_0 / Q8_0) | 13,96 GiB | 0,10353 / 0,10210 | 88,67% / 88,48% | 0,1395 | 0,0903 | 0,0949 | 0,0668 / 0,0630 |
| UD-IQ2_XXS (IQ4_NL / Q8_0) | 11,90 GiB | 0,16706 / 0,16606 | 84,94% / 85,02% | 0,2208 | 0,1536 | 0,1343 | 0,1193 |
| WV-v6.5-12GB (PLE-Q4_0 / Q8_0) | 11,70 GiB | 0,17299 / 0,17217 | 85,14% / 85,26% | 0,2335 | 0,1572 | 0,1405 | 0,1160 / 0,1134 |

Evaluacion AIME 2025: realizada end-to-end con wv-serve (wv_runtime v1.5.9) sobre 1 x RTX PRO 6000 Blackwell, B=30 con batching continuo, modo xhigh. Los resultados numericos de esta evaluacion no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,55 GiB de pesos en VRAM para la variante Ultra (100% de pesos activos residentes); la tabla PLE (20,27 GiB) permanece en SSD con lectura O_DIRECT y un LRU de hasta 1 GiB en RAM, sin consumir VRAM.
- Variante WV-v6.5-16GB: 13,96 GiB de VRAM con PLE-Q4_0.
- Variante WV-v6.5-12GB: 11,70 GiB de VRAM con PLE-Q4_0.
- GPU recomendadas: RTX PRO 6000 Blackwell (usada en la evaluacion AIME), RTX 4090, RTX 5090 y cualquier GPU con 24 GB o mas de VRAM. La model card menciona "24 GB+ / TokenWing" como objetivo.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 5090 (24 GB y 32 GB respectivamente) con margen para cache KV.
- Opciones de despliegue: runtime propietario wv-serve (wv_runtime v1.5.9) mencionado en la model card. Soporte para vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Almacenamiento: se requiere SSD o NVMe para la tabla PLE (20,27 GiB en 128 shards) por defecto; en hosts con HDD se recomienda precargar PLE en RAM si hay 36 GiB disponibles (ple_q8_0) o 24 GiB (ple_q4_0) para evitar stalls de 40-80 ms/token.
- Latencia y throughput: overhead de TPS por lectura de PLE desde SSD estimado en menos del 1-3% segun el autor. No se proporcionan cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo / cuantizacion | Parametros | VRAM | KLD combinado | Top-1 | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| WV-v6.5-Ultra (este modelo) | 56,82B totales / 3B activos | 18,49 GiB | 0,05069 | 91,95% | Apache 2.0 | safetensors |
| UD-Q3_K_XL | 56,82B totales / 3B activos | 18,87 GiB | 0,05116 / 0,04952 | 91,54% / 91,77% | Apache 2.0 (heredada) | GGUF (IQ4_NL / Q8_0) |
| RadixArk NVFP4 | 56,82B totales / 3B activos | 25,32 GiB | 0,07762 | 90,24% | no disponible | no disponible |
| WV-v6.5-16GB | 56,82B totales / 3B activos | 13,96 GiB | 0,10353 / 0,10210 | 88,67% / 88,48% | Apache 2.0 | safetensors |
| UD-IQ2_S | 56,82B totales / 3B activos | 13,90 GiB | 0,11390 / 0,11346 | 87,94% / 87,77% | Apache 2.0 (heredada) | GGUF (IQ4_NL / Q8_0) |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni de la cuantizacion; se desconoce el comportamiento diferencial en dominios sensibles.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; la cuantizacion introduce una degradacion medible (KLD 0,05187 frente a BF16) que puede amplificar errores en tareas de razonamiento largo.
- La tabla PLE depende de lectura desde SSD mediante O_DIRECT; en sistemas sin NVMe o con HDD se producen stalls de 40-80 ms/token que degradan gravemente la latencia.
- El runtime wv-serve es propietario y especifico del esquema Weave; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad del despliegue.
- La longitud de contexto no esta documentada en la informacion proporcionada; no se puede garantizar el comportamiento en contextos largos.
- Los idiomas soportados no estan documentados; se desconoce el rendimiento multilingue tras la cuantizacion.
- La evaluacion AIME 2025 se realizo con un unico runtime y una unica GPU (RTX PRO 6000 Blackwell); no hay datos de reproducibilidad en otras configuraciones.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener terminos adicionales que no se detallan en la informacion proporcionada.
- El repositorio tiene 56 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente (diciembre de 2026) sin validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.96bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de evaluacion AIME 2025: https://huggingface.co/datasets/MathArena/aime_2025
- Paper, blog, repositorio o demo del esquema Weave WV-v6.5: no disponible en la informacion proporcionada.
