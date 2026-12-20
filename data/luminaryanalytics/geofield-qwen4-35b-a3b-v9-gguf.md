# LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v9-GGUF

## Resumen

GeoField-Qwen4-35B-A3B-v9-GGUF es un ajuste fino con aprendizaje por refuerzo verificable (RLVR) y posterior cuantizacion a GGUF del modelo base Qwen/Qwen4-35B-A3B, publicado por Luminary Analytics. El modelo parte de una arquitectura MoE con 56.376.690.560 parametros totales segun los metadatos del Hub (la model card indica 55,5B totales, 35B activos y 3B activos por token, mas tablas PLE N-gram de 20B descargadas a CPU). El entrenamiento anade 240 tareas verificables sin fuga de datos (120 de LiveCodeBench v1-v5, 60 de GSM8K/MATH y 60 tareas procedurales de Python) sobre las 150 tareas de la version v8, alcanzando 390 tareas RLVR acumuladas y 212 actualizaciones de gradiente mediante GRPO.

La relevancia practica del release reside en su estrategia de cuantizacion: mantiene en Q8_0 sin perdida las proyecciones densas por token (attn_, shexp, ssm_, hc_) y aplica cuantizacion imatrix calibrada con 64 fragmentos de WikiText-2 solo a los 256 expertos MoE enrutados. Segun la model card, esto permite que la variante Q2_K quepa en 15,2 GiB de VRAM con MTP activo manteniendo un 94,51 % en HumanEval, frente al 72,56 % que se obtiene al cuantizar tambien el backbone denso a 2-4 bits. El paquete incluye GGUFs Q4_K_M y Q2_K, un codificador de vision multimodal (mmproj) y cabezas de prediccion multi-token para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con backbone denso (proyecciones GatedDeltaNet, SSM y shared experts) y tablas PLE N-gram descargadas a CPU |
| Parametros totales | 56.376.690.560 (metadatos del Hub); la model card indica 55,5B totales |
| Parametros activos | 35B activos en el MoE; 3B activos por token |
| Longitud de contexto | 8.192 tokens por defecto en los ejemplos de llama-server; hasta 1.048.576 tokens con el parche GeoField v7 |
| Tipos de cuantizacion | GGUF Q4_K_M (5,23 BPW), Q2_K (3,70 BPW), Q8_0 para proyecciones densas, imatrix; mmproj Q8_0; MTP en Q4_0, Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo hereda de Qwen4-35B-A3B una arquitectura MoE con 256 expertos enrutados y un backbone denso que incluye proyecciones de atencion (attn_), shared experts (shexp), modulos de espacio de estados (ssm_) y cabezas de control (hc_). El ajuste se realiza con RLVR y GRPO sobre tareas con recompensa verificable: 120 tareas oficiales de LiveCodeBench v1-v5 con contest_date anterior a 2025-01-20, 60 tareas de GSM8K-train y MATH-train numericas, y 60 tareas procedurales o de docstring en Python. La model card indica 390 tareas RLVR acumuladas (150 de v8 mas 240 nuevas) y 212 actualizaciones de gradiente.

Entre las tecnicas destacadas figuran Dual-Domain Self-Correction Sleep Rescue, anclaje KL sobre WikiText-2 con wt2_kl <= 0,05 y fusion sin perdida de adaptadores BF16 en los 160 pesos de atencion completa y shared experts. La cuantizacion GGUF emplea imatrix calibrado con 64 chunks de WikiText-2 sobre los expertos enrutados, preservando el backbone denso en Q8_0. Se incluyen cabezas MTP (Multi-Token Prediction) para decodificacion especulativa, con una mejora declarada de 1,6 a 1,75 veces sin perdida de calidad.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Generacion de codigo y resolucion de problemas de programacion competitiva (LiveCodeBench, HumanEval).
- Razonamiento matematico y resolucion de problemas numericos (GSM8K, MATH).
- Soporte multimodal de vision mediante el codificador mmproj Q8_0 incluido en el repo.
- Tool calling y uso de agentes: la model card reporta 32/32 en NativeAgentTools.
- Decodificacion especulativa mediante cabezas MTP Q4_0, Q8_0 y BF16.
- Contexto extendido hasta 1.048.576 tokens y memoria persistente continua con el parche GeoField v7.
- Autocorreccion en dos dominios (Sleep Rescue) segun la model card.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de revision o autocompletado con llama-server, usando Q4_K_M en GPU de 24 GB y las cabezas MTP para reducir latencia en un 1,6-1,75x.
- Resolucion de problemas matematicos en tutoria o evaluacion automatica: el 98 % en GSM8K en BF16 y 94-97 % en GGUF lo hace adecuado para generar soluciones paso a paso con verificacion posterior.
- Agentes con tool calling: el 100 % en NativeAgentTools permite construir asistentes que invocan APIs y funciones en flujos multi-paso.
- Analisis de documentos e imagenes: el codificador de vision mmproj Q8_0 permite procesar capturas, diagramas o documentos escaneados junto con texto en un mismo contexto.
- Asistencia de programacion en equipos con GPU de 16 GB: la variante Q2_K con backbone denso en Q8_0 cabe en 15,2 GiB de VRAM con MTP activo y mantiene 94,51 % en HumanEval.
- Procesamiento de contextos muy largos: con el parche GeoField v7 y 1.048.576 tokens se pueden analizar repositorios completos o expedientes extensos, con memoria persistente en geofield_mem.json.
- Evaluacion de modelos y benchmarking interno: el repo incluye los JSON sin editar de los benchmarks en BF16 y llama-server CUDA, utiles para reproducir comparativas.

## Benchmarks y rendimiento

Evaluacion post-fusion en BF16 sobre 1x NVIDIA H200 (temp=0.0, sin fuga de datos), segun la model card:

| Benchmark | Stock Qwen4-35B-A3B (bf16) | GeoField-v8 (bf16) | GeoField-v9 (bf16) | Delta vs Stock |
|---|---:|---:|---:|---:|
| LiveCodeBench-v6 (80) | 62,50 % | 65,00 % | 68,75 % | +6,25 pp |
| LCB-v6 Hard (12) | 0,0 % | 8,3 % | 25,0 % | +25,0 pp |
| GSM8K (100) | 90,0 % | 90,0 % | 98,0 % | +8,00 pp |
| NativeAgentTools (32) | 100,0 % | 100,0 % | 100,0 % | paridad |
| HumanEval (164) | 93,29 % | 94,51 % | 93,90 % | +0,61 pp |
| HardAlgo (24) | 50,00 % | 66,67 % | 58,33 % | +8,33 pp |
| WT2-4K Perplexity | 6,24 | 6,40 | 6,4015 | sin deriva |

Comparativa en llama-server C++/CUDA con GGUF (imatrix + backbone denso Q8_0):

| Modelo / variante | VRAM (--parallel 1) | Decode pico (MTP-Q4_0) | GSM8K (100) | HardAlgo (24) | LCB-v6 (80) | HumanEval (164) | Vision |
|---|---:|---:|---:|---:|---:|---:|---|
| Stock ggml-org Q4_K_M | ~20,4 GB | 259,6 tok/s | 90,0 % | 50,00 % | 62,50 % (Hard 0/12) | 93,29 % | 3/3 |
| GeoField-v8 Q4_K_M | 22,08 GB | 261,9 tok/s | 90,0 % | 66,67 % | 65,00 % (Hard 1/12) | 94,51 % | 3/3 |
| GeoField-v9 Q4_K_M (Dense-Q8) | 23,5 GiB | 253,2 tok/s | 97,0 % | 62,50 % | 62,50 % (Hard 2/12) | 92,07 % | 3/3 |
| GeoField-v9 Q2_K (Dense-Q8) | 15,2 GiB | 209,6 tok/s | 94,0 % | 45,83 % | 57,50 % | 94,51 % | compatible |

## Requisitos de hardware

- VRAM estimada: 23,5 GiB para Q4_K_M con vision y MTP; 15,2 GiB para Q2_K con MTP; el backbone GPU de Q4_K_M ocupa ~21,1 GiB.
- GPU recomendadas: NVIDIA H200 para la evaluacion BF16 reportada; cualquier GPU de 24 GB (RTX 4090, A5000, L40S) para Q4_K_M; GPU de 16 GB para Q2_K.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB con Q4_K_M y en GPUs de 16 GB con Q2_K.
- Opciones de despliegue: llama.cpp / llama-server (unico runtime documentado en la model card); el repo incluye 11 GGUFs en 4 y 3 particiones.
- Throughput reportado: 253,2 tok/s en Q4_K_M y 209,6 tok/s en Q2_K con MTP Q4_0 y --parallel 1; el stock Q4_K_M alcanza 259,6 tok/s.
- Flags relevantes: --spec-draft-n-max 4 --spec-draft-n-min 1, -ngl 99, -fa on, -c 8192; contexto de 1.048.576 tokens con el parche GeoField v7.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoField-Qwen4-35B-A3B-v9 | 56,38B totales / 35B activos | 8K por defecto; 1M con parche | GSM8K 98 %, LCB-v6 68,75 %, HumanEval 93,90 % (BF16) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (stock) | 56,38B totales / 35B activos | no disponible | GSM8K 90 %, LCB-v6 62,50 %, HumanEval 93,29 % | no disponible en la informacion | modelo base |
| GeoField-Qwen4-35B-A3B-v8 | 56,38B totales / 35B activos | no disponible | GSM8K 90 %, LCB-v6 65,00 %, HumanEval 94,51 % | Apache 2.0 | GGUF en HF |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta evaluacion especifica; el modelo mantiene la perplexity de WikiText-2 en 6,4015, sin deriva frente a v8.
- Limitaciones de contexto e idioma: los idiomas soportados no estan declarados; el contexto por defecto en los ejemplos es de 8192 tokens y el contexto de 1M requiere aplicar un parche externo de llama.cpp.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con las obligaciones habituales de atribucion y aviso.
- Caveats para produccion: el repo tiene 0 descargas y 0 likes en el momento de la consulta; la cuantizacion Q2_K degrada HardAlgo a 45,83 % y LCB-v6 a 57,50 %, por lo que para tareas de codigo dificil conviene Q4_K_M o BF16.
- La cuantizacion del backbone denso a 2-4 bits reduce HumanEval a 72,56 % y HardAlgo a 4,17 % segun la ablacion de la model card; usar siempre las variantes Dense-Q8 incluidas.
- La model card declara 55,5B totales mientras los metadatos del Hub indican 56.376.690.560 parametros; existe una discrepancia menor no aclarada.
- El despliegue documentado se limita a llama.cpp; no hay instrucciones para vLLM, TGI u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v9-GGUF
- Repositorio GitHub: https://github.com/LA-Rich/GeoField
- Parche llama.cpp GeoField v7: https://github.com/LA-Rich/GeoField/tree/main/geofield_llamacpp
- Adaptadores LoRA r=32: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v9-Adapters
- Release anterior v8: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
