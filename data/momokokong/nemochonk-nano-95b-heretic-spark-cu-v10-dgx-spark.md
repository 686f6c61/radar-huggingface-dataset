# momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v10-DGX-Spark

## Resumen
NemoChonk-Nano-95B-Heretic-spark-cu-v10-DGX-Spark es un repositorio de binarios y parches fuente precompilados del proyecto spark.cu, una version personalizada de andginja/spark.cu, orientada a ejecutar modelos de la familia NemoChonk (etiquetada como Mistral5) con capacidades de vision sobre una unica NVIDIA DGX Spark (GB10, 128 GB de memoria unificada LPDDR5X). Lo publica el usuario momokokong y la licencia declarada es MIT. El repositorio pesa 0,1 GB, de modo que no contiene los pesos del modelo de 95B, sino las herramientas de ejecucion: binarios aarch64 con CUDA 13.1.115 para sm_121a y parches de codigo.

El foco tecnico es el serving con sesgo a chino tradicional (zh-TW) sobre GB10, con mejoras de prefill, decodificacion especulativa EAGLE-3, un router dual de drafters A+B y un mecanismo de sesgo de decodificacion (--zh-tw-bias) que penaliza tokens solo simplificados. Segun las mediciones del autor, la version recomendada v10.7-main-zhtw logra 9.223,4 tok/s de prefill en cold_32k (~44K) y 102,75 tok/s de media en un test de pureza zh-TW, con 0 caracteres simplificados fugados en las etiquetas de razonamiento model card. Es relevante ahora porque el hardware GB10 (DGX Spark) es reciente y el ecosistema de kernels CUDA para sm_121a y el ajuste por region linguistica son pocos.

La ficha describe un artefacto de inferencia y optimizacion, no una model card al uso: muchos datos clasicos del modelo (parametros activos, dataset, contexto nativo) no estan confirmados. Observese que el nombre del modelo incluye una etiqueta de "abliterated/heretic" que sugiere finetuning para eliminar rechazos y presenta riesgos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (ejecucion sobre spark.cu; modelo de la familia NemoChonk / Mistral5 según etiquetas) |
| Parametros totales | no disponible (el nombre sugiere 95B, no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se usan --max-seq 262144 y --kv-tokens 2097152 en la linea de lanzamiento recomendada) |
| Tipos de cuantizacion | MXFP8 (codigo de prefill), FP8 (sitios de rescore) segun parches; no disponible el listado completo |
| Idiomas soportados | Multilingue; enfasis en chino tradicional (zh-TW) y CJK |
| Licencia | MIT |
| Formato de pesos | no disponible (el repo contiene binarios aarch64 CUDA y parches; los pesos no estan en el repo) |

Nota: los tags del repositorio y del model card indican cuda, dgx-spark, gb10, sm_121a, nemochonk, mistral5, spark-cu, vision, eagle3. No hay datos de pipeline ni de idiomas declarados por Hugging Face.

## Arquitectura y entrenamiento
Esta ficha documenta un kit de ejecucion (fork de spark.cu) precompilado para aarch64 y CUDA 13.1.115 sobre sm_121a (NVIDIA GB10). Los parches incluidos en la version v10.7-main-zhtw incorporan PRs #15 a #23 del proyecto y aportaciones propias: correccion de condicion de carrera SMEM en wide-residual, aceleracion de decode C=1 (launch_dsa_splitk_mqa), precalentamiento de buckets cuBLASLt por debajo de 4096, padding de stride SMEM en histograma u8, GEMM BF16 en tensor cores y scratch cudaMalloc de doble pool.

En el plano linguistico se reordena el vocabulario en subtiers: Tier-1 con zh-TW, CJK compartido, puntuacion, emoji y UTF-8 parciales; Tier-2 con latin occidental y CJK solo simplificado. Esto reduce las filas de escaneo del drafter MTP de 63.488 a 42.752 (-32,7 %). Ademas, un sesgo de decodificacion de 1 MiB de VRAM penaliza 5.203 tokens solo simplificados (-3,00) y 17 frases de TI continental (-1,50), lo que elimina las fugas de chino simplificado en etiquetas de razonamiento. Se describe tambien un router dual A+B de drafters con soporte DFlash2 y gating sensible a CJK. No se facilitan datos de entrenamiento del modelo base ni de los drafters.

## Capacidades
- Generacion de texto multilingue con enfasis declarado en chino tradicional zh-TW.
- Soporte de vision: se mencionan OCR sobre imagenes (4/4 PASS en el test del autor), redimensionado INTER_CUBIC y un limite kMaxVisionImgTokens de 65.536.
- Razonamiento con etiquetas think: el autor mide "Pureza" de contenido en esas etiquetas, con 0 caracteres simplificados prohibidos.
- Decodificacion especulativa con EAGLE-3 (archivo drafter v7 heretic zhtw) y router de dos drafters (modo A+B) controlado por variable SPARK_HYBRID_START_DFLASH.
- Tool calling / function calling: se muestra compatibilidad con tool_choice en modalidades auto, required y named.
- Serving con batching: soporta batch-mtp, max-batch 8, KV cache de hasta 2.097.152 tokens y contexto hasta 262.144.
- Inferencia multi-stream concurrente (C4, C8) con metricas de throughput agregado.
- Sesgo configurable de decodificacion por region/idioma (--zh-tw-bias) que se desactiva automaticamente para japones, coreano, arabe o cirilico con allow_shortlist=false.
- Compatibilidad con prompts exactos de longitud T==64, tras corregir los guards MXFP8 en PR #16.

## Casos de uso
- Atencion al cliente en Taiwan en chino tradicional: el serving configurado con --zh-tw-bias y el reordenamiento Tier-1 garantiza respuestas sin caracteres simplificados, incluso dentro de etiquetas think, lo que reduce el riesgo de resultados culturalmente inadecuados para mercados zh-TW.
- Procesado documental con OCR y vision: la capacidad de vision y el limite de 65.536 tokens de imagen permiten transcribir facturas, formularios o capturas con OCR de cuatro casos validados por el autor.
- Asistentes con tool calling e integraciones: la compatibilidad verificada con tool_choice en modos auto/required/named permite invocar APIs y orquestar acciones en flujos de agentes.
- Despliegue local en DGX Spark: al ser binarios nativos sm_121a, ofrecen prefill de 9.223 tok/s en ~44K y decode mantenido en torno a 100 tok/s en un unico equipo, util en entornos sin infraestructura en nube.
- Evaluacion de agentes multi-paso con contexto muy largo: el max-seq de 262.144 y KV cache de 2M tokens permiten mantener conversaciones o documentos extensos sin truncar.
- Servicio multiusuario con inferencia concurrente: las mediciones conc_4_zh (~170 agg tok/s) y C8_zh (~312 agg tok/s) muestran que el kit soporta varias sesiones sobre el mismo dispositivo.
- Investigacion comparativa de tecnicas de drafters: el router A+B y la comparativa EAGLE-3 frente a DFlash2 sirven para estudiar el impacto de la decodificacion especulativa en throughput y latencia.

## Benchmarks y rendimiento
Los datos siguientes son mediciones de inferencia del autor (spark.cu) en DGX Spark, no resultados de benchmarks academicos de calidad (MMLU, HumanEval, GSM8K no estan disponibles).

| Metrica | A17 (v10.7 E3) | A18 (v10.7 hybrid+tlwu) | A19 (81b3420 E3) | A20 (81b3420 A+B+tlwu) |
|---|---:|---:|---:|---:|
| Prefill cold_32k (~44K) | 9.173,8 tok/s | 9.117,5 tok/s | 9.223,4 tok/s | 9.202,7 tok/s |
| Replay warm_32k | 727.664,3 tok/s | 725.577,5 tok/s | 784.614,2 tok/s | 792.936,2 tok/s |
| Prefill cold_64k (~88K) | 8.110,2 tok/s | 8.091,4 tok/s | 8.136,9 tok/s | 8.093,5 tok/s |
| Pureza think / visible simplificado | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Pureza media E2E (10 zh-TW) | 99,37 tok/s | 95,45 tok/s | 102,75 tok/s | 101,54 tok/s |
| Tech2Wild C1 mediana / agg | 127,86 / 119,45 | 124,43 / 117,49 | 133,52 / 121,54 | 127,48 / 118,40 |
| Tech2Wild C4 agg | 217,18 | 217,85 | 219,45 | 218,45 |
| conc_4_zh agg | 171,99 | 169,86 | 169,94 | 165,51 |
| C8_zh agg | 309,22 | 304,58 | 311,95 | 276,87 |
| Vision OCR 4 casos | 4/4 PASS | 4/4 PASS | 4/4 PASS | 4/4 PASS |
| tool_choice (auto/req/named) | PASS/PASS/PASS | PASS/PASS/PASS | PASS/PASS/PASS | PASS/PASS/PASS |
| T==64 cold / tail | PASS / PASS | PASS / PASS | PASS / PASS | PASS / PASS |

Evolucion previa (v10.5.1): el reordenamiento Tier-1 redujo las filas de escaneo del drafter de 63.488 a 42.752 (-32,7 %); el sesgo --zh-tw-bias llevo las fugas de simplificado de 152 a 0 y aumento la media E2E de pureza de 97,17 a 101,27 tok/s (+4,2 %). Prefill de 44K/88K en torno a 7.980/7.858 tok/s. No se informan benchmarks de calidad del modelo base.

## Requisitos de hardware
- Hardware objetivo: NVIDIA DGX Spark con GB10 (sm_121a) y 128 GB de memoria unificada LPDDR5X, arquitectura aarch64.
- VRAM/ memoria: no se dan cifras directas de peso del modelo; el sesgo --zh-tw-bias ocupa 1,00 MiB. Tras prefill de 88K el autor reporta MemAvailable de 23,07 GiB.
- CUDA: 13.1.115, compilado para sm_121a; no es portable a GPUs x86 o de otras arquitecturas sin recompilar.
- Despliegue: binarios spark-cu (fork de spark.cu) con servidor compatible con OpenAI; parametros recomendados --preset v10-crown --zh-tw-bias -3.0 --mtp 4 --batch-mtp 8 --max-batch 8 --max-seq 262144 --kv-tokens 2097152 y drafter EAGLE-3 eagle3_v7_heretic_zhtw_oc.safetensors.
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para estos binarios; el repositorio solo documenta spark.cu.
- Latencia y throughput: prefill cold_32k ~9.223 tok/s, cold_64k ~8.137 tok/s, decodificacion C1 ~133 tok/s, C4 ~219 agg tok/s, C8 ~312 agg tok/s (segun mediciones del autor).

## Comparativa con modelos similares
No disponible. El autor no ofrece comparacion con modelos de la misma categoria ni con stacks de inferencia alternativos; las comparativas internas (A17-A20) son variantes del mismo codigo sobre el mismo hardware.

## Limitaciones y advertencias
- No es una model card completa: faltan datos del modelo base (parametros, arquitectura, dataset, contexto nativo, idiomas oficiales). El nombre "95B" no esta verificado.
- El sufijo "Heretic" sugiere un finetuning orientado a reducir rechazos; puede aumentar el riesgo de contenido no seguro y requiere filtros propios en produccion.
- Riesgo de alucinacion estandar en LLM; los tests mostrados son de rendimiento y formato, no de exactitud factual.
- Sesgo linguistico deliberado: el sesgo --zh-tw-bias penaliza chino simplificado y frases de TI continental, lo que puede perjudicar peticiones legitimas en chino simplificado; se desactiva solo si allow_shortlist=false.
- Dependencia fuerte de hardware: binarios sm_121a aarch64 para GB10; no se menciona soporte para otras GPUs.
- Regresiones conocidas: ya corregida la salida basura en prompts o colas de cache de longitud exacta 64; otras versiones anteriores presentaban fugas de simplificado.
- Licencia MIT del repositorio, pero la licencia del modelo base y de los pesos no se indica; verificar antes de uso comercial.
- El repo no incluye pesos (0,1 GB): es necesario obtener el modelo base y el drafter por separado.
- Metricas autorreportadas, con pocas repeticiones y sin protocolo publico.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v10-DGX-Spark
- Proyecto upstream spark.cu: https://github.com/andginja/spark.cu
- Fork del autor: https://github.com/momokokong/spark.cu (rama v10.7-heretic-visfix-cjk)
- Binario v10.7 main-zhtw: bin/spark-cu-v10.7-81b3420-zhtw-visfix-cjk-aarch64-sm121a-cu131 (SHA-256 649fc6919b1fe67f0ec64ace5c04d1e1d93f5aa0dc69ee78c44e1d35372522c2)
- Drafter EAGLE-3: eagle3_v7_heretic_zhtw_oc.safetensors (referenciado en la model card)
