# m-polignano/decision4rec-kev-9b

## Resumen

Decision4Rec Kev-9B es un adaptador LoRA de tipo "decision model" construido sobre el modelo base Qwen/Qwen3.5-9B-Base congelado, publicado por Marco Polignano (usuario m-polignano) en el contexto del proyecto Decision4Rec. Su funcion no es generar texto libre, sino actuar como un clasificador de ranking: recibe los 30 mejores candidatos de un pool multi-agente (con texto del item, declaraciones del grafo de conocimiento del escenario y los agentes que propusieron cada candidato) y devuelve una probabilidad por candidato en un unico forward pass, siguiendo el protocolo que el autor denomina System One con pregunta de tipo `choice`.

El modelo forma parte de la version 2 del articulo Decision4Rec, donde ocupa la fila de 9B de la tabla de tamanos entrenada sobre el mismo subconjunto fijo de 8.000 registros que los modelos de 0,8B, 4B y 27B. Es relevante para quienes construyen sistemas de recomendacion secuencial con re-ranking sobre pools de agentes, porque demuestra que un adaptador LoRA de rango 16 sobre un base de 9B puede anadir informacion medible (entre 0,013 y 0,057 nats por eleccion segun dominio) por encima de la lista del pool, sin reentrenar el modelo base.

La arquitectura subyacente es un transformer denso de 9B parametros en el base Qwen3.5-9B-Base, sobre el que se anaden adaptadores LoRA de rango 16 en todas las capas lineales mas una "pointer head" que produce la distribucion sobre los candidatos. Todo el entrenamiento se ejecuto en una unica NVIDIA DGX Spark con la herramienta Kev, en bf16 y con gradient checkpointing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-9B-Base) con adaptadores LoRA de rango 16 en todas las capas lineales y pointer head |
| Parametros totales | 9B en el modelo base (congelado); el adaptador LoRA y la cabeza se distribuyen como repo de 0,2 GB |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo se publica en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (datos de entrenamiento en catalogos de productos y juegos en ingles) |
| Licencia | Apache-2.0 para el adaptador y la cabeza; el modelo base conserva su propia licencia |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El modelo reutiliza el transformer denso de Qwen3.5-9B-Base, que permanece congelado durante todo el entrenamiento. Sobre el se montan adaptadores LoRA de rango 16 en todas las capas lineales y una pointer head que transforma las representaciones de los 30 candidatos en una distribucion de probabilidad sobre ellos. El punto de partida declarado es el adaptador y la pointer head del modelo jaredpalmer/kev-9b, sobre los que se realiza el ajuste especifico de Decision4Rec.

El entrenamiento usa un subconjunto aleatorio fijo de 8.000 registros (semilla 2026) extraidos de los 34.667 registros de elecciones reales siguientes empleados por los modelos de 0,8B y 4B, provenientes de Amazon Video Games, Amazon Musical Instruments y Steam. El objetivo es la verosimilitud del item que el usuario realmente eligio a continuacion, sin usar salidas de ningun modelo comercial. La receta es una epoca, learning rate 5e-5, schedule one-cycle, micro-batch 2 con 4 acumulaciones (8 registros por paso), bf16 y gradient checkpointing, ejecutada con `kev.train` (commit 84847f0) en una sola NVIDIA DGX Spark. El mismo conjunto de 8.000 registros entrena los modelos data-matched de 0,8B, 4B, 9B y 27B del articulo.

## Capacidades

- Re-ranking supervisado de candidatos: dado un pool de hasta 30 items con su texto, declaraciones del grafo de conocimiento y metadatos de los agentes que los propusieron, devuelve una probabilidad por candidato.
- Clasificacion de eleccion (`choice`) en un unico forward pass, sin generacion autoregresiva ni decodificacion especulativa.
- Integracion con pools multi-agente: el modelo consume explicitamente la identidad de los agentes que encontraron cada candidato como senal de entrada.
- Aprovechamiento de conocimiento estructurado: incorpora declaraciones del grafo de conocimiento del escenario como contexto textual.
- Aporta informacion adicional medible sobre la lista del pool: 0,054 nats en Video Games, 0,044 en Musical Instruments, 0,031 en Steam, 0,057 en Industrial & Scientific, 0,013 en ML-1M y 0,016 en ML-1M enriquecido, con una media de 0,036 nats por eleccion.
- No soporta tool calling, function calling, agentes multi-step, vision ni audio segun la informacion disponible.
- Capacidades multilingues: no documentadas; los catalogos de entrenamiento son en ingles.

## Casos de uso

- Re-ranking en sistemas de recomendacion secuencial: se usa como ultima etapa sobre los 30 mejores candidatos de un pool de recuperadores, sustituyendo o complementando un ranker residual clasico. Es adecuado porque su salida es directamente una probabilidad calibrada por candidato y su coste es un solo forward pass.
- Recomendacion de videojuegos y productos de consumo: el modelo fue entrenado con catalogos de Amazon Video Games, Amazon Musical Instruments y Steam, por lo que se aplica directamente a dominios con historiales de compra y metadatos textuales de item.
- Orquestacion de pools multi-agente: cuando varios recuperadores o agentes proponen candidatos distintos, el modelo pondera la calidad de cada agente mediante la senal de "quien encontro cada candidato", lo que permite agregar senales heterogeneas sin una heuristica manual de pesos.
- Aprovechamiento de grafos de conocimiento en recomendacion: en escenarios donde existe un KG con declaraciones sobre items, el modelo las incorpora como texto de entrada y puede mejorar el ranking frente a un ranker que solo ve ids o embeddings.
- Evaluacion de la contribucion marginal de un decision model: al publicarse junto a variantes de 0,8B, 4B y 27B entrenadas con los mismos 8.000 registros, sirve como referencia para medir cuanto aporta escalar el modelo base en una tarea de re-ranking concreta.
- Despliegue en infraestructura modesta para prototipos: el adaptador ocupa 0,2 GB y se sirve con `kev.serve` en un puerto local, lo que permite integrarlo en pipelines de investigacion sin reentrenar el base.

## Benchmarks y rendimiento

Informacion adicional en nats por eleccion sobre 2.000 usuarios de test de desarrollo por escenario (objetivo entre los 30 candidatos):

| Escenario | Nats por eleccion |
|---|---|
| Video Games | 0,054 |
| Musical Instruments | 0,044 |
| Steam | 0,031 |
| Industrial & Scientific | 0,057 |
| ML-1M | 0,013 |
| ML-1M enriquecido | 0,016 |
| Media | 0,036 |

Resultados de desarrollo (version 1) de Decision4Rec-Full con este modelo fusionado, NDCG@10 sobre 2.000 usuarios de test de desarrollo por dominio:

| Sistema | Video Games | Musical Instr. | Steam | Industrial & Sci. |
|---|---|---|---|---|
| Mejor baseline entrenado | 0,0622 | 0,0370 | 0,0790 | 0,0310 |
| Pool y ranker residual, sin decision model | 0,0730 | 0,0468 | 0,0786 | 0,0386 |
| Con este modelo (fusionado) | 0,0736 | 0,0485 | 0,0798 | 0,0406 |

Confirmacion del framework en usuarios reservados (version 2, con el modelo de 9B entrenado sobre los 34.667 registros, no este checkpoint):

| Dominio | Referencia | NDCG@10 referencia | Decision4Rec-Full | Ganancia |
|---|---|---|---|---|
| Video Games | SASRecF+ | 0,0478 | 0,0608 | +27,2% |
| Musical Instr. | SASRecF+ | 0,0278 | 0,0375 | +34,8% |
| Steam | SASRecF+ | 0,0613 | 0,0649 | +6,0% |
| Industrial & Sci. (no visto en entrenamiento) | SASRecF+ | 0,0263 | 0,0326 | +23,9% |

En tres escenarios nunca vistos en entrenamiento las ganancias sobre la mejor referencia son +49,2% (CDs and Vinyl), +50,6% (Toys and Games) y +6,1% (Software). No se publican resultados de benchmarks genericos como MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un base de 9B en bf16 mas un adaptador de 0,2 GB, se situa en el rango habitual de un modelo de 9B en precision completa (aproximadamente 18-20 GB en bf16, estimacion orientativa no confirmada por el autor).
- GPU recomendadas: el autor entreno en una unica NVIDIA DGX Spark; para inferencia se puede usar cualquier GPU con memoria suficiente para el base de 9B en bf16, como A100 40/80 GB o H100.
- Cabe en GPU de consumo: no confirmado; un base de 9B en bf16 no cabe en GPUs de 8-12 GB, y no se documentan variantes cuantizadas que lo permitan.
- Opciones de despliegue: `kev.serve` (`uv run --extra serve python -m kev.serve --run m-polignano/decision4rec-kev-9b --port 8009`) y el cliente `decision4rec run` con un backend de tipo `kev-9B-rtm8k.yaml`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decision4rec-kev-9b (este) | 9B base + LoRA r16 | no disponible | Re-ranking de 30 candidatos | Apache-2.0 (adaptador) | Hugging Face |
| decision4rec-kev-9b-all | 9B base + LoRA r16 | no disponible | Re-ranking de 30 candidatos, entrenado con 34.667 registros | Apache-2.0 (adaptador) | Hugging Face |
| jaredpalmer/kev-9b | 9B base + LoRA | no disponible | Decision model, punto de partida | no disponible | Hugging Face |
| Variantes data-matched 0,8B y 4B del articulo | 0,8B / 4B | no disponible | Re-ranking con los mismos 8.000 registros | no disponible | Referenciadas en el articulo |

No se dispone de datos de benchmarks comparativos directos entre estas variantes en la informacion proporcionada, salvo la tabla de tamanos del articulo, que no se reproduce aqui con cifras.

## Limitaciones y advertencias

- Entrenado sobre catalogos de productos y juegos en ingles; el rendimiento en dominios densos con historiales largos (MovieLens) es notablemente menor (0,013-0,016 nats frente a 0,031-0,057 en los dominios de producto).
- Los resultados de desarrollo de la version 1 provienen de los usuarios empleados para disenar el sistema; la confirmacion sobre usuarios reservados se presenta en la seccion de version 2 y corresponde al modelo entrenado con los 34.667 registros, no a este checkpoint.
- El modelo solo ordena los candidatos que recibe; no realiza recuperacion. Su utilidad depende de la calidad del pool de entrada.
- No se documentan capacidades generativas, de tool calling ni multimodales; no debe emplearse como modelo de chat o de generacion.
- El adaptador y la cabeza son Apache-2.0, pero el modelo base Qwen3.5-9B-Base conserva su propia licencia, que debe verificarse antes de uso comercial.
- Los datos de entrenamiento provienen de datasets de investigacion publicos que no se redistribuyen con el modelo.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la calibracion de las probabilidades por candidato no esta documentada fuera de los dominios evaluados.
- No se publican datos de sesgos, contexto maximo ni cuantizaciones soportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m-polignano/decision4rec-kev-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Adaptador de partida: https://huggingface.co/jaredpalmer/kev-9b
- Variante entrenada con todos los registros: https://huggingface.co/m-polignano/decision4rec-kev-9b-all
- Semilla 1 de la variante completa: https://huggingface.co/m-polignano/decision4rec-kev-9b-all-seed1
- Semilla 2 de la variante completa: https://huggingface.co/m-polignano/decision4rec-kev-9b-all-seed2
- Repositorio del proyecto: https://github.com/marcopoli/decision4rec
- Herramienta de entrenamiento Kev: https://github.com/jaredpalmer/kev
