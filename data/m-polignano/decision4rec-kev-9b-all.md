# m-polignano/decision4rec-kev-9b-all

## Resumen

Decision4Rec Kev-9B es un adaptador LoRA de rango 16 con una cabeza pointer (pointer head) entrenado sobre el modelo base Qwen/Qwen3.5-9B-Base, que se mantiene congelado. Lo desarrolla Marco Polignano y colaboradores en el marco del proyecto Decision4Rec, un sistema de recomendacion secuencial multiagente. El modelo no genera texto libre: actua como un clasificador de decisiones que recibe los 30 mejores candidatos de un pool multiagente, junto con el texto de los items, las declaraciones del grafo de conocimiento del escenario y los agentes que encontraron cada candidato, y devuelve una probabilidad por candidato en un unico forward pass (protocolo System One, pregunta de tipo `choice`).

La relevancia del modelo es metodologica: se usa como modelo de decision principal de la version 2 del paper Decision4Rec y sirve para cuantificar cuanto informacion anade una etapa de reranking neuronal sobre las senales del pool. Sobre 2.000 usuarios de desarrollo por escenario, anade entre 0,017 y 0,111 nats por eleccion segun el dominio (media de 0,064). Ademas, el trabajo formula la llamada Evidence Gap Law: la informacion que aporta el modelo de decision cae a medida que crece la evidencia disponible sobre el item objetivo (pendiente agrupada de -0,049 nats por cada diez veces mas compras previas, p = 0,0001).

El modelo se entreno con 34.667 elecciones reales de usuarios de Amazon Video Games, Amazon Musical Instruments y Steam, sobre los 30 mejores candidatos del pool. Pertenece a una familia de tres semillas (0, 1 y 2) y se publica bajo licencia Apache-2.0, con el modelo base sujeto a su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-9B-Base congelado) con adaptadores LoRA de rango 16 en todas las capas lineales y cabeza pointer para scoring de candidatos |
| Parametros totales | 9B en el modelo base; adaptadores LoRA y cabeza pointer adicionales (tamano del repo: 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors; el adaptador es compatible con el base en bf16) |
| Idiomas soportados | no disponible (entrenado sobre catalogos de productos y juegos en ingles) |
| Licencia | Apache-2.0 (adaptador y cabeza); el modelo base conserva su propia licencia |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base (revision `68c46c4b3498877f3ef123c856ecfde50c39f404`) congelado y del adaptador publicado `jaredpalmer/kev-9b` junto con su cabeza pointer como punto de partida. Se entrenan adaptadores LoRA de rango 16 sobre todas las capas lineales y la cabeza pointer. La tarea es de clasificacion/ranking: dado un contexto con los 30 mejores candidatos del pool (texto de item, declaraciones del grafo de conocimiento del escenario y agentes que encontraron cada candidato), el modelo emite una probabilidad por candidato en un solo forward pass.

El entrenamiento uso 34.667 elecciones reales de usuarios de Amazon Video Games, Amazon Musical Instruments y Steam (se descartaron 480 registros mas largos), con el objetivo de maximizar la verosimilitud del item que el usuario eligio realmente; no se usaron salidas de ningun modelo comercial. La receta fue una epoca, learning rate 5e-5, schedule one-cycle, micro-batch 1 con acumulacion de 8 (8 registros por paso, 4.274 pasos), bf16, gradient checkpointing y semilla 0. Se entreno con el trainer Kev (`kev.train`, commit 84847f0) en una unica NVIDIA RTX 3090 durante unas 21 horas.

## Capacidades

- Reranking de candidatos: asigna una probabilidad a cada uno de los 30 candidatos de un pool multiagente en un unico forward pass.
- Integracion de senales heterogeneas: combina texto de items, declaraciones de un grafo de conocimiento y metadatos de los agentes que propusieron cada candidato.
- Clasificacion de decisiones (pipeline `text-classification`) orientada a recomendacion secuencial.
- Protocolo System One: respuesta directa sin cadena de razonamiento explicita.
- No soporta generacion de texto libre, tool calling ni comportamiento agentico; su funcion es exclusivamente de scoring.
- Capacidades multilingues: no disponible; el entrenamiento se limita a catalogos en ingles.

## Casos de uso

- Reranking en sistemas de recomendacion secuencial: se coloca como ultima etapa sobre un pool de candidatos generado por varios recuperadores y agentes, y reordena los 30 mejores segun la probabilidad de eleccion del usuario. Es adecuado porque su objetivo de entrenamiento es exactamente la verosimilitud de la siguiente eleccion real.
- Investigacion en recomendacion multiagente: permite medir cuanto aporta una etapa de decision neuronal frente a las senales del pool, tal como hace la version 2 del paper con la metrica de nats por eleccion.
- Evaluacion de la Evidence Gap Law: sirve para estudiar como varia la informacion anadida por el modelo de decision en funcion de la densidad de historial del usuario objetivo, con pendientes negativas en dominios dispersos y positivas o planas en MovieLens-1M.
- Experimentos de ablacion sobre grafos de conocimiento: al recibir las declaraciones del grafo como parte de la entrada, permite comparar variantes del grafo o de los agentes que generan candidatos.
- Prototipado de sistemas de recomendacion en dominios de catalogo: Video Games, Instrumentos Musicales, Steam, Industrial y Cientifico, CDs y Vinilo, Juguetes y Software, con ganancias de NDCG@10 frente a SASRecF+ de entre +6,0% y +50,6% segun el escenario.
- Reproducibilidad de resultados: las tres semillas publicadas permiten repetir los experimentos del paper y estimar la varianza entre entrenamientos.
- Despliegue de servicio de scoring: el comando `kev.serve` levanta un endpoint en el puerto indicado, util para integrar el reranker en un pipeline existente.

## Benchmarks y rendimiento

Informacion anadida por el modelo al pool, en nats por eleccion, sobre 2.000 usuarios de desarrollo por escenario (objetivo entre los 30 candidatos, bloque "All 34.667 records"):

| Escenario | Nats por eleccion |
|---|---|
| Video Games | 0,111 |
| Musical Instruments | 0,081 |
| Steam | 0,054 |
| Industrial & Scientific | 0,099 |
| ML-1M | 0,017 |
| ML-1M enriquecido | 0,025 |
| Media | 0,064 |

Evidence Gap Law: pendiente de la informacion anadida sobre log10(1 + compras previas del objetivo), en nats por cada diez veces mas, test de permutacion agrupado:

| Escenario | Pendiente |
|---|---|
| Video Games | -0,074 |
| Musical Instruments | -0,051 |
| Steam | -0,075 |
| Industrial & Scientific | -0,139 |
| ML-1M | +0,020 |
| ML-1M enriquecido | +0,028 |
| Agrupado | -0,049 (p = 0,0001) |

Decision4Rec-Full frente a la mejor referencia (SASRecF+), NDCG@10 sobre 10.000 usuarios reservados por dominio, con p de Holm corregida < 0,01 en todas las filas:

| Dominio | Referencia | NDCG@10 referencia | Decision4Rec-Full | Ganancia |
|---|---|---|---|---|
| Video Games | SASRecF+ | 0,0478 | 0,0608 | +27,2% |
| Musical Instruments | SASRecF+ | 0,0278 | 0,0375 | +34,8% |
| Steam | SASRecF+ | 0,0613 | 0,0649 | +6,0% |
| Industrial & Scientific (no usado en entrenamiento) | SASRecF+ | 0,0263 | 0,0326 | +23,9% |

En tres escenarios nunca vistos en entrenamiento las ganancias sobre la mejor referencia son +49,2% (CDs y Vinilo), +50,6% (Juguetes y Juegos) y +6,1% (Software).

## Requisitos de hardware

- El adaptador ocupa 0,2 GB, pero requiere cargar el modelo base Qwen3.5-9B-Base completo en memoria.
- VRAM estimada para inferencia en bf16: aproximadamente 18 GB solo para pesos del base, mas overhead de activaciones y contexto; en cuantizacion de 8 bits alrededor de 9-10 GB y en 4 bits alrededor de 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU de referencia del entrenamiento: una NVIDIA RTX 3090 (24 GB), lo que sugiere que la inferencia cabe en GPUs consumer de gama alta como RTX 3090, RTX 4090 o superiores.
- Para produccion con mayor throughput se recomienda A100 o H100, aunque el autor no publica cifras de latencia ni throughput.
- Opciones de despliegue: servidor propio de Kev (`python -m kev.serve`), o carga del adaptador PEFT sobre el base con librerias compatibles (transformers + PEFT). Compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision4Rec Kev-9B (este modelo) | 9B base + LoRA r16 | no disponible | Reranking de decisiones sobre pool multiagente | Apache-2.0 (adaptador) | Hugging Face |
| SASRecF+ | no disponible | no disponible | Recomendacion secuencial con filtrado | no disponible | Referencia del paper |
| jaredpalmer/kev-9b | 9B base + LoRA | no disponible | Punto de partida del adaptador | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible | LLM base de proposito general | licencia propia del base | Hugging Face |

La comparacion con modelos de proposito general no es directa: este modelo no genera texto ni responde instrucciones, sino que puntua candidatos. La referencia natural es SASRecF+, el mejor baseline del paper, frente al que Decision4Rec-Full mejora entre +6,0% y +34,8% en NDCG@10 en los dominios evaluados.

## Limitaciones y advertencias

- Entrenado sobre catalogos de productos y juegos en ingles; el rendimiento en otros idiomas o catalogos no esta caracterizado.
- En dominios densos con historiales largos (MovieLens) la ganancia es menor (0,017-0,025 nats por eleccion) y la Evidence Gap Law se invierte o se aplana.
- Solo rerankea candidatos que recibe; no recupera items ni genera recomendaciones desde cero.
- Es un modelo de decision, no un asistente conversacional: no soporta generacion de texto, tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero si riesgo de sobreajuste a los dominios de entrenamiento; los escenarios no vistos muestran ganancias mas variables (+6,1% a +50,6%).
- La licencia Apache-2.0 cubre el adaptador y la cabeza; el modelo base Qwen3.5-9B-Base conserva su propia licencia, que debe verificarse para uso comercial.
- Los datos de entrenamiento provienen de datasets de investigacion publicos y no se redistribuyen con el modelo.
- El modelo se publica con tres semillas; los resultados pueden variar entre ellas, por lo que conviene reportar la media.
- No se publican datos de latencia, throughput ni contexto maximo, lo que dificulta dimensionar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m-polignano/decision4rec-kev-9b-all
- Semilla 1: https://huggingface.co/m-polignano/decision4rec-kev-9b-all-seed1
- Semilla 2: https://huggingface.co/m-polignano/decision4rec-kev-9b-all-seed2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Adaptador de partida: https://huggingface.co/jaredpalmer/kev-9b
- Repositorio Decision4Rec: https://github.com/marcopoli/decision4rec
- Trainer Kev: https://github.com/jaredpalmer/kev
