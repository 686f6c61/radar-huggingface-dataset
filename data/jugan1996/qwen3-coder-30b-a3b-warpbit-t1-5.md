# Jugan1996/Qwen3-Coder-30B-A3B-WarpBit-T1.5

## Resumen

Qwen3-Coder-30B-A3B-WarpBit-T1.5 es una cuantizacion extrema del modelo Qwen3-Coder-30B-A3B-Instruct de Alibaba, realizada por el usuario Jugan1996 mediante el runtime WarpBit v0.6. Se trata de un modelo MoE (Mixture of Experts) de 30.000 millones de parametros totales con 3.000 millones activos por token, comprimido desde 56,87 GiB en BF16 hasta 6,664 GiB mediante una combinacion de cuantizacion de 1,50 bits por peso en los expertos enrutados y 4,125 bits por peso en las capas densas de atencion y `lm_head`.

El objetivo declarado es hacer viable la inferencia de un modelo de codigo de gran tamano en GPUs de consumo de 8 GB, sin offload a CPU y sin datos de calibracion ni destilacion. Segun la model card, el modelo se carga en 6,79 GiB residentes con un pico de 6,89 GiB en una RTX 3060 de 12 GB, y alcanza 19,84 tok/s en decodificacion eager con batch 1.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de compresion agresiva (WarpBit v0.6) aplicada a un modelo de referencia para generacion de codigo; por otro, advierte de las limitaciones de una cuantizacion de 1,5 bits, que degrada la calidad respecto al modelo original y exige un runtime propietario no estandar. El repositorio tiene 7,2 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 48 capas, 128 expertos enrutados |
| Parametros totales | 30.000 millones (aproximado, segun modelo base) |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-Coder-30B-A3B-Instruct soporta contexto largo, pero la model card no especifica el valor nativo; menciona extension "infinita" 256K-1M+ mediante WarpInf-F2) |
| Tipos de cuantizacion | 1,50 bits/peso en expertos MoE (bits=3, 1024 estados, F2-FastReg-v3, 8,871 dB SQNR); 4,125 bits/peso en atencion densa y `lm_head` (H4-Chirp, 19,844 dB SQNR); routers y normas en BF16/FP32 sin perdida |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 (segun metadatos de Hugging Face); la model card menciona AGPL-3.0 / comercial para el runtime WarpBit |
| Formato de pesos | safetensors (2 shards) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-Coder-30B-A3B-Instruct, un transformer MoE con 48 capas y 128 expertos enrutados, de los cuales se activan 3.000 millones de parametros por token. La cuantizacion aplicada por WarpBit v0.6 es completamente data-free: no emplea datos de calibracion, ni GPTQ, ni LDLQ, ni destilacion. Los expertos enrutados (28,99B parametros) se comprimen a 1,50 bits por peso mediante un esquema de 1024 estados con cuantizacion F2-FastReg-v3, mientras que las capas densas de atencion y `lm_head` (1,53B parametros) se comprimen a 4,125 bits por peso con H4-Chirp. Routers y normas se mantienen en BF16/FP32 sin perdida.

La innovacion tecnica principal es el runtime WarpBit, que incluye un kernel CUDA de una sola lanzada para MoE 3D (v5) con SMEM totalmente activo, y un mecanismo de contexto extendido denominado WarpInf-F2 que combina compresion de KV cache a 2 bits (factor 7,11x) con spillover a NVMe mediante `os.pread`. La model card afirma que este mecanismo permite contexto de repositorio completo (256K-1M+ tokens) con VRAM constante O(1), aunque no se aportan mediciones independientes de latencia o calidad en esos regimenes. No se especifica el volumen de tokens de entrenamiento ni la composicion del dataset, ya que la cuantizacion no reentrena el modelo.

## Capacidades

- Generacion de codigo en Python y otros lenguajes, con evaluacion declarada de 90,0% pass@1 en una suite de 10 pruebas unitarias con `exec()` real (LRU Cache, Kadane, Merge Intervals, Binary Search, etc.).
- Razonamiento algoritmico y resolucion de problemas de programacion.
- Generacion de texto conversacional y respuesta a instrucciones (hereda el comportamiento instruct del modelo base).
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card, pero presente en el modelo base Qwen3-Coder-30B-A3B-Instruct.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion proporcionada.
- Multilingue limitado a ingles y chino.
- Contexto extendido de repositorio mediante WarpInf-F2 (256K-1M+ tokens) con VRAM constante, segun el autor.
- No se mencionan capacidades de vision ni audio.

## Casos de uso

- Asistencia de codigo en equipos con GPUs de 8 GB: el modelo cabe en 6,89 GiB de VRAM pico, por lo que puede ejecutarse en portatiles con RTX 3060/4060/4070 de 8 GB sin offload a CPU, permitiendo autocompletado y generacion de funciones en local.
- Generacion de codigo en entornos con privacidad estricta: al ejecutarse integramente en una GPU de consumo, no requiere enviar codigo a servicios en la nube, lo que encaja en auditorias de cumplimiento y propiedad intelectual.
- Prototipado rapido de algoritmos: la suite de pruebas con `exec()` real sugiere utilidad para generar funciones autocontenidas (estructuras de datos, algoritmos de ordenacion, busqueda) que se validan con tests unitarios.
- Analisis de repositorios completos: con WarpInf-F2 y contexto de 256K-1M+ tokens, el modelo puede recibir varios ficheros de un repositorio para tareas de refactorizacion o explicacion, aunque la calidad en ese regimen no esta verificada de forma independiente.
- Educacion y ensenanza de programacion: el modelo puede explicar fragmentos de codigo y proponer soluciones paso a paso en ingles o chino, con bajo coste de infraestructura.
- Despliegue en entornos edge o embebidos con GPU: el runtime WarpBit permite inferencia en GPUs de 8 GB, lo que habilita asistentes de codigo en estaciones de trabajo modestas o en laboratorios con hardware limitado.
- Evaluacion de tecnicas de cuantizacion extrema: investigadores pueden usar esta build como referencia para medir la degradacion de calidad a 1,5 bits frente al modelo BF16 original.

## Benchmarks y rendimiento

Los datos disponibles provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado medido | Protocolo |
|---|---|---|
| Python pass@1 con `exec()` real | 90,0% (9/10) | Suite de 10 pruebas unitarias algoritmicas (LRU Cache, Kadane, Merge Intervals, Binary Search, etc.) |
| WikiText-2 test PPL | 18,0161 | Split exacto `32 x 512` de `wikitext-2-raw-v1` Parquet, checkpoint RLHF coding-instruct |
| Velocidad de decodificacion eager B=1 | 19,84 tok/s | Generacion de 128 tokens de codigo Python, sin CUDA Graph |
| VRAM residente / pico | 6,79 / 6,89 GiB | RTX 3060 12 GB, kernel MoE v5 de una sola lanzada |

No se han publicado comparaciones directas con el modelo base BF16 ni con otras cuantizaciones (GGUF, AWQ, GPTQ) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,79 GiB residentes y 6,89 GiB pico segun el autor, con 1-5 GiB libres para KV cache en GPUs de 8-12 GB.
- GPU recomendadas: RTX 3060 12 GB (verificada), RTX 4060/4070 8 GB (declaradas compatibles por el perfil de VRAM), RTX 30/40/50 series en general segun la model card; no se mencionan A100 ni H100 porque el objetivo es consumer.
- Cabe en GPU de consumo: si, en GPUs de 8 GB o mas con el runtime WarpBit.
- Opciones de despliegue: exclusivamente el runtime WarpBit v0.6 (repositorio GitHub Lishu-Technologies/WarpBit), que requiere compilar kernels CUDA. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 19,84 tok/s en decodificacion eager B=1 en RTX 3060 12 GB, sin CUDA Graph. No se aportan datos de throughput con batch mayor ni de latencia de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-WarpBit-T1.5 | 30B totales / 3B activos | No disponible (extension a 256K-1M+ via WarpInf-F2) | 90,0% pass@1 en suite propia de 10 tests; PPL 18,0161 en WikiText-2 | Apache-2.0 (metadatos); runtime AGPL-3.0/comercial | Hugging Face, ModelScope, GitHub WarpBit |
| Qwen3-Coder-30B-A3B-Instruct (base BF16) | 30B totales / 3B activos | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 30B totales / 3B activos | Depende del runtime | No disponible en esta ficha | Apache-2.0 (pesos) | Hugging Face, Ollama, llama.cpp |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,50 bits por peso en los expertos introduce una degradacion de calidad no cuantificada frente al modelo BF16; el 90,0% pass@1 se basa en solo 10 pruebas y no constituye una evaluacion robusta.
- El modelo solo declara soporte de ingles y chino; el rendimiento en castellano no esta verificado.
- Requiere el runtime WarpBit v0.6 y compilacion de kernels CUDA propietarios; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el soporte de la comunidad.
- La licencia presenta una discrepancia: los metadatos de Hugging Face indican Apache-2.0, mientras que la model card muestra AGPL-3.0 / comercial para el runtime. Es necesario verificar la licencia aplicable antes de un uso comercial.
- El repositorio no registra descargas ni interacciones, y la model card contiene afirmaciones no verificadas de forma independiente (contexto "infinito", 8,53x de compresion, 90,0% pass@1).
- Riesgo de alucinacion inherente al modelo base, potencialmente amplificado por la cuantizacion extrema.
- La fecha de creacion del repositorio (2026-12-14) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos o una publicacion programada; conviene verificar la integridad del repositorio.
- No se aportan datos sobre sesgos, composicion del dataset de entrenamiento del modelo base ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen3-Coder-30B-A3B-WarpBit-T1.5
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Runtime WarpBit (GitHub): https://github.com/Lishu-Technologies/WarpBit
- Arquitectura WarpBit v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/ARCHITECTURE_V6.md
- Licencia comercial WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/Qwen3-Coder-30B-A3B-WarpBit-T1.5
