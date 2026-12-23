# ghostcitadel/evidence-reranker

## Resumen

EvidenceRank es un adaptador LoRA de reordenamiento (reranking) de tipo cross-encoder desarrollado por Ghost Citadel sobre el modelo base BAAI/bge-reranker-v2-m3. Está orientado a la ordenación de pasajes de evidencia en inglés y sueco, con énfasis en trazabilidad de procedencia (provenance), cobertura de contradicciones y evaluación point-in-time sobre registros ficticios. El repositorio conserva dos artefactos de investigación: un adaptador original y un candidato de protocolo v1.1.

El modelo se entrenó con 360 grupos de entrenamiento y 72 de desarrollo, separados por entidad, incidente, linaje y paráfrasis, usando un objetivo pairwise con diversidad de raíces por grupo de consulta y un término diferenciable de LambdaLoss nDCG. El adaptador más el scoring head suma 4.589.569 parámetros entrenables, con longitud máxima de entrada de 384 tokens y precisión fp16.

El hallazgo principal publicado por el autor es un resultado nulo: el fine-tune v1.1 no mejora al reranker base congelado en la evaluación independiente (Coverage@5, nDCG@10, Recall@5 y MRR idénticos en inglés y sueco). El propio autor indica que el candidato se conserva por reproducibilidad y no se recomienda sobre el BGE congelado. No es un modelo de producción ni un estimador calibrado de probabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder sobre BAAI/bge-reranker-v2-m3 con adaptador LoRA y scoring head |
| Parametros totales | No disponible (el adaptador tiene 4.589.569 parámetros entrenables; los pesos base no se duplican en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens de entrada máxima durante entrenamiento |
| Tipos de cuantizacion | No disponible (pesos safetensors del adaptador; la cuantización dependería del modelo base) |
| Idiomas soportados | Inglés (en) y sueco (sv) |
| Licencia | Apache-2.0 para adaptador y código; el modelo base conserva su aviso MIT; datos de evaluación CC BY 4.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

EvidenceRank es un adaptador LoRA acoplado a un cross-encoder de reordenamiento (BAAI/bge-reranker-v2-m3, revisión `953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e`). El adaptador y el scoring head añaden 4.589.569 parámetros entrenables sobre los pesos congelados del modelo base. La entrada máxima es de 384 tokens y el entrenamiento se realizó en fp16 con un batch de grupo efectivo de 16.

El entrenamiento empleó 360 grupos independientes de entrenamiento y 72 de desarrollo, separados por entidad, incidente, linaje y paráfrasis. El objetivo es pairwise con diversidad de raíces por grupo de consulta e incluye un término diferenciable de LambdaLoss nDCG. Se probaron dos learning rates en desarrollo con un máximo de dos épocas, seleccionando el checkpoint antes de observar los resultados independientes. El checkpoint seleccionado (época 1) alcanzó una pérdida de entrenamiento de 0,07403 y un pico de memoria GPU de 2.592 MiB en una NVIDIA L4. El historial completo de entrenamiento, checkpoints, hashes de desarrollo y configuración están publicados en el dataset asociado bajo `experiments/remediation/training_protocol/`.

## Capacidades

- Reordenamiento de pasajes de evidencia (text-ranking) mediante puntuaciones de logit brutas.
- Evaluación bilingüe inglés-sueco sobre pares consulta-pasaje.
- Modelado de procedencia (provenance) y cobertura de contradicciones en el corpus de evaluación.
- Evaluación point-in-time sobre registros ficticios.
- Soporte de inferencia en CPU mediante el ejemplo publicado (`examples/cpu_v1_1.py`).
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es exclusivamente un cross-encoder de ranking.

## Casos de uso

- Investigación en recuperación aumentada con conciencia de procedencia: el adaptador permite estudiar cómo se ordenan pasajes con trazabilidad de fuente en inglés y sueco, comparando el comportamiento del adaptador frente al reranker base congelado.
- Evaluación de cobertura de contradicciones: el modelo puntúa pares consulta-pasaje para medir si la evidencia recuperada cubre afirmaciones contradictorias, útil en experimentos de verificación de hechos sobre registros ficticios.
- Reproducción de experimentos de ranking: el script de CPU incluido permite verificar de forma determinista las puntuaciones de cuatro pares sintéticos con una tolerancia de diferencia absoluta de logit bruto inferior a `1e-5`.
- Auditoría de resultados nulos en pipelines de investigación: el repositorio documenta el resultado nulo del fine-tune, sirviendo como caso de estudio metodológico sobre selección de checkpoint y transferencia de ganancias de desarrollo.
- Línea base en estudios de LambdaLoss y objetivos pairwise: el adaptador con término nDCG diferenciable puede emplearse como referencia en experimentos comparativos de funciones de pérdida para reranking.
- Evaluación point-in-time de sistemas de recuperación: los casos sintéticos con variantes emparejadas permiten medir el comportamiento del ranking en escenarios temporales controlados.

## Benchmarks y rendimiento

Evaluación independiente sobre 24 casos sintéticos en ocho familias (siete con Coverage@5 definido; los casos sin fuente requerida usan manejo separado de abstención):

| Modelo | Idioma | Coverage@5 | nDCG@10 | Recall@5 | MRR |
|---|---|---:|---:|---:|---:|
| Frozen BGE | Inglés | 0,9167 | 0,8808 | 0,9167 | 0,7333 |
| EvidenceRank v1.1 | Inglés | 0,9167 | 0,8808 | 0,9167 | 0,7333 |
| Frozen BGE | Sueco | 0,9167 | 0,8620 | 0,9167 | 0,7000 |
| EvidenceRank v1.1 | Sueco | 0,9167 | 0,8620 | 0,9167 | 0,7000 |
| EvidenceRank original | Inglés | 0,8667 | 0,9560 | 0,8667 | 0,8333 |
| EvidenceRank original | Sueco | 0,9167 | 0,8620 | 0,9167 | 0,7000 |

En desarrollo, Coverage@5 empató en 1,0 y el nDCG del checkpoint seleccionado fue 0,98733 frente a 0,97266 del congelado; esta ganancia no se transfirió a la evaluación independiente. El recall@50 de raíz requerida del candidato fue 1,0. El autor advierte que el corpus pequeño no permite afirmaciones poblacionales ni de producción.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en el repositorio; los pesos base de BAAI/bge-reranker-v2-m3 no se duplican y deben descargarse aparte.
- El entrenamiento registró un pico de 2.592 MiB de VRAM en una NVIDIA L4 con fp16 y longitud máxima de 384 tokens.
- Para inferencia, el modelo base es un cross-encoder de tamaño moderado; debería caber en GPUs de consumo como RTX 3060 o superiores, aunque no se publican cifras de VRAM de inferencia.
- El repositorio incluye un ejemplo ejecutable en CPU (`examples/cpu_v1_1.py`), por lo que la inferencia no requiere GPU.
- Opciones de despliegue: PEFT y sentence-transformers para cargar el adaptador sobre el modelo base; no se documentan integraciones con vLLM, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (inglés, nDCG@10) | Disponibilidad |
|---|---|---|---|---|---|
| EvidenceRank v1.1 (adaptador) | 4.589.569 entrenables sobre base | 384 tokens | Apache-2.0 (adaptador) | 0,8808 | Hugging Face |
| BAAI/bge-reranker-v2-m3 (base congelado) | No disponible en la información | No disponible en la información | MIT | 0,8808 | Hugging Face |
| EvidenceRank original (adaptador) | No disponible | 384 tokens | Apache-2.0 (adaptador) | 0,9560 | Hugging Face |

El candidato v1.1 iguala al BGE congelado en todas las métricas publicadas; el adaptador original obtiene mayor nDCG@10 en inglés (0,9560) pero menor Coverage@5 y Recall@5 (0,8667). No se han publicado comparaciones con otros rerankers de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no es de producción, no es un control de cumplimiento ni un estimador calibrado de probabilidad; se requiere aprobación humana para cualquier disposición posterior.
- Resultado nulo confirmado: el fine-tune v1.1 no mejora al reranker base congelado en la evaluación independiente.
- La sigmoide mostrada es una transformación monótona de visualización, no una probabilidad de relevancia calibrada; los logits brutos son puntuaciones de ranking.
- El ejemplo publicado muestra que el candidato no hace sistemáticamente más positivos los pasajes relevantes.
- La evaluación se basa en 24 casos sintéticos en ocho familias; el corpus pequeño no soporta afirmaciones poblacionales ni de producción.
- Los datos de entrenamiento y evaluación son ficticios (registros suecos e ingleses inventados), lo que limita la generalización a dominios reales.
- Cobertura lingüística restringida a inglés y sueco.
- La licencia Apache-2.0 cubre adaptador y código; debe preservarse el aviso MIT del modelo base y la atribución CC BY 4.0 de los datos de evaluación.
- El informe de entrenamiento original contenía un flag booleano incorrecto (`candidate_preferred_on_dev=false`); la corrección está documentada en el dataset sin alterar la evidencia bruta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghostcitadel/evidence-reranker
- Dataset asociado: https://huggingface.co/datasets/ghostcitadel/the-missing-evidence
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Paper de LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
- Reproducción del check de CPU (ML Intern): https://hf.co/chat?mode=ml-intern&prompt=Reproduce%20the%20pinned%20CPU%20check%20for%20ghostcitadel%2Fevidence-reranker
- Auditoría del resultado nulo (ML Intern): https://hf.co/chat?mode=ml-intern&prompt=Audit%20the%20independent%20null%20result%20for%20ghostcitadel%2Fevidence-reranker
