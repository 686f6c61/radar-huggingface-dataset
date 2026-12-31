# enstazao/clm_from_scratch

## Resumen

`enstazao/clm_from_scratch` es una reproducción independiente de CLM-8B, un modelo de decisión contrastivo construido sobre el encoder congelado de Qwen3-8B. En lugar de ajustar el modelo de lenguaje completo, utiliza únicamente sus embeddings de 4096 dimensiones (extraídos del último token) como entrada a dos cabezas de proyección pequeñas —state head y action head— que se entrenan con aprendizaje contrastivo para puntuar pares pregunta-respuesta mediante el producto de una escala aprendida por la similitud coseno.

El interés del proyecto reside en su eficiencia: con solo 18,9 millones de parámetros entrenables y unas 3,7 horas de entrenamiento en una única RTX A6000, alcanza resultados cercanos a los del CLM original en la tarea de selección de la respuesta correcta entre una candidata y diez negativos duros (68,0 % frente al 69,2 % del original en la fase mid-trained). La reproducción sirve como validación reproducible del método y como base para quien quiera estudiar pipelines contrastivos de decisión sin entrenar un LLM desde cero.

El repositorio pesa 0,2 GB y contiene dos carpetas con las dos fases del entrenamiento por separado (pre-training y mid-training), con pesos en safetensors y scripts de carga, bajo licencia Apache 2.0 sobre los pesos derivados (el modelo base Qwen3-8B también es Apache 2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder congelado Qwen3-8B (solo embeddings de 4096 d) + dos cabezas MLP de proyección (state head y action head) con puntuación coseno escalada |
| Parametros totales | No disponible en la model card; los pesos descargables de las cabezas suman 18,9 M de parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Depende del encoder Qwen3-8B; no disponible de forma explícita en la información proporcionada |
| Tipos de cuantizacion | No disponible (las cabezas son pequeñas, probablemente fp16/bf16 en safetensors) |
| Idiomas soportados | No disponibles; hereda el soporte multilingüe del encoder Qwen3-8B subyacente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada par pregunta-respuesta se codifica una sola vez con Qwen3-8B congelado y su embedding del último token (4096 d) pasa por dos cabezas lineales que producen un vector de 512 d normalizado L2. Cada cabeza sigue la misma estructura: `Linear 4096→1536 → GELU → Linear 1536→1536 → LayerNorm → GELU → Linear 1536→512 → L2 normalize`. La salida se puntúa con `scale · cosine(state, action)`, donde `scale` es un parámetro aprendido.

El entrenamiento tiene dos fases. La pre-training usa 62 M de pares con negativos in-batch, batch size 16.384, AdamW con lr constante 0,00653, 30.000 pasos y pérdida final 1,48, terminando en 3,1 h sobre una RTX A6000. La mid-training añade 10 negativos duros por pregunta (2,7 M de pares adicionales, disponibles 26,7 M de los 30 M originales), con lr 0,001, 1.344 pasos y pérdida final 1,64, en 0,6 h. Los datos de embeddings provienen de `Contrastive-LM/CLM-v0.1-Pretrain-Nemotron` y `jackyk02/nemotron_dqa_qwen3_8b_neg_embeddings`.

## Capacidades

- Puntuación contrastiva de pares pregunta-respuesta: devuelve una matriz `[B, B]` de similitudes coseno escaladas.
- Selección de la respuesta correcta entre una candidata y diez negativos duros (top-1 accuracy).
- Recuperación/reranking sobre embeddings precomputados de Qwen3-8B: no requiere ejecutar el LLM en tiempo de inferencia si los embeddings están almacenados.
- Integración como componente de decisión dentro de pipelines de búsqueda, QA o filtrado.
- Hereda la representación semántica multilingüe del encoder Qwen3-8B (aunque el autor no declara idiomas concretos).
- No soporta tool calling, agentes, visión, audio ni generación de texto: no es un modelo generativo, es un modelo de decisión.
- No dispone de modo thinking ni etiquetas think; el base Qwen3 es únicamente un proveedor de embeddings congelado.

## Casos de uso

- **Reranking en sistemas RAG**: dado un pool de chunks recuperados por un retriever léxico o denso, precomputar embeddings con Qwen3-8B y aplicar las cabezas para reordenar según la probabilidad de respuesta correcta; la matriz `[B, B]` permite puntuar una pregunta contra N candidatas en un solo pase.
- **Selección de respuesta en bases de FAQ**: para cada pregunta entrante, puntuar las respuestas candidatas y devolver la de mayor similitud coseno escalada, sustituyendo clasificadores ligeros entrenados ad hoc.
- **Filtrado de pares de entrenamiento para fine-tuning**: usar el modelo como discriminador para eliminar pares pregunta-respuesta ruidosos de un dataset sintético antes de usarlo en SFT.
- **Detección de alucinaciones o respuestas fuera de dominio**: comparar el score obtenido por una respuesta candidata frente a negativos duros extraídos del corpus; scores bajos indican respuesta no soportada.
- **Búsqueda semántica de documentación técnica**: almacenar embeddings de Qwen3-8B de cada documento y usar la cabeza de acción para consultar en tiempo real; el coste de inferencia queda limitado a las cabezas (18,9 M).
- **Evaluación offline de retrievers**: usar el modelo como juez automático para comparar checkpoints de retriever midiendo cuántas veces la respuesta correcta queda en top-1 frente a los negativos duros.
- **Prototipado de research**: reproducir el pipeline contrastivo de CLM sin necesidad de GPU de gran VRAM; se puede entrenar en una sola A6000 y verificar resultados antes de escalar.

## Benchmarks y rendimiento

Conjunto de test held-out: 189.050 preguntas con 1 respuesta correcta y 10 negativos duros (top-1 accuracy).

| Modelo | Pre-trained | Mid-trained |
|---|---|---|
| Esta reproducción | 51,9 % | 68,0 % |
| CLM original | 52,1 % | 69,2 % |
| Reproducción independiente | 50,7 % | 68,5 % |

La reproducción cae 0,2 puntos respecto al original en pre-trained y 1,2 puntos en mid-trained. No hay otros benchmarks (MMLU, GSM8K, HumanEval) en la información proporcionada; el modelo no es generativo, por lo que esos benchmarks no son aplicables.

## Requisitos de hardware

- **Memoria para las cabezas**: 18,9 M de parámetros en fp16 ≈ 38 MB, más buffers de activación; inferencia en CPU viable.
- **Memoria para extraer embeddings**: el encoder Qwen3-8B congelado ocupa ~16 GB en bf16/fp16; si se cuantiza a 8 bits ~8-9 GB, a 4 bits ~5-6 GB. Si los embeddings ya están almacenados en disco, no se necesita el encoder.
- **GPU recomendadas para entrenamiento**: según la model card, una RTX A6000 (48 GB) fue suficiente para completar las dos fases en 3,7 h. Un A100 40 GB o H100 80 GB reducen los tiempos.
- **Consumer GPU**: la inferencia de las cabezas cabe en cualquier GPU moderna o incluso en CPU; la extracción de embeddings a baja precisión cabe en una RTX 4090 (24 GB) o RTX 3090.
- **Despliegue**: carga directa con `safetensors.torch.load_file` y la clase `CLM` del repositorio de GitHub (`https://github.com/enstazao/clm_from_scratch`); no hay soporte específico para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- **Latencia y throughput**: no disponibles en la información proporcionada, pero al tratarse de dos MLP de ~9 M de parámetros cada una con dimensión de salida 512, el coste por batch pequeño es de microsegundos-milisegundos en GPU.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros entrenables | Resultado mid-trained (top-1) | Licencia |
|---|---|---|---|---|
| enstazao/clm_from_scratch | Reproducción con encoder Qwen3-8B congelado + cabezas | 18,9 M | 68,0 % | Apache 2.0 |
| Contrastive-LM/CLM-v0.1-8B | CLM original | No disponible | 69,2 % | No disponible en la información |
| Reproducción independiente (referenciada en model card del autor) | Reimplementación | No disponible | 68,5 % | No disponible en la información |

No se dispone en la información proporcionada de otros modelos de decisión contrastiva comparables (tipo bi-encoders de reranking como BGE-reranker o Cohere Rerank) con métricas sobre este mismo test; por tanto, la comparativa se limita a las tres variantes de CLM reportadas en la model card.

## Limitaciones y advertencias

- **Dependencia del encoder**: cualquier sesgo o limitación lingüística del Qwen3-8B congelado (muy dependiente de inglés y chino en su entrenamiento) se hereda en los embeddings y, por tanto, en las decisiones del modelo. El autor no declara los idiomas soportados.
- **Riesgo de alucinación / sobreconfianza**: como modelo de decisión puede asignar puntuaciones altas a respuestas plausibles pero incorrectas si los negativos duros de entrenamiento no cubren ese tipo de error; los benchmarks miden top-1 frente a negativos duros, no calibración.
- **Dominio restringido**: el entrenamiento se ha realizado sobre `CLM-v0.1-Pretrain-Nemotron` y negativos de `nemotron_dqa`; si el test o el uso en producción están fuera de ese dominio (QA de Nemotron), el rendimiento puede degradarse.
- **Cobertura del dataset de negativos**: solo están disponibles 26,7 M de los 30 M de negativos duros originales por restricciones de publicación; un modelo entrenado con el conjunto completo debería obtener métricas ligeramente superiores.
- **Licencias de los datos fuente**: la licencia Apache 2.0 cubre los pesos, pero el autor advierte explícitamente de revisar las licencias de los datasets de origen antes de reutilizar los pesos en producción.
- **No es un modelo de generación**: no puede producir texto, solo puntuar pares; no se debe usar como LLM.
- **Test held-out**: las preguntas de test son `shard_00` chunks 27-29, definidos por el autor, no un conjunto estándar público; la comparabilidad con terceros puede no estar garantizada.
- **Regional/uso comercial**: la licencia Apache 2.0 permite uso comercial, pero el encoder Qwen3-8B subyacente (también Apache 2.0) debe considerarse al desplegar el pipeline completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enstazao/clm_from_scratch
- Repositorio de código: https://github.com/enstazao/clm_from_scratch
- CLM original en Hugging Face: https://huggingface.co/Contrastive-LM/CLM-v0.1-8B
- Repositorio CLM original: https://github.com/Contrastive-LM/CLM
- Página del proyecto: https://contrastive-lm.notion.site
- Dataset de embeddings de pretraining: https://huggingface.co/datasets/Contrastive-LM/CLM-v0.1-Pretrain-Nemotron
- Dataset de negativos duros: https://huggingface.co/datasets/jackyk02/nemotron_dqa_qwen3_8b_neg_embeddings
- Encoder base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
