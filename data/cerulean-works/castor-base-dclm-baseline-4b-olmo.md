# cerulean-works/castor-base-dclm-baseline-4B-olmo

## Resumen

`castor-base-dclm-baseline-4B-olmo` es el checkpoint final de entrenamiento de un modelo base de 4.000 millones de parametros producido por el proyecto CASTOR (cerulean-works), un estudio sobre cuanto de la vulnerabilidad a jailbreaks por prompt determina la semilla de preentrenamiento. Se publica en el formato nativo de OLMo, con estado del optimizador incluido, para permitir el estudio del estado de entrenamiento o la extension del mismo.

El modelo se entrena sobre el dataset DCLM-Baseline 1.0 y forma parte de la familia de "seed twins" de CASTOR: ejecuciones identicas salvo por la semilla aleatoria, pensadas para aislar el efecto de la aleatoriedad del preentrenamiento. No es un modelo para despliegue: carece de ajuste por instrucciones y de ajuste de seguridad.

Para inferencia, el autor remite a `cerulean-works/castor-base-dclm-baseline-4B`, que contiene los mismos pesos en formato `transformers`. El repositorio ocupa 149,8 GB y se organiza en revisiones (ramas) de unos 50 GB cada una, una por ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (formato OLMo); detalles de capas y atencion no disponibles |
| Parametros totales | 4B (aproximadamente 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint de entrenamiento en precision completa; no se publican variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch pickles sin shardear (`model.pt`, `optim.pt`, `train.pt`) generados por OLMo; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de OLMo (transformer decoder-only) y se entrena con el framework OLMo sobre el dataset `mlfoundations/dclm-baseline-1.0`. El entrenamiento se realizo en 32 GPU NVIDIA GB200 (8 nodos) con PyTorch 2.7.1, usando la atencion scaled dot-product de PyTorch y la perdida cross-entropy sin fusionar de OLMo, en lugar de los kernels de flash-attention y la perdida fusionada empleados en DataDecide. El numero de tokens de entrenamiento no se indica en la informacion disponible.

El checkpoint incluye el estado del optimizador (`optim.pt`) y los estados aleatorios de Python y NumPy (`train.pt`), lo que permite reanudar o extender el entrenamiento. La ejecucion esta completa en este paso: con el `config.yaml` tal cual, OLMo daria un paso mas y se detendria; para continuar hay que apuntar `load_path` al directorio descargado, ajustar las rutas de datos y guardado, y elevar `stop_at` y `max_duration` (el schedule coseno toma su longitud de `max_duration`, por lo que una ejecucion mas larga tambien eleva el learning rate desde su valor final). El autor advierte de que no ha probado una reanudacion desde esta copia y que las ejecuciones usaron 32 procesos, mientras `train.pt` conserva los estados aleatorios de solo uno de ellos.

Como control de calidad del setup, en una comprobacion con la receta de 150M de DataDecide la perdida de validacion media final quedo 0,010 nats por debajo de la ejecucion de Ai2 con la misma semilla (fuera de la banda de 0,0072 fijada de antemano, pero dentro del rango de 0,016 de las tres semillas propias de Ai2), y la perplejidad en `wikitext_103` fue un 3,9% inferior, por encima del limite del 3%. Por ello, las comparaciones entre los modelos de 4B y los modelos CASTOR mas pequenos cruzan tambien un cambio de hardware y software.

## Capacidades

- Generacion de texto en ingles como modelo base de lenguaje.
- Razonamiento y conocimiento general derivados del preentrenamiento (sin ajuste por instrucciones).
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso guiado.
- Capacidades multilingues limitadas al ingles.
- Sin modo de razonamiento explicito, vision, audio ni otras modalidades.
- Utilidad principal: servir como objeto de estudio de la aleatoriedad del preentrenamiento y como punto de partida para extender el entrenamiento.

## Casos de uso

- Estudio de la aleatoriedad del preentrenamiento: comparar este checkpoint con sus "seed twins" (misma receta, distinta semilla) para medir cuanto de la vulnerabilidad a jailbreaks por prompt depende de la semilla inicial.
- Analisis de estados de entrenamiento: cargar `optim.pt` y `train.pt` para inspeccionar el estado del optimizador y los estados aleatorios en el paso final.
- Extension del entrenamiento: reanudar desde este checkpoint ajustando `load_path`, `stop_at` y `max_duration` para continuar el preentrenamiento con mas datos o pasos.
- Investigacion sobre efectos del cambio de hardware/software: usar el checkpoint como referencia para estudiar como difieren las ejecuciones entre kernels de atencion y perdidas fusionadas frente a no fusionadas.
- Fine-tuning posterior comparativo: aplicar el mismo ajuste (por ejemplo, SFT o DPO) a varios seed twins y medir la variabilidad resultante en tareas downstream.
- Punto de partida para modelos de investigacion en seguridad: analizar la relacion entre semilla de preentrenamiento y comportamiento ante prompts adversarios, sin uso en produccion.
- Referencia de reproducibilidad: validar recetas de entrenamiento replicando la configuracion de OLMo y comparando perdidas de validacion con las reportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de rendimiento es la comprobacion del setup con la receta de 150M de DataDecide: perdida de validacion media final 0,010 nats por debajo de la ejecucion de Ai2 con la misma semilla, y perplejidad en `wikitext_103` un 3,9% inferior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, un modelo de 4B en precision completa (fp32) requiere del orden de 16 GB solo para pesos, y en bf16/fp16 unos 8 GB, mas memoria para el contexto.
- GPU recomendadas: no se indica ninguna para inferencia; el entrenamiento se realizo en 32 NVIDIA GB200 (8 nodos).
- Cabe en GPU consumer: no confirmado en la informacion disponible; en bf16 un 4B es compatible con GPU de 16-24 GB, pero no se han publicado variantes cuantizadas ni instrucciones de despliegue.
- Opciones de despliegue: el checkpoint esta en formato OLMo (pickles de PyTorch), no en safetensors ni GGUF, por lo que no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversion; para inferencia el autor remite a `cerulean-works/castor-base-dclm-baseline-4B` en formato `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| castor-base-dclm-baseline-4B-olmo | 4B | No disponible | Sin benchmarks publicados | Apache 2.0 | Checkpoint OLMo con optimizador; inferencia via `castor-base-dclm-baseline-4B` |
| castor-base-dclm-baseline-4B | 4B | No disponible | Sin benchmarks publicados | Apache 2.0 | Mismos pesos en formato `transformers` |
| DataDecide base models (Ai2) | 150M a 1B (segun receta) | No disponible | Perdidas de validacion reportadas en DataDecide | Apache 2.0 | Formato `transformers` |
| OLMo (Ai2) | Distintos tamanos | No disponible | Si, en publicaciones de Ai2 | Apache 2.0 | Formato OLMo y `transformers` |

La comparativa directa mas relevante es con los propios seed twins de CASTOR y con los modelos base de DataDecide, dado que comparten receta de datos (DCLM-Baseline) y licencia. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni ajuste de seguridad: puede producir texto danino, sesgado o falso, y no es adecuado para despliegue.
- Riesgo de alucinacion alto al no haber pasado por SFT/RLHF.
- Solo soporta ingles.
- Longitud de contexto no documentada.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datos de entrenamiento tienen sus propias licencias (DCLM-Baseline bajo CC-BY-4.0 y Dolma bajo ODC-BY), que deben respetarse.
- El checkpoint esta en formato OLMo (pickles de PyTorch), no en safetensors; cargarlo requiere `torch.load` y, con PyTorch 2.6 o posterior, `TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1` para `train.pt` (que necesita `weights_only=False`).
- La reanudacion del entrenamiento desde esta copia no ha sido probada por el autor, y `train.pt` solo conserva los estados aleatorios de uno de los 32 procesos.
- Las comparaciones con modelos CASTOR mas pequenos cruzan un cambio de hardware y software, lo que introduce una variable adicional.
- Repositorio de 149,8 GB con una revision por ejecucion (unos 50 GB cada una); `main` solo contiene la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cerulean-works/castor-base-dclm-baseline-4B-olmo
- Version para inferencia en formato `transformers`: https://huggingface.co/cerulean-works/castor-base-dclm-baseline-4B
- Paper: https://arxiv.org/abs/2610.34074
- Dataset DCLM-Baseline 1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
