# luxfi/zen-reranker-4B-GGUF

## Resumen

Zen Reranker 4B GGUF (edición Lux Network) es un modelo de reranking basado en cross-encoder, publicado en formato GGUF y derivado mediante ajuste fino del modelo canónico `zenlm/zen-reranker-4B-GGUF`. Lo desarrolla Zen LM, proyecto conjunto de Hanzo AI, Inc. y Zoo Labs Foundation, y esta réplica concreta la distribuye luxfi para nodos L0/L1 de Lux Network con atestación post-cuántica e inferencia verificable on-chain.

El modelo resuelve el problema de la puntuación de relevancia de alta precisión en pipelines de recuperación y RAG: recibe un par consulta-documento y produce una puntuación de relevancia, una etapa típicamente más costosa que la recuperación inicial pero crítico para la calidad final. Con 4.410.057.216 parámetros (aproximadamente 4B), arquitectura basada en Qwen3 y pesos cuantizados en GGUF (repositorio de 2,7 GB), está pensado para ejecutarse en entornos de inferencia locales o en nodos descentralizados.

Su relevancia ahora radica en que combina una licencia permisiva Apache-2.0 con un formato de despliegue ligero (GGUF) y una orientación explícita a verificación criptográfica y distribución soberana de cómputo, lo que encaja con despliegues de RAG autoalojados y con infraestructuras de inferencia descentralizada. El soporte lingüístico declarado se limita a inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en Qwen3 (tag `qwen3`) |
| Parámetros totales | 4.410.057.216 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de reranking construido sobre una arquitectura de tipo Qwen3, según las etiquetas del repositorio, y publicado en formato GGUF para su ejecución con motores compatibles. La tarea declarada es `text-classification`, coherente con un cross-encoder que puntúa pares consulta-documento en lugar de generar texto. El pipeline incluye la etiqueta `conversational`, lo que sugiere que la plantilla de entrada sigue el formato de conversación del modelo base.

Se trata de un ajuste fino (`base_model_relation: finetune`) del checkpoint `zenlm/zen-reranker-4B-GGUF`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas como decodificación especulativa o atención lineal, ya que la model card disponible no los detalla.

## Capacidades

- Reranking de pares consulta-documento para puntuación de relevancia en pipelines de recuperación.
- Integración en pipelines RAG como etapa de reordenación tras la recuperación inicial.
- Clasificación de texto orientada a relevancia (`text-classification`).
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su exposición como servicio.
- Ejecución local mediante formatos GGUF en motores de inferencia compatibles.
- No se declara soporte de tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Reranking en pipelines RAG: el modelo puntúa los pares consulta-documento devueltos por un retriever (BM25, embeddings) y reordena los resultados para que los fragmentos más relevantes lleguen al generador, mejorando la precisión de las respuestas.
- Búsqueda empresarial: se usaría como etapa final de ordenación en buscadores internos sobre documentación, wiki o tickets, donde la puntuación de un cross-encoder supera a la de un bi-encoder en precisión.
- Atención al cliente con base de conocimiento: al integrarse en un sistema de respuestas automáticas, filtra y prioriza los artículos de la base de conocimiento más pertinentes antes de componer la respuesta.
- Sistemas de recomendación de documentación técnica: para consultas de desarrolladores, puntúa fragmentos de documentación, issues y notas de versión y presenta los más relevantes.
- Evaluación de calidad de recuperación: como herramienta offline para puntuar y auditar conjuntos de resultados de un retriever durante el desarrollo, comparando configuraciones de recuperación.
- Verificación de evidencia en flujos con atestación: en nodos de Lux Network, la puntuación de relevancia se integra en flujos de inferencia verificable on-chain, donde la trazabilidad del resultado es requisito.
- Filtrado de contexto para modelos generativos: reduce el número de fragmentos enviados al generador, controlando el coste de tokens y la latencia aguas abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 2,7 GB, por lo que la huella de pesos en cuantización publicada es de aproximadamente 2,7 GB; la VRAM total dependerá del nivel de cuantización y de la longitud de las entradas, datos no disponibles.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de pesos, el modelo cabe en GPU de consumo con 8 GB o más de VRAM en la cuantización distribuida.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM, aunque no se especifican los niveles de cuantización ni los requisitos exactos.
- Opciones de despliegue: motores compatibles con GGUF (el autor documenta `hanzo-engine serve -m luxfi/zen-reranker-4B-GGUF --port 36900`); no se confirma compatibilidad explícita con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| luxfi/zen-reranker-4B-GGUF | 4.410.057.216 | no disponible | Apache-2.0 | GGUF | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| zenlm/zen-reranker-4B-GGUF (modelo base) | no disponible en esta ficha | no disponible | no disponible en esta ficha | GGUF | Hugging Face |
| Alternativas de reranking cross-encoder | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está respaldado.
- Sesgos: no se documentan análisis de sesgo; al ser un derivado de un ajuste fino sobre Qwen3, puede heredar sesgos del modelo base.
- Alucinación: al ser un cross-encoder de puntuación, el riesgo no es de generación de texto, sino de puntuaciones mal calibradas en dominios fuera del entrenamiento.
- Longitud de contexto: no disponible, lo que impide garantizar el comportamiento con documentos largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse `LICENSE` y `NOTICE` del repositorio.
- Es una edición derivada (Lux Network Edition) de un modelo canónico; conviene verificar la procedencia y la integridad de los pesos si se usa en entornos de verificación on-chain.
- El repositorio no presenta descargas ni likes en la fecha de consulta, y no hay benchmarks públicos que respalden su calidad frente a alternativas.
- La compatibilidad con motores de inferencia distintos del recomendado por el autor no está confirmada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luxfi/zen-reranker-4B-GGUF
- Modelo base: https://huggingface.co/zenlm/zen-reranker-4B-GGUF
- Colección Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Lux Network: https://lux.network
- Script de instalación del motor: https://hanzo.sh
