# m-polignano/decision4rec-kev-4b

## Resumen

Decision4Rec Kev-4B es un adaptador LoRA de tipo modelo de decisión (decision model) para sistemas de recomendación secuencial, desarrollado por Marco Polignano y colaboradores en el marco del proyecto Decision4Rec. Se construye sobre el modelo base Qwen/Qwen3.5-4B-Base, que permanece congelado, y añade adaptadores LoRA de rango 16 sobre todas las capas lineales junto con una cabeza pointer. Su función no es generar texto, sino leer los 30 mejores candidatos de un pool multiagente (con texto de ítem, sentencias del grafo de conocimiento del escenario y los agentes que encontraron cada candidato) y devolver una probabilidad por candidato en un único forward pass, siguiendo el protocolo denominado System One y la pregunta de tipo `choice`.

El modelo resuelve el problema del reranking final en pipelines de recomendación multiagente: dado un conjunto acotado de candidatos ya recuperados por otros componentes, estima cuál eligió realmente el usuario a continuación. Se entrenó sobre 34.667 elecciones reales de usuarios de Amazon Video Games, Amazon Musical Instruments y Steam, y su relevancia actual radica en que forma parte de la arquitectura completa Decision4Rec-Full, cuyos resultados reportados superan a referencias como SASRecF+ en NDCG@10 en varios dominios, incluyendo escenarios no vistos en entrenamiento.

El modelo se distribuye como adaptador PEFT (0,2 GB de repositorio) bajo licencia Apache-2.0, mientras que el modelo base conserva su propia licencia Qwen3.5. Está marcado como vista previa privada en su model card y se publicará junto con el artículo correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B-Base congelado) con adaptadores LoRA de rango 16 en todas las capas lineales y cabeza pointer para scoring de candidatos |
| Parametros totales | No disponible (el adaptador LoRA y la cabeza pointer se suman a los parámetros del modelo base Qwen3.5-4B-Base, cuyo recuento exacto no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Estados de hasta 1.792 tokens durante el entrenamiento |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado sobre catálogos de productos y juegos en inglés) |
| Licencia | Apache-2.0 para adaptador y cabeza; el modelo base mantiene su licencia Qwen3.5 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen3.5-4B-Base en la revisión `1001bb4d826a52d1f399e183466143f4da7b741b`, que se mantiene congelado. Sobre él se entrenan adaptadores LoRA de rango 16 aplicados a todas las capas lineales, más una cabeza pointer que produce una probabilidad por cada candidato del pool. El punto de partida declarado es el adaptador y la cabeza pointer del modelo publicado `jaredpalmer/kev-4b`. La entrada es una petición construida por Decision4Rec que combina el estado con el historial del usuario y las sentencias del grafo de conocimiento, junto con una pregunta `choice` que enumera los candidatos y las líneas "found by" con los agentes que los propusieron.

El entrenamiento utilizó 34.667 elecciones reales de usuarios de Amazon Video Games, Amazon Musical Instruments y Steam sobre los 30 mejores candidatos del pool (se descartaron 480 registros más largos). El objetivo es la verosimilitud del ítem que el usuario eligió realmente a continuación, sin usar salidas de ningún modelo comercial. La receta fue una época, tasa de aprendizaje 5e-5, esquema one-cycle, micro-batch 2 con 4 acumulaciones (8 registros por paso), autocast en bf16, gradient checkpointing y estados de hasta 1.792 tokens. Se empleó el entrenador Kev (`kev.train`, commit 84847f0). No se menciona RLHF ni DPO.

## Capacidades

- Scoring de candidatos para recomendación secuencial: devuelve una probabilidad por cada uno de los 30 candidatos del pool en un único forward pass.
- Reranking de pools multiagente: integra en la decisión la información de qué agentes encontraron cada candidato.
- Incorporación de conocimiento estructurado: consume sentencias del grafo de conocimiento del escenario junto al texto de los ítems.
- Condicionamiento por historial de usuario: el estado de entrada incluye el historial y las sentencias asociadas.
- Clasificación de elección (pipeline `text-classification`): responde a la pregunta `choice` con una distribución sobre candidatos.
- No es un modelo generativo de texto libre: no se documenta tool calling, function calling, razonamiento multi-paso ni modo thinking.
- Capacidades multilingües: no disponibles; el entrenamiento se realizó sobre catálogos en inglés.

## Casos de uso

- Reranking final en un recomendador multiagente: Decision4Rec construye el pool de 30 candidatos con varios agentes y este modelo asigna probabilidades para seleccionar el ítem final; encaja porque fue entrenado exactamente con ese formato de petición.
- Recomendación secuencial en comercio electrónico de videojuegos: dado el historial de compras de un usuario y los candidatos recuperados, el modelo estima la siguiente compra; es adecuado porque el dominio de Video Games es uno de los entrenados y muestra la mayor ganancia de información (0,102 nats por elección).
- Recomendación en catálogos de instrumentos musicales: el modelo aporta 0,070 nats por elección en este dominio, por lo que sirve para desempatar candidatos en catálogos de nicho con historiales más dispersos.
- Reranking en plataformas de distribución de videojuegos (Steam): con 0,049 nats de información añadida, se puede usar como etapa final sobre pools generados por recuperadores existentes.
- Transferencia a dominios no vistos: en Industrial & Scientific, nunca visto en entrenamiento, el sistema completo reportó una mejora del +23,9% en NDCG@10 frente a SASRecF+, lo que respalda su uso como reranker en catálogos nuevos con estructura similar.
- Evaluación e investigación en sistemas de recomendación: al ser un adaptador PEFT ligero (0,2 GB), permite reproducir experimentos de la arquitectura Decision4Rec con un coste de almacenamiento y despliegue reducido.
- Integración en pipelines existentes mediante el servidor Kev: se sirve con `kev.serve` en un puerto local y Decision4Rec apunta a ese backend, lo que facilita sustituir el reranker sin reescribir el pipeline.

## Benchmarks y rendimiento

Información añadida por este modelo a la lista del pool, en nats por elección, sobre 2.000 usuarios de test de desarrollo por escenario (objetivo entre los 30 candidatos):

| | Video Games | Musical Instr. | Steam | Industrial & Sci. | ML-1M | ML-1M enr. | Media |
|---|---|---|---|---|---|---|---|
| Este modelo | 0,102 | 0,070 | 0,049 | 0,086 | 0,007 | 0,018 | 0,055 |

Pendiente de la ley de brecha de evidencia (información añadida frente a log10(1 + compras previas del objetivo), en nats por cada diez veces, test de permutación agrupado):

| | Video Games | Musical Instr. | Steam | Industrial & Sci. | ML-1M | ML-1M enr. | Agrupado |
|---|---|---|---|---|---|---|---|
| Este modelo | -0,057 | -0,013 | -0,045 | -0,128 | -0,001 | +0,019 | -0,038 (p = 0,0002) |

Resultados de desarrollo (versión 1), NDCG@10 de Decision4Rec-Full sobre 2.000 usuarios de test de desarrollo por dominio (ranking sobre catálogo completo, leave-one-out):

| Sistema | Video Games | Musical Instr. | Steam | Industrial & Sci. |
|---|---|---|---|---|
| Mejor baseline entrenado | 0,0622 | 0,0370 | 0,0790 | 0,0310 |
| Pool y ranker residual, sin modelo de decisión | 0,0730 | 0,0468 | 0,0786 | 0,0386 |
| Con este modelo (fusionado) | 0,0780 | 0,0504 | 0,0801 | 0,0407 |

Confirmación en usuarios reservados (versión 2, con el modelo de decisión de 9B entrenado sobre los 34.667 registros, no este adaptador de 4B), NDCG@10 sobre 10.000 usuarios reservados por dominio, con p < 0,01 corregido por Holm en todas las filas:

| Dominio | Referencia | NDCG@10 referencia | Decision4Rec-Full | Ganancia |
|---|---|---|---|---|
| Video Games | SASRecF+ | 0,0478 | 0,0608 | +27,2% |
| Musical Instr. | SASRecF+ | 0,0278 | 0,0375 | +34,8% |
| Steam | SASRecF+ | 0,0613 | 0,0649 | +6,0% |
| Industrial & Sci. (no usado en entrenamiento) | SASRecF+ | 0,0263 | 0,0326 | +23,9% |

En tres escenarios nunca vistos en entrenamiento las ganancias sobre la mejor referencia son +49,2% (CDs and Vinyl), +50,6% (Toys and Games) y +6,1% (Software).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo base de aproximadamente 4B parámetros, la inferencia requiere cargar el modelo base completo, lo que sitúa el requisito en el rango típico de un modelo de 4B (varios GB según precisión).
- GPU recomendadas: no disponibles en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible; depende del modelo base Qwen3.5-4B-Base y de la cuantización empleada, que no se documenta.
- Opciones de despliegue: servidor Kev (`python -m kev.serve --run m-polignano/decision4rec-kev-4b --port 8009`), con Decision4Rec apuntando a ese backend mediante un fichero de configuración. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision4Rec Kev-4B (este modelo) | Adaptador sobre base de ~4B | Estados de hasta 1.792 tokens en entrenamiento | Reranking de pools multiagente con grafo de conocimiento | Apache-2.0 (adaptador); Qwen3.5 (base) | Hugging Face, vista previa privada |
| `jaredpalmer/kev-4b` | Adaptador sobre base de ~4B | No disponible | Modelo de decisión Kev del que parte este adaptador | No disponible | Hugging Face |
| SASRecF+ | No disponible | No disponible | Recomendación secuencial (referencia de los benchmarks) | No disponible | Referencia en el artículo |
| Decision4Rec-Full con modelo de decisión de 9B | Base de ~9B | No disponible | Arquitectura completa con modelo de decisión mayor | No disponible | Resultados reportados en el artículo; no se indica publicación |

## Limitaciones y advertencias

- Entrenado sobre catálogos de productos y juegos en inglés; el rendimiento en otros idiomas no está documentado.
- Los dominios densos con historiales largos (MovieLens) ganan menos: la información añadida cae a 0,007 y 0,018 nats por elección en ML-1M y ML-1M enriquecido.
- Solo rankea los candidatos que recibe; no recupera ítems. Requiere un pipeline de recuperación previo que genere el pool.
- Espera las peticiones construidas por Decision4Rec (estado con historial y sentencias, pregunta `choice` con candidatos y líneas "found by"); otras peticiones funcionan pero no formaron parte del entrenamiento, por lo que el comportamiento fuera de distribución no está garantizado.
- Los resultados de desarrollo de la versión 1 provienen de los usuarios empleados para diseñar el sistema; la confirmación en usuarios reservados de la versión 2 corresponde al modelo de decisión de 9B, no a este adaptador de 4B.
- La model card lo marca como vista previa privada pendiente de publicación con el artículo; su disponibilidad pública estable no está garantizada.
- Los datos de entrenamiento provienen de conjuntos de investigación públicos que no se redistribuyen con el modelo.
- El modelo base conserva su propia licencia Qwen3.5, que puede imponer condiciones adicionales al uso comercial del conjunto.
- Riesgo de sesgos y alucinación: no documentado en la información disponible; al ser un modelo de scoring sobre candidatos cerrados, el riesgo de generar ítems inexistentes es bajo, pero los sesgos de los catálogos de entrenamiento pueden reflejarse en las probabilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m-polignano/decision4rec-kev-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Adaptador de partida: https://huggingface.co/jaredpalmer/kev-4b
- Repositorio Decision4Rec: https://github.com/marcopoli/decision4rec
- Entrenador Kev: https://github.com/jaredpalmer/kev
