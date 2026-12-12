# Launch80/Qwen4-35B-A3B-FITQ

## Resumen

Qwen4-35B-A3B-FITQ es una cuantización del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo MoE (Mixture of Experts) desarrollado por Alibaba Qwen. La cuantización la firma Launch80 mediante FITQ v1.0.3, un formato propietario de cuantización con codificación en trellis, y está optimizada específicamente como quantización de referencia para Saber Engine sobre GPUs AMD Radeon AI PRO R9700 (gfx1201 / RDNA4). El resultado es un único fichero autocontenido de 32,738 GB en disco (20,221 GiB de pesos de texto en GPU) que no requiere el checkpoint base.

El modelo resuelve el problema de desplegar un MoE de 35B parámetros totales en hardware de consumo profesional AMD con fidelidad cercana a BF16: la divergencia KL agrupada es de 0,0147 y el Top-1 match frente a BF16 alcanza el 95,92% bajo activaciones simuladas A8 con TP=2. Incluye además un drafter especulativo D-Flash 2 `t6` anclado (469 MB) que acelera la decodificación.

Es relevante ahora porque demuestra que el ecosistema de cuantización está migrando hacia formatos nativos de runtime (FITQ) con soporte explícito de tensor parallelism y aceleración especulativa, en lugar de depender exclusivamente de GGUF o safetensors. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con atención, Gated DeltaNet y hyper-connection mixers; incluye torre de visión |
| Parametros totales | 35B (según denominación del modelo base) |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | 1M (según la receta de servicio con Saber Engine) |
| Tipos de cuantizacion | FITQ v1.0.3: expertos enrutados mixtos t4/t6 (trellis), trunk/atención/head/shared en plain8 (8 bits), torre de visión int8row, tablas PLE packedrow, normas/routers/embeddings exactos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | model.fitq (formato propietario FITQ 1.0), fichero único autocontenido |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos, que incorpora atención estándar, capas Gated DeltaNet y hyper-connection mixers, además de una torre de visión para entrada multimodal y tablas PLE (n-gram) alojadas en host. La cuantización FITQ v1.0.3 aplica una asignación guiada por sensibilidad: 13.312 proyecciones de expertos enrutados en t4 y 7.296 en t6 (codificación trellis), 273 tensores en plain8 para atención, Gated DeltaNet, mixers, expertos compartidos y lm_head, 112 tensores de visión en int8row, 128 tablas PLE en packedrow y 842 tensores en precisión exacta (normas, routers, embeddings y sesgos). El recetario es reproducible con `fitq quantize` usando `--bpw 4.8`, `--tp-safe 2`, `--moe-router-power 2` y `--quality max`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO. La innovación técnica destacable de esta release es el empaquetado en un único fichero con soporte nativo de TP=1 y TP=2, junto con la integración de un drafter especulativo D-Flash 2 `t6` anclado que permite decodificación especulativa pura.

## Capacidades

- Generación de texto y razonamiento general, con buen rendimiento medido en dominios de chat, agéntico, código, STEM, multilingüe y estructurado.
- Capacidades de código: Top-1 match del 98,42% frente a BF16 en el dominio de código.
- Capacidades matemáticas: throughput de 520 tok/s en tareas de matemáticas con el drafter, y dominio STEM con Top-1 del 97,35%.
- Capacidades multilingües: dominio multilingüe evaluado con 8.255 tokens y Top-1 del 92,55%.
- Salida estructurada: dominio estructurado con Top-5 del 100,00% y KL de 0,00719.
- Razonamiento agéntico multi-paso: dominio agéntico evaluado con Top-1 del 95,03%.
- Visión: torre de visión cuantizada en int8row, lo que implica soporte de entrada de imagen.
- Decodificación especulativa: compatible con el drafter D-Flash 2 `t6` para acelerar la generación.
- Soporte de tensor parallelism TP=1 y TP=2.
- No se documenta explícitamente soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Despliegue en clúster AMD RDNA4: servir el modelo con Saber Engine en 2× Radeon AI PRO R9700 con TP=2 y el drafter D-Flash 2, alcanzando 861,9 tok/s agregados con concurrencia 8, adecuado para entornos con hardware AMD y requisitos de throughput alto.
- Generación de código en producción: con Top-1 del 98,42% frente a BF16 en código y 441 tok/s en decodificación single-stream, es apto para autocompletado y generación en pipelines de CI/CD donde la fidelidad de la cuantización es crítica.
- Asistentes conversacionales de contexto largo: la ventana de 1M tokens y el prefill de 12.152 tok/s a 2k y 13.988 tok/s a 64k permiten gestionar conversaciones multi-turno con documentos extensos.
- Razonamiento matemático y STEM: 520 tok/s en matemáticas y Top-1 del 97,35% en STEM lo hacen útil para tutores automáticos o resolución de problemas técnicos.
- Procesamiento de documentos estructurados: Top-5 del 100,00% en el dominio estructurado permite extracción y validación de JSON, tablas y formularios con alta fiabilidad.
- Aplicaciones multimodales: la torre de visión int8row permite tareas de descripción de imágenes o extracción de información visual sin sacrificar el rendimiento del texto.
- Evaluación de cuantizaciones y benchmarking de hardware: el recetario reproducible y el recibo de verificación (32.357 tensores comprobados) lo convierten en referencia para validar pipelines FITQ en nuevas GPUs.

## Benchmarks y rendimiento

| Metrica | FITQ v1.0.1 | FITQ v1.0.3 |
|---|---:|---:|
| KL agrupada (ponderada por token) | 0,01544 | 0,01471 |
| KL macro (ponderada por documento) | 0,01409 | 0,01332 |
| KL macro por dominio (6 dominios) | 0,01434 | 0,01354 |
| KL token p95 / p99 | 0,06134 / 0,19668 | 0,05778 / 0,18597 |
| KL doc mediana / p90 / max | 0,00997 / 0,03106 / 0,04505 | 0,00938 / 0,02524 / 0,04094 |
| Top-1 match (agrupado / macro dominio) | 95,73% / 95,89% | 95,92% / 96,10% |
| Top-5 match (agrupado) | 99,88% | 99,92% |
| Perplejidad (BF16 → quant) | 2,8983 → 2,8940 | 2,8985 → 2,9027 |
| Wilcoxon exacto (docs) | — | 28 mejoran / 8 empeoran (p = 0,0090) |

| Dominio | Tokens | KL v1.0.3 | Delta vs v1.0.1 | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|
| Agéntico | 3.222 | 0,01183 | −10,71% | 95,03% | 99,50% |
| Multilingüe | 8.255 | 0,03015 | −8,79% | 92,55% | 99,90% |
| Estructurado | 6.154 | 0,00719 | −6,94% | 98,13% | 100,00% |
| Chat | 8.485 | 0,01738 | −6,44% | 95,11% | 99,94% |
| Código | 4.295 | 0,00650 | −3,87% | 98,42% | 99,95% |
| STEM | 9.110 | 0,00820 | +23,23% | 97,35% | 99,99% |

Rendimiento de inferencia con Saber Engine (2× Radeon AI PRO R9700, 210 W, TP=2, drafter D-Flash 2 t6):

| Escenario | Resultado |
|---|---|
| Decodificación single-stream (b=1) | ~395–445 tok/s (p50 update 10,2–10,5 ms) |
| Matemáticas | 520 tok/s |
| JSON | 485 tok/s |
| Código | 441 tok/s |
| Concurrencia c=8 | 861,9 tok/s agregados |
| Prefill 2k | 12.152 tok/s |
| Prefill 8k | 14.958 tok/s |
| Prefill 16k | 14.831 tok/s |
| Prefill 32k | 14.761 tok/s |
| Prefill 64k | 13.988 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 20,221 GiB de pesos de texto en GPU, más 0,437 GiB del drafter D-Flash 2 t6; el fichero en disco ocupa 32,738 GB.
- GPU recomendadas: 2× AMD Radeon AI PRO R9700 (gfx1201 / RDNA4) como configuración de referencia con TP=2; también soporta TP=1.
- No se documenta compatibilidad con GPUs NVIDIA (A100, H100, RTX 4090) en la información disponible; el modelo está etiquetado para ROCm y RDNA4.
- Opciones de despliegue: Saber Engine (runtime nativo FITQ) mediante `tools/serve_qwen4.sh` o el fetcher `tools/fetch_packs.sh qwen4-fitq`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; decodificación p50 de 10,2–10,5 ms por token en single-stream y 861,9 tok/s agregados con concurrencia 8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ | 35B totales / 3B activos | 1M | Apache 2.0 | FITQ | Hugging Face, runtime Saber Engine |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors (presumible) | Hugging Face |
| Qwen4-35B-A3B-DFlash2-FITQ-t6 (drafter) | no disponible (469 MB) | no disponible | Apache 2.0 (presumible) | FITQ | Hugging Face |

No se dispone de datos de benchmarks estándar ni de otras cuantizaciones comparables (GGUF, AWQ, GPTQ) en la información proporcionada para establecer una comparativa de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- La información sobre sesgos del modelo base no está disponible en la documentación proporcionada.
- Riesgo de alucinación inherente al modelo base; la cuantización introduce una divergencia KL de 0,0147 frente a BF16, con un 4,08% de tokens cuyo Top-1 no coincide con BF16.
- El dominio STEM muestra un empeoramiento medio de KL del +23,23% frente a v1.0.1, atribuido a un único documento de matemáticas atípico; conviene validar tareas matemáticas específicas antes de producción.
- El dominio multilingüe presenta el KL más alto (0,03015) y el Top-1 más bajo (92,55%), por lo que el rendimiento en idiomas distintos del inglés puede degradarse más.
- La licencia Apache 2.0 permite uso comercial, pero el formato FITQ y el runtime Saber Engine son proyectos independientes cuya madurez y soporte a largo plazo no se detallan.
- El despliegue está orientado a GPUs AMD RDNA4 con ROCm; no se documenta soporte para NVIDIA ni para runtimes de inferencia convencionales, lo que limita la portabilidad.
- El modelo requiere descargar por separado el drafter D-Flash 2 t6 para obtener el rendimiento de decodificación especulativa anunciado; sin él, el throughput será menor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Launch80/Qwen4-35B-A3B-FITQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter D-Flash 2 t6: https://huggingface.co/Launch80/Qwen4-35B-A3B-DFlash2-FITQ-t6
- Saber Engine (repositorio): https://github.com/GGZ14/saber-engine
- FITQ (repositorio): https://github.com/Morrowmake/fitq
