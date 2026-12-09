# Krishando/GLM-5.3-REDXIII

## Resumen

GLM-5.3-REDXIII es una derivación post-entrenada y cuantizada del modelo GLM-5.3 de zai-org, publicada por el desarrollador independiente Krishando. Se trata de un modelo Mixture-of-Experts (MoE) de 743.000 millones de parámetros totales con 40.800 millones activos por token, que conserva la totalidad de los 256 expertos enrutados por capa sin poda ni fusión. La innovación principal es la compresión de los expertos a 1,0 bits por peso mediante el esquema CPTC K1, manteniendo el resto del modelo (atención MLA, indexador disperso DSA, capas densas, embeddings y cabecera de salida) en FP8 sin pérdida mediante el códec de entropía ECF8.

El objetivo del proyecto es permitir la ejecución de un modelo de 743B parámetros con contexto completo de 262.144 tokens en un único dispositivo NVIDIA DGX Spark (GB10, 128 GiB de memoria unificada), algo que el checkpoint oficial en FP8 no permite por su huella de memoria. El checkpoint ocupa aproximadamente 102,9 GiB en disco y unos 111,3 GiB en ejecución incluyendo la caché KV a contexto completo.

Es relevante ahora porque demuestra que técnicas de cuantización extrema (1,0 bpw) combinadas con preservación bit-exacta de los componentes sensibles permiten servir modelos de escala frontera en hardware de escritorio profesional, con una fidelidad medida frente al FP8 oficial de 0,472 de divergencia KL en todos los tokens y 0,150 en razonamiento (un 22 % mejor que la cuantización base).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA y indexador disperso DSA (glm_moe_dsa) |
| Parámetros totales | 64.409.437.440 (según safetensors del repo); 743B según la model card |
| Parámetros activos | 40,8B por token |
| Longitud de contexto | 262.144 tokens (262k) |
| Tipos de cuantización | CPTC K1 (1,0 bpw, trellis) en expertos enrutados; ECF8 (FP8 codificado por entropía, sin pérdida) en backbone; BF16/FP32 en routers, RMSNorms y sesgos; BF16 en embeddings y lm_head |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | glm-5.3 (other) |
| Formato de pesos | safetensors |
| Tamaño del repo | 126,0 GB |
| Huella del checkpoint | ~102,9 GiB (111,3 GiB en ejecución con caché KV a 262k) |
| Expertos | 256 enrutados por capa, todos preservados (sin poda ni fusión) |
| Descargas / likes | 129 / 1 |

## Arquitectura y entrenamiento

El modelo base GLM-5.3 emplea una arquitectura MoE con atención Multi-head Latent Attention (MLA) y un indexador disperso DSA que selecciona qué expertos activar por token. La derivación REDXIII mantiene bit-exactos todos los componentes sensibles a la fidelidad: proyecciones de atención (q_a, q_b, kv_a, kv_b, o_proj), indexador DSA (wq_b, wk, weights_proj), expertos compartidos y capas densas L00–L02, todo almacenado en ECF8 (FP8 con codificación de entropía sin pérdida). Solo los 256 expertos enrutados de las capas L03–L77 se comprimen a 1,0 bpw mediante CPTC K1 con transformadas de Hadamard (suh/svh) y adaptadores de bajo rango (rank=64) en las capas L30–L77.

El post-entrenamiento aplicado sobre la cuantización base busca mejorar la fidelidad de razonamiento, reduciendo la divergencia KL en razonamiento de 0,192 a 0,150 (un 22 % de mejora) a costa de un ligero aumento en la KL global (0,454 a 0,472). El proyecto incluye además un drafter de decodificación especulativa emparejado (GLM-5.3-REDXIII-DSpark, 3 capas) que acepta 2,58 tokens en modo greedy y 2,43 a temperatura 1,0. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento y fidelidad de razonamiento mejorada respecto a la cuantización base (KLD de 0,150).
- Generación de código, con tasas de aceptación especulativa del 71–81 % en ediciones de código.
- Tool calling / function calling, con soporte de gramáticas y cierre de llamadas en streaming.
- Razonamiento multi-paso y uso como agente.
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa mediante drafter emparejado DSpark.
- Ejecución en un único dispositivo DGX Spark con contexto completo.

## Casos de uso

- Asistencia de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión y edición de código, con tasas de aceptación especulativa del 71–81 % en ediciones y throughput de 15,2–19,7 tok/s.
- Agentes autónomos con tool calling: soporta function calling con gramáticas y streaming, adecuado para orquestación de tareas multi-paso en un solo dispositivo.
- Análisis de documentos largos: con 262k tokens de contexto puede procesar contratos, informes o bases de código completas sin fragmentación, con TTFT de 0,28–0,32 s en prefijos de 16k en caché.
- Atención al cliente automatizada: conversaciones multi-turno con reutilización de prefijo en caché (prefill de 5.138–6.811 tok/s en 2k y 49.907–57.264 tok/s en 16k).
- Despliegue en hardware de escritorio profesional: servir un modelo de 743B en un único DGX Spark (128 GiB) sin clúster, con 12,9–16,8 tok/s de decodificación según contexto.
- Investigación y evaluación de cuantización extrema: referencia para estudiar el impacto de 1,0 bpw en fidelidad de razonamiento y tool calling frente al FP8 oficial.
- Procesamiento por lotes de contexto largo: suites de evaluación con contexto de 131k sin errores, útil para tareas de recuperación y síntesis sobre corpus extensos.

## Benchmarks y rendimiento

Fidelidad frente al FP8 oficial (medida sobre ~200k–220k tokens):

| Checkpoint | KLD todos los tokens | KLD razonamiento | KLD tool-call | Acuerdo top-1 | Top-1 confiado (margen ≥1) | Tasa de bucle (T=0,8, n=200) |
|---|---|---|---|---|---|---|
| GLM-5.3 FP8 oficial | 0,000 | 0,000 | 0,000 | 100,0 % | 100,0 % | — |
| GLM-5.3-CPTC-EXL3 (base) | 0,454 | 0,192 | 0,088 | 77,07 % | 86,67 % | 0/200 (0,0 %) |
| GLM-5.3-REDXIII | 0,472 | 0,150 (−22 %) | no disponible | 76,39 % | 85,97 % | no disponible |

Throughput en un único DGX Spark a 262k de contexto:

| Carga de trabajo | Decodificación (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|
| Suite de 6 prompts (320 tok, 262k) | 14,29 (T=0,2) / 14,35 (T=0,0) / 13,53 (T=1,0) | — | 0,72–1,47 s |
| Prompt corto en frío (15–24 tok) | 11,2–15,2 | — | 0,20–0,34 s |
| Código (T=1,0) | 15,2–19,7 | 49–120 | 0,89–1,54 s |
| Multi-turno 2k en caliente | 10,2–15,3 | 5.138–6.811 | 0,29–0,38 s |
| Multi-turno 16k en caliente | 13,3–19,8 | 49.907–57.264 | 0,28–0,32 s |
| Escalado de contexto (512/2k/16k/65k/131k) | 16,8/13,3/16,0/14,5/12,9 | 279/439/496/485/441 | 297,2 s a 131k |

Comparativa de suites a 262k de contexto:

| Suite | REDXIII (1 Spark, 1,0 bpw) | mixed-K-EXL3 (2 Spark, 2,15 bpw) | Flash-FP4 (2 Spark, 320B/18B) |
|---|---|---|---|
| core (bugs ex-oracle) | 17/20 (85,0 %) | 22/23 (95,7 %) | 21–23/23 (91–100 %) |
| tool_calling | 4/5 | 5/5 | 5/5 |
| long_context | no disponible (truncado) | no disponible | no disponible |

## Requisitos de hardware

- VRAM/memoria unificada: ~111,3 GiB en ejecución con contexto de 262k (checkpoint de ~102,9 GiB más caché KV).
- GPU recomendada: NVIDIA DGX Spark (GB10) con 128 GiB de memoria unificada; es el único dispositivo validado en la model card.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GiB, etc.) por la huella de 102,9 GiB.
- Despliegue: el autor reporta ejecución en un solo DGX Spark con TP=1, caché de prefijo en NVMe y captura de grafo CUDA para decodificación. No se especifican otros motores (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia: TTFT de 0,20–0,34 s en prompts cortos y 0,28–0,32 s en prefijos de 16k en caché; 297,2 s de TTFT a 131k en frío.
- Throughput: decodificación de 12,9–19,8 tok/s según carga; prefill de 279–57.264 tok/s según longitud y caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Fidelidad (KLD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-5.3-REDXIII | 743B (40,8B activos) | 262k | 1,0 bpw + ECF8 | 0,472 global / 0,150 razonamiento | glm-5.3 | 1 DGX Spark |
| GLM-5.3-CPTC-EXL3 | 743B (40,8B activos) | 262k | base quant | 0,454 global / 0,192 razonamiento | glm-5.3 | 1 DGX Spark |
| GLM-5.3-mixed-K-EXL3 | 743B (40,8B activos) | 262k | 2,15 bpw | no disponible | glm-5.3 | 2 DGX Spark |
| GLM-5.3-Flash-FP4 | 320B (18B activos) | 262k | FP4 | no disponible | glm-5.3 | 2 DGX Spark |

## Limitaciones y advertencias

- Modelo comunitario no revisado ni avalado por zai-org ni por los autores del modelo base.
- Idiomas limitados a inglés y chino; no se garantiza calidad en castellano.
- La cuantización a 1,0 bpw introduce divergencia respecto al FP8 oficial (KLD global 0,472, acuerdo top-1 del 76,39 %), lo que puede afectar tareas sensibles a la fidelidad exacta.
- El post-entrenamiento mejora el razonamiento pero empeora ligeramente la KLD global frente a la cuantización base (0,454 a 0,472).
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones adicionales.
- Restricciones de licencia glm-5.3: es necesario revisar el archivo LICENSE para uso comercial.
- Solo validado en un único DGX Spark; no hay datos de despliegue en otros hardware o motores de inferencia.
- La suite long_context aparece truncada en la información disponible; no se dispone de resultados completos.
- La tasa de bucle solo se reporta para la cuantización base (0/200), no para REDXIII.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Krishando/GLM-5.3-REDXIII
- Cuantización base: https://huggingface.co/Krishando/GLM-5.3-CPTC-EXL3
- Drafter especulativo: https://huggingface.co/Krishando/GLM-5.3-REDXIII-DSpark
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.3
