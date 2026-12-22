# Linkup-Platform/linkup-racine-sparse-pretrain-xs

## Resumen

Linkup-racine-sparse-pretrain-xs es un codificador (encoder) disperso entrenado para recuperación léxica, desarrollado por Linkup Research. Se construye sobre el backbone Racine, un encoder de 17 millones de parámetros entrenado desde cero con normalización de texto BM25, y se publica como checkpoint de preentrenamiento contrastivo no supervisado (CPT) listo para ser afinado. El modelo produce representaciones dispersas tipo SPLADE, es decir, vectores de pesos léxicos sobre el vocabulario, en lugar de embeddings densos.

La relevancia de este checkpoint radica en su eficiencia: al emplear normalización BM25 en el texto de entrada, Linkup reporta una codificación 2 veces más rápida que los encoders BPE estándar, con solo 17 millones de parámetros totales (4 millones sin contar los embeddings). Está pensado como punto de partida para tareas de recuperación de información en inglés, con licencia Apache 2.0 y compatibilidad con sentence-transformers y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con normalizacion BM25 |
| Parametros totales | 16.964.484 (17M; 4,0M sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo se basa en el backbone Linkup-Platform/linkup-racine-base-xs, un encoder de arquitectura ModernBERT entrenado desde cero con normalización de texto BM25. Sobre esa base se aplica un preentrenamiento contrastivo no supervisado (CPT) que produce representaciones dispersas tipo SPLADE, orientadas a recuperación léxica. El dataset de preentrenamiento indicado es lightonai/embeddings-pre-training-curated.

El checkpoint se publica como base para afinado posterior, no como modelo final de recuperación. La innovación técnica destacada por el autor es la normalización BM25 integrada en el pipeline de tokenización, que según la model card permite una codificación 2 veces más rápida que los encoders BPE convencionales. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de representaciones dispersas (sparse embeddings) para recuperación léxica.
- Producción de vectores tipo SPLADE con pesos sobre el vocabulario.
- Extracción de características (pipeline feature-extraction) mediante sentence-transformers.
- Codificación eficiente gracias a la normalización BM25 del texto de entrada.
- Punto de partida para afinado en tareas de recuperación y ranking.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un modelo de embeddings, no un LLM generativo.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Recuperación léxica en motores de búsqueda: el modelo genera representaciones dispersas comparables con índices invertidos, lo que permite integrarlo en sistemas de búsqueda documental en inglés con infraestructura léxica existente.
- Búsqueda híbrida (dense + sparse): al producir vectores SPLADE, puede combinarse con un retriever denso para mejorar el recall en consultas con términos raros o nombres propios.
- Base para afinado en dominios específicos: al ser un checkpoint de preentrenamiento contrastivo, es adecuado como inicialización para fine-tuning supervisado en recuperación de un dominio concreto (legal, técnico, e-commerce).
- Reranking de candidatos: las puntuaciones dispersas pueden usarse para reordenar los resultados de una primera fase de recuperación en pipelines de RAG.
- Indexación de bajo coste: sus 17M de parámetros y la codificación 2 veces más rápida que encoders BPE lo hacen apto para indexar grandes corpus en inglés con requisitos de latencia ajustados.
- Experimentación en investigación: sirve como baseline reproducible para estudiar preentrenamiento contrastivo disperso y normalización BM25 en recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 17M de parámetros; el repositorio ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en CPU y en GPUs de gama baja.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (endpoints compatibles según los tags del Hub), y exportación a otros runtimes según necesidad.
- Latencia y throughput estimados: no disponibles; el autor afirma una codificación 2 veces más rápida que encoders BPE estándar, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| linkup-racine-sparse-pretrain-xs | 17M (4M sin embeddings) | No disponible | Sparse (SPLADE) | Apache 2.0 | Hugging Face |
| SPLADE (modelos de referencia) | No disponible en esta ficha | No disponible | Sparse | No disponible | Hugging Face |
| Encoders BPE densos (p. ej. MiniLM) | No disponible en esta ficha | No disponible | Dense | No disponible | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de rendimiento multilingüe.
- Es un checkpoint de preentrenamiento contrastivo, no un modelo final afinado; su rendimiento en recuperación dependerá del fine-tuning posterior.
- Riesgo de alucinación no aplica directamente al ser un encoder, pero las representaciones dispersas pueden verse afectadas por sesgos del corpus de preentrenamiento.
- La longitud de contexto no está documentada, lo que limita la planificación de documentos largos.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos del backbone base.
- Requiere código personalizado (tag custom-code) para cargar el modelo, lo que puede complicar la integración en algunos entornos.
- No se han publicado benchmarks, por lo que no hay evidencia pública de su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Linkup-Platform/linkup-racine-sparse-pretrain-xs
- Modelo base: https://huggingface.co/Linkup-Platform/linkup-racine-base-xs
- Dataset: https://huggingface.co/datasets/lightonai/embeddings-pre-training-curated
- Paper (arXiv): https://arxiv.org/abs/2612.31336
- Web de Linkup: https://www.linkup.so/
- LinkedIn: https://www.linkedin.com/company/linkup-platform/
- X: https://x.com/Linkup_platform
