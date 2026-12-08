# m-polignano/decision4rec-kev-9b-all-seed1

## Resumen

Decision4Rec Kev-9B (seed 1) es un adaptador LoRA de tipo decision model construido sobre el modelo base Qwen/Qwen3.5-9B-Base, desarrollado por m-polignano en el marco del proyecto Decision4Rec. No es un modelo generativo de uso general: es un clasificador/reranker que recibe los 30 mejores candidatos de un pool multi-agente (con texto del item, sentencias del grafo de conocimiento del escenario y los agentes que propusieron cada candidato) y devuelve una probabilidad por candidato en un unico forward pass, siguiendo el protocolo que el autor denomina System One y la pregunta `choice`.

El modelo se entrena sobre 34.667 elecciones reales de usuarios de tres dominios de Amazon y Steam (Video Games, Musical Instruments y Steam), optimizando la verosimilitud del item que el usuario eligio realmente, sin usar salidas de modelos comerciales. Es la semilla 1 de las tres semillas del decision model principal de la version 2 del paper; la semilla 0 se publica por separado como `decision4rec-kev-9b-all`.

Su relevancia actual reside en el marco experimental que acompana al modelo: la llamada Evidence Gap Law, que describe como la informacion anadida por el decision model decae a medida que crece la evidencia previa sobre el item objetivo, y la confirmacion del framework sobre usuarios frescos con ganancias de NDCG@10 de hasta +34,8% frente a SASRecF+ en dominios reservados. El repositorio ocupa 0,2 GB, lo que refleja que solo se distribuyen los pesos del adaptador y la cabeza pointer, no el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-9B-Base congelado) con adaptadores LoRA rank-16 en todas las capas lineales y cabeza pointer para scoring de candidatos |
| Parametros totales | 9B en el modelo base (congelado); el adaptador LoRA y la cabeza pointer se distribuyen aparte (repo de 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-9B-Base; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | no disponible oficialmente; los datos de entrenamiento son catalogos de productos y juegos en ingles |
| Licencia | Apache-2.0 para adaptador y cabeza; el modelo base conserva su propia licencia |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); no se publican pesos GGUF |

## Arquitectura y entrenamiento

El modelo parte del adaptador publicado `jaredpalmer/kev-9b` y su cabeza pointer, y anade adaptadores LoRA de rango 16 sobre todas las capas lineales del Qwen3.5-9B-Base congelado (revision `68c46c4b3498877f3ef123c856ecfde50c39f404`). La cabeza pointer produce una probabilidad por cada uno de los 30 candidatos de entrada en un unico forward pass, sin generacion autoregresiva. El objetivo de entrenamiento es la verosimilitud del item realmente elegido por el usuario, sin destilacion desde modelos comerciales.

El entrenamiento usa 34.667 registros reales (se descartaron 480 registros mas largos) sobre los 30 mejores candidatos del pool, con una epoca, learning rate 5e-5, schedule one-cycle, micro-batch 1 con 8 pasos de acumulacion (8 registros por paso, 4.274 pasos), bf16 y gradient checkpointing, semilla 1. Se ejecuto con el trainer Kev (`kev.train`, commit 84847f0) en una unica NVIDIA RTX 3090 durante aproximadamente 21 horas. La innovacion destacable no es arquitectonica sino metodologica: el modelo integra en la decision el texto del item, sentencias del grafo de conocimiento del escenario y los agentes que propusieron cada candidato, y el paper formula la Evidence Gap Law sobre la informacion anadida en funcion de la evidencia previa.

## Capacidades

- Reranking de candidatos: recibe hasta 30 candidatos y devuelve una probabilidad por candidato en un solo forward pass.
- Clasificacion de eleccion: responde a la pregunta `choice` del protocolo System One.
- Integracion de evidencia heterogenea: texto del item, sentencias del grafo de conocimiento del escenario y agentes proponentes.
- Recomendacion secuencial: modela la siguiente eleccion del usuario a partir de su historial.
- Uso en pipelines multi-agente: consume la salida de un pool de agentes recuperadores y decide entre sus propuestas.
- No soporta tool calling, function calling, agentes multi-paso ni generacion de texto libre: es un decision model, no un LLM conversacional.
- Capacidades multilingues: no documentadas; entrenado sobre catalogos en ingles.

## Casos de uso

- Reranking en sistemas de recomendacion de e-commerce: dado un pool de candidatos recuperados por varios agentes, el modelo asigna una probabilidad a cada uno y permite reordenar el top-30 antes de mostrar resultados, aprovechando la integracion de texto y grafo de conocimiento.
- Recomendacion secuencial en catalogos de videojuegos o instrumentos musicales: el modelo esta entrenado especificamente sobre Amazon Video Games, Amazon Musical Instruments y Steam, por lo que es adecuado para predecir la siguiente compra en esos dominios.
- Ensemble de recuperadores: cuando varios agentes proponen candidatos distintos, el decision model puede actuar como juez final incorporando la identidad del agente proponente como senal.
- Evaluacion de frameworks de recomendacion: util como componente de referencia en experimentos academicos que comparen arquitecturas secuenciales (SASRecF+, etc.) bajo el protocolo Decision4Rec.
- Filtrado de candidatos en produccion con latencia baja: al resolver la decision en un unico forward pass sobre 30 candidatos, encaja en etapas de reranking donde no se puede permitir generacion autoregresiva.
- Investigacion sobre Evidence Gap Law: permite reproducir los experimentos de la version 2 del paper, incluida la medicion de la pendiente de informacion anadida por decada de compras previas.
- Escenarios con grafo de conocimiento: dominios donde existan sentencias estructuradas sobre items (categorias, atributos, relaciones) que puedan inyectarse como contexto en la decision.

## Benchmarks y rendimiento

Resultados de NDCG@10 de Decision4Rec-Full (que usa el decision model de 9B entrenado sobre los 34.667 registros) frente a SASRecF+ en 10.000 usuarios reservados por dominio, con p de Holm corregida < 0,01 en todas las filas:

| Dominio | Referencia | NDCG@10 referencia | Decision4Rec-Full | Ganancia |
|---|---|---|---|---|
| Video Games | SASRecF+ | 0,0478 | 0,0608 | +27,2% |
| Musical Instr. | SASRecF+ | 0,0278 | 0,0375 | +34,8% |
| Steam | SASRecF+ | 0,0613 | 0,0649 | +6,0% |
| Industrial & Sci. (no usado en entrenamiento) | SASRecF+ | 0,0263 | 0,0326 | +23,9% |

En tres escenarios nunca vistos en entrenamiento las ganancias sobre la mejor referencia son +49,2% (CDs and Vinyl), +50,6% (Toys and Games) y +6,1% (Software).

Pendiente de la Evidence Gap Law (informacion anadida sobre log10(1 + compras previas del objetivo), en nats por decada, media de las tres semillas):

| | Video Games | Musical Instr. | Steam | Industrial & Sci. | ML-1M | ML-1M enr. | Pooled |
|---|---|---|---|---|---|---|---|
| Kev-9B (media 3 semillas) | -0,074 | -0,051 | -0,075 | -0,139 | +0,020 | +0,028 | -0,049 (p = 0,0001) |

La pendiente es negativa en dominios dispersos y positiva o plana en MovieLens-1M, donde la mayoria de objetivos son bien conocidos. No se publican resultados de benchmarks estandar de LLM (MMLU, HumanEval, GSM8K) porque el modelo no es un LLM generativo de uso general.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base Qwen3.5-9B-Base completo.
- VRAM estimada para el base en bf16: en torno a 18-20 GB solo para pesos, mas overhead de activaciones y contexto; en cuantizacion de 8 bits aproximadamente 10-12 GB y en 4 bits alrededor de 6-8 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: el autor entreno en una unica NVIDIA RTX 3090 (24 GB); para inferencia son adecuadas RTX 3090, RTX 4090, A100, H100 y, con cuantizacion agresiva, GPUs consumer de 8-12 GB.
- Cabe en GPU consumer: si, en RTX 3090/4090 sin cuantizar; en GPUs de 8-12 GB requeriria cuantizacion del base no documentada por el autor.
- Despliegue: el autor proporciona el servidor `kev.serve` (`uv run --extra serve python -m kev.serve --run m-polignano/decision4rec-kev-9b-all-seed1 --port 8009`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el modelo es un adaptador PEFT con cabeza pointer y no un modelo generativo estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo requirio unas 21 horas en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decision4rec-kev-9b-all-seed1 (este) | 9B base + LoRA rank-16 | no disponible | Reranking de 30 candidatos | Apache-2.0 (adaptador) | Hugging Face, 39 descargas |
| decision4rec-kev-9b-all (seed 0) | 9B base + LoRA rank-16 | no disponible | Reranking de 30 candidatos | Apache-2.0 (adaptador) | Hugging Face |
| jaredpalmer/kev-9b | 9B base + LoRA | no disponible | Decision model (punto de partida) | no disponible | Hugging Face |
| SASRecF+ (referencia del paper) | no disponible | no disponible | Recomendacion secuencial | no disponible | Referencia experimental |

La comparacion relevante es frente a SASRecF+, que obtiene NDCG@10 inferior en los cuatro dominios evaluados (ver seccion de benchmarks). Frente a las otras semillas y al adaptador de partida, la unica diferencia documentada es la semilla de entrenamiento; el resto de la receta es identica.

## Limitaciones y advertencias

- Entrenado sobre catalogos de productos y juegos en ingles; el rendimiento en otros idiomas o dominios no esta garantizado.
- En dominios densos con historiales largos (MovieLens) la ganancia es menor e incluso la pendiente de informacion anadida puede ser positiva o plana.
- Solo ordena los candidatos que recibe: no recupera items; necesita un pool de recuperadores previo.
- No es un LLM generativo: no soporta conversacion, tool calling ni razonamiento multi-paso.
- Riesgo de sobreajuste a los tres dominios de entrenamiento (Amazon Video Games, Amazon Musical Instruments y Steam); los resultados en dominios nuevos son variables (+49,2%, +50,6% y +6,1% en los tres escenarios no vistos).
- Los datos de entrenamiento provienen de datasets de investigacion publicos que no se redistribuyen con el modelo.
- La licencia Apache-2.0 cubre adaptador y cabeza, pero el modelo base Qwen3.5-9B-Base mantiene su propia licencia, que debe verificarse para uso comercial.
- No se documentan sesgos especificos ni tasas de alucinacion; al ser un clasificador, el riesgo principal es de calibracion y de sesgo en los catalogos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m-polignano/decision4rec-kev-9b-all-seed1
- Semilla 0: https://huggingface.co/m-polignano/decision4rec-kev-9b-all
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Adaptador de partida: https://huggingface.co/jaredpalmer/kev-9b
- Repositorio Decision4Rec: https://github.com/marcopoli/decision4rec
- Trainer Kev: https://github.com/jaredpalmer/kev
