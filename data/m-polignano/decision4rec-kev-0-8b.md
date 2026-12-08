# m-polignano/decision4rec-kev-0.8b

## Resumen

Decision4Rec Kev-0.8B es un adaptador LoRA de tipo "decision model" entrenado sobre el modelo base Qwen/Qwen3.5-0.8B-Base congelado. Lo desarrolla m-polignano (Marco Polignano y colaboradores) en el marco del proyecto Decision4Rec, una arquitectura de recomendacion secuencial multi-agente. El modelo no genera texto libre: recibe los 30 mejores candidatos de un pool multi-agente, junto con el texto de los items, las sentencias del grafo de conocimiento del escenario y los agentes que encontraron cada candidato, y devuelve una probabilidad por candidato en un unico forward pass (protocolo "System One", pregunta de tipo `choice`).

Se trata de un componente de reranking dentro de un sistema mayor: Decision4Rec-Full. Su funcion es fusionar la evidencia del pool con la probabilidad aprendida del modelo de decision para reordenar los candidatos. El modelo esta pensado para recomendacion secuencial (prediccion de la siguiente compra) en catalogos de productos y videojuegos, y se distribuye como adaptador PEFT (rank-16 LoRA sobre todas las capas lineales mas una cabeza pointer) de apenas 0,1 GB.

Es relevante porque demuestra que un modelo de 0,8B parametros, entrenado solo con elecciones reales de usuarios y sin salidas de modelos comerciales, puede aportar informacion util sobre un pool de candidatos ya filtrado, con ganancias medibles en NDCG@10 en dominios dispersos y con un patron claro de rendimiento decreciente a medida que crece la evidencia sobre el item objetivo (la denominada "Evidence Gap Law" del articulo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B-Base congelado) con adaptadores LoRA rank-16 y cabeza pointer |
| Parametros totales | no disponible (modelo base de 0,8B; el adaptador y la cabeza son adicionales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | estados de hasta 1.792 tokens durante el entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre catalogos de productos en ingles) |
| Licencia | apache-2.0 para adaptador y cabeza; el modelo base conserva su licencia propia (Qwen3.5) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base en la revision `dc7cdfe2ee4154fa7e30f5b51ca41bfa40174e68`, que permanece congelado. Sobre el se entrenan adaptadores LoRA de rango 16 en todas las capas lineales, mas una cabeza pointer que produce una probabilidad por cada candidato del pool. La entrada es una peticion construida por Decision4Rec: un estado con el historial del usuario y las sentencias del grafo de conocimiento, seguido de una unica pregunta de eleccion con los candidatos y sus lineas de "encontrado por" (que agentes del pool propusieron cada uno). El modelo devuelve una probabilidad por candidato en un solo forward pass.

El entrenamiento usa 34.667 elecciones reales de usuarios de Amazon Video Games, Amazon Musical Instruments y Steam, evaluadas sobre los 30 mejores candidatos del pool (se descartaron 480 registros mas largos). El objetivo es la verosimilitud del item que el usuario realmente eligio despues, sin usar salidas de ningun modelo comercial. La receta es una epoca, learning rate 1e-4, schedule one-cycle, micro-batch de 8 (8 registros por paso), autocast bf16, gradient checkpointing y estados de hasta 1.792 tokens. El entrenamiento se realizo con el trainer `kev.train` de Kev (commit 84847f0).

## Capacidades

- Clasificacion y ranking de candidatos: devuelve una probabilidad por candidato en un unico forward pass, no genera texto.
- Reranking de un pool multi-agente de 30 candidatos, incorporando el texto de los items y las sentencias del grafo de conocimiento del escenario.
- Integracion de metadatos de procedencia: usa las lineas de "encontrado por" para saber que agente propuso cada candidato.
- Recomendacion secuencial: modela la siguiente eleccion del usuario a partir de su historial.
- Protocolo "System One" con pregunta de tipo `choice`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad propia; es un componente dentro de un sistema multi-agente.
- Capacidades multilingues: no disponible; el entrenamiento se hizo sobre catalogos en ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Reranking de recomendaciones en e-commerce: dado un pool de 30 candidatos generados por varios agentes (recuperadores, filtros, modelos de ranking), el modelo reordena los candidatos combinando la evidencia del pool con la probabilidad aprendida. Es adecuado porque su salida es directamente una probabilidad por candidato, sin coste de generacion de texto.
- Prediccion de la siguiente compra en catalogos de videojuegos y productos musicales: el modelo se entrena especificamente sobre elecciones reales de Amazon Video Games, Amazon Musical Instruments y Steam, por lo que encaja en dominios con historiales dispersos donde la evidencia sobre el item objetivo es escasa.
- Fusion con un ranker residual: en la arquitectura Decision4Rec-Full, la salida del modelo se fusiona con el ranking del pool y un ranker residual; se usaria como una senal mas dentro de un pipeline de ranking de dos etapas.
- Escenarios con grafo de conocimiento: cuando el catalogo dispone de sentencias estructuradas (atributos, relaciones), el modelo las incorpora al estado y puede aprovechar esa evidencia adicional para desambiguar candidatos.
- Sistemas de recomendacion con restricciones de coste: al ser un adaptador de 0,1 GB sobre un modelo de 0,8B, permite desplegar un paso de decision sin invocar modelos grandes, lo que reduce latencia y coste frente a alternativas de mayor tamano.
- Evaluacion e investigacion en recomendacion secuencial: sirve como bloque reproducible para comparar arquitecturas de decision sobre pools multi-agente, con receta de entrenamiento y datos documentados.

## Benchmarks y rendimiento

Informacion anadida por este modelo a la lista del pool, en nats por eleccion, sobre 2.000 usuarios de test de desarrollo por escenario cuyo objetivo esta entre los 30 candidatos:

| | Video Games | Musical Instr. | Steam | Industrial & Sci. | ML-1M | ML-1M enr. | Media |
|---|---|---|---|---|---|---|---|
| este modelo | 0,049 | 0,013 | 0,023 | 0,041 | 0,000 | 0,006 | 0,022 |

Pendiente de la informacion anadida sobre log10(1 + compras previas del objetivo), en nats por cada factor diez (Evidence Gap Law):

| | Video Games | Musical Instr. | Steam | Industrial & Sci. | ML-1M | ML-1M enr. | Agrupado |
|---|---|---|---|---|---|---|---|
| este modelo | -0,015 | -0,008 | -0,029 | -0,073 | -0,001 | +0,007 | -0,020 (p = 0,0012) |

Resultados de desarrollo (version 1), NDCG@10 de Decision4Rec-Full sobre 2.000 usuarios de test de desarrollo por dominio (ranking sobre catalogo completo, leave-one-out). Industrial and Scientific nunca se vio en entrenamiento:

| Sistema | Video Games | Musical Instr. | Steam | Industrial & Sci. |
|---|---|---|---|---|
| mejor baseline entrenado | 0,0622 | 0,0370 | 0,0790 | 0,0310 |
| pool y ranker residual, sin modelo de decision | 0,0730 | 0,0468 | 0,0786 | 0,0386 |
| con este modelo (fusionado) | 0,0741 | 0,0467 | 0,0802 | 0,0401 |

Confirmacion del marco sobre usuarios frescos (cifras principales de la version 2, con el modelo de decision de 9B entrenado sobre los 34.667 registros; NDCG@10 sobre 10.000 usuarios reservados por dominio, p de Holm corregida < 0,01 en todas las filas):

| Dominio | Referencia | NDCG@10 referencia | Decision4Rec-Full | Ganancia |
|---|---|---|---|---|
| Video Games | SASRecF+ | 0,0478 | 0,0608 | +27,2% |
| Musical Instr. | SASRecF+ | 0,0278 | 0,0375 | +34,8% |
| Steam | SASRecF+ | 0,0613 | 0,0649 | +6,0% |
| Industrial & Sci. (nunca en entrenamiento) | SASRecF+ | 0,0263 | 0,0326 | +23,9% |

En tres escenarios nunca vistos en entrenamiento las ganancias sobre la mejor referencia son +49,2% (CDs and Vinyl), +50,6% (Toys and Games) y +6,1% (Software).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo base de 0,8B en bf16 ocupa aproximadamente 1,6 GB de pesos; el adaptador LoRA y la cabeza anaden una fraccion minima (el repo completo pesa 0,1 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo cabe con holgura en GPUs de consumo, pero no se documentan modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base, aunque no se confirma en la model card.
- Opciones de despliegue: servidor propio de Kev (`python -m kev.serve --run m-polignano/decision4rec-kev-0.8b --port 8009`), invocado desde Decision4Rec con un backend `kev-0.8b-rtm.yaml`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos de decision o reranking en la informacion disponible. La model card solo compara el sistema completo Decision4Rec-Full frente a baselines de recomendacion secuencial (SASRecF+ y otros baselines entrenados), no este adaptador de forma aislada.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision4Rec Kev-0.8B | base 0,8B + LoRA | 1.792 tokens de estado | Reranking/decision sobre pool de 30 candidatos | apache-2.0 (adaptador) | Hugging Face, preview privada |
| SASRecF+ | no disponible | no disponible | Recomendacion secuencial | no disponible | Referencia del articulo |
| Modelo de decision de 9B de Decision4Rec | 9B | no disponible | Reranking/decision | no disponible | Uso interno en el articulo |

## Limitaciones y advertencias

- Entrenado sobre catalogos de productos y videojuegos en ingles; el rendimiento en otros idiomas o dominios no esta documentado.
- En dominios densos con historiales largos (MovieLens-1M) la ganancia es practicamente nula (0,000 nats por eleccion en ML-1M).
- La informacion anadida decrece a medida que crece la evidencia sobre el item objetivo (pendiente agrupada de -0,020 nats por factor diez, p = 0,0012); en escenarios con mucho historial previo el modelo aporta poco.
- Solo ordena los candidatos que recibe: no recupera items del catalogo.
- Los resultados de desarrollo de la version 1 provienen de los usuarios usados para disenar el sistema; la confirmacion sobre usuarios reservados se presenta en la seccion de la version 2 y corresponde al modelo de 9B, no a este adaptador de 0,8B.
- Espera las peticiones construidas por Decision4Rec (estado con historial y sentencias, pregunta de eleccion con candidatos y lineas de "encontrado por"); otras peticiones funcionan pero no formaron parte del entrenamiento.
- El modelo base Qwen3.5 conserva su propia licencia, distinta de la Apache-2.0 del adaptador; hay que verificar ambas para uso comercial.
- Los datos de entrenamiento provienen de datasets de investigacion publicos que no se redistribuyen con el modelo.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, aunque al ser un clasificador de candidatos el riesgo de generar contenido inventado es bajo por diseno.
- Estado del modelo: preview privada que se hara publica con el articulo; puede cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m-polignano/decision4rec-kev-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Adaptador de partida: https://huggingface.co/jaredpalmer/kev-0.8b
- Repositorio Decision4Rec: https://github.com/marcopoli/decision4rec
- Repositorio Kev: https://github.com/jaredpalmer/kev
