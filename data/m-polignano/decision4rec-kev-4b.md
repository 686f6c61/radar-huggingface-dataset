# m-polignano/decision4rec-kev-4b

## Resumen

Decision4Rec Kev-4B es un adaptador LoRA de reranking para recomendación secuencial, publicado por m-polignano como parte de la arquitectura Decision4Rec-Full. No es un modelo de lenguaje autónomo: actúa como "modelo de decisión" que recibe los 30 mejores candidatos generados por un pool multiagente (con texto de ítem, afirmaciones de un grafo de conocimiento del escenario y qué agente encontró cada candidato) y devuelve una probabilidad por candidato en un único forward pass.

Se construye sobre Qwen/Qwen3.5-4B-Base congelado (4B parámetros) al que se añaden adaptadores LoRA de rango 16 en todas las capas lineales más una cabeza de apuntador (pointer head). El entrenamiento usa 34.667 elecciones reales de usuarios de Amazon Video Games, Amazon Musical Instruments y Steam, optimizando la verosimilitud del siguiente ítem elegido, sin datos de modelos comerciales.

Su relevancia actual es metodológica: documenta de forma explícita la "Evidence Gap Law" (la información añadida cae a medida que crece la evidencia previa sobre el objetivo) y valida que un reranker neural sobre un pool retrieve-and-rerank mejora NDCG@10 entre +6% y +50% frente a referencias SASRecF+ en dominios concretos, incluidos escenarios no vistos durante el entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de Qwen3.5-4B-Base congelado + adaptadores LoRA (rango 16) y cabeza de apuntador |
| Parametros totales | Base de 4B parámetros congelados; adaptadores LoRA + cabeza no cuantificados (repo de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Estados de hasta 1.792 tokens durante entrenamiento |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible explícitamente; catálogo entrenado en inglés |
| Licencia | Apache-2.0 (adaptador y cabeza); modelo base Qwen3.5 con su propia licencia |
| Formato de pesos | safetensors (adapter PEFT) |
| Librería | peft |
| Tarea (pipeline) | text-classification |
| Modelo base | Qwen/Qwen3.5-4B-Base (rev. 1001bb4d826a52d1f399e183466143f4da7b741b) |
| Punto de partida | Adapter y pointer head de jaredpalmer/kev-4b |
| Descargas / likes | 38 descargas, 0 likes |
| Fecha de creación / actualización | 2026-10-16 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo reutiliza los pesos congelados de un transformer decoder de 4B parámetros (Qwen3.5-4B-Base) y añade dos componentes entrenables: adaptadores LoRA de rango 16 insertados en todas las capas lineales y una cabeza de apuntador que produce una probabilidad por cada uno de los 30 candidatos en un único pase hacia delante (protocolo System One, pregunta de tipo "choice"). La entrada es un estado que combina historial de usuario, afirmaciones del grafo de conocimiento y líneas de "encontrado por" que atribuyen cada candidato a un agente.

El conjunto de entrenamiento son 34.667 elecciones reales de siguiente ítem sobre los 30 mejores candidatos (se descartaron 480 registros más largos) procedentes de Amazon Video Games, Amazon Musical Instruments y Steam. Se entrenó una sola época con tasa de aprendizaje 5e-5, planificación one-cycle, micro-batch de 2 con 4 pasos de acumulación (8 registros por paso), autocast bf16, gradient checkpointing y estados de hasta 1.792 tokens, con el trainer Kev `kev.train` (commit 84847f0). La función objetivo es la verosimilitud del ítem realmente elegido por el usuario; no se usaron salidas de modelos comerciales ni RLHF/DPO según la documentación disponible.

## Capacidades

- Reranking de candidatos: asigna una probabilidad por candidato en un único forward pass sobre un pool de 30 elementos.
- Consumo de estado estructurado: historial de usuario + afirmaciones de grafo de conocimiento + etiquetas de procedencia de cada candidato.
- Protocolo "System One" (`choice`): decisión directa sin generación de texto ni cadena de razonamiento.
- Recomendación secuencial: modela la elección del siguiente ítem dado el historial previo.
- Integración con Decision4Rec-Full: se sirve vía el backend Kev y se fusiona con el pool y un ranker residual.
- Inferencia multilingüe: no disponible (no documentada).
- Tool calling / function calling: no documentado.
- Modos de razonamiento extendido (thinking mode): no aplica según la card actual.
- Visión o audio: no disponibles.

## Casos de uso

- Reranking en pipelines retrieve-and-rerank de e-commerce: se introduce como etapa final que reordena los 30 candidatos devueltos por un retriever o un pool de agentes, usando el historial del usuario y el grafo del catálogo; es adecuado porque su entrenamiento replica exactamente ese esquema (30 candidatos por elección).
- Recomendación secuencial en catálogos de videojuegos o instrumentos musicales: los dominios de entrenamiento son Video Games, Musical Instruments y Steam, por lo que el modelo está alineado con distribuciones reales del sector.
- Sistemas de recomendación multiagente con atribución de fuente: la entrada incluye las líneas "found by" de cada candidato, de modo que el reranker puede aprovechar la procedencia del pool como señal auxiliar.
- Evaluación de frameworks de decisión neural: útil como modelo de referencia para reproducir los resultados del paper (comportamiento de la Evidence Gap Law en distintos dominios).
- Filtrado de candidatos poco conocidos en dominios dispersos: la model card reporta que la información añadida es mayor donde hay menos evidencia previa (Amazon Video Games: 0,102 nats por elección; ML-1M: 0,007), por lo que resulta útil en catálogos de cola larga.
- Integración en servidores de recomendación compatibles con Kev: se puede montar con `uv run --extra serve python -m kev.serve --run m-polignano/decision4rec-kev-4b --port 8009` y apuntar Decision4Rec al puerto indicado.
- Transferencia a dominios no vistos: el modelo generaliza razonablemente (Industrial & Scientific nunca visto en entrenamiento, con +23,9% NDCG@10 sobre SASRecF+ en la versión 2), lo que permite usarlo como punto de partida antes de fine-tuning específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de propósito general. La model card reporta métricas específicas de recomendación:

Información añadida por el modelo sobre el pool (nats por elección, 2.000 usuarios de test por dominio, objetivo entre los 30 candidatos):

| Dominio | Nats por elección |
|---|---|
| Video Games | 0,102 |
| Musical Instruments | 0,070 |
| Steam | 0,049 |
| Industrial & Scientific | 0,086 |
| ML-1M | 0,007 |
| ML-1M enr. | 0,018 |
| Media | 0,055 |

Evidence Gap Law (pendiente sobre log10(1 + compras previas del objetivo), nats por década):

| Dominio | Pendiente |
|---|---|
| Video Games | -0,057 |
| Musical Instruments | -0,013 |
| Steam | -0,045 |
| Industrial & Scientific | -0,128 |
| ML-1M | -0,001 |
| ML-1M enr. | +0,019 |
| Pooled | -0,038 (p = 0,0002) |

NDCG@10 en desarrollo (versión 1, 2.000 usuarios de test por dominio, ranking sobre catálogo completo, leave-one-out):

| Sistema | Video Games | Musical Instr. | Steam | Industrial & Sci. |
|---|---|---|---|---|
| Mejor baseline entrenado | 0,0622 | 0,0370 | 0,0790 | 0,0310 |
| Pool + ranker residual, sin modelo de decisión | 0,0730 | 0,0468 | 0,0786 | 0,0386 |
| Con este modelo (fused) | 0,0780 | 0,0504 | 0,0801 | 0,0407 |

Validación en usuarios reservados (versión 2, con el modelo de decisión de 9B, 10.000 usuarios nunca vistos, p de Holm < 0,01 en todas las filas):

| Dominio | Referencia | NDCG@10 referencia | Decision4Rec-Full | Ganancia |
|---|---|---|---|---|
| Video Games | SASRecF+ | 0,0478 | 0,0608 | +27,2% |
| Musical Instruments | SASRecF+ | 0,0278 | 0,0375 | +34,8% |
| Steam | SASRecF+ | 0,0613 | 0,0649 | +6,0% |
| Industrial & Scientific (no visto) | SASRecF+ | 0,0263 | 0,0326 | +23,9% |

En tres escenarios no vistos en entrenamiento las ganancias sobre la mejor referencia son +49,2% (CDs and Vinyl), +50,6% (Toys and Games) y +6,1% (Software).

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 4B parámetros; en bf16 la inferencia requiere aproximadamente 8-9 GB solo para pesos, más los adaptadores LoRA (repo de 0,2 GB) y las activaciones de estados de hasta 1.792 tokens con 30 candidatos por petición. En int8 o int4 la huella baja a unos 4-2,5 GB, aunque el autor no publica cuantizaciones específicas.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue con batching; para inferencia individual bastan GPUs con 12-16 GB (RTX 3090, RTX 4080, RTX 4090, A6000).
- GPUs de consumo: cabe en RTX 3090, RTX 4080, RTX 4090 y tarjetas equivalentes con 12+ GB en bf16; con cuantización int8 en algunos modelos de 8-10 GB (no disponible la matriz exacta de cuantizaciones soportadas por el serializer Kev).
- Despliegue: el autor recomienda el servidor Kev (`uv run --extra serve python -m kev.serve --run m-polignano/decision4rec-kev-4b --port 8009`). Al ser un adapter PEFT sobre Qwen3.5-4B-Base, también puede cargarse con Transformers/peft; el soporte de llama.cpp, Ollama, vLLM o TGI para este adapter específico no está documentado.
- Latencia y throughput: no disponible. El diseño de "un único forward pass sobre 30 candidatos" está pensado para baja latencia en reranking, pero no se publican medidas concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Decision4Rec Kev-4B | Reranker LoRA sobre LLM | 4B base + LoRA r16 | estados hasta 1.792 tokens, 30 candidatos | reranking secuencial en Decision4Rec | Apache-2.0 (adaptador) | Hugging Face, vía Kev |
| jaredpalmer/kev-4b | Adapter + pointer head | 4B base + LoRA | no disponible en la card | mismo esquema de decisión | no disponible | Hugging Face |
| SASRecF+ | Modelo secuencial (referencia) | no disponible | historial de usuario | recommendation secuencial | no disponible | referencia citada en el paper |
| Modelo de decisión de 9B (versión 2 del paper) | Reranker LoRA de mayor tamaño | 9B base | no disponible | reranking de Decision4Rec-Full | no disponible | no disponible |

No se localizan alternativas públicas directas con el mismo contrato de entrada (30 candidatos + grafo + procedencia); la comparativa se limita a las disponibles en la documentación.

## Limitaciones y advertencias

- Solo rerankea: no recupera; la calidad del resultado está acotada por los candidatos que el pool le pase.
- Sesgo de dominio: entrenado sobre catálogos en inglés de Amazon Video Games, Amazon Musical Instruments y Steam; su comportamiento en otros idiomas o sectores no está validado.
- Menor rendimiento en dominio densos: la ganancia sobre MovieLens-1M es marginal (0,007 nats por elección), como recoge la propia Evidence Gap Law.
- Los avisos de la sección de desarrollo de la versión 1 proceden de los usuarios usados para diseñar el sistema; la validación sobre 10.000 usuarios reservados se reporta para el modelo de decisión de 9B de la versión 2, no para este adaptador de 4B.
- Riesgo de sobreajuste al esquema de preguntas: la card advierte explícitamente de que otras peticiones distintas a las construidas por Decision4Rec funcionan, pero no formaron parte del entrenamiento.
- Datos de entrenamiento no redistribuidos: provienen de datasets de investigación públicos; cualquier uso en producción debe verificar los términos de esos datasets.
- Licencia: el adaptador y la cabeza son Apache-2.0, pero el modelo base Qwen3.5 mantiene su propia licencia, que debe verificarse antes del despliegue comercial.
- No es un modelo de lenguaje: no debería usarse para generación de texto, código o razonamiento fuera de su contrato de reranking.
- Minimización de sesgos: no se documentan evaluaciones de sesgo, seguridad ni robustez frente a datos envenenados en el pool de candidatos.

## Enlaces

- Hugging Face: https://huggingface.co/m-polignano/decision4rec-kev-4b
- Repositorio Decision4Rec: https://github.com/marcopoli/decision4rec
- Trainer Kev: https://github.com/jaredpalmer/kev (commit 84847f0)
- Adapter de partida: https://huggingface.co/jaredpalmer/kev-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Cita del artículo (Polignano et al., 2026): Decision4Rec: A Jev-Inspired Framework of Decision Models on Knowledge and Active Graphs for Multi-Agent Recommender Systems; no se proporciona DOI en la información disponible.
