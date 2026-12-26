# flaitenberger/lr-jepa

## Resumen

LR-JEPA (Language-Reasoning JEPA) es un conjunto de checkpoints entrenados para el articulo *Language-Reasoning JEPA: A Latent World Model for Planning over Language*, de Filipe Laitenberger, Patrick Haller y Alan Akbik, presentado en ICLR 2027. Se trata de un modelo del mundo en espacio latente (JEPA, *Joint Embedding Predictive Architecture*) orientado a la planificacion y el razonamiento sobre secuencias de lenguaje, entrenado desde cero sobre dos familias de problemas sinteticos: FSA (aplicacion de reglas) e iGSM (aritmetica modulo 23).

El repositorio de Hugging Face contiene 124 ficheros (7,2 GB; 7,7 GB de tamano total de repo) con un checkpoint `.pt` por modelo y semilla, incluyendo variantes con cabeza TD, cabeza de ranking, ablaciones, modelos mayores (20M, 50M y 90M) y lineas base de lenguaje a nivel de token. Todo el codigo de entrenamiento y evaluacion vive en el repositorio de GitHub del proyecto.

Su relevancia es metodologica: propone evaluar modelos del mundo latentes como planificadores sobre lenguaje, con busqueda tipo ICEM sobre el modelo aprendido, en lugar de generar directamente la respuesta token a token. La licencia MIT facilita la reproduccion de los experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (modelo del mundo en espacio latente) para planificacion sobre lenguaje; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | No disponible de forma agregada; la model card menciona variantes de 20M, 50M y 90M para `fsa_ranking` y `fsa_lm` |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt`; no se mencionan GGUF, AWQ ni similares) |
| Idiomas soportados | No disponible (entrenamiento sobre problemas sinteticos FSA e iGSM) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), un fichero por modelo y semilla; incluye pesos, configuracion y numero de pasos de entrenamiento; `SHA256SUMS` con checksums |

## Arquitectura y entrenamiento

LR-JEPA es una arquitectura del tipo JEPA: aprende un modelo del mundo en espacio latente y planifica sobre ese espacio en lugar de predecir tokens. El repositorio incluye variantes con cabeza TD (aprendizaje por diferencias temporales hacia el objetivo), cabeza de ranking, y ablaciones (`no_sigreg`, `no_prediction`, y variantes de la cabeza de ranking). Tambien se publican cabezas TD montadas sobre un modelo del mundo congelado, entrenado o aleatorio, para aislar el efecto del modelo aprendido.

El entrenamiento se realiza desde cero sobre dos familias de problemas sinteticos: FSA, consistente en aplicacion de reglas, e iGSM, aritmetica modulo 23. Se publican varios modelos por semilla (7 semillas para `fsa_lrjepa` e `igsm_lrjepa`, 3 para la mayoria del resto), lo que permite medir varianza entre ejecuciones. No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Razonamiento y planificacion sobre problemas de aplicacion de reglas (FSA) y aritmetica modular (iGSM).
- Planificacion por busqueda en el espacio latente: la evaluacion usa busqueda ICEM con profundidad y numero de pasos configurables (`--search icem --depth 4 --steps 11 16`).
- Modelado del mundo con prediccion de distancia al objetivo (variantes `_td`) y con cabeza de ranking.
- Evaluacion comparativa frente a lineas base de lenguaje a nivel de token (`fsa_lm`, `igsm_lm` y sus versiones de 20M, 50M y 90M) y frente a un modelo del mundo semantico (`fsa_semantic_world_model`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni multilingues.

## Casos de uso

- Investigacion en modelos del mundo latentes: reproduccion de los experimentos del articulo de ICLR 2027 ejecutando `lrjepa.planning.evaluate` con los checkpoints publicados y las semillas indicadas.
- Estudio de planificacion por busqueda en espacio latente: uso de la busqueda ICEM con distintas profundidades (`--depth`) y presupuestos de pasos para medir escalado de la planificacion.
- Analisis de ablaciones: comparacion sistematica de `no_sigreg`, `no_prediction` y variantes de cabeza de ranking con las versiones completas para identificar que componentes aportan capacidad de planificacion.
- Evaluacion de cabezas TD sobre modelos congelados: uso de `fsa_td_on_frozen_lrjepa` y `fsa_td_on_frozen_random` para medir la contribucion del modelo del mundo frente a una cabeza entrenada sobre representaciones aleatorias.
- Linea base para experimentos propios: los modelos `fsa_lm` e `igsm_lm` (incluidas las versiones de 20M, 50M y 90M) sirven como referencia de modelos de lenguaje a nivel de token sobre los mismos problemas sinteticos.
- Reproduccion de resultados con control de varianza: las multiples semillas por modelo permiten estimar intervalos de confianza en tareas de FSA y iGSM antes de publicar resultados comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe los comandos de evaluacion (`lrjepa.planning.evaluate`, `lrjepa.baselines.token_lm eval`, `lrjepa.baselines.semantic_world_model eval`) y los parametros de busqueda, pero no incluye tablas de metricas.

## Requisitos de hardware

- El repo completo ocupa 7,7 GB (124 ficheros, 7,2 GB de checkpoints); conviene descargar solo las variantes necesarias con `hf download --include`.
- No se proporciona el tamano exacto de cada checkpoint ni los parametros de la variante base; las variantes `fsa_ranking_20m`, `fsa_ranking_50m` y `fsa_ranking_90m` sugieren ordenes de magnitud de 20M, 50M y 90M parametros para esas configuraciones, lo que permite inferencia en GPU de consumo, aunque no se confirma en la informacion disponible.
- VRAM estimada: no disponible.
- GPU recomendadas: no disponible.
- Opciones de despliegue documentadas: carga directa en PyTorch mediante `lrjepa.training.build.load_checkpoint`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LR-JEPA (`fsa_lrjepa`, `igsm_lrjepa` y variantes) | No disponible (variantes de 20M, 50M y 90M en `fsa_ranking` y `fsa_lm`) | No disponible | JEPA con planificacion en espacio latente sobre problemas sinteticos | MIT | Hugging Face `flaitenberger/lr-jepa` y GitHub `Thiggel/lr-jepa` |
| `fsa_lm` / `igsm_lm` (linea base del mismo repo) | Variantes de 20M, 50M y 90M | No disponible | Modelo de lenguaje a nivel de token sobre los mismos problemas | MIT | Mismo repositorio |
| `fsa_semantic_world_model` (linea base del mismo repo) | No disponible | No disponible | Modelo del mundo semantico | MIT | Mismo repositorio |
| Otros modelos del mundo JEPA | No disponible en la informacion proporcionada | No disponible | JEPA | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente desde cero sobre dos familias de problemas sinteticos (FSA e iGSM, aritmetica modulo 23): no hay evidencia en la informacion disponible de generalizacion a lenguaje natural, dominios abiertos ni tareas fuera de esas familias.
- No se documentan idiomas soportados ni capacidades multilingues.
- No se publican benchmarks ni metricas de rendimiento en la model card: el rendimiento debe medirse reproduciendo la evaluacion del repositorio.
- No se documenta la longitud de contexto, los datos de entrenamiento ni si hubo RLHF o DPO.
- El repositorio contiene muchas variantes y semillas (124 ficheros): es facil cargar por error un checkpoint de ablacion en lugar del modelo principal; comprobar los nombres en la tabla de ficheros de la model card.
- La licencia es MIT, permisiva para uso comercial, pero los checkpoints estan orientados a investigacion sobre planificacion; no incluyen pipeline ni tarjetas de inferencia estandar.
- No hay evidencia de soporte de tool calling ni de integracion con frameworks de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/flaitenberger/lr-jepa
- Repositorio de codigo: https://github.com/Thiggel/lr-jepa
- Articulo: *Language-Reasoning JEPA: A Latent World Model for Planning over Language*, Filipe Laitenberger, Patrick Haller y Alan Akbik, ICLR 2027 (enlace al paper no disponible en la informacion proporcionada)
