# locailabs/Qwen3.6-35B-A3B-NVFP4

## Resumen

Qwen3.6-35B-A3B-NVFP4 es una cuantizacion en NVFP4 (punto flotante de 4 bits) del modelo Qwen3.6-35B-A3B de Qwen, realizada por Locai Labs, un laboratorio britanico de IA centrado en ejecucion local. El objetivo es reducir el peso del modelo a 24,2 GB para GPUs NVIDIA Blackwell, manteniendo una fidelidad de distribucion (KL divergence) inferior a la de la cuantizacion oficial de NVIDIA.

Se trata de una cuantizacion mixta: los expertos enrutados y compartidos del MoE en NVFP4 (solo pesos), las proyecciones de atencion y de atencion linear principal y la KV cache en FP8, y el resto en BF16 (lm_head, routers, embeddings, normas, encoder de vision y drafter MTP). El modelo mantiene las capacidades multimodales del original (pipeline image-text-to-text) y se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia inmediata es practica: segun el autor, ocupa 3,0 veces menos que BF16 y alcanza hasta 1,2 veces mas rendimiento bajo carga en un B300, con una recuperacion de puntuacion entre el 97% y el 102,3% respecto al original en los benchmarks publicados. Es un ejemplo de despliegue de un modelo MoE grande (35B) en un unico acelerador Blackwell con cuantizacion de bajo nivel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion linear (clase qwen3_5_moe) y encoder de vision; modelo base Qwen3.6-35B-A3B |
| Parametros totales | 35B (segun el nombre; recuento de parametros sin verificar) |
| Parametros activos | 3B (A3B, segun el nombre) |
| Longitud de contexto | No disponible (evaluado hasta 128K en long context KL) |
| Tipos de cuantizacion | NVFP4 (expertos routed y shared, solo pesos), FP8 (proyecciones de atencion, proyecciones de atencion linear principal, KV cache), BF16 (lm_head, routers, embeddings, normas, encoder de vision y drafter MTP) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria vLLM); tamano de repo 24,2 GB |

## Arquitectura y entrenamiento

La arquitectura es la del modelo Qwen3.6-35B-A3B: un transformer de mezcla de expertos (MoE) con atencion linear en parte de sus capas, encoder de vision para entrada de imagenes y una cabeza MTP (multi-token prediction) pensada para decodificacion especulativa. El nombre indica 35.000 millones de parametros totales con 3.000 millones activos por token, lo que reduce el coste computacional por paso frente a un modelo denso del mismo tamano.

El autor no ha publicado informacion sobre el entrenamiento original (tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion: el checkpoint parte del modelo Qwen/Qwen3.6-35B-A3B en la revision `345d467`, y la cuantizacion fue realizada con NVIDIA ModelOpt. La innovacion destacada es la fidelidad de la distribucion: KL divergence del siguiente token frente a BF16 de 0,016 en texto, 0,019 en codigo y 0,035 en contexto largo (99K-128K), frente a 0,035, 0,026 y 0,050 respectivamente en la version NVFP4 oficial de NVIDIA. Tambien se reporta un arnes de ejecucion recomendado en vLLM 0.35.0 con `--kv-cache-dtype fp8`, `--moe-backend humming`, parsers `qwen3` / `qwen3_coder` y decodificacion especulativa con `qwen3_next_mtp` (2 tokens especulativos).

## Capacidades

- Generacion de texto y razonamiento de multiples pasos: los benchmarks incluyen GPQA Diamond, AIME 2025 y MMLU-Pro, lo que evidencia capacidad de razonamiento matematico y cientifico.
- Generacion y resolucion de codigo: evaluado en LiveCodeBench v6 y SciCode; el arnes recomienda el parser `qwen3_coder` y `--enable-auto-tool-choice`.
- Tool calling / function calling: soportado via parser `qwen3_coder` con seleccion automatica de herramientas en vLLM, y soporte de `reasoning-parser qwen3` para modos de razonamiento (etiquetas think).
- Capacidades multimodales de entrada: el pipeline es `image-text-to-text`, con encoder de vision en BF16; evaluado en MMMU (82,0% en esta cuantizacion).
- Seguimiento de instrucciones: evaluado en IFBench (58,5%, por encima del BF16 original).
- Contexto largo: enrutado y evaluado hasta 128K en divergencia; compatible con KV cache FP8.
- Agentes: la combinacion de tool calling, razonamiento y decodificacion especulativa MTP permite flujos multi-paso, aunque el autor no publica benchmarks de agente especificos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto extenso (evaluado hasta 128K) y tool calling para consultar sistemas internos, integrarse en un servicio vLLM con KV cache FP8 para reducir memoria.
- Generacion de codigo en produccion: soporta `tool call parser qwen3_coder` y razonamiento mediante etiquetas think, lo que permite insertarlo en pipelines que llaman a herramientas o ejecutan tests antes de cerrar un cambio.
- Asistente de programacion local en estaciones de trabajo con GPU Blackwell: al ocupar 24,2 GB, cabe en un unico acelerador de 32-48 GB y permite asistencia de codigo sin salida a la nube.
- Analisis de documentos e imagenes (pipeline image-text-to-text): extraccion de informacion de facturas, capturas o diagramas combinada con preguntas en lenguaje natural sobre el contenido.
- Razonamiento matematico y cientifico asistido: con puntuacion del 92,3% en AIME 2025 y 83,9% en GPQA Diamond, es util en tutoria, revision de derivaciones o generacion de explicaciones paso a paso con modo de razonamiento.
- Procesamiento por lotes de alto rendimiento: el modelo escala a 9.688 tokens de salida por segundo con 128 peticiones concurrentes en un B300, adecuado para clasificacion masiva, resumen o enriquecimiento de datos.
- Evaluacion y prototipado de cuantizaciones: al incluir tablas de KL divergence y recuperacion de puntuacion, sirve de referencia para equipos que comparan NVFP4 frente a FP8 o BF16 en despliegues propios.
- Despliegue soberano o con requisitos de la UE: el tag `region:eu` y la licencia Apache 2.0 facilitan entornos con requisitos de residencia de datos y sin dependencia de APIs externas.

## Benchmarks y rendimiento

| Benchmark | Original BF16 | Locai NVFP4 | NVIDIA NVFP4 | Recuperacion |
|---|---:|---:|---:|---:|
| LiveCodeBench v6 (avg@3) | 82,5 | 81,2 | 80,0 | 98,4% |
| SciCode (avg@8) | 38,4 | 37,3 | 35,7 | 97,1% |
| IFBench (avg@5) | 57,2 | 58,5 | 57,8 | 102,3% |
| GPQA Diamond (avg@16; NVIDIA avg@8) | 85,1 | 83,9 | 84,7 | 98,6% |
| AIME 2025 (avg@16) | 92,3 | 92,3 | 92,3 | 100,0% |
| MMLU-Pro (avg@2; NVIDIA avg@1) | 85,0 | 84,6 | 84,7 | 99,5% |
| MMMU (avg@9) | 81,9 | 82,0 | 81,5 | 100,1% |
| SimpleQA-Verified (avg@1) | 20,2 | 19,6 | 18,2 | 97,0% |

Puntuaciones en porcentaje, temperatura 1,0, mismas condiciones de muestreo para todos los modelos. La recuperacion es el porcentaje de la puntuacion NVFP4 de Locai respecto al BF16 original.

KL divergence del siguiente token frente a BF16 (menor es mejor):

| Dominio | Locai NVFP4 | NVIDIA NVFP4 |
|---|---:|---:|
| Texto (C4) | 0,016 | 0,035 |
| Codigo (github-code-clean) | 0,019 | 0,026 |
| Contexto largo, 99K-128K (PG19) | 0,035 | 0,050 |

Delta de verbosidad (cambio en tokens de salida medianos por tarea frente a BF16, menor es mejor): LiveCodeBench -5%, SciCode -14%, IFBench 0%, GPQA Diamond +19%, AIME 2025 -1%, MMLU-Pro +3%, MMMU +1%, SimpleQA-Verified -3%.

Rendimiento en un NVIDIA B300 con vLLM 0.35.0, sin decodificacion especulativa, media de al menos tres ejecuciones, prompts aleatorios de `vllm bench serve`:

| Salida (tokens/s) | Original BF16 | Locai NVFP4 | NVIDIA NVFP4 |
|---|---:|---:|---:|
| 1K in / 1K out, 1 peticion | 368 | 311 | 320 |
| 1K in / 1K out, 32 peticiones | 3.646 | 4.552 | 4.623 |
| 1K in / 1K out, 128 peticiones | 8.240 | 9.688 | 9.655 |
| 8K in / 1K out, 32 peticiones | 2.964 | 3.611 | 3.663 |

## Requisitos de hardware

- VRAM para pesos: el repositorio ocupa 24,2 GB, de modo que la inferencia requiere al menos ese espacio mas la KV cache y las activaciones. Con KV cache en FP8 (recomendado) y contexto largo, prever 32 GB o mas; para 128K de contexto haran falta bastante mas.
- GPUs recomendadas: NVIDIA Blackwell (B300, en las mediciones del autor). NVFP4 es un formato especifico de la generacion Blackwell; no se documenta soporte en A100 ni H100.
- GPU de consumo: no disponible en la informacion proporcionada; no se confirma compatibilidad con RTX 4090 ni RTX 5090. Al no ser un formato GGUF, no se puede ejecutar en llama.cpp ni Ollama.
- Despliegue: vLLM (version recomendada 0.35.0) con `--kv-cache-dtype fp8`, `--moe-backend humming`, `--reasoning-parser qwen3`, `--tool-call-parser qwen3_coder`, `--enable-auto-tool-choice` y decodificacion especulativa `qwen3_next_mtp` con 2 tokens. Tambien disponible en Locai OS desde el catalogo de modelos locales.
- Latencia y throughput: 311-320 tokens/s con un usuario en B300; hasta 9.688 tokens/s de salida con 128 peticiones concurrentes (1K in / 1K out) y 3.611 tokens/s con 32 peticiones de 8K de entrada. La version de Locai esta aproximadamente un 3% por debajo de la NVFP4 de NVIDIA en latencia de un usuario y empatada en concurrencia alta.

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Tamano en disco | Licencia | Ventajas documentadas |
|---|---|---|---|---|
| Qwen/Qwen3.6-35B-A3B (BF16) | BF16 | No disponible (3,0x mayor que 24,2 GB según el autor) | Apache 2.0 | Referencia de calidad; 368 tokens/s con un usuario en B300, inferior en concurrencia alta |
| nvidia/Qwen3.6-35B-A3B-NVFP4 | NVFP4 oficial de NVIDIA | No disponible | Apache 2.0 | Ligeramente mas rapido (320 vs 311 tokens/s) y mejor en GPQA Diamond, MMLU-Pro y SimpleQA-Verified; mayor KL divergence (0,035 vs 0,016 en texto) |
| locailabs/Qwen3.6-35B-A3B-NVFP4 | NVFP4 + FP8 + BF16 | 24,2 GB | Apache 2.0 | Mejor KL divergence en texto, codigo y contexto largo; mejor LiveCodeBench, SciCode, IFBench y MMMU; peor GPQA Diamond y SimpleQA-Verified que NVIDIA |
| Alternativas de otros laboratorios | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos: no se han documentado sesgos especificos ni para el modelo base ni para esta cuantizacion. Al ser un derivado de Qwen3.6-35B-A3B, hereda los del modelo original, que no se detallan en la informacion disponible.
- Alucionacion: SimpleQA-Verified se queda en 19,6% (frente a 20,2% en BF16), lo que indica una tasa de factualidad limitada en preguntas de conocimiento cerrado; conviene verificar hechos en produccion.
- Fidelidad numerica: la cuantizacion introduce desviaciones medibles. El delta de verbosidad en GPQA Diamond es +19%, y SciCode pierde un 2,9% de recuperacion; usar con cautela en tareas donde la longitud de la respuesta o la precision numerica sean criticas.
- Contexto y idioma: la informacion no especifica la longitud maxima de contexto soportada por el modelo base ni la lista de idiomas; la evaluacion de contexto largo llega a 128K. No asumir cobertura multilingue sin validacion propia.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero es obligatorio conservar el aviso de licencia y la atribucion a Qwen; se pide citar tambien la cuantizacion de Locai Labs. No es una version oficial de Qwen.
- Hardware: NVFP4 solo se ejecuta en GPUs NVIDIA Blackwell; no sirve para A100, H100 ni GPUs de consumo no Blackwell, y al no haber GGUF no es compatible con llama.cpp, Ollama ni TGI.
- Arnes de ejecucion: la configuracion recomendada depende de vLLM 0.35.0 y de opciones especificas (`--moe-backend humming`, parsers `qwen3` y `qwen3_coder`, drafter MTP); versiones anteriores pueden no reconocer estos parametros.
- Validacion independiente: los benchmarks los ha medido el propio autor, con condiciones de muestreo ligeramente distintas para el modelo de NVIDIA (avg@8 frente a avg@16 en GPQA Diamond, avg@1 frente a avg@2 en MMLU-Pro), por lo que las comparaciones directas deben tomarse con reserva.
- Popularidad: el repositorio tiene 8 descargas y 3 likes en el momento de redactar esta ficha; se trata de una publicacion reciente (29 de diciembre de 2026) sin amplia validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/locailabs/Qwen3.6-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Cuantizacion NVFP4 oficial de NVIDIA: https://huggingface.co/nvidia/Qwen3.6-35B-A3B-NVFP4
- Sitio de Locai Labs: https://locailabs.com
- Documentacion de vLLM bench serve: https://docs.vllm.ai/en/latest/cli/bench/serve/
- Dataset C4: https://huggingface.co/datasets/allenai/c4
- Dataset github-code-clean: https://huggingface.co/datasets/codeparrot/github-code-clean
- Dataset PG19: https://huggingface.co/datasets/emozilla/pg19-test
