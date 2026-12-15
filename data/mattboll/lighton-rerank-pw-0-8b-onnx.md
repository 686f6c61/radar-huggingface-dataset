# mattboll/lighton-rerank-pw-0.8b-onnx

## Resumen

`mattboll/lighton-rerank-pw-0.8b-onnx` es una exportación a ONNX del modelo `lightonai/LightOn-rerank-PW-0.8B`, un cross-encoder reranker de 0,8B parámetros destinado a reordenar pasajes recuperados en pipelines de búsqueda (RAG, búsqueda documental, búsqueda legal). Lo publica el autor `mattboll` como artefacto auxiliar de su proyecto Crible, no como modelo oficial de LightOn: el modelo base fue ajustado por LightOn a partir de `Qwen/Qwen3.5-0.8B`.

El artefacto está pensado exclusivamente para ejecución en CUDA mediante `onnxruntime-genai` 0.19.0: el grafo en fp16 usa operadores contribuidos del dominio `com.microsoft` (incluido `GatedDeltaNet`), por lo que no funciona en CPU ni en builds estándar de ONNX Runtime sin reexportar. El modelo no devuelve una puntuación por sí mismo: el grafo entrega los estados ocultos finales y el llamante calcula `score = h · score_vector`, donde `score_vector` es la diferencia `W[Yes] - W[No]` de las filas del vocabulario correspondientes a los tokens `Yes` y `No`.

Su relevancia es práctica: demuestra una integración de reranking de bajo coste (26-31 ms por candidato largo en una GPU GB10) con contrato de puntuación explícito, digests BLAKE3 verificados en carga y una fidelidad medida frente a la referencia en `transformers` (correlación de Spearman 0,99997 sobre 73 pares en francés).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer causal (derivado de Qwen3.5-0.8B); grafo ONNX con operadores contribuidos `GatedDeltaNet` |
| Parametros totales | 0,8B (según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto general; el contrato de puntuación trunca la consulta a 128 tokens y el pasaje a 512 tokens |
| Tipos de cuantizacion | fp16 (grafo exportado); `score_vector` en fp32; sin cuantizaciones adicionales publicadas |
| Idiomas soportados | Francés (fr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafo `model.onnx` + pesos externos `model.onnx.data`) |
| Libreria | onnx |
| Pipeline | text-ranking |
| Tamano del repo | 1,6 GB |
| Revision upstream | `e2459c2554b95969a68cba3aa6f0bd696723934f` |
| Runtime probado | ONNX Runtime 1.31.0 + CUDA Plugin EP 0.3.0, CUDA 13.0 |

## Arquitectura y entrenamiento

El modelo base `lightonai/LightOn-rerank-PW-0.8B` es un cross-encoder fine-tuneado desde `Qwen/Qwen3.5-0.8B`, un transformer causal de 0,8B parámetros. El reranker evalúa consulta y pasaje conjuntamente mediante una plantilla de chat con mensaje de sistema "Judge whether the document is relevant to the query. Answer Yes or No.", sin modo de razonamiento (las etiquetas think no se emplean). La decisión se reduce a la probabilidad relativa de los tokens `Yes` y `No`.

La exportación ONNX se generó con `tools/export_reranker.py` del repositorio Crible y el model builder de `onnxruntime-genai` 0.19.0, en fp16, para el execution provider CUDA, excluyendo la cabeza de lenguaje (`exclude_lm_head=true`, `exclude_mtp=true`). Se añadió `score_vector.f32` (1.024 valores fp32, 4.096 bytes) con `W[Yes] - W[No]`, y un `model.json` que fija las cadenas de la plantilla, el token de padding y los digests BLAKE3 de todos los ficheros. El grafo devuelve los estados ocultos tras la normalización final; el llamante lee el estado oculto de la última posición real, aplica padding a la derecha y pasa las entradas de past key/value vacías (un único prefill por lote, sin caché).

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO en el modelo base. La fidelidad de la exportación se validó comparando las puntuaciones del grafo en GPU (padding a la derecha) con `transformers` en fp32 sobre CPU (padding a la izquierda) en 73 pares consulta-pasaje de derecho francés y 8 consultas: correlación de Spearman 0,99997, mismo primer pasaje en 8 de 8 consultas y diferencia absoluta máxima de puntuación de 0,028.

## Capacidades

- Reranking de pasajes para consultas en francés e inglés mediante puntuación cross-encoder (log-odds de `Yes` frente a `No`).
- Puntuación por pares consulta-pasaje con truncado fijo: 128 tokens para la consulta y 512 para el pasaje.
- Integración con pipelines de recuperación en dos fases (búsqueda densa o híbrida seguida de reranking).
- Ejecución en lote mediante un único prefill por batch, sin caché KV.
- Verificación de integridad en carga mediante digests BLAKE3 declarados en `model.json`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento: el grafo excluye la cabeza de lenguaje y solo expone estados ocultos.

## Casos de uso

- Reranking en RAG legal en francés: el modelo reordena los candidatos recuperados por búsqueda densa o híbrida antes de pasarlos al generador. En las mediciones de Crible sobre 145 preguntas legales francesas, con 50 candidatos, recall@10 sube de 0,834 a 0,903 tras búsqueda densa y de 0,903 a 0,938 tras búsqueda híbrida.
- Búsqueda documental empresarial en francés e inglés: como segunda etapa de un pipeline BM25 + embeddings, reordena los 20-50 mejores candidatos para mejorar la precisión en el top-10 con un coste de 26-31 ms por candidato largo en GPU GB10.
- Asistentes de atención al cliente con base de conocimiento: reduce falsos positivos en la selección de fragmentos antes de que el LLM redacte la respuesta, al puntuar conjuntamente consulta y pasaje en lugar de comparar embeddings por separado.
- Deduplicación y priorización de resultados en buscadores internos: la puntuación log-odds permite fijar umbrales calibrados para descartar pasajes irrelevantes antes de mostrarlos.
- Evaluación offline de sistemas de recuperación: el contrato de puntuación determinista (prefill único, padding a la derecha, `score_vector` fijo) facilita reproducir métricas de ranking entre versiones del índice.
- Despliegue dentro de la imagen CUDA de Crible: se descarga con `hf download mattboll/lighton-rerank-pw-0.8b-onnx --local-dir models/lighton-rerank-pw-0.8b` y se configura en `crible.toml` con `[reranker] model = "lighton-rerank-pw-0.8b"`.
- Benchmarking de exportaciones ONNX: sirve como referencia para validar fidelidad de grafos fp16 frente a `transformers` en fp32 (Spearman ≥ 0,99 como criterio del propio exportador).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BEIR, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son los del proyecto Crible:

| Metrica | Valor | Contexto |
|---|---|---|
| Correlación de Spearman vs. `transformers` fp32 | 0,99997 | 73 pares consulta-pasaje en francés legal, 8 consultas |
| Diferencia absoluta máxima de puntuación | 0,028 | Grafo fp16 frente a referencia fp32 |
| Coincidencia del primer pasaje | 8 de 8 consultas | Mismo primer resultado que la referencia |
| Recall@10 tras búsqueda densa | 0,834 → 0,903 | 145 preguntas legales francesas, 50 candidatos |
| Recall@10 tras búsqueda híbrida | 0,903 → 0,938 | 145 preguntas legales francesas, 50 candidatos |
| Latencia de reranking | 26-31 ms por candidato largo | GPU NVIDIA GB10 (DGX Spark) |

## Requisitos de hardware

- VRAM estimada: los pesos externos ocupan 1.572.117.248 bytes (aproximadamente 1,46 GiB) en fp16; con activaciones y buffers de ONNX Runtime se recomienda al menos 2-3 GB de VRAM libre, aunque no se publica una cifra oficial.
- GPU recomendadas: NVIDIA GB10 (DGX Spark, compute capability 12.1) es la plataforma probada; cualquier GPU NVIDIA compatible con CUDA 13.0 y el CUDA Plugin EP 0.3.0 debería funcionar, pero no hay validaciones publicadas en A100, H100 ni RTX 4090.
- GPU de consumo: el tamaño de pesos permitiría en principio ejecutarlo en GPUs de consumo con ≥4 GB de VRAM (por ejemplo RTX 3060 o superiores), pero no está verificado y depende de la compatibilidad de los operadores contribuidos `GatedDeltaNet` con la arquitectura concreta.
- CPU: no soportado. El grafo usa operadores contribuidos del dominio `com.microsoft` generados para CUDA; ejecutarlo en CPU requeriría una nueva exportación.
- Opciones de despliegue: `onnxruntime-genai` 0.19.0 con ONNX Runtime 1.31.0 y CUDA Plugin EP 0.3.0 (`cuda_ep_cuda13_0.3.0_linux_aarch64`), o el proyecto Crible (versión 1.2.0 o posterior) en su imagen CUDA. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26-31 ms por candidato largo en GB10; no se publica throughput agregado ni latencia en otras GPUs.
- Entorno de exportación documentado: `nvidia/cuda:13.0.2-runtime-ubuntu24.04` (aarch64, Python 3.12), torch 2.15.0+cpu, transformers 5.27.1, onnx 1.23.2, onnx-ir 1.2.0, onnxscript 0.7.2, onnxruntime 1.31.0, numpy 2.5.5, safetensors 0.8.0, tokenizers 0.23.3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `mattboll/lighton-rerank-pw-0.8b-onnx` | 0,8B | Consulta 128 + pasaje 512 tokens | ONNX fp16 (CUDA) | Apache-2.0 | Exportación no oficial para Crible; solo CUDA |
| `lightonai/LightOn-rerank-PW-0.8B` | 0,8B | No disponible | safetensors (transformers) | Apache-2.0 | Modelo base oficial; ejecutable en CPU/GPU con `transformers` |
| `Qwen/Qwen3.5-0.8B` | 0,8B | No disponible | safetensors | No disponible en la información | Modelo generativo del que deriva el reranker; no es un cross-encoder |

No se dispone de datos de benchmarks comparativos frente a otros rerankers (por ejemplo de la familia BGE o Cohere Rerank) en la información proporcionada, por lo que no se incluyen cifras de rendimiento comparado.

## Limitaciones y advertencias

- No es un modelo oficial de LightOn: es una exportación mantenida por `mattboll` para el proyecto Crible; la redistribución debe conservar la licencia Apache-2.0 y esta model card.
- Solo funciona en CUDA con ONNX Runtime 1.31.0 y CUDA Plugin EP 0.3.0; otras versiones de ONNX Runtime pueden requerir una nueva exportación.
- El grafo no devuelve una puntuación: el llamante debe implementar el contrato (plantilla de `model.json`, truncado 128/512, padding a la derecha, lectura del estado oculto en la última posición real, producto con `score_vector`). Un padding incorrecto o leer otra posición produce puntuaciones erróneas.
- Solo admite francés e inglés; el rendimiento en otros idiomas no está evaluado.
- El truncado a 512 tokens del pasaje implica pérdida de información en documentos largos; los pasajes que superen ese límite se puntúan solo por su prefijo.
- Es un reranker, no un generador: no puede responder preguntas ni resumir; su única salida útil es la puntuación de relevancia.
- No hay datos publicados sobre sesgos, tasas de alucinación (no aplica como generador) ni evaluación fuera del dominio legal francés; la única validación de fidelidad se hizo sobre derecho francés.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción ni mantenimiento continuado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la exportación deben citarse y conservar los avisos correspondientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mattboll/lighton-rerank-pw-0.8b-onnx
- Modelo base oficial: https://huggingface.co/lightonai/LightOn-rerank-PW-0.8B
- Modelo del que deriva el base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Proyecto Crible: https://github.com/mattboll514/crible
- Script de exportación: https://github.com/mattboll514/crible/blob/main/tools/export_reranker.py
- Mediciones del reranker en Crible: `docs/mesures/MES-19-image-cuda-et-reranker.md` (dentro del repositorio de Crible)
