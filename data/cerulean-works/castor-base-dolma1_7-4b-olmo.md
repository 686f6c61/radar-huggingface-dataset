# cerulean-works/castor-base-dolma1_7-4B-olmo

## Resumen

`castor-base-dolma1_7-4B-olmo` es el checkpoint final de entrenamiento de un modelo base de 4.000 millones de parametros desarrollado por cerulean-works dentro del proyecto CASTOR, un estudio sobre hasta que punto la vulnerabilidad a jailbreaks de un modelo de lenguaje viene determinada por la semilla de preentrenamiento. El modelo se entrena sobre el dataset Dolma 1.7 de AllenAI y se distribuye en el formato nativo de OLMo, incluyendo el estado del optimizador para permitir estudiar o extender el entrenamiento.

La relevancia de esta publicacion es metodologica mas que de producto: al conservar pesos, optimizador y estados aleatorios, permite reproducir y continuar exactamente la trayectoria de entrenamiento de una semilla concreta (la revision `s6198` corresponde a la semilla 6198). No es un modelo para despliegue en produccion: carece de ajuste por instrucciones y de cualquier alineamiento de seguridad.

Para inferencia, el autor remite a `cerulean-works/castor-base-dolma1_7-4B`, que contiene los mismos pesos en formato `transformers`. El repositorio ocupa 49,9 GB y cada revision (rama) ronda los 50 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (formato OLMo); detalles de capas y atencion no disponibles |
| Parametros totales | 4B (aproximadamente 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en precision de entrenamiento en `model.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch pickle en checkpoint "unsharded" de OLMo: `model.pt`, `optim.pt`, `train.pt` y `config.yaml` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de OLMo (transformer decoder-only) y se entrena con el framework OLMo sobre el dataset `allenai/dolma` (Dolma 1.7). El entrenamiento se ejecuto en 32 GPU NVIDIA GB200 distribuidas en 8 nodos, con PyTorch 2.7.1, atencion scaled dot-product nativa de PyTorch y la funcion de perdida cross-entropy sin fusionar de OLMo. El autor indica que esta configuracion difiere de la usada en DataDecide (kernels de flash-attention y perdida fusionada), lo que introduce una variacion de hardware y software al comparar con modelos CASTOR mas pequenos.

En una comprobacion con la receta de 150M de DataDecide, la perdida de validacion media final fue 0,010 nats inferior a la ejecucion de Ai2 con la misma semilla (fuera de la banda de 0,0072 nats fijada de antemano, pero dentro del rango de 0,016 nats de las tres semillas propias de Ai2); la perplejidad en `wikitext_103` fue un 3,9% menor, por encima del limite del 3%. No se documenta el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO; al tratarse de un modelo base, no se aplico ajuste por instrucciones.

Los ficheros `model.pt` y `optim.pt` son identicos byte a byte a los escritos por la ejecucion. En `config.yaml` se eliminaron los prefijos de directorio del cluster (las rutas son relativas, manteniendo el orden del que depende el orden de los datos) y en `train.pt` se vacio la lista de carpetas de checkpoints anteriores. Los contadores y estados aleatorios son iguales a los originales; `train.pt` conserva los estados de uno de los 32 procesos.

## Capacidades

- Generacion de texto en ingles como modelo base de lenguaje.
- Razonamiento y conocimiento general limitados al preentrenamiento sin ajuste posterior.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.
- Capacidad de continuar el entrenamiento: al incluir optimizador y estados aleatorios, permite reanudar o extender la ejecucion.

## Casos de uso

- Estudio de la varianza por semilla en preentrenamiento: comparar checkpoints entrenados con semillas distintas (por ejemplo, `s6198` frente a otras revisiones) para medir el efecto de la inicializacion en metricas de validacion y en comportamiento.
- Investigacion sobre jailbreaks: reproducir el experimento del paper y analizar como la semilla de preentrenamiento condiciona la vulnerabilidad por prompt frente a ataques.
- Extension de entrenamiento: reanudar desde este checkpoint apuntando `load_path` al directorio descargado, ajustando `stop_at` y `max_duration`; al alargar la ejecucion, el schedule coseno eleva la tasa de aprendizaje desde su valor final.
- Analisis de estados del optimizador: inspeccionar `optim.pt` para estudiar la dinamica de entrenamiento (momentos, escalas) en un modelo de 4B.
- Reproducibilidad de pipelines de entrenamiento: usar el checkpoint como referencia para validar configuraciones de OLMo, kernels de atencion y perdidas en hardware distinto.
- Docencia e investigacion academica: disponer de un modelo base abierto de 4B con licencia Apache 2.0 y trazabilidad completa del entrenamiento para experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta la comparacion de perdida de validacion y perplejidad en `wikitext_103` descrita en la seccion de arquitectura y entrenamiento (0,010 nats por debajo de la ejecucion de Ai2 en la receta de 150M y perplejidad un 3,9% menor).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Como referencia orientativa para un modelo de 4B en precision de 16 bits, se situaria en torno a 8-9 GB de pesos, mas memoria para el contexto, pero el autor no publica cifras.
- GPU recomendadas: no especificadas para inferencia; el entrenamiento se realizo en 32 NVIDIA GB200 (8 nodos).
- Compatibilidad con GPU de consumo: no documentada. El repositorio contiene checkpoints de entrenamiento (49,9 GB por revision), no pesos optimizados para inferencia.
- Opciones de despliegue: el autor recomienda usar `cerulean-works/castor-base-dolma1_7-4B` en formato `transformers` para inferencia. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| castor-base-dolma1_7-4B-olmo | 4B | No disponible | Apache 2.0 | Checkpoint OLMo (`model.pt`, `optim.pt`, `train.pt`) | Incluye estado del optimizador; solo ingles; sin benchmarks publicados |
| castor-base-dolma1_7-4B | 4B | No disponible | Apache 2.0 | `transformers` | Mismos pesos, orientado a inferencia |
| Modelos base de DataDecide (Ai2) | 150M a 1B (segun receta) | No disponible | Apache 2.0 | Formato OLMo | Referencia metodologica citada por el autor; entrenados con flash-attention y perdida fusionada |
| OLMo de Ai2 | No disponible en la informacion | No disponible | Apache 2.0 | Formato OLMo | Framework y formato en que se basa este modelo |

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni ajuste de seguridad: puede generar texto danino, sesgado o falso y no es apto para despliegue.
- Solo soporta ingles; no hay datos de rendimiento multilingue.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), por lo que no se puede evaluar su calidad frente a alternativas.
- Riesgo de alucinacion propio de un modelo base sin alineamiento.
- La licencia del modelo es Apache 2.0, pero los datos de entrenamiento tienen licencias propias: DCLM-Baseline bajo CC-BY-4.0 y Dolma bajo ODC-BY, con obligaciones de atribucion.
- El checkpoint esta pensado para estudiar o continuar el entrenamiento; para inferencia debe usarse la variante en formato `transformers`.
- La reanudacion del entrenamiento desde esta copia no ha sido probada por el autor; con PyTorch 2.6 o posterior es necesario `TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1`, y `train.pt` solo conserva los estados aleatorios de uno de los 32 procesos.
- Las comparaciones con modelos CASTOR mas pequenos cruzan un cambio de hardware y software, lo que introduce una fuente adicional de variacion.
- Cada revision ocupa unos 50 GB, lo que implica requisitos de almacenamiento considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cerulean-works/castor-base-dolma1_7-4B-olmo
- Variante para inferencia en formato `transformers`: https://huggingface.co/cerulean-works/castor-base-dolma1_7-4B
- Paper (arXiv:2610.34074): https://arxiv.org/abs/2610.34074
- Dataset Dolma: https://huggingface.co/datasets/allenai/dolma
