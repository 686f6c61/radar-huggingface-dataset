# Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave

## Resumen

NemoChonk-Nano-95B-A7B-1.74bpw-Weave es una cuantizacion de muy baja precision (1,74 bits por peso) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario Grawnch. Se trata de un MoE disperso de 95.000 millones de parametros totales con 7.000 millones activos por token, cuantizado mediante el esquema propietario Weave WV-v8.0 (QTIP-V2 para los expertos enrutados y NVFP4 para el tronco de atencion y FFNs densos), con el objetivo de caber en GPU de consumo de 24 GB como la RTX 4090 o la RTX 3090.

El modelo base combina una arquitectura hibrida Gated DeltaProduct, atencion Sparse MQA, 512 expertos con enrutado top-10 y residuales anchos (num_residuals=3), ademas de una torre de vision y un drafter nativo de prediccion multi-token (MTP) de profundidad 3. La cuantizacion reduce el checkpoint a 24,97 GiB en disco y un pico de VRAM medido de 22,19 GiB con contexto de 8K en KV Q8, manteniendo el 100% de los expertos residentes en GPU.

Es relevante ahora porque demuestra que es viable ejecutar un modelo MoE multimodal de 95B en hardware de consumo mediante cuantizacion mixta por capas ponderada por Fisher y destilacion STE de una sola ronda, con una degradacion medida de KLD del 41,3% respecto al checkpoint PTQ inicial y una velocidad de 135 tok/s en Blackwell (230 tok/s con MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaProduct + Sparse MQA + Shortcut MoE (512 expertos, top-10) + Wide Residual (num_residuals=3) + torre de vision + MTP profundidad 3 |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 8192 tokens verificados (KV Q8); no se especifica el maximo nativo del modelo base |
| Tipos de cuantizacion | Weave WV-v8.0: QTIP-V2 1,7384 bpw (expertos MoE), NVFP4 (tronco GDP/DSA/Shared/Dense), SWZ8 (lm_head y torre de vision ~8,5 bpw), BF16 (embeddings), Q8 (KV cache) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con nombre propio) |
| Formato de pesos | safetensors (43 shards) + params.json + tekken.json + wv_manifest.json |

## Arquitectura y entrenamiento

El modelo base es una arquitectura hibrida que combina capas de Gated DeltaProduct (GDP) con rango 3 y transformaciones de Householder, atencion Sparse MQA y bloques Shortcut MoE con 512 expertos y enrutado top-10, todo ello con residuales anchos de profundidad 3. La torre de vision procesa entradas image-text-to-text, y el modelo incorpora un drafter nativo de Multi-Token Prediction de profundidad 3 que permite generar 3 tokens por paso con una tasa de acuerdo de cableado del 86,96%.

La cuantizacion se ha realizado mediante PTQ de precision mixta ponderada por Fisher, seguida de un pulido de co-destilacion STE de una sola ronda (R1, 256 pasos). Segun la model card, esto reduce el KLD medio en 10 dominios de 0,3403 a 0,1996 (-41,3%), con una mejora del 49,0% en los 4 dominios core y del 37,2% en los 6 dominios OOD. La evaluacion se realizo sobre 40.920 posiciones de tokens held-out sin solapamiento de 12-gramas con la calibracion.

## Capacidades

- Generacion de texto multimodal (image-text-to-text) con torre de vision integrada.
- Razonamiento y matematicas (dominio "Math & Reasoning" evaluado con KLD de 0,1626).
- Generacion de codigo en Python, TypeScript, SQL, C++, Rust y JSON/tool-call.
- Soporte de tool calling y function calling (dominio JSON/Tool-Call evaluado, con PPL final inferior al profesor: 1,7457 frente a 1,9945).
- Razonamiento multi-paso y agentes, con prediccion multi-token nativa para acelerar la decodificacion.
- Capacidades multilingues en 12 idiomas (europeos, asiaticos y arabe/hindi).
- Modo de decodificacion especulativa integrado mediante MTP de profundidad 3.
- Ejecucion en CUDA, Vulkan y Metal (Apple Silicon), con soporte explicito para Blackwell sm_120.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con 8K tokens de contexto en KV Q8 y soporte multilingue en 12 idiomas, lo que permite atender usuarios en espanol, frances, aleman o japones sin cambiar de modelo.
- Generacion de codigo en produccion: con tool calling y buen rendimiento en Python, TypeScript, C++ y Rust (KLD entre 0,10 y 0,27), puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o reparacion automatica de errores.
- Asistentes de vision por computador en local: la torre de vision SWZ8_G32 se carga de forma perezosa solo en turnos con imagen y se libera tras la codificacion, lo que permite hacer VQA y descripcion de imagenes en una RTX 4090.
- Agentes autonomos con razonamiento multi-paso: el drafter MTP de profundidad 3 acelera la generacion a 230 tok/s en Blackwell, adecuado para bucles de agente donde la latencia por paso es critica.
- Procesamiento de documentos tecnicos multilingues: con 12 idiomas y contexto de 8K, sirve para resumir, traducir y extraer informacion de documentacion tecnica en entornos sin conexion.
- Despliegue en estaciones de trabajo Apple Silicon: el soporte Metal y el presupuesto de 22,19 GiB de VRAM permiten ejecutar el modelo en Mac con 32 GB de memoria unificada.
- Evaluacion e investigacion de tecnicas de cuantizacion: el modelo incluye manifiesto wv_manifest.json y metricas detalladas por dominio, util como referencia reproducible para estudiar PTQ de muy baja precision en MoE.

## Benchmarks y rendimiento

Resultados de evaluacion de la cuantizacion frente a los logits del profesor nativo (40.920 posiciones held-out):

| Dominio | PPL profesor | KLD PTQ | PPL final | KLD final (delta PPL) | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Python Code | 3,1577 | 0,1594 | 3,3348 | 0,1047 (+5,61%) | 86,31% | 96,31% |
| TypeScript / SQL | 1,9850 | 0,2226 | 2,2975 | 0,1806 (+15,74%) | 90,44% | 98,92% |
| Math & Reasoning | 2,0880 | 0,2098 | 2,3284 | 0,1626 (+11,51%) | 88,54% | 98,88% |
| Multilingual Prose (DE/ES/FR/JA) | 6,2395 | 0,4960 | 7,3762 | 0,2194 (+18,22%) | 79,30% | 97,07% |
| Chinese Prose (zh) | 7,6440 | 0,3463 | 9,1220 | 0,2146 (+19,34%) | 80,13% | 97,29% |
| WikiText-2 Test | 8,2867 | 0,3993 | 9,0709 | 0,1894 (+9,46%) | 81,11% | 97,41% |
| C++ Code | 2,6627 | 0,2567 | 2,8532 | 0,1636 (+7,15%) | 89,12% | 98,36% |
| C4 Validation | 10,9274 | 0,4228 | 11,9335 | 0,1507 (+9,21%) | 81,38% | 98,34% |
| Rust Code | 2,7574 | 0,3551 | 3,3425 | 0,2652 (+21,22%) | 83,75% | 97,26% |
| JSON / Tool-Call | 1,9945 | 0,5350 | 1,7457 | 0,3455 (-12,47%) | 90,08% | 97,48% |
| CORE-4 Mean | 4,9431 | 0,2978 | 5,3844 | 0,1519 (+8,93%) | 84,33% | 97,73% |
| OOD-6 Mean | 3,3393 | 0,3686 | 3,7019 | 0,2315 (+10,86%) | 85,47% | 97,73% |
| ALL-10 Overall Mean | 3,9065 | 0,3403 | 4,3004 | 0,1996 (+10,08%) | 85,02% | 97,73% |

Rendimiento medido en Blackwell (RTX PRO 6000, sm_120a): 135,37 tok/s en B=1 con CUDA Graph, 230,18 tok/s con MTP nativo de profundidad 3 (factor 1,70x, 3,00 tok/paso), y prefill de 1.787,7 tok/s (PF-2048) y 1.737,5 tok/s (PF-8192). Acuerdo de cableado MTP profundidad 1 del 86,96% (60/69 en prompts de matematicas, codigo y prosa).

## Requisitos de hardware

- VRAM pico medida: 22,19 GiB con 8K de KV Q8, estados GDP y MTP de profundidad 3, sin offload de expertos.
- Cabe en GPU de consumo de 24 GB: RTX 4090 y RTX 3090.
- Cabe en Apple Silicon con 32 GB de memoria unificada (via Metal).
- GPU de datacenter recomendadas: RTX PRO 6000 (Blackwell sm_120a, donde se midio el rendimiento), A100/H100 para mayor throughput.
- Despliegue mediante el runtime propietario wv_runtime (libreria "custom"), con soporte CUDA, Vulkan y Metal. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Los embeddings BF16 (1,50 GiB) pueden residir en RAM del sistema con --embed-in-ram, liberando VRAM.
- La torre de vision (1,65 GiB) se carga de forma perezosa solo en turnos con imagen y se libera tras la codificacion.
- Latencia y throughput medidos en Blackwell: 135 tok/s B=1 y 230 tok/s con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-1.74bpw-Weave | 95B totales / 7B activos | 8K verificado | QTIP-V2 + NVFP4 + SWZ8 | mistral-5-ecosystem-open-weight-license | Hugging Face (Grawnch) |
| NemoChonk-Nano-95B-A7B-2.25bpw-Weave | 95B totales / 7B activos | no disponible | Weave 2,25 bpw | mistral-5-ecosystem-open-weight-license | Hugging Face (Grawnch), tier de 32 GB |
| NemoChonk-Nano-95B-A7B-Preview (profesor) | 95B totales / 7B activos | no disponible | BF16/FP original | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |

No se dispone de datos comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,74 bpw degrada la perplejidad entre un 5,6% y un 21,2% segun el dominio; Rust y chino son los dominios mas afectados.
- La licencia mistral-5-ecosystem-open-weight-license no es una licencia open source estandar; hay que revisar LICENSE.md para conocer las restricciones de uso comercial.
- El runtime es propietario (libreria "custom", wv_runtime) y no se documenta compatibilidad con los ecosistemas habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad.
- El contexto verificado es de 8K tokens en KV Q8; no se especifica el maximo nativo del modelo base ni el comportamiento mas alla de 8K.
- La evaluacion de vision solo menciona una comprobacion de humo (smoke check) de VQA, sin metricas detalladas publicadas.
- El modelo hereda los sesgos y riesgos de alucinacion del modelo base, agravados por la cuantizacion agresiva.
- El numero de descargas (73) y likes (0) es bajo, por lo que hay poca validacion comunitaria independiente.
- La fecha de creacion (2026-12-18) y el modelo base "Preview" sugieren un ecosistema reciente con soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Tier alternativo 2.25 bpw: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave
- Licencia: LICENSE.md (referenciado en la model card, sin URL directa en la informacion disponible)
