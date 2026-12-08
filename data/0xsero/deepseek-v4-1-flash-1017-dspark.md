# 0xSero/DeepSeek-V4.1-Flash-1017-DSpark

## Resumen

DeepSeek-V4.1-Flash-1017-DSpark es un conjunto de pesos de decodificador especulativo nativo (DSpark) entrenado sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017 y publicado por el usuario 0xSero. No se trata de un modelo nuevo: sustituye únicamente los tres shards MTP nativos (`mtp.0.*`, `mtp.1.*`, `mtp.2.*`) del modelo base, dejando el resto de shards, el tokenizador y la configuración bit a bit idénticos. El objetivo es acelerar la inferencia del modelo base mediante decodificación especulativa sin alterar su distribución de salida.

El artefacto ocupa 7,9 GB en el repositorio y contiene 2.401 tensores MTP-only distribuidos en los shards `model-00044`, `model-00045` y `model-00046` de un total de 48. Se ha entrenado mediante cuatro rondas iterativas de destilación on-policy sobre 15,26 millones de tokens, con secuencias de hasta 205K tokens, y está pensado para ejecutarse en vLLM sobre GPUs Blackwell (SM120) con cuantización MXFP8/MXFP4.

Su relevancia es práctica: permite reducir la latencia de decodificación del modelo base DeepSeek-V4.1-Flash-1017 con un coste de integración mínimo, ya que los pesos se exportan directamente a los shards nativos y no requieren modificar el modelo objetivo. La información pública disponible es fundamentalmente la model card del autor; no hay datos independientes de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador especulativo DSpark (MTP) acoplado a un transformer MoE con MLA y atención SWA; incluye cabeza Markov y `main_proj` |
| Parametros totales | No disponible para el conjunto completo; 1.456,8 M parámetros entrenables (889,2 M en adaptadores LoRA de rango 96 sobre 384 expertos + 567,7 M en parámetros densos BF16) |
| Parametros activos | 128 expertos MXFP4 por bloque MTP (3 bloques); no se detalla el número de expertos activos por token |
| Longitud de contexto | Hasta 524.288 tokens verificados en inferencia; entrenamiento con secuencias de hasta 205K tokens |
| Tipos de cuantizacion | MXFP8 y MXFP4 nativos (descuantización/recuantización UE8M0 bit-exacta); pesos densos en BF16 durante entrenamiento |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (shards nativos `model-00044/45/46-of-00048.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un decodificador especulativo DSpark que se integra en los tres bloques MTP nativos del modelo base. Cada bloque contiene atención MLA con ventana deslizante (SWA), una MoE de 128 expertos en MXFP4, una FFN compartida y componentes mHC. El bloque `mtp.2.*` añade además `main_proj`, `markov_head` y `markov_embed`. Los 384 expertos enrutados (3 × 128) se entrenaron con adaptadores LoRA de rango 96 que se fusionaron directamente en los pesos MXFP4 nativos en el momento de la exportación; el resto de parámetros (atención densa, mHC, FFN compartida, router y Markov) se entrenaron en BF16 completo.

El entrenamiento consistió en cuatro rondas iterativas de destilación on-policy pura sobre 15,26 millones de tokens repartidos en 2.853 shards: 1.997 trayectorias de prosa larga en más de 20 géneros, 520 flujos de codificación, depuración y agentes multi-turno, 104 secuencias de contexto largo (32K–205K tokens) y 232 trayectorias de anclaje (código, SQL, matemáticas, HTML estructurado). La función de pérdida combina KL a temperaturas 1,0 y 0,75, entropía cruzada sobre el argmax del modelo objetivo y una pérdida auxiliar de la cabeza base. Se aplicó muestreo programado Markov al 30% con cadena Q=8 y ventana deslizante W=128, DDP sobre 4 GPUs (lote efectivo de 128 bloques especulativos por paso), decaimiento coseno y EMA con decay 0,996; la exportación se tomó del pico EMA en el paso 1750.

## Capacidades

- Decodificación especulativa lossless: preserva la distribución del modelo objetivo (100% lossless según el autor) sin sobrecoste de latencia en inferencia.
- Aceleración de generación de texto en tareas de código, SQL estructurado, pruebas matemáticas y prosa, con ganancias medidas de throughput de hasta el 24,6%.
- Soporte de contextos largos verificados hasta 524.288 tokens, con recuperación verbatim de aguja 10/10 entre 32K y 467K tokens.
- Integración con flujos agénticos y de codificación multi-turno, entrenado explícitamente sobre transcripciones reales de ingeniería.
- Compatible con vLLM (`vllm-moet-sm120` r39) mediante tensor parallelism TP=4 y backend `nvfp4_ds_mla`.
- No se documentan capacidades de visión, audio ni tool calling propias; estas dependerían del modelo base, sobre el que no se aporta detalle en la información disponible.

## Casos de uso

- Aceleración de inferencia en producción sobre DeepSeek-V4.1-Flash-1017: sustituir los tres shards MTP del modelo base por estos pesos reduce la latencia de decodificación entre un 17% y un 25% en tareas de código, SQL y matemáticas sin reentrenar ni recalibrar el modelo objetivo.
- Generación de código en pipelines de CI/CD: el modelo eleva el throughput en `fraser_code_t0` de 452,8 a 563,4 tok/s, lo que permite servir autocompletado o revisión de código con menor coste por token.
- Asistentes de análisis de documentos largos: con 512K de contexto y recuperación verbatim fiable hasta 467K tokens, es adecuado para resumir o consultar contratos, informes técnicos o expedientes extensos en una sola pasada.
- Agentes multi-turno de ingeniería: el entrenamiento incluye 520 flujos reales de depuración y agentes, lo que lo hace apropiado para tareas de resolución de incidencias con historial conversacional largo.
- Generación de SQL estructurado: el benchmark `structured_sql` muestra 511,8 tok/s con τ=4,47, útil para interfaces de consulta a bases de datos donde importa la latencia interactiva.
- Redacción y análisis de prosa larga: aunque la ganancia es menor (+2,6% en `prose_essay`), mantiene velocidad estable (233–253 tok/s) desde 32K hasta 480K tokens, adecuado para generación editorial con contexto extenso.
- Servicio de pruebas matemáticas asistidas: 433,2 tok/s en `math_proof` con τ=3,47 permite razonamiento paso a paso con tiempos de respuesta contenidos en entornos de investigación.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en vivo con vLLM (`vllm-moet-sm120` r39, TP=4, `nvfp4_ds_mla`, k=7, UVM Engram, contexto máximo 524.288, 6.187.744 tokens KV en GPU) sobre 4× RTX PRO 6000 Blackwell a 300 W.

Comparativa directa frente a `moet-r21` (k=5, disk Engram) a 512K de contexto:

| Benchmark | moet-r21 | Este modelo (Round 4 EMA, k=7) | Delta |
|---|---:|---:|---:|
| `structured_sql` (C=1) | 410,7 tok/s | 511,8 tok/s (τ=4,47) | +24,6% |
| `fraser_code_t0` (C=1) | 452,8 tok/s | 563,4 tok/s (τ=5,09) | +24,4% |
| `coding_rust` (C=1) | 374,8 tok/s | 440,9 tok/s (τ=3,81) | +17,6% |
| `math_proof` (C=1) | 368,9 tok/s | 433,2 tok/s (τ=3,47) | +17,4% |
| `prose_essay` (C=1) | 269,8 tok/s | 276,7 tok/s (τ=2,40) | +2,6% |
| `fraser_code_t06` (C=1) | 512,5 tok/s | 512,7 tok/s (τ=4,62) | 0,0% |
| Prefill sin caché | 13.533 tok/s | 21.922–25.446 tok/s | +62% a +88% |
| Especulación τ a C=8 | 3,52 | 3,87 (739,8 tok/s agregados) | +10,2% τ |

Barrido de escalado de contexto a 512K:

| Contexto | Tokens de prompt | TTFT | Prefill sin caché | Velocidad de decodificación | Tasa de paso | τ | Recuperación de aguja |
|---|---:|---:|---:|---:|---:|---:|:---:|
| 32K | 30.720 | 1,98 s | 15.480 tok/s | 247,0 tok/s | 122,7 st/s | 2,01 | PASS |
| 64K | 63.743 | 2,51 s | 25.446 tok/s | 247,4 tok/s | 121,8 st/s | 2,03 | PASS |
| 128K | 126.226 | 5,08 s | 24.854 tok/s | 248,7 tok/s | 122,4 st/s | 2,03 | PASS |
| 256K | 250.871 | 10,59 s | 23.694 tok/s | 253,6 tok/s | 120,8 st/s | 2,10 | PASS |
| 384K | 376.217 | 16,44 s | 22.881 tok/s | 241,7 tok/s | 119,0 st/s | 2,03 | PASS |
| 480K | 467.001 | 21,30 s | 21.922 tok/s | 233,3 tok/s | 116,1 st/s | 2,00 | PASS |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el artefacto DSpark ocupa 7,9 GB en disco (2,5 + 2,4 + 2,6 GB en los tres shards). La VRAM total de inferencia depende del modelo base DeepSeek-V4.1-Flash-1017, no cuantificado en la información disponible.
- GPU validadas: 4× NVIDIA RTX PRO 6000 Blackwell (96 GB) para entrenamiento; inferencia medida con TP=4 sobre el mismo hardware a 300 W.
- Arquitectura requerida: SM120 (Blackwell) con soporte MXFP8/MXFP4 y backend `nvfp4_ds_mla` en vLLM. No se documenta compatibilidad con GPUs consumer (RTX 4090, 5090) ni con arquitecturas anteriores.
- Despliegue: vLLM con la build `vllm-moet-sm120` r39 o posterior, tensor parallelism TP=4, k=7 y UVM Engram. No se mencionan llama.cpp, Ollama ni TGI.
- Memoria KV: 6.187.744 tokens KV en GPU, equivalentes a 11,80× la concurrencia de 512K completa.
- Rendimiento medido: decodificación de 233–253 tok/s y prefill sin caché de 21.922–25.446 tok/s según longitud de contexto; TTFT de 1,98 s a 32K y 21,30 s a 480K.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Throughput (code_t0) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| DeepSeek-V4.1-Flash-1017-DSpark (este) | Decodificador especulativo MTP | 512K | 563,4 tok/s | No disponible | Hugging Face (0xSero) |
| moet-r21 (k=5, disk Engram) | Decodificador especulativo MTP | 512K | 452,8 tok/s | No disponible | Referencia interna del autor |
| DeepSeek-V4.1-Flash-1017 (base) | Modelo MoE completo | No disponible | No disponible | No disponible | Hugging Face (deepseek-ai) |

La comparación se limita a las variantes citadas por el autor; no se dispone de datos de otros decodificadores especulativos comparables (EAGLE, Medusa) sobre este modelo base en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base DeepSeek-V4.1-Flash-1017 y solo reemplaza los shards MTP; sin el resto de shards no genera texto.
- Dependencia de hardware específico: validado únicamente en Blackwell SM120 con vLLM `vllm-moet-sm120`; no hay evidencia de funcionamiento en otras GPUs o frameworks.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución, lo que supone un riesgo para producción.
- Idiomas no documentados: el entrenamiento se describe en términos de géneros y flujos, sin desglose lingüístico; el rendimiento fuera del inglés es incierto.
- Sesgos y alucinación: no se documentan evaluaciones de sesgo ni tasas de alucinación; la recuperación de aguja verbatim no equivale a fidelidad factual en generación abierta.
- Métricas autoinformadas: todos los benchmarks proceden del autor, sin replicación independiente ni comparación con estándares externos.
- Naturaleza del artefacto: al ser pesos de decodificación especulativa, las mejoras de calidad dependen del modelo objetivo; la afirmación de "100% lossless" se basa en la paridad de cuantización declarada, no en una auditoría externa.
- Fecha de creación futura (2026-12-08) y ausencia de descargas o likes: la madurez y el mantenimiento del repositorio no están contrastados.

## Enlaces

- Hugging Face: https://huggingface.co/0xSero/DeepSeek-V4.1-Flash-1017-DSpark
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
