# frankmorales2020/deepseek-v4.1-flash-1214-gov-mask-ud-iq1_s-gguf

## Resumen

DeepSeek-V4.1-Flash-1214-GGUF + gov_mask checkpoint es un repositorio derivado del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (un Mixture-of-Experts de 763 000 millones de parametros) que incorpora un checkpoint experimental de *continual learning* con la tecnica "gov_mask", orientado a eliminar el olvido catastrofico. Lo publica el usuario frankmorales2020 en formato GGUF (5 particiones, 122,4 GB en total) y combina los pesos cuantizados UD-IQ1_S de Unsloth con 19 tensores adicionales (adaptadores y cabezas de clasificacion) anadidos a la primera particion.

El problema que aborda es el olvido catastrofico al aprender tareas sucesivas sobre un modelo congelado: tres tareas de clasificacion binaria derivadas de AG News (World vs Sports, Business vs Sci/Tech y World vs Sci/Tech) se aprenden una tras otra usando pequenos adaptadores en los 4 ultimos bloques del decodificador, con mascaras que asignan unidades de forma exclusiva a cada tarea. La model card reporta 92,12 % ± 0,34 % de precision media en las tres tareas con un olvido medido de 0,00 en las tres semillas evaluadas.

Es relevante por su enfoque metodologico (entrenamiento continuo con garantia de no interferencia entre tareas) y por haberse ejecutado en una unica A100 de 80 GB con el modelo base cargado en RAM del host, lo que demuestra viabilidad tecnica en hardware de un solo nodo. No obstante, el repositorio es un artefacto de investigacion: no es un modelo generalista listo para produccion y los runtimes GGUF estandar no pueden aplicar el checkpoint sin hooks personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (40 bloques de decodificador en el modelo base); adaptadores "gov_mask" con LayerNorm sin parametros afines y activacion GELU tras los bloques 36-39 |
| Parametros totales | 763 000 millones (modelo base); el checkpoint gov_mask anade 19 tensores de adaptadores y cabezas |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card indica que los textos de entrenamiento se truncan a 96 tokens) |
| Tipos de cuantizacion | UD-IQ1_S (1 bit con esquema UD); adaptadores y cabezas en F16, mascaras en I8 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF particionado en 5 shards (1 062 tensores: 1 043 del base + 19 del checkpoint) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 763 000 millones de parametros con 40 bloques de decodificador. Sobre el se insertan 4 adaptadores residuos con 128 unidades cada uno: `y = x + up(GELU(down(LayerNorm(x))) * mask)`, con LayerNorm sin parametros afines. Cada tarea dispone tambien de una cabeza binaria que lee el estado oculto final en el ultimo token real, tras una LayerNorm sin parametros. La asignacion de unidades por capa queda en 42, 43 y 43 para las tareas A, B y C respectivamente.

El entrenamiento sigue un esquema de dos fases por tarea: en la fase 1 todas las unidades estan activas y solo se entrenan las libres, registrando la utilidad CBP (contribution utility) de cada una; la tarea retiene una fraccion equitativa de las unidades libres con mayor utilidad y re-inicializa el resto; en la fase 2 se entrenan las unidades retenidas con las de tareas anteriores activas pero congeladas, y al terminar se congelan tanto las unidades como la cabeza. Se emplea Adam con tasa de aprendizaje 1e-3 y tamano de lote 16, hasta 3 epocas en fase 1 y 2 en fase 2 con parada temprana (paciencia 2). Los gradientes solo fluyen por los 4 ultimos bloques y no se usa perdida JEPA. Los datos son AG News (`fancyzhx/ag_news`): 250 textos de entrenamiento y 100 de validacion por clase, y 500 de test por clase, con particion fijada con `RandomState(0)`.

El entrenamiento se ejecuto en una A100 de 80 GB en Colab, cargando el base con Unsloth desde `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` (UD-IQ1_S) y manteniendo 32 de las 40 capas del decodificador en RAM del host; el uso de GPU fue de 33,7 GiB (pico 39,0 GiB) y cada semilla tardo entre 2 y 2,5 horas.

## Capacidades

- Clasificacion de texto binaria en tres tareas AG News aprendidas de forma secuencial (World vs Sports, Business vs Sci/Tech y World vs Sci/Tech).
- Aprendizaje continuo con olvido catastrofico nulo medido: FGT = 0,00 ± 0,00 y deriva maxima 0,0000 en las tres semillas.
- Uso combinado del modelo base (capacidades generativas generales segun la model card de DeepSeek-V4.1-Flash-1214, no detalladas aqui) con los adaptadores de clasificacion de este repositorio.
- Separacion estricta de tareas: cada tarea usa unicamente las unidades de las que es propietaria y su propia cabeza; la identidad de tarea se proporciona en tiempo de test.
- Capacidades de tool calling, agentes, vision, audio, razonamiento multilingue o modo de razonamiento: no disponible en la informacion proporcionada para este checkpoint.
- Almacenamiento del clasificador dentro de la primera particion GGUF (19 tensores `govmask.*`) con metadatos de configuracion y resultados por semilla.

## Casos de uso

- Investigacion en aprendizaje continuo: el checkpoint sirve como referencia reproducible de un metodo que garantiza que las tareas nuevas no alteran las anteriores, verificable mediante hashes de las unidades retenidas por cada tarea.
- Validacion de tecnicas anti-olvido sobre modelos MoE a gran escala: permite replicar la comparacion de precision media, FGT y deriva frente a alternativas como LoRA secuencial o fine-tuning completo, con tres semillas ya documentadas.
- Clasificacion de noticias con etiquetas cambiantes: servicio que anade nuevos pares de categorias sin reentrenar los anteriores, aplicando cada cabeza especifica segun la tarea solicitada.
- Auditoria de certificacion: el campo "certified" y la matriz de precision se pueden extraer de `govmask.results_json` para automatizar la aceptacion o rechazo de nuevos checkpoints en un proceso de evaluacion interno.
- Ensayo de integracion de hooks personalizados en runtimes GGUF: el repositorio documenta como leer los tensores `govmask.*` con la libreria `gguf` e insertar adaptadores como forward hooks tras los bloques 36-39.
- Base para experimentos de bajo presupuesto: demuestra que un MoE de 763 000 millones puede ajustarse con cambios acotados en una sola A100 de 80 GB descargando capas a RAM del host, lo que sirve de plantilla para otros equipos con hardware equivalente.
- Extraccion de representaciones del token final para tareas de analisis de textos cortos (hasta 96 tokens) mediante la cabeza lineal por tarea.

## Benchmarks y rendimiento

Precision de test (%) en las tres tareas AG News binarias, con identidad de tarea proporcionada en test y 3 semillas (la model card no incluye comparativas con otros modelos):

| Semilla | Tarea A | Tarea B | Tarea C (ultima) | ACC | FGT | Deriva | Certificada |
|---|---|---|---|---|---|---|---|
| 123 | 97,1 | 84,5 | 93,9 | 91,83 | 0,00 | 0,0000 | si |
| 124 | 96,5 | 86,5 | 93,1 | 92,03 | 0,00 | 0,0000 | si |
| 125 | 96,6 | 87,8 | 93,1 | 92,50 | 0,00 | 0,0000 | si |
| Media ± sd | | | 93,37 ± 0,46 | 92,12 ± 0,34 | 0,00 ± 0,00 | | 3 de 3 |

- ACC es la precision media tras aprender la ultima tarea.
- FGT (olvido) es la media, sobre las tareas A y B, de la mejor precision anterior menos la precision final.
- Deriva es el mayor cambio de precision de una tarea anterior tras aprender tareas posteriores; A y B conservaron exactamente su precision de test tras cada tarea nueva y se verifico el hash de las unidades propiedad de cada tarea.
- Una semilla se certifica cuando la ultima tarea alcanza al menos 85 % y FGT es como maximo 10.
- El checkpoint publicado corresponde a la semilla 125, la de mejor precision de validacion.
- No se han publicado resultados de benchmarks en la informacion disponible para capacidades generativas (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- Tamanos de fichero: 16,3 MB (shard 1), 49,12 GB (shard 2), 48,90 GB (shard 3), 24,36 GB (shard 4) y 110,60 GB (shard 5); total de 122,4 GB en el repositorio. El despliegue requiere descargar las 5 particiones completas.
- VRAM estimada en inferencia: no disponible como cifra verificada; el shard 5 mas grande (110,60 GB) indica que el conjunto completo de pesos UD-IQ1_S no cabe en una GPU consumer ni en una A100 de 80 GB sin descarga de capas a RAM del host.
- GPU utilizada en el entrenamiento: una NVIDIA A100 de 80 GB, con 32 de las 40 capas del decodificador en RAM del host, 33,7 GiB de memoria GPU y pico de 39,0 GiB.
- GPU recomendadas: A100 80 GB o H100 80 GB para cargar con descarga a host; no disponible informacion sobre otras GPU compatibles.
- GPU consumer: no cabe en ninguna GPU consumer actual en el conjunto de pesos publicado.
- Opciones de despliegue: los runtimes GGUF estandar no pueden aplicar el checkpoint porque carecen de hooks gov_mask y pueden rechazar los tensores extra; la model card indica cargar el base (por ejemplo con Unsloth desde `unsloth/DeepSeek-V4.1-Flash-1214-GGUF`, cuantizacion UD-IQ1_S), leer los tensores `govmask.*` del shard 1, anadir los adaptadores como forward hooks tras los bloques 36-39 con `mask = task_masks[t][k]` y aplicar `head_t` sobre la LayerNorm del estado oculto final del ultimo token real.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado resultados de comparacion con modelos alternativos en la informacion proporcionada. A modo de referencia estructural:

| Aspecto | Este checkpoint | Base (deepseek-ai/DeepSeek-V4.1-Flash-1214) | Adaptaciones LoRA secuenciales |
|---|---|---|---|
| Parametros totales | 763 000 millones (base) + adaptadores gov_mask | 763 000 millones | Depende del adaptador |
| Longitud de contexto | no disponible | no disponible | no disponible |
| Precision | 92,12 ± 0,34 de ACC en las tres tareas AG News binarias | no evaluado en AG News segun la informacion disponible | no disponible |
| Olvido medido | 0,00 ± 0,00 (FGT) y deriva 0,0000 | no aplica | no disponible |
| Licencia | no disponible | no disponible | no disponible |
| Disponibilidad | GGUF en Hugging Face (5 shards), 0 descargas, 0 likes | repositorio de Unsloth en Hugging Face | no disponible |

## Limitaciones y advertencias

- Es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de estabilidad fuera del experimento descrito.
- Las tareas evaluadas son de clasificacion binaria muy acotada (dos clases por tarea sobre AG News) con 250 textos de entrenamiento y 100 de validacion por clase, y textos truncados a 96 tokens: los resultados no extrapolan a tareas abiertas ni a contextos largos.
- La evaluacion proporciona la identidad de tarea en tiempo de test; sin ese dato hay que resolver la seleccion de cabeza externamente.
- Los runtimes GGUF convencionales no aplican el checkpoint: es necesario codigo personalizado con hooks y lectura manual de tensores; pueden surgir incompatibilidades si el runtime rechaza tensores desconocidos (1 062 tensores frente a los 1 043 originales).
- Las particiones 2 a 5 son byte a byte identicas a las de Unsloth; cualquier fallo o deriva de descarga en esas particiones invalida la reproducibilidad.
- Riesgo de alucinacion: no disponible para este checkpoint; capacidad textual general heredada del base no documentada.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Licencia: no disponible en el repositorio, por lo que no se puede confirmar si el uso comercial esta permitido; debe consultarse la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de cualquier despliegue.
- El entrenamiento se realizo en Colab con descarga de 32 de las 40 capas a RAM del host; reproducir el entrenamiento requiere 2 a 2,5 horas por semilla y capacidades de memoria del host considerablemente superiores a las de un portatil.

## Enlaces

- Repositorio principal: https://huggingface.co/frankmorales2020/deepseek-v4.1-flash-1214-gov-mask-ud-iq1_s-gguf
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF base de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Papers, blogs, repos y demos adicionales: no disponible en la informacion proporcionada.
