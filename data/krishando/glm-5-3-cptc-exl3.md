# Krishando/GLM-5.3-CPTC-EXL3

## Resumen

GLM-5.3-CPTC-EXL3 es una cuantización comunitaria del modelo GLM-5.3 de Z.ai (zai-org), publicada por el usuario Krishando. Se trata de una variante "fiel" del cuantizado base, cuyo objetivo es preservar al máximo el comportamiento del release oficial en FP8 reduciendo el espacio necesario para servir un modelo de 743.000 millones de parámetros (40.800 millones activos por token) en un único dispositivo de 128 GiB. El checkpoint empaqueta los 256 expertos enrutados por capa a 1,0 bpw mediante el esquema CPTC K1, mientras que el backbone (atención MLA, indexador disperso DSA, expertos compartidos, capas densas, embeddings y cabeza de salida) se conserva en ECF8, una codificación entrópica sin pérdida de FP8.

La arquitectura es un transformer MoE con atención MLA y un indexador disperso DSA, con una ventana de contexto de 262.144 tokens. El modelo base GLM-5.3 está entrenado principalmente en inglés y chino, y esta cuantización hereda esas capacidades sin poda ni fusión de expertos: se mantienen los 256 expertos enrutados de todas las capas.

La relevancia de esta ficha radica en que demuestra que un modelo de casi tres cuartos de billón de parámetros puede servirse en hardware de consumo profesional (una DGX Spark GB10) a contexto completo, con una fidelidad medida frente al FP8 oficial de 0,454 de KLD en todos los tokens y un 77,07 % de acuerdo top-1. Es, por tanto, un caso de estudio de cuantización extrema (1 bit por peso en los expertos) aplicada a un MoE de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA e indexador disperso DSA (glm_moe_dsa) |
| Parámetros totales | 64.409.437.440 (según safetensors del repo); la model card declara 743B para el modelo base completo |
| Parámetros activos | 40.800 millones por token (modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | CPTC K1 (1,0 bpw) en expertos enrutados; ECF8 (FP8 con codificación entrópica sin pérdida) en backbone; BF16/FP32 en routers, RMSNorm y sesgos; BF16 en embeddings y lm_head |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | glm-5.3 (license: other, license_name: glm-5.3) |
| Formato de pesos | safetensors |
| Tamaño del repo | 126,0 GB |
| Huella del checkpoint | ~102,9 GiB (111,3 GiB en vivo con caché KV de 262k) |
| Expertos enrutados | 256 por capa, sin poda ni fusión |
| Adaptadores de bajo rango | rank=64 en capas L30–L77 |

## Arquitectura y entrenamiento

El modelo base GLM-5.3 emplea una arquitectura MoE con atención MLA (Multi-head Latent Attention) y un indexador disperso DSA, con 256 expertos enrutados por capa y 40.800 millones de parámetros activos por token sobre un total de 743.000 millones. Esta cuantización concreta no altera la topología: mantiene íntegros todos los expertos y aplica compresión selectiva solo a los expertos enrutados (capas L03–L77), que pasan de 8 bits a 1 bit mediante CPTC K1 con transformadas de Hadamard (suh/svh) y adaptadores de bajo rango de rango 64 en las capas L30–L77. El resto de componentes se almacena en ECF8, una codificación entrópica sin pérdida de FP8 que garantiza que atención, indexador, expertos compartidos, capas densas, embeddings y cabeza de salida sean bit-exactos respecto al release oficial FP8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card tampoco documenta innovaciones de decodificación más allá del uso de un drafter especulativo emparejado (DSpark de 3 capas), que acelera la generación con una media de 2,58 tokens aceptados en modo greedy y 2,43 a temperatura 1,0. La fidelidad medida frente al FP8 oficial es de 0,454 de KLD en todos los tokens, 0,192 en razonamiento y 0,088 en tool calling, con un 77,07 % de acuerdo top-1 y un 86,67 % en top-1 confiado (margen ≥ 1).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de múltiples pasos con contexto de hasta 262.144 tokens.
- Tool calling y function calling, con cierre de llamadas transmitidas en streaming verificado en vivo.
- Generación y edición de código, con tasas de aceptación especulativa del 71–81 % en ediciones de código.
- Razonamiento matemático y tareas de tipo "core" de depuración lógica (17/20 en la suite core de ex-oracle bugs).
- Capacidades de agente con planificación multi-turno y uso de herramientas en flujos largos.
- Decodificación especulativa mediante el drafter DSpark emparejado (3 capas).
- Soporte de contexto largo con caché de prefijo en NVMe persistente entre reinicios.
- No se documenta soporte de visión ni de audio en la información disponible.

## Casos de uso

- Asistencia de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión y generación de parches, aprovechando su tool calling y su rendimiento de 15,2–19,7 tok/s en tareas de código con aceptación especulativa del 71–81 % en ediciones.
- Agentes autónomos de larga duración: con 262k tokens de contexto y caché de prefijo persistente, puede mantener el estado de una sesión de agente durante horas sin perder el hilo de la conversación ni de las herramientas invocadas.
- Análisis de documentos extensos: informes, contratos o bases de código de hasta 131k tokens caben en una sola pasada, con TTFT de 1,05–1,27 s en reutilización de caché de prefijo en NVMe.
- Atención al cliente multilingüe (inglés/chino): conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos, con latencias de decodificación de 10,2–15,3 tok/s en modo multi-turno templado.
- Despliegue en hardware de borde o laboratorio: una única DGX Spark GB10 de 128 GiB sirve el modelo completo a 262k de contexto, lo que permite ejecutar un MoE de 743B sin clúster multi-GPU.
- Evaluación e investigación de cuantización extrema: sirve como referencia reproducible para estudiar el impacto de 1,0 bpw en expertos enrutados frente a FP8, con métricas de KLD y acuerdo top-1 publicadas.
- Generación de código en entornos con restricciones de memoria: el checkpoint de ~102,9 GiB cabe en un solo dispositivo, lo que simplifica el despliegue frente a alternativas que requieren dos nodos.

## Benchmarks y rendimiento

Resultados medidos por el autor frente al FP8 oficial (evaluación sobre ~200k–220k tokens):

| Checkpoint | KLD todos los tokens | KLD razonamiento | KLD tool calling | Acuerdo top-1 | Top-1 confiado (margen ≥ 1) | Tasa de bucle (T=0,8, n=200) |
|---|---|---|---|---|---|---|
| GLM-5.3 FP8 oficial | 0,000 | 0,000 | 0,000 | 100,0 % | 100,0 % | — |
| GLM-5.3-CPTC-EXL3 (220.209 tok) | 0,454 | 0,192 | 0,088 | 77,07 % | 86,67 % | 0/200 (0,0 %) |
| GLM-5.3-REDXIII (199.440 tok) | 0,472 | 0,150 | — | 76,39 % | 85,97 % | — |

Rendimiento en una DGX Spark GB10 (128 GiB UMA, TP=1, contexto 262k, con drafter DSpark):

| Carga de trabajo | Decodificación (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|
| Suite de 6 prompts (320 tok/prompt, 262k) | 14,29 (T=0,2) / 14,35 (T=0,0) / 13,53 (T=1,0) | — | 0,72–1,47 s |
| Prompt corto en frío (15–24 tok) | 11,2–15,2 | — | 0,20–0,34 s |
| Código (T=1,0, nuevo/edición) | 15,2–19,7 | 49–120 | 0,89–1,54 s |
| Multi-turno templado 2k | 10,2–15,3 | 5.138–6.811 | 0,29–0,38 s |
| Multi-turno templado 16k | 13,3–19,8 | 49.907–57.264 | 0,28–0,32 s |
| Éxito de caché de prefijo NVMe 16k en frío | 12,6–13,6 | 12.628–15.231 | 1,05–1,27 s |
| Escalado de contexto 512/2k/16k/65k/131k | 16,8 / 13,3 / 16,0 / 14,5 / 12,9 | 279 / 439 / 496 / 485 / 441 | 297,2 s a 131k |

Comparativa de suites de evaluación a 262k (0 errores hasta 131k):

| Suite | REDXIII (1x Spark, 743B a 1,0 bpw) | mixed-K-EXL3 (2x Spark, 2,15 bpw) | Flash-FP4 (2x Spark, 320B/18B) |
|---|---|---|---|
| core (ex-oracle bugs) | 17/20 (85,0 %) | 22/23 (95,7 %) | 21–23/23 (91–100 %) |
| tool_calling | 4/5 | 5/5 | 5/5 |

## Requisitos de hardware

- VRAM estimada: ~102,9 GiB de checkpoint y ~111,3 GiB en vivo con caché KV de 262k.
- GPU recomendada: una única NVIDIA DGX Spark (GB10, 128 GiB UMA) es el objetivo declarado y validado por el autor.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GiB, RTX 3090 de 24 GiB); requiere un dispositivo de 128 GiB o un clúster multi-GPU.
- Opciones de despliegue: el autor no documenta el motor de inferencia exacto, pero las métricas se obtuvieron con TP=1, captura de grafo CUDA para decodificación, caché de prefijo en NVMe y decodificación especulativa con el drafter DSpark.
- Latencia y throughput: 14,29 tok/s de decodificación en la suite de 6 prompts a 262k; TTFT de 0,20–0,34 s en prompts cortos y 0,28–0,32 s a 16k con prefijo templado; prefill de hasta 57.264 tok/s a 16k.
- El drafter DSpark añade 2,58 tokens aceptados por paso en greedy y 2,43 a T=1,0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-CPTC-EXL3 (este) | 743B totales / 40,8B activos | 262.144 | CPTC K1 + ECF8 | glm-5.3 | Hugging Face (comunidad) |
| GLM-5.3-REDXIII | 743B totales / 40,8B activos | 262.144 | 1,0 bpw + ECF8 | glm-5.3 | Hugging Face (comunidad, mismo autor) |
| GLM-5.3-mixed-K-EXL3 | 743B totales / 40,8B activos | 262.144 | 2,15 bpw | glm-5.3 | Hugging Face (comunidad) |
| GLM-5.3-Flash-FP4 | 320B totales / 18B activos | 262.144 | FP4 | glm-5.3 | Hugging Face (comunidad) |
| zai-org/GLM-5.3 (FP8 oficial) | 743B totales / 40,8B activos | 262.144 | FP8 | glm-5.3 | Hugging Face (oficial) |

## Limitaciones y advertencias

- Cuantización a 1,0 bpw en expertos enrutados: la fidelidad frente al FP8 oficial es de 0,454 de KLD y 77,07 % de acuerdo top-1, por lo que se producen divergencias en la generación respecto al modelo original.
- Release comunitario no revisado ni respaldado por Z.ai ni por los autores del modelo base, según declara el propio autor.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano ni de otras lenguas.
- Riesgo de alucinación inherente al modelo base y potencialmente amplificado por la compresión de expertos; el autor reporta 0/200 bucles a T=0,8 pero no documenta otras métricas de calidad.
- Licencia "glm-5.3" con restricciones de uso comercial no detalladas en la información disponible; es necesario consultar el archivo LICENSE del repo antes de un uso en producción.
- Requiere hardware específico de 128 GiB (DGX Spark GB10); no es desplegable en GPUs de consumo estándar.
- El rendimiento de decodificación es bajo en términos absolutos (11–20 tok/s), adecuado para agentes y código pero no para aplicaciones de chat de baja latencia a gran escala.
- La model card no documenta sesgos conocidos ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Krishando/GLM-5.3-CPTC-EXL3
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.3
- Variante post-entrenada del mismo autor: https://huggingface.co/Krishando/GLM-5.3-REDXIII
- Drafter especulativo emparejado: https://huggingface.co/Krishando/GLM-5.3-REDXIII-DSpark
