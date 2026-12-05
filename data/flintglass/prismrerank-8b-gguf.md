# flintglass/PrismRerank-8B-GGUF

## Resumen

PrismRerank-8B (GGUF) es la versión cuantizada en formato GGUF del reranker empresarial PrismRerank-8B, desarrollado por flintglass y derivado de Qwen3-Reranker-8B. Se trata de un modelo de reordenamiento (reranking) para sistemas de recuperación de información y RAG, que evalúa pares consulta-documento emitiendo un veredicto binario "yes"/"no" mediante generación de texto. El autor destaca que el modelo se entrenó sin datos de MS MARCO (100% Zero MS MARCO), lo que, junto con la licencia Apache-2.0, lo posiciona como una opción "comercialmente segura" frente a rerankers entrenados sobre datasets con restricciones de uso.

Según la model card, el modelo logra un barrido 8-for-8 frente a Qwen3-Reranker-8B Base, con un 72,15% de NDCG@10 media zero-shot en 7 benchmarks, un 61,43% en BEIR-5 (+1,14 puntos) y un 100% de precisión Top-1 (800/800) en el conjunto fuera de distribución PrismRetrieve-Hard. Publicado en diciembre de 2026, es relevante ahora porque ofrece reranking multilingüe con contexto de 32K tokens, ejecutable localmente con llama.cpp u Ollama, sin costes de licencia ni dependencias de APIs externas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (reranker generativo basado en Qwen3-Reranker-8B) |
| Parametros totales | 8.188.548.096 (~8,19 B) |
| Parametros activos | no disponible (no se indica arquitectura MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | Q4_K_M (~5,0 GB), Q5_K_M (~5,8 GB), Q6_K (~6,7 GB), Q8_0 (~8,7 GB) |
| Idiomas soportados | Multilingüe (inglés destacado en la model card; lista completa no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo base en BF16 safetensors) |

## Arquitectura y entrenamiento

El modelo es un reranker generativo construido sobre Qwen3-Reranker-8B, que a su vez parte de la familia Qwen3 de transformers decoder. En lugar de usar un mecanismo de puntuación dedicado, el modelo recibe una instrucción, la consulta y el documento en un formato de chat (plantilla con etiquetas im_start/im_end) y genera un veredicto binario "yes" o "no" tras un bloque de razonamiento delimitado por etiquetas think (visible en el prompt de ejemplo, donde el bloque think se deja vacío con temperatura 0.0 y un máximo de 4 tokens generados).

El entrenamiento utilizó el dataset flintglass/PrismRetrieve-Hard-Corpus, y la model card подчёркива de forma explícita que no se emplearon datos de MS MARCO ("100% Zero MS MARCO"), un argumento de comercialidad dado que MS MARCO tiene restricciones de redistribución derivadas de los datos web originales. No se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del corpus ni el uso de técnicas como RLHF o DPO.

## Capacidades

- Reranking de documentos frente a consultas en pipelines de recuperación (RAG), mediante clasificación binaria "yes"/"no" por par consulta-documento.
- Reordenamiento multilingüe, con soporte destacado para inglés; el tag "multilingual" indica capacidad cross-lingual.
- Manejo de consultas e instrucciones personalizables: el campo `<Instruct>` permite ajustar la tarea de recuperación a cada caso.
- Contexto de 32K tokens, apto para rerankear documentos largos o lotes con instrucciones extensas.
- Compatibilidad verificada con llama.cpp y Ollama; cada cuantización se prueba con llama-cli antes de publicarse.
- Razonamiento estructurado opcional mediante etiquetas think (en el uso recomendado se deja vacío para máxima velocidad).
- Pipeline etiquetado como text-generation y conversational en Hugging Face, aunque su función principal es reranking.

## Casos de uso

- Reranking en pipelines RAG empresariales: tras la recuperación inicial con un retriever denso o BM25, el modelo reordena los candidatos pasando cada documento como par consulta-documento, con veredicto binario a temperatura 0.0 para resultados deterministas.
- Búsqueda empresarial sobre documentación interna: el contexto de 32K tokens permite procesar informes largos (por ejemplo, memorias financieras) sin trocear excesivamente el texto.
- Asistentes de atención al cliente con RAG local: al ejecutarse con Q4_K_M en portátiles o GPUs edge, puede reranquear documentos de la base de conocimiento sin enviar datos a servicios externos.
- Búsqueda multilingüe en organizaciones con documentación en varios idiomas: el entrenamiento multilingüe y la ausencia de datos de MS MARCO permiten desplegar sin preocupaciones de licencia sobre los datasets.
- Sistemas de recuperación sensibles a cumplimiento normativo: la licencia Apache-2.0 y el entrenamiento "zero MS MARCO" facilitan el uso comercial y la redistribución en productos cerrados.
- Evaluación de calidad de recuperación: el dataset PrismRetrieve-Hard-Corpus y la precisión Top-1 del 100% en ese conjunto OOD lo hacen útil como juez de relevancia en benchmarks internos.
- Integración en apps locales con Ollama: los ficheros GGUF listos para Ollama permiten incorporar reranking en aplicaciones de escritorio con una sola descarga.

## Benchmarks y rendimiento

| Benchmark | PrismRerank-8B | Qwen3-Reranker-8B Base |
|---|---|---|
| NDCG@10 media zero-shot (7 benchmarks) | 72,15% | no disponible (el modelo logra un "8-for-8 clean sweep", es decir, pierde en todas las comparaciones) |
| BEIR-5 zero-shot | 61,43% (+1,14 pts sobre la base) | no disponible |
| PrismRetrieve-Hard Top-1 (OOD) | 100,00% (800/800) | no disponible |

Los datos provienen de la model card del autor y no han sido verificados de forma independiente. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible, lo cual es esperable al tratarse de un reranker especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,0 GB con Q4_K_M, ~5,8 GB con Q5_K_M, ~6,7 GB con Q6_K y ~8,7 GB con Q8_0, más overhead de contexto (KV cache) según la longitud de los documentos reranqueados.
- GPU recomendadas: cualquier GPU de consumo con 6-8 GB de VRAM para Q4_K_M/Q5_K_M (por ejemplo RTX 3060, RTX 4060); RTX 4090 (24 GB) permite usar Q8_0 con contextos largos con holgura. No se requieren A100 ni H100.
- Cabe en GPUs de consumo: sí, todas las cuantizaciones publicadas caben en tarjetas de gama media; Q4_K_M está recomendado explícitamente para portátiles y GPUs edge. También es viable ejecución en CPU con llama.cpp, con menor throughput.
- Opciones de despliegue: llama.cpp (verificado por el autor con llama-cli en cada release) y Ollama; el formato GGUF es compatible además con cualquier runtime basado en llama.cpp (LM Studio, etc.). No se menciona soporte para vLLM o TGI en este repo GGUF.
- Latencia y throughput: no disponible; el uso recomendado (temperatura 0.0, máximo 4 tokens generados, bloque think vacío) minimiza la latencia por par consulta-documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Diferenciador |
|---|---|---|---|---|---|
| PrismRerank-8B (GGUF) | ~8,19 B | 32K | Apache-2.0 | GGUF (BF16 base) | Entrenamiento 100% sin MS MARCO; 72,15% NDCG@10 zero-shot según el autor |
| Qwen3-Reranker-8B | ~8 B | 32K | Apache-2.0 | safetensors | Modelo base del que deriva; según el autor, superado en todos los benchmarks comparados |
| Qwen3-Reranker-4B | ~4 B | 32K | Apache-2.0 | safetensors | Menor tamaño y coste por consulta, rendimiento inferior esperable |

No se dispone de comparativas numéricas directas frente a Qwen3-Reranker-4B ni frente a rerankers no basados en Qwen3 (por ejemplo, bge-reranker) en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks (72,15% NDCG@10, 100% Top-1 en PrismRetrieve-Hard) provienen exclusivamente de la model card del autor y carecen de verificación independiente; el 100% en un conjunto OOD puede indicar que el conjunto de evaluación guarda relación con los datos de entrenamiento.
- El modelo emite veredictos binarios "yes"/"no": no produce explicaciones ni puntuaciones continuas ricas, lo que limita su uso como fuente de justificaciones para el usuario final.
- Como modelo generativo usado como clasificador, existe riesgo de que genere tokens fuera del veredicto esperado; se recomienda temperatura 0.0 y límite de tokens bajo (como en el quickstart oficial).
- La lista completa de idiomas soportados no está documentada; el tag "multilingual" no precisa cobertura por idioma ni calidad fuera del inglés.
- Sesgos conocidos: no disponible; no se documenta auditoría de sesgos.
- Licencia Apache-2.0: sin restricciones de uso comercial, pero el modelo hereda la base Qwen3-Reranker-8B, cuyos términos conviene revisar en despliegues con requisitos de cumplimiento estrictos.
- Riesgo de alucinación: bajo en la tarea de reranking por diseño (salida binaria), pero el razonamiento en etiquetas think no está activado en el uso recomendado, por lo que no debe tratarse como un juez explicativo.
- Repositorio muy nuevo (2 descargas al momento de la ficha): la madurez de las cuantizaciones y los reportes de la comunidad son aún limitados.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismRerank-8B-GGUF
- Modelo base BF16: https://huggingface.co/flintglass/PrismRerank-8B
- Colección de cuantizaciones GGUF de Flintglass: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
- Dataset de entrenamiento/evaluación: https://huggingface.co/datasets/flintglass/PrismRetrieve-Hard-Corpus
- Modelo base original: https://huggingface.co/Qwen/Qwen3-Reranker-8B
