# davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ8R-DFlash2

## Resumen

Este repositorio contiene una cuantizacion IQ8R (int8 rotado sin datos) del modelo Qwen4-35B-A3B-Uncensored, una variante "abliterated" del Qwen4-35B-A3B de Alibaba, empaquetada por el usuario davetha para el motor de inferencia Radiance 2.5.0. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que lo situa en la gama de modelos eficientes en computo pero con una huella de memoria considerable.

La particularidad de este build es la integracion del drafter DFlash2 de RadixArk, un modelo de decodificacion especulativa por difusion de bloques que acelera la generacion. Segun la model card, el rendimiento en decodificacion pasa de 258,2 tok/s con la cabeza MTP original a 326,1 tok/s con DFlash2, un incremento del 26%. El contenedor esta pensado para servir en dos tarjetas de 32 GB (por ejemplo, dos Radeon AI PRO R9700) con tensor parallelism de 2.

El modelo base es una version sin censura (abliterated) que, segun advierte el autor, cumplira peticiones que el modelo original rechaza. La licencia es Apache 2.0, lo que permite uso comercial, aunque el caracter "uncensored" introduce riesgos de contenido que el integrador debe gestionar. El repositorio tiene 58,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con decodificacion especulativa DFlash2 |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | 200.000 tokens (segun configuracion de servicio incluida) |
| Tipos de cuantizacion | IQ8R (int8 rotado sin datos) para pesos base y lineales del drafter; KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.rad` (Radiance), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE que activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones. La variante Uncensored ha sido sometida a un proceso de "abliteration", una tecnica de modificacion de pesos que elimina o atenua las direcciones de rechazo aprendidas durante el alineamiento, de modo que el modelo deja de negarse a responder ciertas peticiones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica de este build es la incorporacion del drafter DFlash2, un modelo de difusion de bloques para decodificacion especulativa que se mergea con `rad-convert --reuse` sin recuantizar los pesos base. El contenedor no incluye la cabeza MTP (Multi-Token Prediction) original y en su lugar draftea con DFlash2 a profundidad 7. La cuantizacion IQ8R aplica una rotacion a los pesos antes de cuantizar a int8, lo que preserva mejor la distribucion de activaciones sin necesidad de datos de calibracion. El KV cache tambien se almacena en int8.

## Capacidades

- Generacion de texto y prosa en ingles (los ejemplos de la model card estan en ese idioma).
- Razonamiento multi-paso y tareas de matemeticas: la model card reporta un calculo exacto de 48271 × 9137 = 441052127 en modo greedy.
- Generacion de codigo y edicion de ficheros: los benchmarks internos incluyen tareas `code`, `file_edit` y `json`.
- Tool calling / function calling: se verifica una llamada correcta a herramientas con formato OpenAI.
- Recuperacion de informacion en contexto largo: recupera un "needle" en un prompt de 73.386 tokens en 6,0 segundos.
- Modo uncensored: responde a peticiones que el modelo original rechaza (con los riesgos asociados).
- Decodificacion especulativa integrada mediante DFlash2 para acelerar la generacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia en edicion de codigo sobre repositorios grandes: con 200.000 tokens de contexto y 346 tok/s en tareas de edicion de ficheros, el modelo puede mantener el contexto de varios modulos y proponer parches coherentes en un flujo de trabajo tipo IDE.
- Generacion de JSON estructurado a alta velocidad: el benchmark interno reporta 430 tok/s en tareas `json`, lo que lo hace adecuado para pipelines que producen salidas estructuradas para APIs o bases de datos.
- Razonamiento matematico y verificacion: los 464 tok/s en tareas `math` y la exactitud en calculos greedy permiten usarlo en asistentes de resolucion de problemas con verificacion paso a paso.
- Agentes con tool calling: la llamada correcta a herramientas en formato OpenAI permite integrarlo en frameworks de agentes que necesitan invocar funciones externas de forma fiable.
- Analisis de documentos largos: la recuperacion de un needle en 73.386 tokens en 6 segundos lo habilita para resumen y QA sobre contratos, informes o expedientes extensos.
- Despliegue en hardware AMD de consumo profesional: la configuracion para dos Radeon AI PRO R9700 con ROCm y RDNA4 permite montar un servidor de inferencia local sin depender de CUDA.
- Generacion de prosa y resumenes a gran escala: con 227 y 293 tok/s respectivamente, es viable para tareas de redaccion y sintesis por lotes.

## Benchmarks y rendimiento

Los datos disponibles son mediciones internas del autor con BetterBench quick, single stream, en dos Radeon AI PRO R9700 con Radiance 2.5.0, `tp: 2` y KV int8. No son comparables con benchmarks academicos estandar (MMLU, HumanEval, GSM8K).

| Metrica | Valor |
|---|---|
| Decodificacion media con MTP head depth 3 | 258,2 tok/s |
| Decodificacion media con DFlash2 adaptive | 326,1 tok/s (+26%) |
| Decodificacion por tarea: chat | 256 tok/s (mediana) |
| Decodificacion por tarea: code | 325 tok/s (mediana) |
| Decodificacion por tarea: file_edit | 346 tok/s (mediana) |
| Decodificacion por tarea: json | 430 tok/s (mediana) |
| Decodificacion por tarea: math | 464 tok/s (mediana) |
| Decodificacion por tarea: prose | 227 tok/s (mediana) |
| Decodificacion por tarea: reasoning | 294 tok/s (mediana) |
| Decodificacion por tarea: summarization | 293 tok/s (mediana) |
| Decodificacion agregada, concurrencia 1 | 302 tok/s |
| Decodificacion agregada, concurrencia 2 | 435 tok/s |
| Decodificacion agregada, concurrencia 4 | 586 tok/s |
| Decodificacion agregada, concurrencia 8 | 786 tok/s |
| Prefill a 2K de contexto | 12.912 tok/s |
| Prefill a 8K de contexto | 12.785 tok/s |
| Prefill a 16K de contexto | 12.574 tok/s |
| Prefill a 32K de contexto | 12.458 tok/s |
| Prefill a 64K de contexto | 12.406 tok/s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 58,2 GB, por lo que en IQ8R necesita aproximadamente 30 GB por tarjeta en configuracion de dos GPUs; el autor lo sirve en dos tarjetas de 32 GB con `tp: 2`.
- GPU recomendadas: dos Radeon AI PRO R9700 (32 GB, RDNA4) segun la model card; tambien deberia funcionar en dos AMD Instinct o dos GPUs con 32 GB o mas que soporten ROCm.
- Cabe en consumer GPU: no en una sola tarjeta de consumo convencional; requiere dos GPUs de 32 GB o una solucion con memoria unificada suficiente.
- Opciones de despliegue: exclusivamente el motor Radiance 2.5.0 o superior mediante Docker (`stilldeadcode/radiance:2.5.0`). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.rad` es propietario.
- Latencia y throughput: 326,1 tok/s de decodificacion media en single stream y hasta 786 tok/s agregados con concurrencia 8; prefill en torno a 12.400-12.900 tok/s hasta 64K de contexto.
- Requiere ROCm, acceso a `/dev/kfd` y `/dev/dri`, y grupos `video` y `render`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (IQ8R + DFlash2) | 35B totales / 3B activos | 200K | Apache 2.0 | Radiance 2.5.0, ROCm | Unica variante con DFlash2 y KV int8 |
| davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4-DFlash2 | 35B totales / 3B activos | no disponible | Apache 2.0 | Radiance, una tarjeta | Cuantizacion IQ4R-V4, menor huella |
| davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2 | 35B totales / 3B activos | no disponible | Apache 2.0 | Radiance, una tarjeta | Version stock (no uncensored) en IQ4R-V4 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | Apache 2.0 | Pesos base | Modelo base sin cuantizar |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "uncensored" (abliterated): cumplira peticiones que el modelo original rechaza, lo que traslada al integrador toda la responsabilidad sobre el contenido generado y su adecuacion legal y etica.
- Riesgo elevado de alucinacion y de respuestas daninas en dominios sensibles; no se han publicado evaluaciones de seguridad.
- La cuantizacion IQ8R y la decodificacion especulativa pueden introducir degradaciones no medidas frente al modelo en precision completa; no hay benchmarks academicos que lo verifiquen.
- El formato `.rad` es propietario y solo funciona con Radiance 2.5.0 o superior, lo que limita la portabilidad y crea dependencia de un unico motor.
- Requiere hardware AMD con ROCm y dos GPUs de 32 GB; no es desplegable en CUDA ni en configuraciones de una sola tarjeta de consumo.
- No hay informacion sobre idiomas soportados ni sobre el rendimiento en castellano.
- El repositorio no registra descargas ni likes, por lo que no hay validacion de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede incumplir politicas de plataformas o normativas sectoriales.
- El contenedor no incluye la cabeza MTP original; depende de DFlash2 a profundidad 7, y su comportamiento fuera de la configuracion probada no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ8R-DFlash2
- Build IQ8R sin DFlash2: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ8R
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Build IQ4R-V4 + DFlash2 (una tarjeta): https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4-DFlash2
- Build stock IQ4R-V4 + DFlash2: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
