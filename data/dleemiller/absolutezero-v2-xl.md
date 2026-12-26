# dleemiller/AbsoluteZero-v2-xl

## Resumen
AbsoluteZero-v2-xl es un cross-encoder especializado en tareas de clasificación y ordenación de pares de textos, desarrollado por dleemiller. Se construye como un ajuste fino del encoder jhu-clsp/ettin-encoder-1b (familia ModernBERT) y se distribuye a través de la librería sentence-transformers. Su propósito es ofrecer un modelo universal zero-shot capaz de resolver NLI, reranking, similitud semántica, clasificación zero-shot, evaluación de respuestas (LLM-judge) y moderación de contenido con el mismo conjunto de pesos.

El modelo concentra aproximadamente 1.031 millones de parámetros y ha sido entrenado con más de 1.500 millones de tokens de datos curados de NLI, STS, reranking, QA y preferencias humanas. Es relevante ahora porque consolida en un único checkpoint numerosas tareas que tradicionalmente requerían modelos especializados distintos, y lo hace con licencia Apache 2.0, lo que facilita su integración en pipelines de búsqueda, RAG y evaluación de modelos generativos.

Su enfoque es purely encoder (no generativo), orientado a puntuar y clasificar textos. Esto lo hace especialmente útil para sistemas de recuperación aumentada, ranking de candidatos y filtros de calidad, donde la latencia y el coste por inferencia importan más que la generación libre.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (cross-encoder), base jhu-clsp/ettin-encoder-1b |
| Parámetros totales | 1.031.269.123 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura ModernBERT como encoder de doble entrada (cross-encoder), lo que significa que procesa pares de textos conjuntamente para producir una puntuación o una distribución de probabilidades sobre etiquetas. Se entrenó sobre más de 1.500 millones de tokens que combinan datos de inferencia de lenguaje natural, similitud textual, reranking, respuesta a preguntas y preferencias humanas (destilación de conocimiento de jueces LLM). El entrenamiento combina técnicas de destilación y ajuste para NLI y reward modeling.

Un detalle técnico destacable es la inclusión de una temperatura de calibración de OpenNLI (T = 1,14) en los pesos publicados: al invocar `apply_softmax=True`, el modelo devuelve probabilidades calibradas, lo que simplifica su integración en sistemas de decisión que requieren umbrales consistentes. El repositorio ocupa 12,4 GB, consistente con el tamaño de los pesos en precisión completa.

## Capacidades
- Inferencia de lenguaje natural (NLI) para determinar implicación, contradicción o neutralidad entre textos.
- Reranking de pasajes o documentos (función `rank()`), útil para ordenar resultados de búsqueda.
- Similitud semántica mediante la función `similarity()`, con producción de puntuaciones tipo Pearson.
- Clasificación zero-shot de textos mediante instrucciones o etiquetas candidatas.
- Evaluación de respuestas de forma automática (LLM-judge) con la función `judge()`.
- Gradación y moderación de contenido, incluyendo evaluaciones de seguridad.
- Modelado de preferencias (reward modeling) sobre pares de respuestas.
- Modelo exclusivamente en inglés; no se documenta soporte multilingüe.

## Casos de uso
- Reranking en pipelines de RAG: el modelo puntúa y ordena pasajes recuperados por un sistema de búsqueda vectorial, gracias a su capacidad de cross-encoder para capturar interacciones finas entre consulta y documento.
- Evaluación automática de respuestas generadas: la función `judge()` permite comparar salidas de distintos LLM y producir puntuaciones de preferencia sin latencia de un juez generativo de gran tamaño.
- Filtrado de seguridad en plataformas de contenido: la moderación y las puntuaciones de seguridad permiten construir clasificadores rápidos en CPU o GPU de gama media.
- Clasificación zero-shot de tickets o correos: el modelo asigna categorías a textos sin necesidad de reentrenamiento, útil cuando aparecen nuevas etiquetas en producción.
- Búsqueda semántica con precisión: la similitud textual permite construir un ranking final sobre candidatos recuperados inicialmente, incrementando la precisión del sistema de búsqueda.
- Detección de contradicciones en bases de conocimiento: el módulo NLI permite validar afirmaciones frente a documentos de referencia y detectar inconsistencias en corpus empresariales.
- Clasificación de preguntas y respuestas en atención al cliente: el modelo clasifica intenciones y valida respuestas frente a documentación, con inferencia por debajo de los requisitos de un modelo generativo.

## Benchmarks y rendimiento
Los resultados están declarados por el autor en el model-index y marcados como no verificados.

| Benchmark | Métrica | Valor |
|---|---|---|
| OpenNLI Leaderboard | Skill Index (overall) | 58,8 |
| OpenNLI Leaderboard | Skill Index: NLI | 63,8 |
| OpenNLI Leaderboard | Skill Index: Reasoning | 54,0 |
| OpenNLI Leaderboard | Skill Index: Grounding | 55,1 |
| OpenNLI Leaderboard | Skill Index: Summarization | 57,0 |
| OpenNLI Leaderboard | Skill Index: Domain | 64,3 |
| STS Benchmark | Pearson | 0,927 |
| STS Benchmark | Spearman | 0,926 |
| RewardBench 2 | Mean accuracy | 53,9 |
| RewardBench 2 | Factuality | 39,8 |
| RewardBench 2 | Precise IF | 36,9 |
| RewardBench 2 | Math | 51,4 |
| RewardBench 2 | Safety | 73,6 |
| RewardBench 2 | Focus | 94,3 |
| RewardBench 2 | Ties | 27,3 |
| NanoBEIR | nDCG@10 (mean) | 0,717 |
| NanoBEIR | nDCG@10: ClimateFEVER | 0,344 |
| NanoBEIR | nDCG@10: DBPedia | 0,762 |
| NanoBEIR | nDCG@10: FEVER | 0,943 |
| NanoBEIR | nDCG@10: FiQA2018 | 0,612 |
| NanoBEIR | nDCG@10: HotpotQA | 0,970 |
| NanoBEIR | nDCG@10: MSMARCO | 0,661 |
| NanoBEIR | nDCG@10: NFCorpus | 0,554 |
| NanoBEIR | nDCG@10: NQ | 0,774 |
| NanoBEIR | nDCG@10: QuoraRetrieval | 0,923 |
| NanoBEIR | nDCG@10: SCIDOCS | 0,527 |
| NanoBEIR | nDCG@10: SciFact | 0,816 |

## Requisitos de hardware
- VRAM estimada: alrededor de 4 a 6 GB en FP16/BF16 para los 1.031 millones de parámetros y un tamaño de lote moderado; con cuantización de 8 bits descendería a unos 2 a 3 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: A100 40 GB, H100 80 GB u L40S para alto throughput; RTX 4090 24 GB o RTX 3090 24 GB para desarrollo y cargas medianas.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o superiores sin cuantización y en tarjetas de 8-12 GB con cuantización o lotes pequeños.
- Opciones de despliegue: sentence-transformers nativa, Text Embeddings Inference (compatible con endpoints), vLLM y llama.cpp si se dispone de conversión a GGUF; no se documenta soporte oficial de Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AbsoluteZero-v2-xl | 1,03 B | No disponible | OpenNLI 58,8; STS-B 0,927; NanoBEIR 0,717 | Apache 2.0 | Hugging Face |
| jhu-clsp/ettin-encoder-1b | ~1 B | No disponible | Encoder base para NLI y similitud | Apache 2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 | ~568 M | No disponible | Reranking multilingüe con soporte de instructivos | MIT (según ficha del autor) | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | ~22 M | No disponible | Reranking de MS MARCO, menor tamaño | Apache 2.0 | Hugging Face |

La comparativa cuantitativa con estos modelos no está documentada en la información proporcionada; solo se dispone de los números del autor para AbsoluteZero-v2-xl.

## Limitaciones y advertencias
- Todos los benchmarks están marcados como no verificados ("verified: false") y son autodeclarados por el autor.
- El modelo solo trabaja en inglés; no se garantiza calidad en castellano ni en otros idiomas.
- La longitud máxima de contexto no está documentada, por lo que los textos largos pueden truncarse silenciosamente.
- El módulo de reward modeling obtiene un valor bajo en "Ties" (27,3), lo que sugiere dificultad para reconocer respuestas equivalentes.
- El rendimiento en "Factuality" y "Precise IF" de RewardBench 2 es bajo (39,8 y 36,9 respectivamente), por lo que no es fiable como juez en escenarios que exijan precisión factual o instrucciones complejas.
- No se publican cuantizaciones oficiales ni versiones GGUF para uso en CPU; integrarlo en entornos sin GPU requiere conversiones propias.
- La licencia Apache 2.0 permite uso comercial, pero al ser un derivado de jhu-clsp/ettin-encoder-1b conviene revisar las condiciones del modelo base antes de producción.
- El calendario de actualizaciones es reciente (publicado el 19 de diciembre de 2026), por lo que puede presentar inestabilidades no documentadas.

## Enlaces
- Hugging Face: https://huggingface.co/dleemiller/AbsoluteZero-v2-xl
- OpenNLI Leaderboard: https://huggingface.co/spaces/dleemiller/open-nli-leaderboard
- Modelo base jhu-clsp/ettin-encoder-1b: https://huggingface.co/jhu-clsp/ettin-encoder-1b
- RewardBench 2 dataset: https://huggingface.co/datasets/allenai/reward-bench-2
- STS Benchmark dataset: https://huggingface.co/datasets/sentence-transformers/stsb
- NanoBEIR dataset: https://huggingface.co/datasets/sentence-transformers/NanoBEIR-en
