# Agandser/anime-recsys-artifacts

## Resumen

`anime-recsys-artifacts` no es un modelo de lenguaje, sino un repositorio de artefactos de serving para un sistema de recomendación de anime. Lo publica el usuario Agandser y contiene los pesos entrenados y el catálogo de ítems que alimentan la demo del proyecto `anime-recsys` alojado en GitHub. Incluye varios modelos de filtrado colaborativo y de contenido: EASE, ALS, MultiVAE, un transformer de conjuntos enmascarados, ItemKNN, RP3beta, modelos de contenido, un ranker CatBoost con objetivo YetiRank y un índice FAISS construido con embeddings bge-m3 para búsqueda por sinopsis.

El repositorio está pensado para desplegar la API de recomendación del proyecto sin necesidad de reentrenar. Se entrenó sobre el dataset `MRamazan/User-Animelist-Dataset` combinado con metadatos de AniList. No contiene valoraciones de usuarios, solo los modelos serializados y el catálogo de ítems necesario para la inferencia. El tamaño del repositorio es de 1,5 GB y la licencia es MIT.

Su relevancia es acotada: no compite con modelos generativos ni con sistemas de recomendación de propósito general, sino que sirve como ejemplo reproducible de un pipeline híbrido (colaborativo más contenido más ranking) para un dominio concreto como es el anime. No hay información sobre arquitectura de lenguaje, parámetros, contexto ni capacidades generativas porque no aplica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de modelos de recomendación: EASE, ALS, MultiVAE, transformer de conjuntos enmascarados, ItemKNN, RP3beta, modelos de contenido, ranker CatBoost (YetiRank) e índice FAISS sobre bge-m3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | artefactos serializados de los modelos (no se detalla el formato exacto; incluye índice FAISS) |

## Arquitectura y entrenamiento

El repositorio agrupa varios componentes de un sistema de recomendación híbrido. Por un lado, modelos de filtrado colaborativo clásico y neuronal (EASE, ALS, MultiVAE, ItemKNN, RP3beta y un transformer de conjuntos enmascarados) que explotan las interacciones usuario-ítem. Por otro, modelos de contenido y un índice FAISS con embeddings bge-m3 para búsqueda semántica por sinopsis. Sobre las salidas de estos modelos se aplica un ranker CatBoost con objetivo YetiRank, que reordena los candidatos. No se especifican hiperparámetros, número de dimensiones latentes, tamaño del catálogo ni número de interacciones de entrenamiento.

El entrenamiento se realizó sobre el dataset `MRamazan/User-Animelist-Dataset` enriquecido con metadatos de AniList. No se indica el número de usuarios, ítems ni el volumen de interacciones. No se menciona el uso de RLHF, DPO ni técnicas de alineación, algo esperable dado que no es un modelo generativo. Tampoco se detalla si hubo validación cruzada, splits temporales o métricas offline durante el entrenamiento.

## Capacidades

- Generación de recomendaciones de anime a partir de interacciones usuario-ítem mediante múltiples modelos colaborativos.
- Búsqueda semántica por sinopsis mediante el índice FAISS construido con embeddings bge-m3.
- Reordenación de candidatos con un ranker CatBoost (YetiRank) que combina señales de los modelos base.
- Modelado de contenido a partir de metadatos de AniList (no se detalla qué campos exactamente).
- Serving reproducible: la descarga del repositorio coloca los artefactos donde la API del proyecto los espera.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de un LLM.

## Casos de uso

- Demo de sistema de recomendación de anime: descargar el repositorio y ejecutar `make demo` en el proyecto `anime-recsys` para levantar la API con todos los artefactos ya entrenados, sin reentrenar.
- Punto de partida para experimentación con ensembles de recomendación: los artefactos permiten comparar EASE, ALS, MultiVAE, ItemKNN y RP3beta sobre el mismo catálogo y las mismas interacciones.
- Búsqueda por sinopsis en un catálogo de anime: el índice FAISS con bge-m3 permite consultas en lenguaje natural sobre las descripciones de las series.
- Reordenación con aprendizaje supervisado: el ranker CatBoost YetiRank sirve como ejemplo de cómo combinar señales de varios recomendadores base en una etapa de ranking.
- Evaluación de pipelines híbridos colaborativo más contenido: el repositorio incluye tanto modelos de interacción como modelos de contenido, lo que facilita medir la contribución de cada familia.
- Base para un servicio de recomendación en producción de pequeña escala: al ser artefactos serializados con licencia MIT, se pueden integrar en una API propia, siempre que se respete la licencia del dataset de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al no ser un modelo de lenguaje, los requisitos dependen del componente; el índice FAISS y los embeddings bge-m3 son la parte más pesada.
- GPU recomendadas: no disponible. El índice FAISS puede ejecutarse en CPU; bge-m3 se beneficia de GPU, pero no se especifica modelo concreto.
- Cabe en GPU de consumo: no disponible con los datos aportados.
- Opciones de despliegue: la API del proyecto `anime-recsys` en GitHub; descarga mediante `hf download Agandser/anime-recsys-artifacts --local-dir .`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (artefactos de serving para un recomendador de anime).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- El repositorio no incluye valoraciones de usuarios, solo modelos entrenados y catálogo; cualquier evaluación requiere el dataset original.
- No se documentan métricas offline (Recall@k, NDCG, MAP) ni comparaciones con baselines, por lo que el rendimiento real es desconocido.
- El dominio está limitado a anime y al dataset `MRamazan/User-Animelist-Dataset`; la generalización a otros catálogos no está garantizada.
- La licencia del repositorio es MIT, pero la licencia del dataset de origen y de los metadatos de AniList debe verificarse por separado antes de un uso comercial.
- No se especifican sesgos, cobertura del catálogo ni problemas de popularidad, aunque son riesgos habituales en sistemas de recomendación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Agandser/anime-recsys-artifacts
- Proyecto de código: https://github.com/agandser/anime_recsys
- Dataset de entrenamiento: https://huggingface.co/datasets/MRamazan/User-Animelist-Dataset
