# mbwwp6s8/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw-nixlab-307f7d7c

## Resumen

Este repositorio no es un modelo original, sino una copia espejo (backup mirror) byte a byte de una revisión concreta de la cuantización EXL3 a 2,9 bits por peso (bpw) del modelo DeepSeek-V4.1-Flash-1214, publicada originalmente por el usuario `nixlab` y alojada ahora en la cuenta `mbwwp6s8`. El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un modelo multimodal de arquitectura MoE (mixture of experts) desarrollado por DeepSeek, con licencia MIT y orientado a tareas de imagen-texto-a-texto.

La relevancia de esta ficha radica en que la revisión original fue reescrita (squash) en el repositorio upstream, de modo que esta copia preserva exactamente la revisión `307f7d7c14d2` que se usó en un despliegue de producción denominado DS41. La cuantización EXL3 a 2,90 bpw reduce el tamaño de los pesos del decodificador a 210,58 GB (196,1 GiB) repartidos en 43 shards, lo que permite ejecutar un modelo MoE de gran tamaño en configuraciones de doble GPU (por ejemplo, 2× NVIDIA DGX Spark con TensorFold TP2).

El modelo conserva la torre de visión sin cuantizar (16 bits nativos), mantiene los sesgos del router en F32 bit-exactos y preserva el drafter MTP/DSpark a 4 bits. No obstante, requiere descargar por separado las tablas Engram n-gram en FP8 (~203 GB) desde el repositorio base, ya que no están incluidas aquí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con torre de visión multimodal; etiqueta `deepseek_v41` |
| Parametros totales | 105.247.870.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 2,90 bpw (trellis/suh/svh/mul1, codebook mul1, out_scales=always); expertos enrutados 3-bit y 2-bit; atención/indexer/compresor 5-bit; expertos compartidos 5-bit y 4-bit; cabeza de salida 6-bit; MTP/DSpark 4-bit; torre de visión 16-bit nativa |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, librería `exllamav3`), 43 shards, 210,58 GB (196,1 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de DeepSeek (familia V4.1-Flash), con atención, indexer, compresor, expertos enrutados y compartidos, router con sesgos (`gate.bias`, `gate.bias_vl`), cabeza de salida, drafter MTP/DSpark (`mtp.0–2`) y tablas Engram n-gram. La cuantización EXL3 se construyó con `exllamav3 v1.7.4` usando una asignación entera de bits por tensor calibrada para 2× NVIDIA DGX Spark (TensorFold TP2), con 192.495 tensores core.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación técnica destacable en esta ficha es la propia cuantización: bitrates enteros (sin tensores a medio bit), preservación bit-exacta en F32 de los sesgos del router y de los pesos `k_weight`/`q_weight` de las proyecciones Engram, y conservación de claves `markov_head.embed`/`head` para compatibilidad con TensorFold. Las tablas Engram n-gram en FP8 (~203 GB) no están incluidas y deben obtenerse del repositorio base `deepseek-ai/DeepSeek-V4.1-Flash-1214` en la revisión `1589ebaa`.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `image-text-to-text`, etiqueta `conversational`).
- Procesamiento multimodal de imagen y texto (torre de visión nativa de 16 bits).
- Razonamiento y generación de código: capacidades inferidas de la familia DeepSeek, aunque no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Decodificación especulativa mediante drafter MTP/DSpark (`mtp.0–2`).
- Tablas Engram n-gram para memoria asociativa (requieren descarga separada).

## Casos de uso

- Despliegue de producción en doble GPU: la cuantización de 2,90 bpw y 210,58 GB está calibrada para 2× NVIDIA DGX Spark con TensorFold TP2, lo que permite servir el modelo en un nodo de dos aceleradores con 196 GiB de memoria combinada.
- Reproducibilidad de despliegues: al ser una copia byte a byte de la revisión `307f7d7c14d2`, permite reconstruir exactamente el entorno de producción DS41 aunque el repositorio upstream haya reescrito su historial.
- Asistencia multimodal conversacional: el pipeline `image-text-to-text` y la torre de visión nativa permiten gestionar diálogos que combinan imágenes y texto, por ejemplo en análisis de documentos o soporte técnico con capturas.
- Generación de código asistida: la familia DeepSeek-V4.1 está orientada a tareas de código y razonamiento; el drafter MTP/DSpark acelera la decodificación especulativa en pipelines de generación de código.
- Evaluación de fidelidad de cuantización: los datos de `model_diff.py` permiten comparar el comportamiento del modelo cuantizado frente al base FP8/FP4 en tareas de lenguaje, útil para validar si la pérdida de perplejidad (+4,03%) es aceptable en un caso concreto.
- Investigación sobre cuantización extrema: sirve como referencia para estudiar el impacto de bitrates de 2-3 bits en modelos MoE de más de 100.000 millones de parámetros, con métricas de KL y acuerdo Top-1 documentadas.
- Integración con exllamav3: al usar la librería `exllamav3`, puede integrarse en servidores de inferencia compatibles con EXL3 para cargas de trabajo de imagen-texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se documentan métricas de fidelidad de cuantización frente al modelo base FP8/FP4 `1214` en 65.536 tokens (32 × 2048, WikiText-2 test):

| Metrica | Base FP8/FP4 1214 | EXL3 2.9 bpw 1214 | Delta |
|---|---:|---:|---:|
| Perplejidad | 2,8393 | 2,9536 | +0,1144 (+4,03%) |
| Etiqueta real en Top-1 | 74,93% | 74,17% | -0,76 pp |
| Etiqueta real en Top-2 | 84,43% | 83,75% | -0,68 pp |
| Etiqueta real en Top-5 | 91,51% | 91,18% | -0,33 pp |
| Acuerdo Top-1 (EXL3 vs Base) | — | 92,35% | — |
| KL(EXL3 || Base) media | — | 0,0616 nats | — |
| KL(Base || EXL3) media | — | 0,0655 nats | — |
| KL por token mediana / p90 | — | 0,0101 / 0,1606 nats | — |
| KL en tokens de alta confianza (p ≥ 0,95, 49,3% de tokens) | — | 0,0076 media / 0,00043 mediana | — |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del decodificador ocupan 210,58 GB (196,1 GiB) en 43 shards; hay que añadir el espacio de las tablas Engram n-gram (~203 GB) descargadas aparte, por lo que el total supera ampliamente los 400 GB en disco y memoria combinada.
- GPU recomendadas: la cuantización está calibrada para 2× NVIDIA DGX Spark con TensorFold TP2 (196 GiB / 210,58 GB, 192.495 tensores core).
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; por el tamaño (210,58 GB solo de decodificador) no cabe en una única GPU de consumo.
- Opciones de despliegue: `exllamav3` (librería declarada, `exllamav3 v1.7.4`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (EXL3 2.9 bpw 1214) | 105.247.870.674 | no disponible | EXL3 safetensors, 210,58 GB | MIT | Mirror de revisión `307f7d7c14d2` |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` (base) | no disponible | no disponible | FP8/FP4 + tablas Engram FP8 (~203 GB aparte) | MIT | Repositorio base oficial @ `1589ebaa` |
| `nixlab/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw` (original) | no disponible | no disponible | EXL3 safetensors | MIT | Upstream reescrito; la revisión `307f7d7c14d2` ya no es descargable |

No se dispone de datos de rendimiento de benchmarks estándar para establecer una comparativa cuantitativa con alternativas de la misma categoría; la única comparación documentada es la fidelidad frente al base FP8/FP4 recogida en la sección de benchmarks.

## Limitaciones y advertencias

- No es un modelo original: es un mirror de una revisión concreta; la revisión original ya no es descargable upstream (`nixlab` reescribió el historial y el head pasó a `31507125e81c`).
- Las tablas Engram n-gram en FP8 (~203 GB, `model-00047/00048-of-00048.safetensors`) no están incluidas y deben descargarse del repositorio base `deepseek-ai/DeepSeek-V4.1-Flash-1214` @ `1589ebaa`; no reutilizar shards de `1017` ni del lanzamiento original V4.1-Flash.
- La cuantización introduce una pérdida medible: +4,03% de perplejidad y -0,76 pp en Top-1 frente al base FP8/FP4; en tareas sensibles a la precisión puede no ser aceptable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario.
- Idiomas soportados, longitud de contexto, parámetros activos y benchmarks estándar no están disponibles, lo que dificulta evaluar su idoneidad en producción.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: MIT, permite uso comercial con atribución (Copyright (c) 2023 DeepSeek); no obstante, conviene verificar la licencia y condiciones del modelo base y de las tablas Engram descargadas aparte.
- El tamaño de 210,58 GB de decodificador más ~203 GB de tablas Engram exige infraestructura de doble GPU o superior; no es desplegable en hardware de consumo convencional.
- El README de este repositorio sustituye a la model card original; la card de `nixlab` está en `provenance/nixlab-README.md` y el pin y manifiesto en `provenance/REVISION` y `provenance/MANIFEST.jsonl`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mbwwp6s8/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw-nixlab-307f7d7c
- Repositorio original (upstream): https://huggingface.co/nixlab/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Librería exllamav3: no disponible en los datos proporcionados
- Paper, blog, repositorio de código o demo: no disponible en la información proporcionada
