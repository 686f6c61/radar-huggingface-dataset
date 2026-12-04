# MyBrainz/Nemotron-3.5-Rerank-8B-INT8-W8A8

## Resumen

Nemotron-3.5-Rerank-8B-INT8-W8A8 es una cuantización INT8 W8A8 del reranker Nemotron-3.5-Rerank-8B-BF16 de NVIDIA, producida de forma independiente por MyBrainz. Se trata de un modelo de 8.381 millones de parámetros (aproximadamente 8,4 mil millones) especializado en la reordenación de resultados de recuperación (reranking) para pipelines de RAG y búsqueda. La cuantización reduce el peso de los ficheros principales un 44,2% (de 16,762 GB a 9,350 GB) y el pico de memoria GPU muestreado un 37,7% (de 18.607 MiB a 11.599 MiB) respecto al BF16 original.

El modelo conserva la arquitectura y el tokenizador originales (mistral3, con torre de visión) y aplica cuantización simétrica INT8 por canal en los pesos y dinámica por token en las activaciones de 238 módulos Linear de atención y MLP del modelo de lenguaje. La torre de visión y las capas no objetivo mantienen su precisión original. No se usó fine-tuning ni dataset de calibración durante la cuantización, lo que la hace reproducible y de "data-free".

Es relevante porque permite desplegar un reranker de 8B en una sola GPU A100 de 40 GB junto con otros modelos (embeddings, OCR/parser y un modelo de decisión) en un escenario de servicio multi-modelo, algo inviable con el BF16 en el mismo hardware. Está validado exclusivamente con vLLM 0.33.0 sobre A100-SXM4-40GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral3 (transformer con torre de visión), cuantización compressed-tensors int-quantized |
| Parametros totales | 8.381.159.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las pruebas se hicieron con límite de contexto 2048) |
| Tipos de cuantizacion | INT8 W8A8: pesos simétricos INT8 por canal, activaciones INT8 dinámicas por token |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (compressed-tensors), int8 |

## Arquitectura y entrenamiento

El modelo base es un transformer mistral3 con torre de visión, adaptado por NVIDIA para la tarea de text-ranking (reranking de relevancia). La cuantización de MyBrainz afecta a 238 módulos Linear de atención y MLP del modelo de lenguaje, aplicando pesos INT8 simétricos por canal y activaciones INT8 dinámicas por token. Las capas de la torre de visión y otras capas no objetivo conservan su precisión original. El proceso se realizó con LLM Compressor 0.15.0, compressed-tensors 0.20.1, Transformers 5.20.0 y PyTorch 2.11.0+cu130, sin fine-tuning ni dataset de calibración.

La validación de inferencia se hizo con vLLM 0.33.0 sobre NVIDIA A100-SXM4-40GB, donde vLLM seleccionó el kernel `CutlassInt8ScaledMMLinearKernel` para `CompressedTensorsW8A8Int8`, confirmando que se ejecutan operaciones lineales W8A8 INT8 reales. El autor proporciona hashes SHA-256 de los ficheros fuente BF16 (provenance.json) y verifica equivalencia con la revisión upstream `e2684c329fd107cdab06804bca918286de4722e8`. No se dispone de información sobre el dataset de entrenamiento original de NVIDIA ni sobre si hubo RLHF/DPO.

## Capacidades

- Reordenación de relevancia (reranking) de pares consulta-documento, orientada a selección de evidencias en RAG.
- Puntuación de relevancia bruta por par, no calibrada como probabilidad.
- Procesamiento de texto corto y largo (evaluado con cargas short y long).
- Procesamiento multimodal sintético (la torre de visión se conserva en precisión original).
- Ranking por lotes (batch) con throughput medido hasta batch 128 enviado.
- Compatibilidad con vLLM para servicio de inferencia.
- No se documentan capacidades de tool calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Reranking de segunda etapa tras recuperación densa o híbrida: el modelo reordena los candidatos devueltos por un retriever de primera etapa (por ejemplo, el companion Nemotron-3.5-Embed-1B-INT8-W8A8) para mejorar la precisión del top-k en pipelines RAG.
- Selección de evidencias en RAG: puntúa pares consulta-fragmento para decidir qué documentos incluir en el contexto del generador, con throughput de 211,33 pares/s en short_b32 y 41,08 pares/s en long_b32 sobre A100.
- Ranking de documentos largos: adecuado para reordenar pasajes extensos, con latencia P95 de batch de 789,01 ms en long_b32 (frente a 1.190,68 ms en BF16).
- Servicio multi-modelo en una sola GPU: el checkpoint se probó junto a un OCR/parser y un modelo de decisión en una A100 40 GB con pico total de 29.230 MiB, lo que permite consolidar varios componentes de un pipeline RAG en un único acelerador.
- Búsqueda empresarial y motores de recuperación: integración como etapa de scoring en sistemas de búsqueda documental donde el coste de memoria GPU es limitante.
- Evaluación y prototipado de pipelines de retrieval: la reducción de memoria (11.599 MiB de pico frente a 18.607 MiB) facilita experimentar con lotes grandes en hardware limitado.
- Atención al cliente con base documental: reordenar fragmentos recuperados antes de la generación de respuestas, aprovechando el procesamiento por lotes para múltiples consultas concurrentes.

## Benchmarks y rendimiento

Mediciones del autor sobre NVIDIA A100 40 GB con vLLM 0.33.0, ejecución eager, límite de contexto 2048, máximo 32 secuencias activas, utilización de memoria 0,75, 5 rondas tras warmup. Throughput en pares/s; P95 es latencia de batch, no por petición.

| Carga | Throughput BF16 | Throughput INT8 | P95 batch BF16 (ms) | P95 batch INT8 (ms) |
|---|---:|---:|---:|---:|
| short_b1 | 45,46 | 33,65 | 22,30 | 29,91 |
| short_b8 | 116,38 | 129,23 | 74,97 | 62,34 |
| short_b32 | 157,96 | 211,33 | 216,12 | 161,44 |
| short_b128 | 176,91 | 261,78 | 725,53 | 495,29 |
| long_b1 | 20,69 | 29,82 | 49,51 | 34,78 |
| long_b8 | 25,60 | 38,46 | 320,92 | 220,31 |
| long_b32 | 27,10 | 41,08 | 1.190,68 | 789,01 |
| long_b128 | 28,08 | 43,46 | 4.567,41 | 2.950,07 |
| multimodal_b1 | 24,72 | 29,22 | 57,10 | 53,13 |
| multimodal_b16 | 36,36 | 52,95 | 442,50 | 315,06 |

| Métrica | BF16 | INT8 |
|---|---:|---:|
| Ficheros de pesos (GB decimales) | 16,762 | 9,350 |
| Pico de memoria GPU muestreado (MiB) | 18.607 | 11.599 |
| Correlación de Pearson de scores vs BF16 | — | 0,998857 |
| Aciertos top-1 en evaluación sintética | 31/31 | 31/31 |

No se han publicado resultados en MTEB/MMTEB ni benchmarks estándar de ranking en la información disponible; los datos de calidad proceden de una evaluación sintética local limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: pico muestreado de 11.599 MiB (unos 11,3 GiB) en A100 40 GB con la configuración de prueba; el BF16 equivalente requiere 18.607 MiB.
- GPU validadas: NVIDIA A100-SXM4-40GB. El autor no reclama compatibilidad con otras GPU ni runtimes.
- Cabe en GPU de consumo: no confirmado; el autor no valida otras GPU, aunque el tamaño de pesos (9,35 GB) sugiere que podría caber en GPUs con 16 GB o más, sin garantía.
- Despliegue: vLLM 0.33.0 (validado); no forzar carga AWQ, es INT8. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: ver tabla de benchmarks; en short_b1 el INT8 fue un 26,0% más lento que BF16, mientras que en lotes grandes fue hasta un 51,6% más rápido en long_b32.
- Servicio multi-modelo: probado junto a un OCR/parser y un modelo de decisión en una A100 40 GB con pico total de 29.230 MiB (unos 28,54 GiB), resultado de laboratorio en GPU compartida, no un SLA de producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MyBrainz/Nemotron-3.5-Rerank-8B-INT8-W8A8 | 8.381.159.424 | no disponible | INT8 W8A8 | openmdw-1.1 | Hugging Face |
| nvidia/Nemotron-3.5-Rerank-8B-BF16 | 8.381.159.424 (mismo base) | no disponible | BF16 | openmdw-1.1 | Hugging Face |
| MyBrainz/Nemotron-3.5-Embed-1B-INT8-W8A8 | no disponible (1B aprox.) | no disponible | INT8 W8A8 | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros rerankers de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es una release oficial de NVIDIA; es una cuantización comunitaria independiente.
- Validación limitada a vLLM 0.33.0 sobre A100-SXM4-40GB; otras GPU y runtimes no están reclamados como compatibles.
- Los resultados de calidad (31/31 top-1, Pearson 0,998857) provienen de una evaluación sintética local limitada, no de MTEB/MMTEB ni de precisión en producción.
- Los scores de relevancia no son probabilidades calibradas.
- En short_b1 el INT8 fue un 26,0% más lento que BF16; conviene medir la carga real antes de adoptarlo.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación en la puntuación de relevancia no cuantificado en la información disponible.
- Licencia openmdw-1.1: revisar los términos para uso comercial antes de desplegar en producción.
- No forzar la carga como AWQ; el formato es INT8 compressed-tensors.
- El resultado de servicio multi-modelo es de laboratorio en GPU compartida, no un requisito aislado de memoria ni un SLA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MyBrainz/Nemotron-3.5-Rerank-8B-INT8-W8A8
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Revisión upstream verificada: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16/tree/e2684c329fd107cdab06804bca918286de4722e8
- Modelo companion de embeddings: https://huggingface.co/MyBrainz/Nemotron-3.5-Embed-1B-INT8-W8A8
