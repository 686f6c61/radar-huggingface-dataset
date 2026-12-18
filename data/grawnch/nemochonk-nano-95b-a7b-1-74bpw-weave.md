# Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave

## Resumen

NemoChonk-Nano-95B-A7B-1.74bpw-Weave es una cuantizacion de muy baja precision (1,74 bits por peso) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Grawnch. El modelo original es un Mixture of Experts (MoE) de 95.000 millones de parametros totales con 7.000 millones activos, disenado por Mistral AI dentro de su ecosistema Mistral 5, que combina una columna vertebral hibrida (Gated DeltaProduct, Sparse MQA, FFN compartidas y densas) con 29 bloques MoE de 512 expertos y top-10, mas una torre de vision para tareas image-text-to-text.

La relevancia de esta variante reside en el formato de cuantizacion propio denominado Weave WV-v8.0, que comprime el checkpoint completo a 24,97 GiB en disco y permite inferencia con un pico de VRAM medido de 22,19 GiB, es decir, cabe en GPU de consumo como la RTX 4090 o la RTX 3090 de 24 GB, asi como en Apple Silicon de 32 GB. Incluye ademas un drafter nativo de Multi-Token Prediction de profundidad 3 que acelera la decodificacion.

El modelo soporta 12 idiomas (ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso, chino, arabe e hindi) y se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaProduct + Sparse MQA + 512 expertos Shortcut-MoE (top-10) + Wide Residual (num_residuals=3) + torre de vision SWZ8_G32 + drafter MTP de profundidad 3 |
| Parametros totales | 95B (modelo base) |
| Parametros activos | 7B (modelo base) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion usa ventanas de 8192 tokens con KV cache Q8 |
| Tipos de cuantizacion | Weave WV-v8.0: QTIP-V2 V2_IRW8x4_S2 L=16 (1,7384 bpw en MoE enrutado), NVFP4 en columna vertebral, SWZ8 en lm_head, SWZ8_G32 (~8,5 bpw) en torre de vision, QTIP-V2 1,75 bpw en drafter MTP |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors (43 shards) + params.json + tekken.json + wv_manifest.json |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE hibrida con 95B parametros totales y 7B activos por token. La columna vertebral combina capas Gated DeltaProduct (GDP) de rango 3 con Householder, atencion Sparse MQA, FFN compartidas y densas, y residuales anchos (num_residuals=3). El cuerpo MoE consta de 29 bloques Shortcut-MoE con 512 expertos cada uno y enrutamiento top-10. La torre de vision, cuantizada en SWZ8_G32, se carga de forma perezosa solo en turnos con imagen y se libera tras la codificacion. Ademas, incorpora un drafter nativo de Multi-Token Prediction de profundidad 3 (mtp_layer_00.safetensors) que predice hasta 3 tokens por paso.

Esta variante concreta es una cuantizacion post-entrenamiento (PTQ) con pesos mixtos ponderados por Fisher, seguida de un pulido de co-destilacion STE de una sola ronda (R1, 256 pasos). Segun la model card, ese pulido reduce el KLD medio de ALL-10 en un 41,3 % (de 0,3403 a 0,1996), el de CORE-4 en un 49,0 % y el de OOD-6 en un 37,2 %, y eleva el acuerdo de MTP de profundidad 1 del 84,06 % al 86,96 %. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento en 12 idiomas, con evaluacion especifica en prosa multilingue (DE/ES/FR/JA) y chino.
- Generacion de codigo en Python, TypeScript, SQL, C++ y Rust, con evaluacion de perplejidad y KLD frente al profesor.
- Razonamiento matematico, evaluado en el dominio "Math & Reasoning".
- Capacidades multimodales image-text-to-text mediante torre de vision SWZ8_G32 con carga perezosa.
- Soporte de tool calling y function calling, con dominio de evaluacion especifico "JSON / Tool-Call" (Top-1 90,08 %).
- Decodificacion especulativa nativa mediante Multi-Token Prediction de profundidad 3 (hasta 3,00 tokens por paso, 1,70x de aceleracion medida).
- Ejecucion en CUDA, Vulkan, Metal, Apple Silicon y Blackwell (sm_120).
- No se menciona modo de razonamiento extendido ni etiquetas think en la informacion disponible.

## Casos de uso

- Asistente multimodal en estacion de trabajo local: el modelo cabe en una RTX 4090 o RTX 3090 de 24 GB con 22,19 GiB de pico de VRAM, por lo que se puede desplegar un asistente image-text-to-text sin GPU de datacenter, cargando la torre de vision solo en turnos con imagen.
- Generacion de codigo asistida en IDE: con 7B parametros activos y soporte de tool calling, es adecuado para autocompletado y refactorizacion en Python, TypeScript, C++ y Rust, con una perdida de perplejidad medida del 5,61 % en Python y del 7,15 % en C++ respecto al profesor.
- Agentes con llamadas a herramientas: el dominio JSON / Tool-Call muestra Top-1 del 90,08 % y una mejora de perplejidad del 12,47 % frente al profesor, lo que lo hace util para pipelines de agentes que emiten JSON estructurado.
- Atencion al cliente multilingue: soporta 12 idiomas con Top-1 del 79,30 % en prosa multilingue y del 80,13 % en chino, adecuado para conversaciones multi-turno con ventanas de 8192 tokens.
- Analisis de documentos con imagenes: la torre de vision permite extraer informacion de capturas, diagramas o formularios en un flujo image-text-to-text, con la ventaja de que la torre se libera tras la codificacion.
- Despliegue en Apple Silicon: con 32 GB de memoria unificada y soporte Metal, se puede ejecutar en portatiles o Mac Studio para prototipado y evaluacion sin GPU dedicada.
- Servicio de inferencia de alto rendimiento en Blackwell: con 230,18 tok/s en decodificacion MTP y 1.787,7 tok/s de prefill en PF-2048 sobre RTX PRO 6000, es viable para cargas de batch pequeno en produccion.

## Benchmarks y rendimiento

La model card publica evaluaciones de perplejidad y KLD frente a los logits del profesor nativo sobre 40.920 posiciones de tokens retenidas, en 10 dominios. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Dominio | PPL profesor | PPL final | KLD final (delta PPL) | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|
| Python Code | 3,1577 | 3,3348 | 0,1047 (+5,61 %) | 86,31 % | 96,31 % |
| TypeScript / SQL | 1,9850 | 2,2975 | 0,1806 (+15,74 %) | 90,44 % | 98,92 % |
| Math & Reasoning | 2,0880 | 2,3284 | 0,1626 (+11,51 %) | 88,54 % | 98,88 % |
| Multilingual Prose (DE/ES/FR/JA) | 6,2395 | 7,3762 | 0,2194 (+18,22 %) | 79,30 % | 97,07 % |
| Chinese Prose (zh) | 7,6440 | 9,1220 | 0,2146 (+19,34 %) | 80,13 % | 97,29 % |
| WikiText-2 Test | 8,2867 | 9,0709 | 0,1894 (+9,46 %) | 81,11 % | 97,41 % |
| C++ Code | 2,6627 | 2,8532 | 0,1636 (+7,15 %) | 89,12 % | 98,36 % |
| C4 Validation | 10,9274 | 11,9335 | 0,1507 (+9,21 %) | 81,38 % | 98,34 % |
| Rust Code | 2,7574 | 3,3425 | 0,2652 (+21,22 %) | 83,75 % | 97,26 % |
| JSON / Tool-Call | 1,9945 | 1,7457 | 0,3455 (-12,47 %) | 90,08 % | 97,48 % |
| CORE-4 Mean | 4,9431 | 5,3844 | 0,1519 (+8,93 %) | 84,33 % | 97,73 % |
| OOD-6 Mean | 3,3393 | 3,7019 | 0,2315 (+10,86 %) | 85,47 % | 97,73 % |
| ALL-10 Overall Mean | 3,9065 | 4,3004 | 0,1996 (+10,08 %) | 85,02 % | 97,73 % |

Rendimiento medido en Blackwell (RTX PRO 6000, sm_120a): 135,37 tok/s en decodificacion cruda B=1 con CUDA Graph; 230,18 tok/s con MTP de profundidad 3 (1,70x, 3,00 tok/step); prefill de 1.787,7 tok/s (PF-2048) y 1.737,5 tok/s (PF-8192). Acuerdo de MTP de profundidad 1: 86,96 % (60/69).

## Requisitos de hardware

- VRAM estimada para inferencia: 22,19 GiB de pico medido con n_cold_in_ram=0, 8K Q8 KV, estados GDP y MTP de profundidad 3. Presupuesto objetivo de 22,50 GiB con 0 % de offload de expertos.
- Checkpoint en disco: 24,97 GiB en 43 shards safetensors, incluyendo torre de vision y drafter MTP.
- GPU recomendadas: RTX 4090 y RTX 3090 (24 GB) como objetivo de consumo; RTX PRO 6000 (Blackwell, sm_120a) para el rendimiento medido.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB; tambien en Apple Silicon de 32 GB.
- Opciones de despliegue: runtime propio wv_runtime (libreria custom); la model card menciona soporte CUDA, Vulkan, Metal, Apple Silicon y Blackwell sm_120. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 135,37 tok/s crudo y 230,18 tok/s con MTP en RTX PRO 6000; prefill de 1.787,7 tok/s en PF-2048. No hay datos para RTX 4090 ni Apple Silicon.
- Los embeddings (1,50 GiB en BF16) pueden residir en RAM del sistema con --embed-in-ram, liberando VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-1.74bpw-Weave | 95B totales / 7B activos | No disponible (evaluado a 8192) | PPL ALL-10 4,3004; 230,18 tok/s con MTP en RTX PRO 6000 | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas, 0 likes) |
| NemoChonk-Nano-95B-A7B-2.25bpw-Weave | 95B totales / 7B activos | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (companion tier de 32 GB) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | Profesor de referencia (PPL ALL-10 3,9065) | No disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks estandar ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,74 bpw introduce degradacion medible: la perplejidad media ALL-10 empeora un 10,08 % respecto al profesor, con un maximo del 21,22 % en Rust y del 19,34 % en chino.
- Riesgo de alucinacion: al ser una cuantizacion agresiva de un modelo MoE, la perdida de precision en los expertos enrutados puede aumentar errores en dominios poco representados en la calibracion.
- La evaluacion se limita a perplejidad y KLD frente al profesor; no hay resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) que permitan estimar el rendimiento real en uso.
- La longitud de contexto maxima no se declara de forma explicita; la evaluacion usa ventanas de 8192 tokens con KV Q8, por lo que contextos mayores no estan verificados.
- El modelo requiere un runtime propio (libreria custom, wv_runtime) y no se indica compatibilidad con ecosistemas estandar como vLLM, llama.cpp u Ollama, lo que limita su integracion.
- La licencia mistral-5-ecosystem-open-weight-license es una licencia "other" con terminos propios; es necesario revisar LICENSE.md antes de cualquier uso comercial.
- El repositorio registra 0 descargas y 0 likes, sin validacion independiente de la comunidad.
- La torre de vision se carga de forma perezosa; en turnos con imagen el pico de VRAM aumenta por encima de los 22,19 GiB medidos en texto.
- Los embeddings residen en RAM del sistema (1,50 GiB) si se usa --embed-in-ram; sin esa opcion el consumo de VRAM aumenta.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Tier companion 2.25 bpw: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave
- Licencia: LICENSE.md (referenciado en la model card, sin URL directa disponible)
