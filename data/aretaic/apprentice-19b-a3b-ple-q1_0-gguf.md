# aretaic/Apprentice-19B-A3B-PLE-Q1_0-GGUF

## Resumen

Apprentice-19B-A3B-PLE-Q1_0-GGUF es una cuantización quirúrgica publicada por el usuario aretaic sobre el modelo Apprentice-19B-A3B de TokenBender (DeusExperiments), a su vez construido con la herramienta Chantless a partir de Qwen/Qwen4-35B-A3B. No se trata de un modelo nuevo entrenado desde cero, sino de una intervención de un único tensor: la tabla de consulta per_layer_token_embd (Engram / PLE) se recuantiza de IQ4_NL (10,73 GiB) a Q1_0 (2,68 GiB), mientras los otros 881 de 882 tensores permanecen bit a bit idénticos al original (verificados por SHA-256).

El resultado es un GGUF de 13,11 GiB (14.077.978.944 bytes), un 38,03% más pequeño que el Apprentice original (21,16 GiB), pensado para ejecutarse íntegramente en GPU en hardware de consumo y en plataformas con memoria unificada como AMD Strix Halo. La arquitectura subyacente es un transformer MoE de 128 expertos con capacidades de agente y tool calling, según los tags del repositorio (qwen4, moe, conversational, endpoints_compatible).

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización selectiva de bajo impacto medible; por otro, aporta una evaluación causal emparejada (8 benchmarks, McNemar exacto) que cuantifica el coste de comprimir únicamente la tabla PLE. Es un caso práctico de cómo reducir huella de memoria sin degradar de forma estadísticamente significativa el rendimiento en tareas de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags: qwen4, moe); derivado de Qwen/Qwen4-35B-A3B vía Chantless |
| Parametros totales | 39.401.452.672 (dato de safetensors del modelo base); el nombre comercial indica 19B-A3B |
| Parametros activos | A3B según nomenclatura (aprox. 3B activos); no se detalla el reparto exacto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q1_0 en el tensor PLE; el resto de tensores heredados del upstream (mezcla IQ4_NL y otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (13,11 GiB / 14.077.978.944 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 128 expertos, según se describe en la model card, derivado de Qwen/Qwen4-35B-A3B mediante la herramienta Chantless de DeusExperiments. La intervención de aretaic no reentrena nada: preserva 881 de 882 tensores bit a bit idénticos al upstream y solo sustituye la cuantización de per_layer_token_embd.weight (tabla Engram / PLE) de IQ4_NL a Q1_0. Esta tabla actúa como mecanismo de consulta por capa, y su compresión es la que explica la reducción de 8,05 GiB de tamaño.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La model card sí documenta una innovación relevante en el plano de la evaluación: al fijar el backbone, la comparación entre PLE=IQ4_NL y PLE=Q1_0 aísla el efecto causal exacto de la recuantización, con intervalos de confianza bootstrap emparejados y prueba exacta de McNemar sobre 8 benchmarks. También se reporta divergencia KL frente a una referencia sin cuantizar (Confirm KL), que pasa de 0,9458 a 0,9978 (+5,49%).

## Capacidades

- Generación de texto conversacional (tag conversational en el repositorio).
- Tool calling y function calling: evaluado en BFCL v3 (subconjunto de 300 ejemplos con simple, multiple y live_simple), con 81,3% de acierto.
- Razonamiento agéntico de varios pasos: el modelo base se describe como especialista en tareas agénticas y de uso de herramientas.
- Generación de código: evaluado en HumanEval (78,0%) y MBPP (53,7%).
- Razonamiento matemático: evaluado en MATH-500 (35,0%).
- Conocimiento general y QA: MMLU (37,6%) y TriviaQA (14,0%).
- Razonamiento científico de nivel avanzado: GPQA Diamond (27,3% en modo logprob).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue en infraestructuras tipo API compatible con OpenAI.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue de agentes con tool calling en hardware de consumo: con 13,11 GiB en Q1_0, el modelo cabe en GPUs de 16 GB o en plataformas de memoria unificada como AMD Strix Halo, y mantiene un 81,3% en BFCL v3, adecuado para asistentes que invocan APIs y funciones.
- Automatización de soporte técnico con invocación de herramientas: el modelo puede encadenar consultas a sistemas internos (CRM, ticketing) mediante function calling, con la ventaja de que su huella reducida permite ejecutarlo en una sola máquina sin clúster.
- Generación de código asistida en entornos con recursos limitados: HumanEval del 78,0% lo sitúa como opción razonable para autocompletado y generación de funciones en estaciones de trabajo con una GPU de 16-24 GB, usando llama.cpp con -ngl 99.
- Prototipado e investigación sobre cuantización selectiva: al ser un caso documentado de splice de un solo tensor con evaluación causal, sirve como referencia para estudiar el impacto de comprimir tablas de embedding por capa en modelos MoE.
- Evaluación comparativa de recetas de cuantización: los datos de Confirm KL y los 8 benchmarks permiten usar este GGUF como baseline en estudios de degradación por cuantización en modelos MoE de 128 expertos.
- Inferencia en local para pruebas de pipelines agénticos: su compatibilidad con endpoints y su tamaño permiten montar un servidor de pruebas en una máquina personal para validar flujos multi-step antes de escalar a modelos mayores.
- Análisis de rendimiento en hardware AMD: la model card reporta métricas en Strix Halo con Vulkan (pp512 de 1.233,05 tok/s), lo que lo convierte en un banco de pruebas útil para medir throughput en GPUs integradas.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card y comparan el upstream (PLE=IQ4_NL, 21,16 GiB) con esta versión (PLE=Q1_0, 13,11 GiB) bajo el mismo harness. Se incluye también la variante LAMQ2 de 256 expertos (18,99 GiB) como referencia.

| Benchmark | Split / N | PLE=IQ4_NL (21,16 GiB) | PLE=Q1_0 (13,11 GiB) | Delta causal | McNemar p | LAMQ2 256-exp (18,99 GiB) |
|---|---|---:|---:|---:|---:|---:|
| BFCL v3 subset | exam_300 | 80,7% (242/300) | 81,3% (244/300) | +0,67 pp | 0,864 | 74,0% (222/300) |
| HumanEval | N=164 | 80,5% (132/164) | 78,0% (128/164) | -2,44 pp | 0,481 | 89,6% (147/164) |
| MBPP | full_test (N=378) | 56,1% (212/378) | 53,7% (203/378) | -2,38 pp | 0,272 | 63,2% (239/378) |
| MMLU | s42 (N=1.000) | 39,0% (390/1000) | 37,6% (376/1000) | -1,40 pp | 0,393 | 71,2% (712/1000) |
| GPQA Diamond | logprob (N=198) | 29,8% (59/198) | 27,3% (54/198) | -2,53 pp | 0,533 | 39,4% (78/198) |
| MATH-500 | N=100 | 38,0% (38/100) | 35,0% (35/100) | -3,00 pp | 0,549 | 75,0% (75/100) |
| TriviaQA | N=200 | 17,0% (34/200) | 14,0% (28/200) | -3,00 pp | 0,286 | 76,5% (153/200) |
| JevBench (off->low, τ=0,75) | N=231 | 87,9% (203/231) | 87,4% (202/231) | -0,43 pp | 1,000 | 94,8% (219/231) |
| JevBench (off only) | N=231 | 79,2% (183/231) | 80,5% (186/231) | +1,30 pp | 0,607 | no disponible |

Divergencia KL frente a referencia sin cuantizar:

| Modelo | Tamano en disco | WT2 Mean KL | Reasoning Mean KL | Avg Confirm KL |
|---|---:|---:|---:|---:|
| Apprentice (PLE=IQ4_NL) | 21,16 GiB | 1,3455 | 0,5462 | 0,9458 |
| Apprentice (PLE=Q1_0) | 13,11 GiB | 1,4204 | 0,5752 | 0,9978 (+5,49%) |
| LAMQ2 w3c_t2_1900 (256 exp) | 18,99 GiB | 0,2169 | 0,2402 | 0,2286 |

La conclusión de la model card es que ninguna de las caídas por benchmark es individualmente significativa (p mínimo de 0,272), con 7 de 8 estimaciones puntuales ligeramente a la baja (-0,4 a -3,0 pp). El contraste especialista frente a generalista (81,3% frente a 74,0% en BFCL v3, p no ajustada de 0,0115) se atribuye a diferencias en el backbone podado y en la receta de cuantización del núcleo, no al splice PLE.

## Requisitos de hardware

- VRAM estimada: 13,11 GiB para el archivo GGUF completo; en la prueba en Strix Halo se observó un consumo de 13,61 GiB de GTT más 0,57 GiB de RSS de host, sin swap.
- GPU recomendadas: AMD Strix Halo (memoria unificada) validada con Vulkan; GPUs con 16 GB o más de VRAM (RTX 4080/4090, A100, H100) para ejecución completa en GPU con -ngl 99.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o superiores si se descarga el modelo completo en VRAM; en GPUs de 12 GB requeriría offload parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (versión b12974 usada en las pruebas), Ollama y otros runners compatibles con GGUF; el tag endpoints_compatible sugiere integración con servidores tipo OpenAI. vLLM y TGI no están confirmados para este formato.
- Latencia y throughput: en Strix Halo con llama-bench all-GPU (t16), pp512 de 1.233,05 tok/s frente a 1.141,64 tok/s del upstream (+8,0% en procesamiento de prompt). No se reportan cifras de generación (tg) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 (N=300) | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Apprentice-19B-A3B PLE=Q1_0 (este) | 39,4B totales / A3B activos | no disponible | 81,3% | 37,6% | 78,0% | Apache 2.0 | GGUF 13,11 GiB |
| Apprentice-19B-A3B PLE=IQ4_NL (upstream) | 39,4B totales / A3B activos | no disponible | 80,7% | 39,0% | 80,5% | Apache 2.0 | GGUF 21,16 GiB |
| LAMQ2 w3c_t2_1900 (256 expertos) | no disponible (variante de Qwen4-35B-A3B) | no disponible | 74,0% | 71,2% | 89,6% | no disponible | GGUF 18,99 GiB |

El contraste relevante es que el modelo especialista en agentes supera al generalista en BFCL v3 pero queda por debajo en conocimiento general (MMLU, TriviaQA) y en código (HumanEval, MBPP). No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo base es un derivado podado y recuantizado de Qwen4-35B-A3B; los resultados de MMLU (37,6%) y TriviaQA (14,0%) son bajos en términos absolutos, lo que refleja un backbone degradado respecto al original.
- La cuantización Q1_0 de la tabla PLE introduce una divergencia KL adicional del +5,49% frente al upstream, con caídas puntuales de hasta -3,0 pp en algunos benchmarks, aunque no significativas estadísticamente en las pruebas reportadas.
- Riesgo de alucinación: no se documenta ninguna evaluación específica de factualidad o tasa de alucinación; los bajos resultados en TriviaQA sugieren cautela en tareas de conocimiento factual.
- Sesgos conocidos: no disponible; la model card no incluye análisis de sesgos.
- Idiomas soportados: no disponible; no se confirma cobertura multilingüe.
- Longitud de contexto: no disponible; no se especifica la ventana máxima soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35-A3B y de la herramienta Chantless.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una publicación muy reciente y sin validación comunitaria independiente.
- Las métricas de rendimiento se obtuvieron en un único entorno (AMD Strix Halo con Vulkan y llama.cpp b12974); no hay datos de throughput en GPUs NVIDIA ni de latencia en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aretaic/Apprentice-19B-A3B-PLE-Q1_0-GGUF
- Modelo base (upstream): https://huggingface.co/TokenBender/Apprentice-19B-A3B-GGUF
- Modelo origen de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante LAMQ2 de 256 expertos: https://huggingface.co/aretaic/Qwen4-35B-A3B-19GiB-GGUF
- Herramienta Chantless: https://deusexperiments.com/chantless/
- Informe de inspección de tensores: apprentice_ple_q1_0_inspect.json (incluido en el repositorio)
