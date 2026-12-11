# alexfrih/Qwen4-35B-A3B-GSQ3-CPU-GGUF

## Resumen

Qwen4-35B-A3B-GSQ3-CPU-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B desarrollado por el equipo Qwen de Alibaba, publicada por el usuario alexfrih con el objetivo de ejecutarlo en CPU pura, sin GPU. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56,4 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, lo que lo situa en la categoria de modelos grandes pero con coste de inferencia reducido por token.

La ficha tecnica del autor describe un shard preconvertido para el motor qwen4-cpu que preserva los expertos enrutados calibrados de ISTA-DASLab (GSQ-RCO-IQ3_XXS), recomprime el tronco denso siempre activo a Q4_0, mantiene las Hyper-Connections en Q5_0 y comprime la capa de borrador MTP (blk.40) a Q2_K/Q4_0. El paquete incluye ademas listas cortas (shortlists) para la cabeza de salida del borrador MTP y para la cabeza de salida objetivo, reduciendo el coste de decodificacion especulativa.

La relevancia de esta publicacion es practica: permite desplegar un modelo MoE de 56,4B en VPS de CPU y equipos de escritorio sin GPU, algo inusual en esta categoria de tamano. La licencia del modelo base es Apache-2.0. No obstante, la informacion disponible es escasa: no se detallan idiomas, benchmarks, contexto nativo ni composicion del dataset de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Hyper-Connections y capa de borrador MTP |
| Parametros totales | 56,4 mil millones (segun model card del autor) |
| Parametros activos | 3 mil millones (aproximado, segun nombre A3B) |
| Longitud de contexto | no disponible (la shortlist MTP usa 16.384 tokens) |
| Tipos de cuantizacion | GGUF con mezcla: IQ3_XXS (expertos enrutados), Q4_0 (tronco denso), Q5_0 (Hyper-Connections), Q2_K/Q4_0 (capa MTP) |
| Idiomas soportados | no disponible (la shortlist opcional cubre latin, frances, codigo y matematicas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards; el segundo es una tabla n-gram de 21 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56,4B parametros totales y aproximadamente 3B activos por token, segun la nomenclatura A3B. La model card del autor menciona Hyper-Connections (campos `hc_*`) y una capa de borrador MTP (Multi-Token Prediction) en el bloque `blk.40`, que se emplea para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La publicacion de alexfrih no reentrena el modelo: parte de la cuantizacion GSQ-RCO de ISTA-DASLab y la reempaqueta para CPU. Los expertos enrutados conservan la calibracion BF16 original en IQ3_XXS, mientras que el tronco denso siempre activo se recomprime a Q4_0 y las Hyper-Connections a Q5_0. Se incluyen dos artefactos auxiliares: una shortlist MTP de 16.384 tokens (15,16 veces mas pequena que la cabeza de borrador completa) y una shortlist opcional de 142.208 tokens para latin, frances, codigo y matematicas (1,75 veces mas pequena que el vocabulario completo de 248.320 tokens). El segundo shard es una tabla n-gram de 21 GiB que se transmite desde NVMe mediante `-dple`.

## Capacidades

- Generacion de texto y razonamiento: capacidades propias del modelo base Qwen4-35B-A3B, si bien no se detallan en la informacion disponible.
- Codigo y matematicas: la shortlist opcional incluye tokens especificos para codigo y matematicas, lo que sugiere soporte para estas tareas.
- Decodificacion especulativa: incorpora capa de borrador MTP con shortlist de 16.384 tokens para acelerar la generacion.
- Multilingue: la shortlist opcional cubre latin y frances, ademas de codigo y matematicas; el resto de idiomas no esta documentado.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en VPS de CPU sin GPU: el paquete esta disenado para ejecutarse con qwen4-cpu en servidores sin acelerador, lo que permite ofrecer un modelo de 56,4B en infraestructura de bajo coste.
- Prototipado y evaluacion local: investigadores pueden probar el comportamiento del modelo base Qwen4-35B-A3B en equipos de escritorio antes de invertir en GPU.
- Procesamiento por lotes en CPU: tareas de generacion de texto no interactivas donde el throughput importa menos que el coste por token.
- Generacion de codigo asistida: la shortlist opcional incluye tokens de codigo, adecuada para autocompletado o generacion en entornos con CPU.
- Traduccion y procesamiento de texto en latin y frances: la shortlist opcional de 142.208 tokens cubre estos idiomas, reduciendo el coste de la cabeza de salida.
- Investigacion sobre decodificacion especulativa: la capa MTP y las shortlists permiten estudiar tecnicas de aceleracion en CPU con un modelo MoE grande.
- Entornos con almacenamiento NVMe rapido: el segundo shard (tabla n-gram de 21 GiB) se transmite desde disco, por lo que conviene en servidores con NVMe local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica, el paquete esta disenado para CPU pura sin GPU.
- Memoria RAM: el primer shard ocupa 13,16 GiB; el segundo shard (tabla n-gram) ocupa 21 GiB y se transmite desde NVMe, por lo que se recomienda al menos 32 GiB de RAM y almacenamiento NVMe local rapido.
- GPU recomendadas: no aplica; el motor qwen4-cpu no requiere GPU.
- Cabe en consumer GPU: no aplica (orientado a CPU); en GPU seria necesario reconvertir a otro formato.
- Opciones de despliegue: motor qwen4-cpu (instalacion via `install.sh`), basado en ik_llama.cpp segun las tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ3-CPU-GGUF (esta ficha) | 56,4B | ~3B | no disponible | Apache-2.0 | GGUF CPU |
| Qwen4-35B-A3B (base) | 56,4B | ~3B | no disponible | Apache-2.0 | pesos originales |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 56,4B | ~3B | no disponible | Apache-2.0 (heredada) | GGUF GSQ-RCO |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion sobre el modelo base (idiomas, contexto, datos de entrenamiento, benchmarks) no esta disponible en la ficha; no debe asumirse nada que no este documentado.
- El paquete depende de un motor especifico (qwen4-cpu) y de un segundo shard de 21 GiB descargado aparte; sin el, el modelo no funciona correctamente.
- Las shortlists reducen el vocabulario de salida: si se usa la shortlist latin/frances/codigo/matematicas, el modelo no podra generar tokens fuera de esa lista; para vocabulario completo hay que desactivar `QWEN4_SHORTLIST_FILE`.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de la cuantizacion de ISTA-DASLab.
- El rendimiento en CPU puede ser limitado para uso interactivo; no se publican metricas de latencia ni throughput.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alexfrih/Qwen4-35B-A3B-GSQ3-CPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor qwen4-cpu: https://github.com/alexfrih/qwen4-cpu
- Instalador: https://raw.githubusercontent.com/alexfrih/qwen4-cpu/main/install.sh
