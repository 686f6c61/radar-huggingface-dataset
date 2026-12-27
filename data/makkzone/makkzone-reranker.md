# makkzone/makkzone-reranker

## Resumen

makkzone-reranker es un re-ranker en inglés desarrollado por el usuario makkzone, orientado a la recuperación de información sobre listas cortas de candidatos, con especial énfasis en preguntas duplicadas y títulos de artículos científicos. Su versión 27.0.0rc1 empaqueta un scorer de títulos congelado (V25) que combina dos encoders congelados en lugar de entrenar pesos nuevos: IEITYuan/Yuan-embedding-2.0-en y BAAI/bge-small-en-v1.5.

El paquete recibe una consulta y una lista de títulos, y devuelve cada título con su índice original y una puntuación relativa. La relevancia se calcula fusionando las similitudes coseno de ambos encoders mediante una regla adaptativa que pondera cada canal según su dispersión y el gap entre la primera y la quinta posición. No se han publicado datos sobre el tamaño de contexto nativo de los encoders más allá del truncado a 192 tokens aplicado por el scorer.

Es relevante porque propone una alternativa de bajo coste (sin entrenamiento nuevo) para tareas de re-ranking en MTEB, con resultados comparados frente a modelos como Qwen3-Reranker-0.6B, Jina Reranker v2 y BGE reranker v2 M3 en un conjunto de títulos emparejados. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos encoders transformer congelados (Yuan-embedding-2.0-en + BGE-small-en-v1.5) con regla de fusión adaptativa |
| Parametros totales | 629.136.512 (suma de ambos encoders) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens por entrada (truncado aplicado por el scorer, instrucciones de consulta incluidas) |
| Tipos de cuantizacion | inferencia con bfloat16 (Yuan) y float32 (BGE) en los tests publicados; no se documentan formatos GGUF/AWQ/GPTQ |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (los pesos se descargan por separado desde los modelos upstream; el repositorio contiene código de fusión y scripts de evaluación) |

## Arquitectura y entrenamiento

El modelo no entrena pesos neuronales nuevos. Es un módulo de scoring que combina dos encoders congelados de 629.136.512 parámetros en total. Las entradas se truncan a 192 tokens (incluyendo las instrucciones de consulta). Yuan utiliza el último token no padding y BGE utiliza el primer token; ambas salidas se normalizan L2. El scorer estandariza las similitudes coseno de cada canal entre los candidatos con un suelo de desviación estándar de 0,000001, aplica pesos iniciales de 0,8 para Yuan y 0,2 para BGE, y multiplica cada peso por 1 + 0,75 veces el gap estandarizado entre la primera y la quinta posición (capado a un gap de 2). En listas más cortas se usa la última posición disponible; un singleton puntúa cero.

Los benchmarks se ejecutaron con PyTorch 2.9.1 y Transformers 4.57.6 sobre Apple Metal, con Yuan en bfloat16 y BGE en float32. El evaluador MTEB 2.28.18 usa relevancia binaria, resolución aleatoria de empates con semilla y 10.000 remuestreos bootstrap emparejados sobre 600 consultas. Los resultados de Ask Ubuntu, Stack Overflow y SciDocsRR se consideran expuestos al desarrollo, porque se usaron para seleccionar la regla de fusión; BuiltBench y ERESS se añadieron después de congelar la regla.

## Capacidades

- Re-ranking de listas cortas de títulos o documentos candidatos, devolviendo cada elemento con índice base cero y puntuación relativa.
- Detección de preguntas duplicadas (Ask Ubuntu, Stack Overflow).
- Re-ranking de títulos de artículos científicos (SciDocsRR).
- Re-ranking de búsqueda de productos concatenando título y descripción (ERESS), aunque con pérdida por truncado.
- Inferencia en CPU, CUDA (preferida por defecto) y Apple Metal.
- Ajuste de `batch_size` y `device` para controlar memoria.
- Puntuación dependiente del conjunto de candidatos: cambiar la lista cambia el ranking.
- No hay soporte documentado de tool calling, capacidades de agente, visión, audio ni modo de razonamiento.
- Multilingüe: no; solo inglés.

## Casos de uso

- Re-ranking de resultados en buscadores de documentación técnica: dada una consulta y una lista de títulos de artículos o entradas de ayuda, devuelve el orden refinado con sus índices originales, aplicable en un pipeline de recuperación de dos etapas (BM25 o embedding retrieval seguido de re-ranking).
- Detección de preguntas duplicadas en foros y plataformas de soporte: con 81,22 de MAP en AskUbuntuDupQuestions (361 consultas, nDCG@10 de 86,43), el scorer puede filtrar candidatos antes de la moderación manual.
- Re-ranking de referencias científicas: en SciDocsRR obtiene 86,64 de MAP y 90,60 de nDCG@10 sobre 3.978 consultas, útil para ordenar resultados de citas o recomendaciones de artículos.
- Búsqueda de productos en catálogos con descripciones largas: en ERESS alcanza 71,92 de nDCG@5, pero hay que tener en cuenta que el 37,4 % de los 67.459 productos excede el límite de tokens de Yuan y el 36,5 % el de BGE antes del truncado a 192 tokens, por lo que información al final de la descripción puede perderse.
- Experimentación académica con re-rankers sin entrenamiento: al no incluir pesos nuevos, el repositorio sirve como base reproducible para comparar reglas de fusión (la regla fija 80/20 puntuó 79,28 frente a 79,06 de la adaptativa en la muestra emparejada).
- Integración en sistemas de recuperación con restricciones de memoria: el tamaño total de 629 M parámetros repartidos entre dos encoders permite ejecución en CPU o Metal, con control de `batch_size`, y ofrece una alternativa a re-rankers de 0,6 B con instrucciones de duplicados.
- Evaluación de pipelines de IR en CI: el repositorio incluye `compare.py` y `benchmark.py` para reproducir las métricas y comparar contra Qwen, BGE y Jina.
- Despliegue multilingüe: no aplica; el modelo solo soporta inglés.

## Benchmarks y rendimiento

Resultados completos en splits de test (MTEB 2.28.18, scores multiplicados por 100, MAP a 1.000):

| Tarea | Consultas | Metrica principal | Score | nDCG@10 |
|---|---:|---|---:|---:|
| AskUbuntuDupQuestions | 361 | MAP | 81,22 | 86,43 |
| StackOverflowDupQuestions | 2.992 | MAP | 54,69 | 62,19 |
| SciDocsRR | 3.978 | MAP | 86,64 | 90,60 |
| BuiltBenchReranking | 179 | MAP | 63,37 | 65,11 |
| ERESSReranking | 4.367 | nDCG@5 | 71,92 | 78,19 |

Comparativa con títulos emparejados (200 consultas muestreadas por columna, 15.944 pares, nDCG@10 × 100):

| Scorer | Ask Ubuntu | Stack Overflow | SciDocsRR | Media |
|---|---:|---:|---:|---:|
| makkzone-reranker | 85,45 | 59,66 | 92,06 | 79,06 |
| Yuan alone | 87,83 | 57,87 | 91,09 | 78,93 |
| Qwen3-Reranker-0.6B | 67,25 | 61,96 | 89,96 | 73,06 |
| BGE-small alone | 66,02 | 56,71 | 91,06 | 71,27 |
| Jina Reranker v2 base multilingual | 65,27 | 53,94 | 88,03 | 69,08 |
| BGE reranker v2 M3 | 66,96 | 53,34 | 82,47 | 67,59 |

La ganancia media sobre Qwen es de 6,00 puntos (intervalo bootstrap pareado del 95 %: 4,27 a 7,74). La ganancia sobre Yuan es de 0,13 puntos (−0,53 a 0,81), no significativa. Una mezcla fija 80/20 obtuvo 79,28 en esta muestra. Los intervalos omiten la incertidumbre de selección de modelo.

## Requisitos de hardware

- VRAM estimada: no se publica cifra; el primer uso descarga aproximadamente 1,3 GB de pesos de encoders fijados. Con 629 M parámetros en bfloat16/float32, la huella de pesos está en el orden de 1,3–2,5 GB más activaciones de batch.
- GPU recomendadas: no se indican modelos concretos. Los tests publicados se ejecutaron en Apple Metal y CPU; el dispositivo por defecto prefiere CUDA, luego Apple Metal y luego CPU.
- Compatibilidad con GPU consumer: no se documenta; el tamaño (629 M parámetros) permite inferencia en GPU de gama media y consumer, pero no hay datos de VRAM medidos.
- Opciones de despliegue: paquete Python propio (`makkzone_reranker`) instalado con `python -m pip install .`; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Dependencias de reproducción: PyTorch 2.9.1, Transformers 4.57.6; Jina requiere `onnxruntime`; el evaluador necesita conexión online con el Hub para resolver listas de candidatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media nDCG@10 (muestra emparejada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| makkzone-reranker | 629.136.512 (dos encoders) | 192 tokens truncados | 79,06 | no disponible | Hugging Face, 0 descargas |
| Qwen3-Reranker-0.6B | 0,6 B | no disponible | 73,06 | no disponible | no disponible |
| BGE-small-en-v1.5 (alone) | no disponible | no disponible | 71,27 | no disponible | upstream en Hub |
| Jina Reranker v2 base multilingual | no disponible | no disponible | 69,08 | no disponible | no disponible |
| BGE reranker v2 M3 | no disponible | no disponible | 67,59 | no disponible | no disponible |

Nota: Yuan alone obtuvo 78,93 en la misma muestra, por lo que la ganancia del ensemble sobre Yuan no es significativa.

## Limitaciones y advertencias

- No hay pesos neuronales nuevos: el valor añadido es la regla de fusión; los resultados dependen de los encoders upstream.
- Los resultados de Ask Ubuntu, Stack Overflow y SciDocsRR están expuestos al desarrollo (usados para seleccionar la regla de fusión).
- El solapamiento de pretraining de los encoders upstream es desconocido.
- Truncado a 192 tokens: en ERESS, 25.230 de 67.459 productos (37,4 %) exceden el límite de Yuan y 24.636 (36,5 %) el de BGE antes del truncado; información al final de documentos largos se pierde.
- Las puntuaciones dependen del conjunto de candidatos y no son probabilidades ni umbrales válidos entre consultas; dividir la lista cambia el ranking.
- Empates: se preserva el orden de entrada; las diferencias entre puntuaciones cercanas pueden variar con el hardware y el padding.
- Solo inglés; no hay capacidades multilingües.
- No tiene verificación factual ni función de decisión clínica.
- La licencia no está disponible, lo que impide confirmar el uso comercial sin consultar al autor.
- El repositorio no incluye la búsqueda de pasajes separada ni el componente servidor.
- La evaluación con Qwen y Yuan empleó instrucciones de preguntas duplicadas en las tres tareas, lo que puede penalizarlos en títulos científicos.
- Los intervalos de confianza omiten la incertidumbre de selección de modelo.
- Estado del repositorio: 0 descargas y 0 likes, versión 27.0.0rc1 (candidata).

## Enlaces

- Hugging Face: https://huggingface.co/makkzone/makkzone-reranker
- Encoder upstream Yuan: https://huggingface.co/IEITYuan/Yuan-embedding-2.0-en
- Encoder upstream BGE: https://huggingface.co/BAAI/bge-small-en-v1.5
- Resultados por tarea: results/AskUbuntuDupQuestions.json, results/StackOverflowDupQuestions.json, results/SciDocsRR.json, results/BuiltBenchReranking.json, results/ERESSReranking.json (dentro del repositorio)
- Métricas y incertidumbre: comparison.json (dentro del repositorio)
- Script de replicación de muestra: compare.py (dentro del repositorio)
- Código del scorer: makkzone_reranker/__init__.py (dentro del repositorio)
- Evaluador: MTEB 2.28.18 (referenciado en la model card)
