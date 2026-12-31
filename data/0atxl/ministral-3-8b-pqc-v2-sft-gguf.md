# 0atxl/Ministral-3-8B-PQC-v2-SFT-GGUF

## Resumen

Ministral-3-8B-PQC-v2-SFT-GGUF es un ajuste fino supervisado (SFT) del modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16, publicado por el usuario 0atxl en Hugging Face y distribuido en formato GGUF para inferencia local. El checkpoint corresponde al Epoch 3 congelado de un entrenamiento SFT en el que se selecciono un LoRA sobre las capas de lenguaje, se valido en un conjunto de desarrollo y se fusiono con el modelo base para la inferencia.

El corpus de ajuste contenia 3.600 filas tras la descontaminacion frente a cuatro particiones retenidas. El adaptador usado durante el entrenamiento obtuvo 31/48 en desarrollo y el checkpoint fusionado 30/48, sin que las puntuaciones de las particiones retenidas intervinieran en la seleccion. La model card documenta tambien que la ronda 1 de GRPO con compilador fue rechazada: de 800 prompts con ocho rollouts cada uno, los 192 grupos de la banda 1-7 de aprobados eran auditorias de decision y ninguno de los 600 grupos de codigo de migracion cumplio los criterios para ejecutar la ronda.

El modelo se distribuye en cuantizacion Q4_K_M y Q8_0. La evaluacion de paridad frente a la ejecucion BF16 en elementos de migracion de confirmacion dio 9/10 (90 %) en BF16, 9/10 en Q8_0 (paridad confirmada) y 7/10 en Q4_K_M, que no alcanzo la paridad exigida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Mistral (transformador denso) del modelo mistralai/Ministral-3-8B-Instruct-2512-BF16, no detallada en la informacion disponible |
| Parametros totales | 8.489.553.920 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformador denso de aproximadamente 8.490 millones de parametros. Sobre esa base se aplica un ajuste fino supervisado en el que se entrena un adaptador LoRA sobre las capas de lenguaje; el adaptador se selecciona por rendimiento en el conjunto de desarrollo y se fusiona en el checkpoint final para la inferencia. El conjunto de datos SFT consta de 3.600 filas tras la descontaminacion respecto a cuatro particiones retenidas, lo que es un volumen pequeno de datos de ajuste.

La model card documenta que el adaptador puntuo 31/48 en desarrollo y el checkpoint fusionado 30/48, y que las particiones retenidas no se usaron para elegir el checkpoint. Se intento una primera ronda de GRPO con compilador, que fue rechazada: de 800 prompts con ocho rollouts por prompt, los 192 grupos comprendidos entre 1 y 7 aprobados eran auditorias de decision, y ninguno de los 600 grupos de codigo de migracion fue elegible (0/600, con 0/8 aprobados en cada uno). Ninguna de las dos rondas se ejecuto.

El sondeo remoto de la evaluacion uso UID sin privilegios por proceso hijo, entornos limpiados, reglas de ficheros Landlock, restricciones de syscalls por seccomp y limites de recursos. Los canarios no encontraron credenciales, no pudieron acceder a datos de trabajo ni a ficheros SSL privados, no permitieron escrituras en las herramientas y no tuvieron acceso a la red. Los procesos compartieron espacios de nombres del host, por lo que las comprobaciones no garantizan aislamiento completo. Ninguno de los 6.400 rollouts supero el tiempo limite de ejecucion. La ejecucion bloqueada se califico por separado con bubblewrap local.

## Capacidades

- Generacion de texto en formato conversacional (pipeline de text-generation, con etiqueta de conversacion en los metadatos).
- Produccion y razonamiento sobre codigo, en particular tareas de codigo de migracion evaluadas en el proceso de entrenamiento y de paridad.
- Ajuste supervisado orientado a un flujo de trabajo concreto, denominado PQC en el identificador del modelo; dicha capacidad se respalda con las pruebas de ejecucion de migraciones de la model card.
- Compatible con endpoints (etiqueta endpoints_compatible).
- Capacidad multilingue: no disponible.
- Tool calling, funcion calling o agentes: no disponible en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito: no disponible.

## Casos de uso

- Migraciones de codigo asistidas: el modelo se ha ajustado y evaluado en tareas de migracion con ejecucion bloqueada y verificacion por pruebas, por lo que encaja en tareas de transformacion de codigo de confianza, con revision independiente posterior.
- Auditoria de decisiones tecnicas recurrentes: gran parte de los grupos de rollouts evaluados correspondian a auditorias de decision, lo que indica utilidad en tareas de clasificacion o validacion de decisiones en pipelines internos.
- Inferencia local en cuantizacion Q8_0 cuando se requiere paridad con BF16: en la evaluacion de migraciones Q8_0 igualo a BF16 (9/10 frente a 9/10), por lo que resulta adecuada para maquinas con unos 10 GB de VRAM.
- Despliegue en estaciones de trabajo de baja memoria con Q4_K_M: esta cuantizacion reduce el requisito de VRAM, asumiendo la perdida de rendimiento medida (7/10 frente a 9/10 en la tarea de paridad).
- Integracion en entornos aislados: la metodologia de evaluacion del autor usaba Landlock, seccomp, UID sin privilegios y limites de recursos, de forma que el modelo encaja en infraestructuras con restricciones de acceso a red y a ficheros.
- Prototipado conversacional con un modelo de 8B: al proceder de un instructivo de Mistral y distribuirse en GGUF, sirve para iterar libremente en flujos de chat antes de pasar a un modelo mayor.
- Evaluacion de cuantizaciones en tareas de codigo: el modelo incluye ambos GGUF con verificacion de paridad, lo que permite comparar directamente Q4_K_M y Q8_0 en integracion continua.

## Benchmarks y rendimiento

| Tarea | BF16 greedy | Q8_0 | Q4_K_M |
|---|---|---|---|
| Elementos de migracion de confirmacion | 9/10 (90,00 %) | 9/10 (90,00 %), delta 0,00 pp, McNemar p=1 | 7/10 (70,00 %), delta -20,00 pp, McNemar p=0,5 |
| Discrepancias frente a BF16 | - | Ninguna | confirm_mc_04 (fallo), confirm_mc_08 (fallo) |
| Estado frente a la condicion de paridad | Referencia | Cumple | No cumple |

| Metrica de desarrollo del ajuste | Valor |
|---|---|
| Adaptador de entrenamiento en desarrollo | 31/48 |
| Checkpoint fusionado en desarrollo | 30/48 |
| Grupos elegibles para GRPO (codigo de migracion) | 0/600 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5-6 GB con Q4_K_M y de 9-10 GB con Q8_0 para un modelo de 8,49 mil millones de parametros; no se dispone de mediciones del autor.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo encaja en tarjetas de consumo con 12 GB o mas (por ejemplo, la serie RTX 3060 de 12 GB o superior), y en GPUs de centro de datos como A100 o H100 sin necesidad de ellas.
- GPU de consumo: cabe en tarjetas consumer de 8 GB solo con Q4_K_M y poco margen de contexto; Q8_0 requiere al menos 12 GB de VRAM.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, servidores GGUF); el formato no permite vLLM ni TGI sin conversion a otro formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tiempo de ejecucion: ninguno de los 6.400 rollouts de la evaluacion alcanzo el limite de tiempo de ejecucion (execution_timeout), dato que no equivale a una medicion de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion propia del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 0atxl/Ministral-3-8B-PQC-v2-SFT-GGUF | 8.489.553.920 | No disponible | 9/10 BF16 y Q8_0, 7/10 Q4_K_M en migracion de confirmacion | No disponible | GGUF en Hugging Face, 0 descargas |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B (aprox.) | No disponible | No evaluado en el conjunto de paridad | No disponible | BF16 en Hugging Face (modelo base) |
| mistralai/Ministral-8B-Instruct-2410 | 8B (aprox.) | No disponible | No disponible | No disponible | Hugging Face (no confirmado en esta fuente) |
| Llama 3.1 8B Instruct | 8.030 millones | 128.000 tokens | No disponible | Llama 3.1 Community License | Hugging Face |

Correcciones a la tabla: no se dispone de datos de contexto ni de licencia para el modelo evaluado ni para su base; los valores de contexto y licencia de Llama 3.1 8B Instruct no provienen de la informacion proporcionada en esta busqueda y deben verificarse en la fuente oficial.

## Limitaciones y advertencias

- Licencia: la model card no declara licencia, por lo que no se puede confirmar si el uso comercial esta permitido; ademas, la licencia heredada de Mistral-3-8B-Instruct-2512-BF16 no figura en la informacion disponible.
- La cuantizacion Q4_K_M no alcanza la paridad de ejecucion frente a BF16: pierde 2 de 10 casos (delta -20,00 pp); para tareas de codigo o migracion conviene usar Q8_0 o BF16.
- El corpus SFT es pequeno (3.600 filas) y los rendimientos en desarrollo (30-31 sobre 48) son moderados; el modelo no deberia compararse con instructivos generalistas de gran escala sin evaluacion propia.
- No se documento ningun ajuste por RLHF o DPO: el entrenamiento se limito a SFT y las rondas de GRPO se rechazaron.
- Las migraciones generadas requieren revision independiente y pruebas antes de desplegarse, segun la propia model card.
- El sondeo remoto compartio espacios de nombres del host: no hay garantia de aislamiento completo en el entorno de evaluacion.
- Los identificadores de cuantizacion y avisos de la model card son autoresponsabilidad del autor del repositorio, no del proveedor del modelo base.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible.
- Idiomas: no disponibles; no se ha verificado el rendimiento en castellano.
- Repositorio con 0 descargas y 0 me gusta: no hay evidencia de uso en produccion ni soporte comunitario.

## Enlaces

- Repositorio del modelo: https://huggingface.co/0atxl/Ministral-3-8B-PQC-v2-SFT-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
