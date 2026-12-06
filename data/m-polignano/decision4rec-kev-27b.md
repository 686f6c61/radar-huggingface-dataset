# m-polignano/decision4rec-kev-27b

## Resumen

Decision4Rec Kev-27B es un adaptador LoRA de rango 16 con una cabeza de puntero (pointer head) entrenado sobre el modelo base Qwen/Qwen3.8-27B, que se mantiene congelado. Lo desarrolla Marco Polignano y forma parte del framework Decision4Rec, un sistema de recomendación secuencial multi-agente en el que varios agentes proponen candidatos y un modelo de decisión lee el conjunto y asigna una probabilidad a cada uno en una sola pasada hacia delante. El modelo no genera texto: se usa como clasificador (pipeline text-classification) para reordenar los 30 mejores candidatos de un pool.

Su función concreta es la de "modelo de decisión" dentro del protocolo que el autor denomina System One: recibe el texto de cada ítem candidato, las declaraciones del grafo de conocimiento del escenario y los agentes que propusieron cada candidato, y devuelve una probabilidad por candidato. Esto lo hace relevante para pipelines de recomendación que ya disponen de un sistema de recuperación y necesitan una etapa de reranking precisa y barata en cómputo, ya que solo requiere una inferencia por consulta.

El checkpoint corresponde al bloque "Same 8,000 records" de la versión 2 del artículo, es decir, está entrenado sobre una muestra aleatoria fija de 8.000 registros de elección real, no sobre el conjunto completo de 34.667 registros que usan los modelos de decisión de 9B y 27B de los resultados principales. Esta distinción es importante para interpretar sus cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.8-27B, congelado) + adaptadores LoRA de rango 16 en todas las capas lineales + cabeza de puntero |
| Parametros totales | 27B (modelo base congelado); adaptadores y cabeza: no disponible con precision (repo de 0,5 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.8-27B) |
| Tipos de cuantizacion | no disponible (el repo publica safetensors del adaptador PEFT; no se listan cuantizaciones) |
| Idiomas soportados | no disponible (entrenado sobre catalogos de productos y juegos en ingles) |
| Licencia | Apache-2.0 para el adaptador y la cabeza; el modelo base conserva su propia licencia |
| Formato de pesos | safetensors (adaptador PEFT/LoRA + cabeza de puntero) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre Qwen/Qwen3.8-27B (revision 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0), que permanece congelado. Se entrenan adaptadores LoRA de rango 16 en todas las capas lineales junto con una cabeza de puntero que produce una probabilidad por candidato. El punto de partida es la release de adaptador de jaredpalmer/kev-27b (tag v1-lora) y su cabeza de puntero; la release actual de Kev-27B es un fine-tune completo sin adaptador del que partir, de ahí que se use la versión anterior como inicialización.

Los datos de entrenamiento son una muestra aleatoria fija de 8.000 registros (semilla 2026) extraída de los 34.667 registros de elección real utilizados para los modelos de 0,8B y 4B, procedentes de Amazon Video Games, Amazon Musical Instruments y Steam, evaluados sobre los 30 mejores candidatos del pool. El objetivo es la verosimilitud del ítem que el usuario realmente eligió después, sin usar salidas de ningún modelo comercial. La receta es una época, tasa de aprendizaje 2e-5, schedule one-cycle, micro-batch 1 con 8 pasos de acumulación (8 registros por paso), bf16 y gradient checkpointing, entrenado con Kev (kev.train, commit 84847f0) sobre una NVIDIA DGX Spark.

## Capacidades

- Reranking de candidatos: asigna una probabilidad a cada uno de los 30 mejores candidatos de un pool en una sola pasada hacia delante.
- Integración de señales heterogéneas: incorpora el texto del ítem, las declaraciones del grafo de conocimiento del escenario y la identidad de los agentes que propusieron cada candidato.
- Protocolo System One: responde a la pregunta `choice` del framework devolviendo una distribución de probabilidad sobre los candidatos.
- Clasificación de texto (pipeline text-classification) más que generación de texto libre.
- No realiza recuperación: solo ordena los candidatos que recibe.
- Capacidades multilingües: no disponible; el entrenamiento se limita a catálogos en inglés.
- Tool calling, agentes multi-paso, visión o audio: no disponible / no soportado según la información publicada.

## Casos de uso

- Reranking en motores de recomendación de e-commerce: dado un pool de candidatos generado por un sistema de recuperación (SASRec u otro), el modelo reordena los 30 mejores usando el grafo de conocimiento y las señales de los agentes, mejorando el NDCG@10 del sistema completo.
- Recomendación secuencial multi-agente: se integra como etapa de decisión final en el framework Decision4Rec, donde varios agentes proponen candidatos y este modelo resuelve la elección.
- Recomendación de videojuegos en tiendas digitales: entrenado sobre Steam y Amazon Video Games, es adecuado para reordenar catálogos de juegos con historiales de compra.
- Recomendación de instrumentos musicales: el modelo cubre el dominio de Amazon Musical Instruments, útil para tiendas especializadas con catálogos densos.
- Despliegue como servicio de inferencia dedicado: el autor documenta el arranque con `kev.serve` en un puerto concreto, lo que permite montarlo como microservicio de reranking detrás de un orquestador.
- Evaluación de sistemas de recomendación en investigación: sirve como modelo de decisión de referencia a 27B dentro de la tabla de tamaños del artículo, para comparar con las variantes de 0,8B, 4B y 9B sobre los mismos 8.000 registros.
- Generalización a dominios no vistos: el framework muestra ganancias en escenarios no vistos en entrenamiento (CDs and Vinyl, Toys and Games, Software), lo que permite usarlo como componente de decisión en catálogos nuevos con cautela.

## Benchmarks y rendimiento

Información añadida por el modelo a la lista del pool, en nats por elección, sobre 2.000 usuarios de test de desarrollo por escenario cuyo objetivo está entre los 30 candidatos:

| Escenario | Nats por elección |
|---|---|
| Video Games | 0,085 |
| Musical Instr. | 0,058 |
| Steam | 0,034 |
| Industrial & Sci. | 0,069 |
| ML-1M | 0,025 |
| ML-1M enr. | 0,027 |
| Media | 0,050 |

Resultados de desarrollo (versión 1), NDCG@10 sobre 2.000 usuarios de test por dominio, ranking sobre catálogo completo con leave-one-out:

| Sistema | Video Games | Musical Instr. | Steam | Industrial & Sci. |
|---|---|---|---|---|
| Mejor baseline entrenado | 0,0622 | 0,0370 | 0,0790 | 0,0310 |
| Pool y ranker residual, sin modelo de decisión | 0,0730 | 0,0468 | 0,0786 | 0,0386 |
| Con este modelo (fusionado) | 0,0789 | 0,0492 | 0,0831 | 0,0402 |

Confirmación del framework sobre usuarios reservados (versión 2, con el modelo de decisión de 9B entrenado sobre los 34.667 registros, no este checkpoint):

| Dominio | Referencia | NDCG@10 referencia | Decision4Rec-Full | Ganancia |
|---|---|---|---|---|
| Video Games | SASRecF+ | 0,0478 | 0,0608 | +27,2% |
| Musical Instr. | SASRecF+ | 0,0278 | 0,0375 | +34,8% |
| Steam | SASRecF+ | 0,0613 | 0,0649 | +6,0% |
| Industrial & Sci. (no visto en entrenamiento) | SASRecF+ | 0,0263 | 0,0326 | +23,9% |

En tres escenarios nunca vistos en entrenamiento las ganancias sobre la mejor referencia son +49,2% (CDs and Vinyl), +50,6% (Toys and Games) y +6,1% (Software).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Al tratarse de un adaptador sobre un modelo base de 27B, la inferencia requiere cargar el modelo base completo; en bf16 esto supone del orden de 54 GB de pesos, más el adaptador y la cabeza.
- GPU recomendadas: no disponible de forma explícita; el entrenamiento se realizó en una NVIDIA DGX Spark. Para inferencia en bf16 se necesitan GPUs de centro de datos con memoria suficiente (A100 80 GB, H100 80 GB o superiores).
- GPU de consumo: no disponible; un modelo base de 27B no cabe en GPUs de consumo de 24 GB sin cuantización, y la model card no documenta cuantizaciones del adaptador.
- Opciones de despliegue: el autor documenta `kev.serve` (`uv run --extra serve python -m kev.serve --run m-polignano/decision4rec-kev-27b --port 8009`) y el cliente `decision4rec run` con un fichero de configuración de backend (`configs/backends/kev-27B-rtm8k.yaml`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decision4rec-kev-27b (este) | 27B base + LoRA r16 | no disponible | 8.000 registros (semilla 2026) | Apache-2.0 (adaptador) | Hugging Face, 68 descargas |
| decision4rec-kev-9b-all | 9B base + LoRA | no disponible | 34.667 registros | no disponible | Hugging Face |
| decision4rec-kev-9b-all-seed1 / seed2 | 9B base + LoRA | no disponible | 34.667 registros, semillas 1 y 2 | no disponible | Hugging Face |
| Kev-27B (jaredpalmer) | 27B | no disponible | fine-tune completo | no disponible | Hugging Face |

La comparación de rendimiento entre estos checkpoints no está publicada de forma desagregada en la información disponible; la model card solo indica que los modelos de decisión de 9B y 27B de los resultados principales de la versión 2 se entrenan sobre los 34.667 registros y no son este checkpoint.

## Limitaciones y advertencias

- Entrenado sobre catálogos de productos y juegos en inglés; el rendimiento en otros idiomas no está documentado.
- En dominios densos con historiales largos (MovieLens) la ganancia es menor: 0,025 nats por elección frente a 0,085 en Video Games.
- Los resultados de desarrollo de la versión 1 provienen de los usuarios usados para diseñar el sistema; la confirmación sobre usuarios reservados corresponde a la versión 2 y al modelo de 9B, no a este checkpoint.
- El modelo ordena candidatos pero no recupera: sin un pool de recuperación previo no aporta valor.
- Riesgo de alucinación: al ser un clasificador sobre candidatos dados, el riesgo se traduce en asignar probabilidad alta a ítems irrelevantes del pool, no en generar contenido ficticio.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre catálogos de Amazon y Steam, puede heredar los sesgos de popularidad de esas plataformas.
- Licencia: el adaptador y la cabeza son Apache-2.0, pero el modelo base Qwen/Qwen3.8-27B conserva su propia licencia, que debe verificarse para uso comercial.
- Los datos de entrenamiento provienen de conjuntos de investigación públicos que no se redistribuyen en el repo.
- El repo ocupa 0,5 GB, coherente con un adaptador y una cabeza, no con pesos completos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m-polignano/decision4rec-kev-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Release de partida (adaptador): https://huggingface.co/jaredpalmer/kev-27b
- Repositorio del framework: https://github.com/marcopoli/decision4rec
- Entrenador Kev: https://github.com/jaredpalmer/kev
- Modelo de decisión de 9B con todos los registros: https://huggingface.co/m-polignano/decision4rec-kev-9b-all
- Variante semilla 1: https://huggingface.co/m-polignano/decision4rec-kev-9b-all-seed1
- Variante semilla 2: https://huggingface.co/m-polignano/decision4rec-kev-9b-all-seed2
