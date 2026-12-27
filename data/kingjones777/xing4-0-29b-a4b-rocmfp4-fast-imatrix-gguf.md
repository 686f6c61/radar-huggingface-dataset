# kingjones777/Xing4.0-29B-A4B-ROCmFP4-FAST-imatrix-GGUF

## Resumen

Xing4.0-29B-A4B-ROCmFP4-FAST-imatrix-GGUF es una cuantización en 4 bits del modelo base XingChen-AGI/Xing4.0-29B-A4B, publicada por el usuario kingjones777 en Hugging Face. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 31.215 millones de parámetros totales y 4 mil millones activos por token, según la nomenclatura A4B del identificador. La cuantización emplea el formato propietario ROCmFP4, diseñado específicamente para GPU AMD (Strix Halo, gfx1151), con un promedio de 4,27 bits por peso y un tamaño de 15,51 GiB.

El modelo resuelve el problema de ejecutar un MoE de 29B en hardware AMD con memoria unificada limitada, ofreciendo la variante FAST (la más rápida y pequeña de la familia) con una matriz de importancia (imatrix) que reduce la perplejidad un 0,8% respecto a la versión sin imatrix. Es relevante porque demuestra la viabilidad de cuantizaciones de 4 bits optimizadas para ROCm en equipos de consumo como el Ryzen AI Max+ 395, aunque requiere un fork específico de llama.cpp (ROCmFPX, rama xing4-port) que no está en el repositorio principal.

El contexto declarado es de 262.144 tokens, aunque en hardware de 128 GiB solo se alcanzan 32.768 tokens con MTP activado, debido a la asignación de KV cache sin compresión. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con mHC (hyper-connections) y MLA (Multi-head Latent Attention), 41 capas, 1 capa MTP |
| Parámetros totales | 31.215.031.088 (31,2B) |
| Parámetros activos | 4B (según nomenclatura A4B) |
| Longitud de contexto | 262.144 tokens declarados; 32.768 tokens alcanzables en 128 GiB con MTP |
| Tipos de cuantización | ROCmFP4 (4,25 bits/peso), Q4_K (4,5 bits), Q8_0 (8,5 bits), FP32 para routers/norms/scales |
| Idiomas soportados | no disponible (el modelo base es de origen chino; el trace de razonamiento suele ser en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tensor types ROCmFP4 ≥ 100) |

## Arquitectura y entrenamiento

El modelo base Xing4.0-29B-A4B emplea una arquitectura MoE con hyper-connections (mHC) y Multi-head Latent Attention (MLA) con dimensiones de cabeza n_embd_head_k=192 y n_embd_head_v=128. El modelo tiene 41 bloques (block_count=41) e incluye una capa de predicción especulativa MTP (nextn_predict_layers=1) en la capa 40, cuyos pesos están incluidos en estos archivos GGUF. La cuantización ROCmFP4 usa una escala por cada 32 pesos, con routers, normas y escalas en FP32 para preservar la precisión de enrutamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La matriz de importancia (imatrix) se calculó con wikitext en inglés (598 chunks, 552 entradas cargadas), lo que probablemente explica la ganancia moderada del 0,8% en perplejidad dado que el modelo base es de origen chino. El archivo .imatrix se incluye en el repositorio para reproducir o recalibrar la cuantización.

## Capacidades

- Generación de texto con modo de razonamiento (thinking) activado por defecto; el trace de razonamiento se separa en `reasoning_content` y suele aparecer en chino incluso para respuestas en inglés.
- Razonamiento multi-paso con presupuesto de tokens amplio: una respuesta de dos frases consumió 569 tokens de finalización; se recomienda `max_tokens` ≥ 600 para evitar contenido vacío.
- Tool calling / function calling verificado en este archivo exacto (finish_reason: tool_calls, con llamada a get_weather).
- Capacidades multilingües: no disponibles en metadatos, pero el modelo base tiene origen chino y el trace de razonamiento es frecuentemente en chino.
- Decodificación especulativa mediante MTP integrado (layer 40), con ganancia medida del 48,9% en decode usando `--spec-draft-n-max 1`.
- Compatibilidad con endpoints (tag endpoints_compatible) y pipeline de text-generation conversacional.

## Casos de uso

- Atención al cliente automatizada en hardware AMD: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto efectivo en Strix Halo de 128 GiB, con tool calling verificado para consultas de APIs externas (clima, bases de datos). Adecuado por su tamaño contenido (15,51 GiB) y licencia Apache 2.0.
- Generación de código asistida en entornos ROCm: integrable en pipelines de desarrollo con `llama-server --jinja`, aprovechando el tool calling para ejecutar funciones y el modo thinking para razonamiento paso a paso, con decodificación MTP que mejora el throughput en un 48,9%.
- Razonamiento matemático y lógico en local: el modo thinking por defecto favorece problemas multi-paso, siempre que se presupuesten al menos 600 tokens de salida; adecuado para estaciones de trabajo con 128 GiB de memoria unificada.
- Agentes autónomos con múltiples herramientas: el soporte de function calling y el contexto de 32K permiten cadenas de razonamiento con varias llamadas a herramientas, aunque el throughput de decode (29,69 t/s en tg128) limita la interactividad.
- Prototipado de modelos MoE en AMD sin GPU dedicada: permite experimentar con arquitecturas MoE de 29B (4B activos) en un Ryzen AI Max+ 395 con ROCm 7.2.4, usando el fork ROCmFPX y la rama xing4-port.
- Evaluación comparativa de cuantizaciones: el repositorio incluye el archivo .imatrix y la receta de reproducción, lo que permite recalibrar con datos en chino o mixtos para mejorar la perplejidad (la ganancia actual del 0,8% sugiere margen de mejora).
- Despliegue en entornos con restricciones de memoria: la variante FAST (15,51 GiB) es la más pequeña de la familia, adecuada para hardware con 16-32 GB de VRAM/unified memory cuando la prioridad es velocidad y tamaño frente a calidad (COHERENT ofrece mejor PPL: 9,0639 frente a 9,1506).

## Benchmarks y rendimiento

| Métrica | Valor | Notas |
|---|---|---|
| Perplejidad (PPL) FAST + imatrix | 9,1506 ± 0,280 | vs FAST sin imatrix: 9,2258 ± 0,282 (−0,8%) |
| Perplejidad COHERENT sin imatrix | 9,0639 ± 0,274 | Mejor calidad que FAST; −1,8% vs FAST |
| Perplejidad port BF16 (validación) | 8,3608 | vs transformers bf16: 8,4252 (mismos tokens) |
| tg128 (generación) | 29,69 t/s | Archivo FAST-imatrix |
| pp512 (prefill) | 830,8 t/s | Archivo FAST-imatrix |
| Decode con MTP off | 12,67 t/s | Prompt 589 tokens, 160 generados, 32K ctx |
| Decode con MTP `--spec-draft-n-max 1` | 18,87 t/s | +48,9%; longitud media aceptada 1,65 |
| Decode con MTP `--spec-draft-n-max 2` | 14,45 t/s | +14,0%; longitud media aceptada 1,83 |
| Prefill con MTP `--spec-draft-n-max 1` | 388,9 t/s | −14,5% respecto a off (454,8 t/s) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son métricas de perplejidad y throughput medidas por el autor de la cuantización.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,51 GiB para el archivo FAST-imatrix (16,66 GB según cabeceras, 4,27 bits/peso promedio). El tamaño del repositorio es de 16,7 GB incluyendo el .imatrix (88 MB).
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), ROCm 7.2.4, 123 GiB unificados (entorno de medición del autor). La cuantización ROCmFP4 está diseñada para GPU AMD.
- Cabe en consumer GPU: sí, en equipos con ≥16 GB de memoria unificada o VRAM, siempre que soporten ROCm y la arquitectura gfx1151 o similar.
- Opciones de despliegue: llama-server del fork ROCmFPX (rama xing4-port, commit cbc2cd5). Stock llama.cpp no puede cargar estos tensores (ROCmFP4 ≥ 100, fuera de GGML_TYPE_COUNT) ni la arquitectura xing4. No se menciona soporte de vLLM, Ollama o TGI.
- Latencia y throughput: tg128 29,69 t/s, pp512 830,8 t/s; con MTP `--spec-draft-n-max 1`, decode 18,87 t/s y prefill 388,9 t/s (penalización del 14,5% en prefill).
- Contexto y KV cache: la asignación de 262.144 tokens requiere 209.920 MiB (205 GiB) sin compresión (~0,80 MiB/token) e impide su uso en 128 GiB. Con MTP, 131.072 falla y solo caben 32.768 tokens. Las banderas `-ctk q8_0 -ctv q8_0` se ignoran silenciosamente en esta arquitectura (la asignación a 131.072 fue de 104.960 MiB, sin beneficio de cuantización).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (PPL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xing4.0-29B-A4B-ROCmFP4-FAST-imatrix | 31,2B totales / 4B activos | 32K efectivos (128 GiB); 262K declarados | 9,1506 | Apache 2.0 | GGUF, fork ROCmFPX |
| Xing4.0-29B-A4B-ROCmFP4-GGUF (tiers estándar) | 31,2B / 4B |‑| COHERENT: 9,0639; FAST: 9,2258 | Apache 2.0 | GGUF, fork ROCmFPX |
| XingChen-AGI/Xing4.0-29B-A4B (base) | 31,2B / 4B | 262.144 declarados | BF16: 8,4252 (validación) | Apache 2.0 | pesos completos, transformers |
| Otros MoE de ~30B (comparativa no disponible) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la misma categoría dentro de la información proporcionada.

## Limitaciones y advertencias

- Requiere el fork ROCmFPX (rama xing4-port, commit cbc2cd5); llama.cpp estándar no carga los tensores ROCmFP4 ni reconoce la arquitectura xing4.
- Contexto efectivo limitado a 32.768 tokens en 128 GiB con MTP activado; los 262.144 declarados no son alcanzables (205 GiB de KV cache). Con MTP desactivado puede usarse más contexto, pero no se ha verificado más allá de 32K.
- Las banderas `-ctk q8_0 -ctv q8_0` se ignoran silenciosamente; no planificar el contexto en función de KV cuantizada.
- Modo thinking activado por defecto: respuestas cortas requieren ≥600 tokens de `max_tokens` (un `max_tokens: 200` devuelve contenido vacío). El trace de razonamiento suele estar en chino aunque la respuesta esté en inglés.
- La ganancia de la imatrix es modesta (−0,8%) y no supera la calidad de COHERENT (9,0639 vs 9,1506); el calibrado se hizo con wikitext en inglés sobre un modelo de origen chino.
- Idiomas soportados no documentados en metadatos; sesgos lingüísticos no evaluados.
- Riesgo de alucinación no cuantificado en la información disponible.
- No testeado: contextos >32K, backend Vulkan.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero la cuantización depende de un fork no oficial de llama.cpp, lo que implica soporte comunitario, no oficial.
- La medición de `llama-perplexity` puntúa solo la segunda mitad de cada ventana; scripts ingenuos dan 11,91 para el mismo modelo y datos. Hay que igualar la ventana antes de comparar.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Xing4.0-29B-A4B-ROCmFP4-FAST-imatrix-GGUF
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.0-29B-A4B
- Tiers estándar (no imatrix): https://huggingface.co/kingjones777/Xing4.0-29B-A4B-ROCmFP4-GGUF
- Fork ROCmFPX: https://github.com/kingjones30/ROCmFPX (rama xing4-port, commit cbc2cd5)
