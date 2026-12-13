# cyber-pirates/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es un empaquetado en formato Basalt (version 2) del checkpoint BF16 sin censura `kitaniai/Qwen4-35B-A3B-Uncensored`, que a su vez deriva del modelo base `Qwen/Qwen4-35B-A3B` de Alibaba Qwen. El modelo es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token, disenado para generacion de texto, razonamiento, codigo y vision, con una ventana de contexto larga y soporte de decodificacion especulativa mediante drafters.

El pack lo publica el usuario `cyber-pirates` y lo cuantiza `Shockem` con la herramienta `convert.py` del proyecto Basalt. Los expertos enrutados se almacenan en NVFP4, las proyecciones densas en int8 por fila, la tabla n-gram en Q8_0 y se incluye el drafter de bloques DFlash 2 de RadixArk junto con el MTP oficial de Qwen. El resultado es un unico fichero `.basalt` de 41.798 GiB (44.880.788.958 bytes) que se sirve con el motor Basalt, no con llama.cpp, vLLM ni Ollama.

La relevancia de esta ficha es doble: por un lado documenta una variante "uncensored" que aplica una ablacion ortogonal que preserva magnitud (Heretic 2.1.0) sobre 34 tensores de proyeccion, manteniendo el layout original incluida la vision; por otro, muestra un pipeline de cuantizacion mixta NVFP4/int8/Q8_0 con decodificacion especulativa integrada, un enfoque poco habitual en el ecosistema open source y orientado a despliegue en una o varias GPU con el motor Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con proyecciones densas, hyper-connections y modulo de vision; deriva de Qwen4-35B-A3B |
| Parametros totales | 35B (segun nomenclatura del modelo; no se detalla desglose exacto) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados NVFP4; proyecciones densas int8 por fila (escala FP32, amax/127); tabla n-gram Q8_0; hyper-connections E4M3 con escala BF16 por fila; drafter DFlash 2 en BF16; MTP con dense y expertos Q2_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (version 2), un unico fichero de 41.798 GiB; no incluye safetensors ni GGUF estandar |
| Tamano del repo | 44,9 GB |
| Modelo base | kitaniai/Qwen4-35B-A3B-Uncensored (revision base c06f0c1) |
| Herramienta de cuantizacion | convert.py del proyecto Basalt (regla de Model Optimizer para NVFP4) |
| Drafter incluido | DFlash 2 de RadixArk (revision cb9d9b21), 5 capas, block size 8, lee capas objetivo 19, 23, 27, 31 y 35, BF16, 754 MiB |
| Motor compatible | Basalt 0.7.1 (engine 02b525dd1) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de Qwen con 35B parametros totales y 3B activos, que incorpora proyecciones densas de atencion, GDN (gated delta network) y shared-expert, ademas de hyper-connections y un proyector de vision (`model.visual.*`). El checkpoint sin censura de Kitani modifica 34 tensores de proyeccion mediante Heretic 2.1.0, una tecnica de ablacion ortogonal que preserva la magnitud, y conserva el layout upstream completo, incluida la torre de vision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

El empaquetado Basalt reorganiza los pesos en secciones especializadas: expertos enrutados en NVFP4 (16,875 GiB), seccion `gguf` de 21,273 GiB dominada por la tabla n-gram (160.003.584 filas de 128 dimensiones en Q8_0), proyecciones densas int8 (1,323 GiB), pool denso residual (0,121 GiB), hyper-connections FP8 (0,329 GiB, 168 tensores) y el drafter de bloques. La innovacion tecnica principal es la decodificacion especulativa integrada: por defecto Basalt usa DFlash 2 en una sola GPU y el MTP oficial cuando hay varias GPU, con flags `--drafter dflash2` y `--drafter mtp`. El proceso de construccion requirio varias pasadas de `convert.py` (`--dense-i8`, `--hc-fp8`, `--one-copy`, `--mtp`) para evitar duplicar tensores de hyper-connection, que en la version anterior (47.149.995.709 bytes) impedian la carga.

## Capacidades

- Generacion de texto y razonamiento multi-turno sobre el modelo base Qwen4-35B-A3B.
- Generacion de codigo y matematicas, heredadas del checkpoint Qwen subyacente.
- Procesamiento de vision: el pack incluye el proyector visual del checkpoint (`vision/mmproj` y `vision/text_vocab`), por lo que conserva la capacidad multimodal del modelo original.
- Decodificacion especulativa con DFlash 2 (block size 8) y con MTP oficial, lo que acelera la generacion en Basalt.
- Variante "uncensored": la ablacion de Heretic 2.1.0 reduce los rechazos del modelo en temas sensibles, sin ser una abliteracion completa (el autor remite al pack abliterated para ese caso).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; depende del modelo base Qwen4-35B-A3B.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Despliegue de inferencia en una sola GPU con Basalt: el pack esta pensado para `basalt serve models/Qwen4-35B-A3B-Uncensored-NVFP4.basalt`, con DFlash 2 activo por defecto, lo que permite servir el modelo en un solo acelerador con decodificacion especulativa.
- Servicio multi-GPU con MTP: en configuraciones de varias GPU, Basalt usa el MTP oficial como drafter por defecto, lo que resulta adecuado para entornos de produccion con mayor throughput y menor latencia por token.
- Asistentes conversacionales sin filtros restrictivos: la ablacion de Heretic 2.1.0 reduce los rechazos en temas sensibles, util para investigación sobre alineacion, red teaming o generacion creativa sin restricciones excesivas.
- Procesamiento de documentos con componentes visuales: al conservar el proyector de vision, el pack puede emplearse en tareas de comprension de imagenes y texto dentro de Basalt, siempre que el motor exponga esa ruta.
- Generacion de codigo y asistencia tecnica: hereda las capacidades del Qwen4-35B-A3B base, con 3B parametros activos por token, lo que reduce el coste computacional frente a un modelo denso de 35B.
- Investigacion sobre cuantizacion mixta: el fichero documenta una combinacion NVFP4/int8/Q8_0/E4M3 con tabla n-gram y drafters, util como referencia para estudiar el impacto de cada seccion en calidad y velocidad.
- Experimentacion con decodificacion especulativa: la presencia de dos drafters (DFlash 2 y MTP) permite comparar estrategias de aceleracion sobre el mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 41.798 GiB, por lo que la inferencia requiere al menos esa cantidad de memoria agregada entre GPU y, si el motor lo permite, memoria del sistema; no se detalla el reparto exacto entre VRAM y RAM.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona configuraciones de una GPU (con DFlash 2) y de varias GPU con peer GPUs (con MTP).
- Cabe en consumer GPU: no es viable en GPUs de consumo de 24 GB o 48 GB por el tamano del fichero; se necesita un entorno multi-GPU o con memoria unificada de gran capacidad.
- Opciones de despliegue: exclusivamente Basalt 0.7.1 (engine 02b525dd1) con `basalt serve`; no es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato `.basalt`.
- Latencia y throughput: no disponibles; el autor solo confirma que con tres peer GPUs y `--spec 2` el motor alcanzo el estado READY y cargo la capa de draft.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4-Basalt | 35B totales / 3B activos | no disponible | `.basalt` | Apache 2.0 | Pack cuantizado con DFlash 2 y MTP, solo Basalt |
| kitaniai/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache 2.0 (heredada) | Checkpoint sin censura de origen, sin cuantizar |
| Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt | 35B totales / 3B activos | no disponible | `.basalt` | Apache 2.0 | Variante abliterada completa, referenciada por el autor |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors | Apache 2.0 | Modelo base oficial de Alibaba Qwen |

## Limitaciones y advertencias

- La ablacion "uncensored" no equivale a una abliteracion completa; el autor remite explicitamente al pack abliterated para quien busque eliminar por completo los rechazos.
- Riesgo de alucinacion y de generar contenido sensible: al reducir los filtros, aumenta la probabilidad de respuestas no deseadas en produccion; se recomienda moderacion externa.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del checkpoint Qwen4-35B-A3B subyacente.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el checkpoint sin censura pueden arrastrar condiciones adicionales no detalladas; conviene verificar las licencias de `kitaniai/Qwen4-35B-A3B-Uncensored` y de `Qwen/Qwen4-35B-A3B`.
- Dependencia de un motor propietario del formato: el fichero solo carga en Basalt 0.7.1; no hay conversion a GGUF ni a safetensors publicada en este repo.
- El proceso de construccion requirio pasadas especificas (`--one-copy`, `--mtp`) para evitar tensores duplicados de hyper-connection; la version anterior no cargaba, lo que indica fragilidad del pipeline.
- El modelo base Kitani sigue la revision `c06f0c1` y no contiene la actualizacion MTP oficial, que se injerto desde el commit `e45bb952` de Qwen; cualquier divergencia entre ambas revisiones no esta documentada.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente.

## Enlaces

- Hugging Face del pack: https://huggingface.co/cyber-pirates/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Checkpoint sin censura de origen: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack abliterated referenciado: https://huggingface.co/Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
