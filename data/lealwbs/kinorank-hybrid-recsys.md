# Lealwbs/kinorank-hybrid-recsys

## Resumen

KinoRank es un sistema de recomendación híbrido de películas desarrollado por el usuario Lealwbs y publicado bajo licencia MIT. No se trata de un modelo de lenguaje neuronal, sino de un pipeline de aprendizaje automático clásico combinado con recuperación vectorial semántica y una capa de orquestación conversacional. Su objetivo es resolver el problema del ranking personalizado de películas combinando señal colaborativa (patrones de usuarios similares) con señal semántica (similitud entre descripciones y géneros), y exponiendo el resultado a través de una interfaz de agente con herramientas Pydantic.

La arquitectura se organiza en tres etapas: recuperación híbrida mediante factorización de matrices ALS y búsqueda vectorial FAISS con embeddings de `BAAI/bge-small-en-v1.5`, fusión de rankings con Reciprocal Rank Fusion (RRF), y reordenación supervisada con LightGBM en modo LambdaRank más un paso de diversificación Maximal Marginal Relevance (MMR). La capa final es un agente con herramientas tipadas que interpreta la intención del usuario, recupera y reordena candidatos, y genera explicaciones basadas en contribuciones TreeSHAP por película.

Es relevante como referencia práctica de sistemas de recomendación en producción ligera: el repositorio no contiene pesos neuronales propios (el tamaño del repo es de 0,0 GB), sino artefactos serializados (modelo ALS en `.npz`, índice FAISS, modelo LightGBM en texto, tabla de características en Parquet). Está entrenado y evaluado sobre el dataset `grouplens/movielens-latest-small`, con un esquema de validación temporal por usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido en tres etapas: ALS (factorización de matrices) + FAISS (búsqueda vectorial) + LightGBM LambdaRank + MMR + agente con tools Pydantic |
| Parametros totales | No disponible (no es una red neuronal única; ALS con 64 factores latentes y LightGBM con árboles boosted) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; la consulta de usuario se procesa vía `parse_user_intent`) |
| Tipos de cuantizacion | No disponible (no aplica a este tipo de pipeline; los artefactos son binarios/NumPy/FAISS/Parquet) |
| Idiomas soportados | No disponible (la model card está en portugués; el modelo de embeddings `BAAI/bge-small-en-v1.5` es principalmente inglés) |
| Licencia | MIT |
| Formato de pesos | `als_model.npz`, `faiss_semantic.index`, `item_embeddings.npy`, `lgbm_ranker.txt`, `feature_stats.parquet` |

## Arquitectura y entrenamiento

El sistema combina dos vías de recuperación. La vía colaborativa usa Alternating Least Squares con 64 factores latentes, con proyección en tiempo real para usuarios nuevos (cold-start) y soporte para importar archivos de Letterboxd. La vía semántica genera embeddings densos de 384 dimensiones con `BAAI/bge-small-en-v1.5` y los indexa en FAISS con `IndexFlatIP`. Ambas listas se fusionan con Reciprocal Rank Fusion para producir 100 candidatos inéditos por usuario.

El reordenamiento se realiza con LightGBM configurado con `objective="lambdarank"`, empleando 15 variables de usuario, ítem y cruce, y extrayendo contribuciones TreeSHAP por película para las explicaciones. Después se aplica MMR con lambda = 0,75 para equilibrar relevancia y diversidad semántica/género. La capa de agente expone tres herramientas Pydantic: `parse_user_intent`, `retrieve_and_rank` y `rerank_and_explain`, con bloqueo de identificadores externos al catálogo y fallback determinístico. El entrenamiento se evalúa con partición temporal por usuario: 70% de eventos más antiguos para entrenamiento, 15% para validación y 15% final para test, sobre 604 usuarios del conjunto de test.

## Capacidades

- Recomendación personalizada de películas combinando filtrado colaborativo y similitud semántica.
- Cold-start para usuarios nuevos mediante proyección en tiempo real de factores ALS.
- Importación de archivos de Letterboxd para construir el perfil del usuario.
- Recuperación de hasta 100 candidatos inéditos por usuario en la etapa de fusión.
- Reordenación supervisada con LightGBM LambdaRank usando 15 características de usuario, ítem y cruce.
- Explicabilidad por recomendación mediante valores TreeSHAP.
- Diversificación de la lista final con MMR (lambda = 0,75) para evitar listas homogéneas.
- Capa conversacional con tools Pydantic para interpretar la intención del usuario y aplicar restricciones (género, duración, año, exclusiones).
- Trava de catálogo que bloquea identificadores externos y aplica fallback determinístico.
- No soporta tool calling genérico ni agentes de propósito general fuera del dominio de recomendación de películas.
- No dispone de capacidades de visión, audio ni generación de texto libre más allá de las explicaciones generadas desde las contribuciones del modelo.

## Casos de uso

- Recomendación de películas en una aplicación de catálogo: el pipeline recupera candidatos con ALS y FAISS y devuelve un top-k ordenado y diversificado, adecuado para una pantalla de "para ti" con latencias de decenas de milisegundos.
- Asistente conversacional de cine: la capa de agente interpreta consultas como "thriller psicológico estilo Fincher, menos de 135 minutos, posterior a 1994, sin terror" y aplica filtros estructurados sobre el catálogo antes de recuperar y reordenar.
- Onboarding de usuarios nuevos: la proyección en tiempo real de ALS permite generar recomendaciones razonables para usuarios sin historial, usando cold-start HR@10 de 0,1573 en la evaluación publicada.
- Importación de historial desde Letterboxd: el sistema acepta ficheros de Letterboxd para inicializar el perfil y alimentar la vía colaborativa sin necesidad de interacción previa en la plataforma.
- Explicabilidad para confianza del usuario: las contribuciones TreeSHAP por película permiten generar explicaciones por recomendación, útiles en interfaces que justifican cada sugerencia.
- Diversificación de listas editoriales: el paso MMR con lambda = 0,75 evita recomendar diez títulos casi idénticos en género y semántica, mejorando la diversidad intra-lista (ILD@10 = 0,3421).
- Integración en pipelines de datos con Parquet: la tabla `feature_stats.parquet` con estadísticas bayesianas y metadatos enriquecidos puede reutilizarse en otros sistemas analíticos o de BI.
- Prototipado de sistemas de recomendación: al ser un pipeline ligero con artefactos serializados y licencia MIT, sirve como base para experimentar con RRF, LambdaRank y MMR sin dependencia de GPUs.

## Benchmarks y rendimiento

Evaluación sobre 604 usuarios del conjunto de test temporal (70/15/15 cronológico por usuario) según la model card:

| Modelo | NDCG@10 | Recall@20 | MAP@10 | Cobertura (%) | Cold-Start HR@10 | Diversidad (ILD@10) | p50 (ms) | p95 (ms) |
|---|---|---|---|---|---|---|---|---|
| Popularity Baseline | 0,0515 | 0,0620 | 0,0280 | 2,50% | 0,1738 | 0,3599 | 0,01 | 0,01 |
| Collaborative-Only (ALS) | 0,0574 | 0,1181 | 0,0277 | 31,48% | 0,1474 | 0,3328 | 0,16 | 0,47 |
| Semantic-Only (FAISS) | 0,0082 | 0,0173 | 0,0038 | 32,17% | 0,0712 | 0,1967 | 0,72 | 0,87 |
| Hybrid Two-Stage (RRF + LightGBM) | 0,0642 | 0,1002 | 0,0323 | 28,94% | 0,1556 | 0,3379 | 5,93 | 7,76 |
| Hybrid + MMR (Full KinoRank) | 0,0648 | 0,1012 | 0,0325 | 28,84% | 0,1573 | 0,3421 | 11,26 | 14,21 |

## Requisitos de hardware

- No requiere GPU: todos los artefactos (ALS, FAISS `IndexFlatIP`, LightGBM) se ejecutan en CPU.
- VRAM estimada para inferencia: 0 GB (inferencia en CPU; los embeddings semánticos se precalculan con `BAAI/bge-small-en-v1.5`, que sí puede requerir GPU para generación masiva, pero no para consulta).
- GPU recomendadas: no aplica para el pipeline de recomendación; opcionalmente una GPU consumer (RTX 3060 o superior) para regenerar embeddings con `bge-small-en-v1.5` a mayor velocidad.
- Cabe en cualquier equipo de consumo: el tamaño del repositorio es de 0,0 GB y los artefactos son ficheros NumPy, FAISS y Parquet de pequeño tamaño.
- Opciones de despliegue: servicio Python con las dependencias `lightgbm`, `faiss`, `numpy`, `pandas`/`pyarrow` y `sentence-transformers`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: según la model card, p50 de 11,26 ms y p95 de 14,21 ms para el pipeline completo (KinoRank con MMR); la etapa de búsqueda híbrida se declara por debajo de 15 ms.

## Comparativa con modelos similares

| Sistema | Enfoque | Contexto / datos | Métrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KinoRank (este modelo) | Híbrido ALS + FAISS + LightGBM LambdaRank + MMR | MovieLens latest-small, 604 usuarios de test | NDCG@10 0,0648 | MIT | Hugging Face |
| Collaborative-Only (ALS) | Filtrado colaborativo puro | Mismo conjunto de evaluación | NDCG@10 0,0574 | No disponible | Baseline interno del repo |
| Semantic-Only (FAISS) | Búsqueda vectorial pura | Mismo conjunto de evaluación | NDCG@10 0,0082 | No disponible | Baseline interno del repo |
| Popularity Baseline | Ranking por popularidad | Mismo conjunto de evaluación | NDCG@10 0,0515 | No disponible | Baseline interno del repo |

No se dispone de comparación con otros sistemas de recomendación de películas de terceros en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado sobre `grouplens/movielens-latest-small`; el rendimiento en catálogos reales de producción puede diferir sustancialmente.
- El sistema está orientado al dominio de películas; no es un modelo de lenguaje general ni soporta tareas fuera de la recomendación cinematográfica.
- El modelo de embeddings `BAAI/bge-small-en-v1.5` es principalmente inglés, lo que puede degradar la vía semántica en consultas en castellano u otros idiomas.
- NDCG@10 de 0,0648 es bajo en términos absolutos; el sistema mejora a las baselines pero no alcanza niveles de ranking de referencia en el estado del arte.
- La cobertura del catálogo cae del 31,48% (ALS solo) al 28,84% en el pipeline completo, lo que indica menor exposición de ítems de cola larga.
- El pipeline tiene una latencia p95 de 14,21 ms, superior a las baselines (0,01-0,87 ms); en escenarios de altísima concurrencia puede requerir optimización.
- Riesgo de alucinación en las explicaciones: al derivarse de TreeSHAP sobre características del modelo, pueden no reflejar fielmente la intención del usuario.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación externa.
- No se han publicado resultados de benchmarks en la información disponible más allá de los internos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Lealwbs/kinorank-hybrid-recsys
- Dataset: https://huggingface.co/datasets/grouplens/movielens-latest-small
- Modelo de embeddings: https://huggingface.co/BAAI/bge-small-en-v1.5
- Repositorio FAISS: https://github.com/facebookresearch/faiss
- LightGBM: https://github.com/microsoft/LightGBM
- Letterboxd: https://letterboxd.com
