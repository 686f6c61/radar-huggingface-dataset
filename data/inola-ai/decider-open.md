# inola-ai/decider-open

## Resumen

Inola Decider Open es un modelo de clasificacion de texto de 3,76 mil millones de parametros desarrollado por inola-ai, derivado mediante fine-tuning de Qwen/Qwen3.5-4B. En lugar de generar texto, devuelve probabilidades calibradas en un unico forward pass: recibe un estado (un correo, un documento, un log, una conversacion) y una pregunta tipada, y responde con la distribucion de probabilidad sobre las posibles respuestas.

El modelo cubre tres tipos de decision: `noul` (si/no), `choice` (entre 2 y 26 opciones, una correcta) y `score` (rubrica ordenada de 1 a 10 niveles). Esta pensado para routing, triage, puertas de pipeline, seleccion de opciones y puntuacion basada en rubricas, ejecutandose localmente en una GPU de 16 GB.

La version actual es la 1.8.4 (actualizada el 28 de diciembre de 2026), que introduce una redaccion nueva del prompt, calibracion ajustada en `prompt.json` y requiere `typecastlm` 1.4 o superior. Su relevancia radica en ofrecer una alternativa open-weight (Apache-2.0) a modelos propietarios de decision, con metricas publicadas de precision, NLL y calibracion (ECE) sobre el conjunto JevBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza de clasificacion (derivada de Qwen3.5-4B, `qwen3_5_text`) |
| Parametros totales | 3.759.694.784 (3,76B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16, 7,5 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint en formato `typecastlm`; compatible con Transformers como sequence classifier) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B (Alibaba Cloud, Apache-2.0) y sustituye la salida de generacion de texto por una cabeza de clasificacion (`score.weight`, una fila por etiqueta). El checkpoint incluye `head.json` con todas las filas de cada marca, `prompt.json` con la redaccion del prompt usada en entrenamiento y la calibracion (una temperatura por modo y un desplazamiento verdadero/falso para si/no), y un formato propietario de `typecastlm` con una tercera fila de veredicto (`unsure`) que `noul` ignora. Las filas con formato `<kind>:<name>` tras las 39 etiquetas compartidas corresponden a la cabeza especifica de cada tipo de pregunta.

El entrenamiento consistio en fine-tuning sobre datos de decision (la model card no detalla el numero de tokens ni la composicion del dataset). La version 1.8.4 usa una redaccion nueva: una linea de sistema por tipo de pregunta, los niveles de la rubrica presentados por posicion y las respuestas permitidas nombradas en la pregunta. La calibracion se ajusto sobre filas de validacion retenidas del conjunto de entrenamiento. La inferencia es de un unico forward pass por respuesta, sin generacion autorregresiva. No se menciona uso de RLHF o DPO.

## Capacidades

- Clasificacion de texto en tres modos: `noul` (si/no, devuelve `p(yes)`), `choice` (2-26 opciones, una correcta, una probabilidad por opcion) y `score` (rubrica ordenada de 1 a 10 niveles, una probabilidad por nivel).
- Clasificacion zero-shot: el modelo evalua preguntas tipadas sobre un estado dado sin entrenamiento adicional.
- Devuelve probabilidades calibradas (temperatura por modo y desplazamiento si/no incluidos en `prompt.json`).
- Inferencia en un unico forward pass, sin generacion de texto, lo que reduce latencia frente a modelos generativos.
- Integracion con `typecastlm` (version 1.4 o superior) y con `transformers` mediante la tarea `decision` registrada por `typecastlm.pipeline`.
- Compatibilidad con lectores sin `typecastlm`: como sequence classifier de `transformers` (`pipeline("text-classification")`), vLLM (`--runner pooling --convert classify`, endpoint `/classify` con `"use_activation": false`) y llama-server (`--embeddings --pooling last`), devolviendo el logit crudo de cada etiqueta.
- Soporte de agentes y tool calling: no disponible.
- Capacidades multilingues: solo ingles (`en`).
- Vision, audio o modo de razonamiento explicito: no disponible.

## Casos de uso

- Triage de correo electronico: dado un correo como estado y una pregunta `choice` con categorias predefinidas (por ejemplo, "facturacion", "soporte", "comercial"), el modelo devuelve la distribucion de probabilidad por categoria en un solo forward pass, lo que permite enrutar mensajes a departamentos con umbral de confianza.
- Puertas de calidad en pipelines de datos: con preguntas `noul` como "¿el documento cumple el formato?", el modelo actua como filtro binario en un pipeline ETL o de ingestion antes de pasar a etapas mas costosas.
- Seleccion de opciones en agentes: con modo `choice` de hasta 26 opciones, el modelo elige la siguiente accion o herramienta a partir de un contexto conversacional, como paso de decision entre llamadas a LLM generativos.
- Puntuacion basada en rubricas: con modo `score` de 1 a 10 niveles, evalua la calidad de una respuesta, un resumen o una traduccion segun criterios ordenados, util en evaluacion automatica de pipelines de generacion.
- Monitorizacion de logs y alertas: clasificar entradas de log con preguntas `noul` o `choice` para detectar incidentes o asignar severidad, aprovechando la inferencia de un unico paso para procesar volumen alto.
- Moderacion de contenido o cumplimiento normativo: comprobar con `noul` si un texto infringe una politica concreta, con probabilidad calibrada que permite fijar umbrales de escalado a revision humana.
- Clasificacion zero-shot en produccion: al exponer etiquetas mediante `choice` en tiempo de inferencia, se pueden anadir categorias nuevas sin reentrenar el modelo.

## Benchmarks y rendimiento

Resultados sobre los 231 items publicos de JevBench con la calibracion incluida en `prompt.json` (intervalos de confianza de Wilson al 95 %; SE = error estandar binomial; NLL = log-probabilidad negativa media de la respuesta correcta; ECE = error de calibracion esperado con 10 bins de igual anchura):

| Tipo | Preguntas | Precision ± SE | NLL | ECE |
|---|---|---|---|---|
| `noul` | 74 | 0,865 ± 0,040 | 0,303 | 0,105 |
| `choice` | 139 | 0,878 ± 0,028 | 0,319 | 0,042 |
| `score` | 18 | 0,833 ± 0,088 | 0,287 | 0,129 |
| Todos | 231 | 0,870 ± 0,022 | 0,311 | 0,049 |

Comparado con Jev 1.14 sobre el mismo conjunto, los intervalos de confianza se solapan en todos los grupos, por lo que la diferencia entre ambos queda dentro del ruido de un conjunto tan pequeno; el autor indica que las 18 preguntas `score` aportan poca informacion. La version 1.6.0 obtuvo 0,861 ± 0,023 (NLL 0,390) sobre los mismos items. No hay mas benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 7,5 GB en bf16 para los pesos; la model card indica que cabe en una GPU de 16 GB con margen para lotes.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM; no se especifican modelos concretos.
- GPU de consumo: cabe en tarjetas de 16 GB o superiores (por ejemplo, gama RTX 4080/4090 de 16-24 GB), segun la afirmacion del autor.
- Opciones de despliegue: `typecastlm` (lector local y tarea `decision` de `transformers`), `transformers` como `text-classification`, vLLM (`--runner pooling --convert classify`, endpoint `/classify`), llama-server (`--embeddings --pooling last`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en JevBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inola Decider Open 1.8.4 | 3,76B | no disponible | 0,870 ± 0,022 (NLL 0,311) | Apache-2.0 | Abierto, Hugging Face |
| Jev 1.14 | no disponible | no disponible | Diferencia dentro del ruido frente a Inola Decider Open | no disponible | no disponible |
| Inola Decider Open 1.6.0 | 3,76B | no disponible | 0,861 ± 0,023 (NLL 0,390) | Apache-2.0 | Version anterior |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); el rendimiento en otros idiomas no esta documentado.
- El conjunto de evaluacion JevBench tiene solo 231 items publicos, de los cuales 18 son de tipo `score`; las estimaciones tienen intervalos amplios y el grupo `score` aporta poca evidencia.
- Las rubricas de mas de 10 niveles se rechazan en lugar de leerse.
- Requiere `typecastlm` 1.4 o superior; versiones anteriores construyen la redaccion de la 1.6.0 y leen este checkpoint de forma incorrecta.
- Los lectores sin `typecastlm` (por ejemplo, `transformers` o vLLM) devuelven logits crudos y deben aplicar la cabeza (`head.json`) y la calibracion de `prompt.json` manualmente, ademas de anadir el `tail` (`Answer:`) al prompt, que la plantilla de chat no escribe.
- La version 1.8.4 tiene una calibracion distinta a versiones anteriores; los resultados de versiones previas no son aplicables.
- Al ser un modelo de decision sin generacion de texto, no sirve para tareas de generacion, razonamiento abierto ni tool calling.
- Riesgo de alucinacion: no aplica en el mismo sentido que en modelos generativos, pero si puede producir clasificaciones erroneas con confianza alta; el ECE de 0,129 en el modo `score` indica calibracion peor que en `choice` (0,042).
- No se detallan sesgos conocidos ni datos sobre composicion del dataset de entrenamiento.
- Uso comercial permitido por la licencia Apache-2.0, con las obligaciones habituales de atribucion y NOTICE.

## Enlaces

- Hugging Face: https://huggingface.co/inola-ai/decider-open
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de evaluacion: https://github.com/inola-ai/model-evals
