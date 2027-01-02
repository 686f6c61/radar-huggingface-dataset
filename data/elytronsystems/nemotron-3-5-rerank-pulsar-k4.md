# ElytronSystems/Nemotron-3.5-Rerank-pulsar-k4

## Resumen

Nemotron-3.5-Rerank-pulsar-k4 es un contenedor listo para servir del modelo reranker multimodal Nemotron-3.5-Rerank-8B-BF16 de NVIDIA, cuantizado en formato EXL3 a 4,0 bits por peso y empaquetado para el motor de inferencia pulsar (versión v0.5.9-beta.3 o posterior). Lo publica ElytronSystems en Hugging Face y conserva la arquitectura Mistral3 del modelo original, orientada a ordenar pasajes de recuperación (text-ranking) en pipelines de RAG y búsqueda híbrida. El repositorio ocupa 16,1 GB y pesa 5,7 GB en disco tras el empaquetado.

El problema que resuelve es práctico: el modelo base de NVIDIA tiene 8,38B de parámetros y no es cómodo de servir en GPUs de gama media o de generación Turing. Esta versión cuantizada reduce los decodificadores lineales (attention y MLP) a 4,0 bpw manteniendo la cabeza de puntuación, los embeddings, las normas y la torre visión en BF16, de modo que puede ejecutarse en tarjetas sm_75 como la Quadro RTX 5000.

Es relevante porque permite usar un reranker de 8B con contexto de 32.768 tokens por par consulta-documento, soporte multimodal (imágenes inline), y un error medio de puntuación de 0,012 frente al modelo original en fp16 en las pruebas del autor. La licencia es OpenMDW-1.1, la misma del modelo base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mistral3 (decoder con cabeza de scoring); cuantizacion EXL3 en lineales, BF16 en cabeza/embeddings/normas/vision |
| Parametros totales | 8,38B (4.678.965.248 segun metadatos detectados por el Hub, que cuenta bytes empaquetados de EXL3 como parametros) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens por par consulta-documento (16.384 antes de pulsar v0.5.9-beta.14) |
| Tipos de cuantizacion | EXL3 4,0 bpw (codebook `mul1`) en lineales del decoder; BF16 en cabeza de puntuacion, embedding, normas, torre vision y proyector multimodal |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (base model bajo Apache-2.0, Ministral-3-8B-Instruct-2512) |
| Formato de pesos | safetensors empaquetados en contenedor pulsar (`custom_code`, libreria `pulsar`) |

## Arquitectura y entrenamiento

El modelo deriva de NVIDIA Nemotron-3.5-Rerank-8B-BF16, cuyo backbone es Ministral-3-8B-Instruct-2512 (Mistral3, Apache-2.0). La arquitectura es un transformer denso con un cabezal de puntuación que produce un logit relevancia por par (consulta, documento); la API expone `relevance_score` como la sigmoide de ese logit. Incluye una torre de visión y un proyector multimodal para documentos con imagen.

La cuantización la realizó ElytronSystems con exllamav3 1.7.6 (`mul1` codebook) y se reempaquetó byte a byte en el contenedor de pulsar. La calibración del 2026-12-30 se hizo en ambos sentidos, porque el modelo lee la entrada en las dos direcciones; las estadísticas se recogieron con el código propio de NVIDIA sobre texto público en el formato de entrada del modelo. Los datos de entrenamiento originales (tokens, composición, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Reranking de recuperación (text-ranking): puntuación de pares consulta-documento con salida ordenada best-first.
- Reranking multimodal: cada documento puede ser texto, imagen (PNG o JPEG inline, base64) o imagen con texto; la consulta es siempre texto.
- Contexto largo: hasta 32.768 tokens por par consulta-documento (16.384 en versiones anteriores de pulsar).
- Servicio HTTP con señal estilo Cohere/Jina sobre `POST /v1/rerank`, con `top_n` y opción `raw_scores: true`.
- Soporte de hasta 128 documentos por petición (con imágenes, una por documento).
- Modo sin visión con `--no-vision` para omitir la torre visión.
- No soporta generación de texto, tool calling ni agentes multi-paso: es un modelo de scoring/reranking.

## Casos de uso

- Reranking de RAG empresarial: tras la búsqueda vectorial o híbrida, reordenar el top-30 de candidatos. El autor reporta subida de MRR de 0,80 a 0,93 en 22 preguntas sobre documentos internos (conjunto pequeño; no repetido con la versión actual).
- Búsqueda documental con contexto largo: cuando los pasajes superan los 4-8k tokens, los 32.768 tokens por par permiten puntuar fragmentos extensos sin truncar.
- Atención al cliente sobre base de conocimiento: filtrar respuestas candidatas antes de pasarlas al LLM generativo, reduciendo alucinaciones al fijar la fuente.
- Reranking multimodal para catálogos y facturas: ordenar documentos que mezclan imágenes y texto (fichas de producto, capturas de facturas) usando el mismo endpoint.
- Motores de búsqueda de código o documentación técnica: la calibración se hizo con texto público y el modelo lee en ambas direcciones, adecuado para pares consulta-código.
- Despliegue en hardware antiguo o de gama media: al caber en Tarjetas Turing (Quadro RTX 5000, sm_75), permite reranking en instalaciones con GPUs sin tensor cores avanzados.
- Sistemas de moderación y deduplicación: usar las puntuaciones crudas (`raw_scores`) para fijar umbrales propios en una cola de revisión.

## Benchmarks y rendimiento

Los únicos datos publicados son de fidelidad de la cuantización frente al modelo original, en 308 pares consulta-documento (22 preguntas × 14 pasajes, sin uso en calibración), con puntuaciones crudas de pulsar:

| Pesos | Error medio de puntuacion | Peor caso | Mismo pasaje top-1 |
|---|---|---|---|
| Este contenedor (EXL3 4.0 bpw, calib. bidireccional) | 0,012 | 0,048 | 21 / 22 |
| Version previa (antes del 2026-12-30) | 0,017 | 0,079 | 22 / 22 |

En imágenes, sobre 12 documentos (seis imágenes, solas y con texto) frente al original en f32 ejecutando código de NVIDIA, la mayor diferencia de puntuación cruda fue 0,019 (0,022 en la versión previa). No se han publicado resultados de benchmarks estándar (MTEB, BEIR, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 5,7 GB empaquetado (repo 16,1 GB).
- VRAM estimada: no disponible explícitamente en la ficha; por el tamaño de pesos (5,7 GB) y la cabecera BF16 más torre visión, se espera ejecución holgada en GPUs de 12-16 GB.
- GPUs probadas: Quadro RTX 5000 (Turing, sm_75). Compilación de pulsar con `CUDA_ARCH=sm_75`, `sm_86` para RTX A6000 y `sm_120f` para DGX Spark.
- Cabe en GPU de consumo: sí para Turing y posteriores; el fabricante no publica una lista exhaustiva.
- Despliegue: pulsar-server (`pulsar v0.5.9-beta.3` o superior), servidor HTTP con `/v1/rerank`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Rerank-pulsar-k4 (este) | 8,38B (EXL3 4,0 bpw) | 32.768 tokens/par | OpenMDW-1.1 | HF (ElytronSystems) | Contenedor pulsar, multimodal |
| nvidia/Nemotron-3.5-Rerank-8B-BF16 | 8,38B | 32.768 tokens/par (inferido del original) | OpenMDW-1.1 | HF (NVIDIA) | Modelo base sin cuantizar |
| Versión previa de este repo (revisión `7f09233c`) | 8,38B | 16.384 tokens/par | OpenMDW-1.1 | HF | Solo texto, calibración previa |

No se dispone de comparativa de rendimiento con otros rerankers (por ejemplo BGE-reranker o Jina) en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones son bajas en valor absoluto: pasajes relevantes dieron 0,06-0,17 y los no relevantes ~0,02; un umbral de 0,1 descarta la mayoría de resultados buenos. Recalibrar cualquier cut-off.
- La calibración cambió el 2026-12-30: las puntuaciones se desplazan ~0,02 de media; revalidar umbrales en producción.
- La prueba de MRR (0,80 a 0,93) se hizo con la versión previa y solo con 22 preguntas; no repetida con la actual.
- Dependencia estricta de pulsar v0.5.9-beta.3 o superior; versiones anteriores rechazan el contenedor.
- El modelo es solo de reranking: no genera texto, no hace tool calling ni agentes.
- Idiomas soportados no documentados en la ficha.
- Restricciones de licencia: OpenMDW-1.1 (no Apache-2.0); revisar `NOTICE` y `THIRD_PARTY_NOTICES.md` para uso comercial, aunque la base (Ministral-3-8B-Instruct-2512) es Apache-2.0.
- Riesgo de sesgos y alucinación no cuantificado; como reranker, cualquier sesgo del corpus de calibración (texto público en inglés) puede trasladarse a la ordenación.
- La cuantización introduce error de ~0,012 de media en las puntuaciones; tolerable para reordenar, inadecuado para decisiones de umbral muy ajustadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ElytronSystems/Nemotron-3.5-Rerank-pulsar-k4
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Backbone: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Motor pulsar: https://github.com/tylerwagler/pulsar
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Revisión previa (solo texto): https://huggingface.co/ElytronSystems/Nemotron-3.5-Rerank-pulsar-k4/tree/7f09233ce38224cab98138b0d799fcf77730bdbe
