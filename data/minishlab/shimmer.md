# minishlab/shimmer

## Resumen

shimmer es un modelo de recuperación dispersa (sparse retrieval) desarrollado por minishlab, concebido como sustituto directo de BM25. Se construye a partir de los embeddings estáticos del modelo blink-8M y transforma cada documento en una representación dispersa sobre un vocabulario propio de 30.000 tokens, sin necesidad de estadísticas de corpus ni de un índice externo para funcionar. El modelo completo tiene 76.000 parámetros y ocupa 851 KB en disco; el repositorio entero, incluido el tokenizador, ronda 1,5 MB.

La propuesta técnica es relevante porque elimina la dependencia de la distribución del corpus: a diferencia de BM25, cuyos pesos IDF dependen de las frecuencias del índice, la representación de un documento en shimmer depende únicamente de su texto. Esto lo hace útil en escenarios donde la distribución del corpus cambia con frecuencia o donde importa más la superposición semántica que la coincidencia exacta de términos. La indexación se realiza con un tokenizador y una búsqueda dispersa que procesa cientos de miles de documentos por segundo, y las consultas se ponderan con una constante por token, de modo que no requieren codificación.

El modelo se distribuye bajo licencia MIT, solo soporta inglés y se integra en el ecosistema model2vec (a partir de la versión 0.12.1 con el extra `sparse`), además de poder cargarse como `SparseEncoder` de Sentence Transformers. Su tamaño reducido y su naturaleza libre de inferencia neuronal durante el uso lo sitúan en una categoría distinta a la de los recuperadores neuronales densos o aprendidos, con un perfil de coste muy inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de recuperación dispersa estática (model2vec) derivado de blink-8M; sin transformer en inferencia |
| Parametros totales | 182.585 (safetensors); la model card indica 76.000 parámetros para el modelo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos estáticos; no requiere cuantización para inferencia) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors; representaciones dispersas `scipy.sparse` sobre vocabulario de 30.000 tokens |

## Arquitectura y entrenamiento

shimmer no es un transformer generativo ni un modelo neuronal que se ejecute en inferencia. Se construye a partir de los embeddings estáticos de blink-8M, un modelo denso estático de 8M de parámetros, y se transforma en un modelo de recuperación dispersa: cada documento se representa como un vector disperso sobre los 30.000 tokens del vocabulario del propio modelo, y cada consulta se pondera con una constante por token. Las representaciones pueden almacenarse como impactos en cualquier índice invertido, pero no requieren corpus ni índice para calcularse: la representación de un documento depende solo de su texto.

El entrenamiento parte del modelo base blink-8M y produce pesos que funcionan como un sustituto de BM25 sin usar estadísticas externas del corpus. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF o DPO; esa información no está disponible. La innovación principal es la eliminación de la dependencia del corpus (frente al IDF de BM25) y la ausencia de codificación en tiempo de consulta, lo que permite indexar cientos de miles de documentos por segundo.

## Capacidades

- Recuperación de información dispersa (sparse retrieval) sobre documentos y consultas en inglés.
- Generación de representaciones dispersas de documentos mediante `encode_document`, devolviendo matrices `scipy.sparse` sobre 30.000 tokens.
- Codificación de consultas sin modelo neuronal (`encode_query`), ponderada con constantes por token.
- Sustituto directo de BM25 en pipelines de búsqueda e índices invertidos.
- Integración con model2vec (`SparseStaticModel`) y con Sentence Transformers (`SparseEncoder`).
- Indexación de alto rendimiento: cientos de miles de documentos por segundo según la model card.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio; es un modelo exclusivamente de recuperación.

## Casos de uso

- Sustitución de BM25 en motores de búsqueda existentes: al ser un reemplazo directo, se puede integrar en un índice invertido almacenando los pesos como impactos y mantener el mismo flujo de consulta sin estadísticas de corpus.
- Recuperación en corpus con distribución cambiante: al no depender de frecuencias del índice, mantiene un rendimiento estable cuando el corpus se actualiza con frecuencia o mezcla dominios heterogéneos.
- Búsqueda semántica ligera en producción: captura superposición semántica entre consulta y documento allende la coincidencia exacta, con un coste de almacenamiento de 851 KB y sin GPU.
- Indexación masiva de documentación técnica o legal: su velocidad de indexación (cientos de miles de documentos por segundo) permite reconstruir índices completos en minutos.
- Primera etapa de un pipeline de recuperación (retrieval de candidatos): puede generar candidatos rápidamente antes de un reordenador neuronal más costoso, reduciendo el coste total.
- Búsqueda en entornos con recursos limitados: su tamaño (1,5 MB con tokenizador) permite desplegarlo en dispositivos edge, contenedores mínimos o funciones serverless.
- Recuperación en dominios especializados donde BM25 falla por vocabulario: la model card muestra mejoras en BRIGHT (17,2 frente a 14,2 de BM25) y BrowseComp-Plus (8,3 frente a 1,7), útiles para búsqueda de evidencia y dominios técnicos.

## Benchmarks y rendimiento

Resultados publicados en la model card (todas las puntuaciones ×100):

| Dataset | Metrica | blink-8M | BM25 | shimmer |
|---|---|---:|---:|---:|
| BEIR-15 | nDCG@10 | 37,7 | 41,3 | 43,0 |
| Decon-BEIR | nDCG@10 | 45,0 | 48,5 | 50,8 |
| RTEB (eng, beta) | nDCG@10 | 30,8 | 32,2 | 39,6 |
| MTEB(eng, v2) retrieval | nDCG@10 | 38,9 | 43,2 | 44,7 |
| BRIGHT | nDCG@10 | 10,5 | 14,2 | 17,2 |
| BrowseComp-Plus (evidence) | nDCG@10 | 2,1 | 1,7 | 8,3 |
| MIRACL-en | nDCG@10 | 25,1 | 34,6 | 36,2 |
| MIRACL-en | R@100 | 69,3 | 81,2 | 81,4 |

Comparación con recuperadores neuronales aprendidos (Tabla 2 del paper SparseUP):

| Dataset | Metrica | DenseOn | LateOn | SlideOn | SparseUP | SparseUP-v2 | shimmer |
|---|---|---:|---:|---:|---:|---:|---:|
| BEIR-15 | nDCG@10 | 56,2 | 57,2 | 56,7 | 54,5 | 57,2 | 43,0 |
| Decon-BEIR | nDCG@10 | 57,9 | 59,1 | 58,4 | 57,5 | 59,5 | 50,8 |
| CURE-en | nDCG@10 | 56,5 | 61,3 | 60,8 | 56,0 | 62,1 | 41,6 |
| LegalPinCite-par | nDCG@10 | 46,3 | 54,7 | 48,2 | 55,2 | 52,3 | 51,5 |
| Finance | nDCG@10 | 59,8 | 59,2 | 62,6 | 63,4 | 66,7 | 64,8 |
| ChemTEB | nDCG@10 | 76,4 | 75,1 | 76,8 | 70,8 | 72,5 | 60,9 |
| BRIGHT-Pro | nDCG@10 | 29,6 | 36,1 | 47,4 | 34,5 | 49,4 | 39,1 |
| LoTTE Forum | S@5 | 82,7 | 81,5 | 78,0 | 75,5 | 80,6 | 52,0 |
| LoTTE Search | S@5 | 83,4 | 83,9 | 81,1 | 78,2 | 82,1 | 54,1 |
| FreshStack | α-nDCG@10 | 19,6 | 24,5 | 15,6 | 23,3 | 22,8 | 23,2 |
| MIRACL-en | nDCG@10 | 55,4 | 64,3 | 60,9 | 56,7 | 60,7 | 36,2 |
| MLDR-en | nDCG@10 | 41,7 | 71,6 | 58,7 | 57,9 | 61,9 | 31,1 |
| LIMIT | R@2 | 0,8 | 74,2 | 12,2 | 8,1 | 28,2 | 80,8 |

shimmer supera a DenseOn en LegalPinCite, Finance, BRIGHT-Pro, FreshStack y LIMIT, y a SparseUP en Finance, BRIGHT-Pro y LIMIT. Frente a los recuperadores neuronales de 150M de parámetros, queda por debajo en la mayoría de suites generales, pero sin ejecutar ningún modelo en inferencia.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia no ejecuta ningún modelo neuronal, solo operaciones dispersas sobre CPU.
- GPU recomendadas: no aplica; cualquier CPU es suficiente.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU; el modelo ocupa 851 KB y el repositorio completo unos 1,5 MB.
- Despliegue: model2vec (`SparseStaticModel`, requiere `model2vec[sparse]>=0.12.1`), Sentence Transformers (`SparseEncoder`), o almacenamiento de los pesos como impactos en un índice invertido existente (por ejemplo, Lucene).
- Throughput: la model card indica indexación de cientos de miles de documentos por segundo; la latencia de consulta es muy baja al no requerir codificación. No se publican cifras exactas de latencia ni de throughput de consulta.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | BEIR-15 nDCG@10 | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| shimmer | Sparse estático | 76.000 (model card) | No disponible | 43,0 | MIT | Hugging Face |
| BM25 | Léxico estadístico | No aplica | No aplica | 41,3 | Algorítmico | Amplia |
| blink-8M | Denso estático | 8M | No disponible | 37,7 | No disponible en la información | Hugging Face |
| SparseUP-v2 | Sparse neuronal aprendido | ~150M | No disponible | 57,2 | No disponible en la información | No disponible en la información |

shimmer se sitúa por encima de BM25 y de blink-8M en recuperación general con un coste de almacenamiento y cómputo muy inferior, pero por debajo de los recuperadores neuronales aprendidos de 150M de parámetros en la mayoría de suites generales. Su ventaja es el coste y la estabilidad frente a cambios de corpus.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- No es un modelo generativo: no produce texto, no razona, no ejecuta código ni soporta tool calling.
- Rendimiento inferior a recuperadores neuronales densos y sparse aprendidos en suites generales (por ejemplo, MLDR-en 31,1 frente a 71,6 de LateOn; LoTTE 52,0 frente a 82,7 de DenseOn).
- Depende de la calidad del tokenizador y del vocabulario de 30.000 tokens; términos fuera de vocabulario o dominios muy especializados pueden degradar la recuperación.
- La model card no detalla sesgos conocidos ni riesgos de alucinación (no aplica al no generar texto), pero al ser un modelo de recuperación hereda los sesgos de los datos usados para construir blink-8M, no documentados.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia del modelo base blink-8M si se redistribuye.
- Las cifras de benchmarks provienen de la model card del autor; no se han verificado de forma independiente en la información disponible.
- No se publican datos sobre longitud de contexto, cuantización ni latencia de consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minishlab/shimmer
- Modelo base blink-8M: https://huggingface.co/minishlab/blink-8M
- Librería model2vec: https://github.com/MinishLab/model2vec
- Sentence Transformers (SparseEncoder): https://github.com/huggingface/sentence-transformers
- Paper SparseUP (referenciado en la model card): no disponible en la información proporcionada.
