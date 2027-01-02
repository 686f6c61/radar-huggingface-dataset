# luxfi/zen-reranker-0.6B-GGUF

## Resumen

Zen Reranker 0.6B GGUF es un modelo de reordenamiento (reranker) basado en arquitectura cross-encoder, publicado por Zen LM (co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation) en formato GGUF. Su propósito es puntuar pares consulta-documento para mejorar la precisión de pipelines de recuperación de información y RAG, descartando pasajes irrelevantes que un retriever inicial (bi-encoder o búsqueda léxica) haya podido devolver.

La versión `luxfi/zen-reranker-0.6B-GGUF` es la "Lux Network Edition", derivada mediante fine-tuning del maestro canónico `zenlm/zen-reranker-0.6B-GGUF` para nodos L0/L1 de Lux Network, con atestación post-cuántica e inferencia verificable on-chain. Los metadatos del Hub indican 751.085.568 parámetros totales y un repositorio de 0,8 GB, lo que es coherente con un modelo alrededor de 0,6B-0,75B.

Es relevante porque ofrece una alternativa abierta (Apache-2.0), ligera y cuantizable en GGUF para la etapa de reranking, ejecutable en hardware modesto, y con soporte declarado de inglés y chino. La información disponible no detalla arquitectura interna, longitud de contexto, esquemas de cuantización concretos ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder (reranker); arquitectura interna no disponible |
| Parametros totales | 751.085.568 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato GGUF; variantes concretas no especificadas) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`; repo de 0,8 GB) |

## Arquitectura y entrenamiento

El modelo se presenta como un cross-encoder para puntuación de relevancia en recuperación, con pipeline `text-classification`. La model card no detalla la arquitectura interna (por ejemplo, si deriva de un transformer Qwen3 como sugiere la etiqueta `qwen3` en los tags del Hub), ni el número de tokens de entrenamiento, la composición del dataset o el uso de RLHF/DPO. Tampoco se especifica la estrategia de cuantización aplicada ni los niveles de cuantización incluidos.

La versión en este repositorio es un fine-tune de `zenlm/zen-reranker-0.6B-GGUF` orientado a Lux Network, con fines de distribución de cómputo y atestación post-cuántica. No se documenta si el fine-tuning modifica la calidad de ranking respecto al maestro canónico.

## Capacidades

- Reordenamiento de resultados de búsqueda: puntuación de pares consulta-pasaje para priorizar documentos relevantes.
- Clasificación de texto (pipeline `text-classification`) orientada a relevancia.
- Integración en pipelines RAG como etapa de reranking posterior al retriever.
- Soporte multilingüe limitado a inglés y chino (`en`, `zh`).
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con despliegue vía `hanzo-engine serve`.
- Capacidad conversacional marcada en los tags del Hub, aunque la tarea principal es de clasificación/ranking.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento explícito.

## Casos de uso

- Reranking en un pipeline RAG: tras recuperar los k pasajes más relevantes de un índice vectorial, el modelo puntúa cada par consulta-pasaje y ordena los resultados para que el LLM generador reciba solo los fragmentos más pertinentes.
- Búsqueda documental en inglés y chino: en bases bilingües, el modelo puede reordenar candidatos recuperados por BM25 o embedding y mejorar la precisión del top-k final.
- Atención al cliente sobre base de conocimiento: seleccionar los artículos de soporte más relevantes antes de construir la respuesta, reduciendo el ruido en el prompt.
- Sistemas de FAQ y soporte técnico: filtrar preguntas frecuentes candidatas y presentar las más alineadas con la consulta del usuario.
- Verificación y deduplicación de fuentes: puntuar pasajes recuperados de múltiples fuentes para priorizar los de mayor relevancia antes de la síntesis.
- Despliegue en nodos con recursos limitados: al ser GGUF de 0,8 GB, puede ejecutarse en entornos perimetrales o nodos Lux Network L0/L1 con GPU modesta o en CPU.
- Evaluación offline de sistemas de recuperación: usar las puntuaciones del cross-encoder como señal para comparar configuraciones de indexado o recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,8 GB en GGUF; el uso real depende de la cuantización elegida (no especificada). Como referencia, un modelo de ~0,75B en GGUF suele caber en menos de 1-2 GB de VRAM según el nivel de cuantización.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabe en GPUs consumer de gama media/alta (por ejemplo, RTX 3060/4060/4090) y en GPUs de datacenter (A100, H100) con amplio margen.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, aunque no se confirman niveles concretos.
- Opciones de despliegue: `hanzo-engine serve -m luxfi/zen-reranker-0.6B-GGUF --port 36900` (según la model card); al ser GGUF, es compatible en principio con runtimes de formato GGUF como llama.cpp u Ollama, aunque no se documenta explícitamente en la ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada (parámetros, contexto, rendimiento o licencia de alternativas no documentados). Se indica "no disponible" para la comparativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen Reranker 0.6B GGUF (Lux Edition) | 751.085.568 | no disponible | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay datos de benchmarks ni de evaluación de calidad de ranking; el rendimiento real en tareas de recuperación no está verificado en la información disponible.
- Sesgos conocidos: no documentados; al ser un modelo entrenado con datos en inglés y chino, puede presentar sesgos propios de esos corpus.
- Riesgo de alucinación: es un modelo de ranking, no un generador; el riesgo se limita a una puntuación de relevancia incorrecta, que puede degradar el top-k de un pipeline RAG.
- Idiomas: solo inglés y chino; el rendimiento en castellano u otros idiomas no está soportado ni documentado.
- Longitud de contexto desconocida: no se indica el máximo de tokens por par consulta-pasaje, lo que limita planificar el truncado de documentos largos.
- Licencia Apache-2.0: permite uso comercial, pero deben revisarse `LICENSE` y `NOTICE` del repositorio.
- Al ser una edición derivada del maestro canónico (`zenlm/zen-reranker-0.6B-GGUF`), la diferencia de comportamiento frente al original no está documentada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/luxfi/zen-reranker-0.6B-GGUF
- Modelo maestro: https://huggingface.co/zenlm/zen-reranker-0.6B-GGUF
- Colección Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Lux Network: https://lux.network
- Herramienta de despliegue (referenciada en la model card): https://hanzo.sh
