# nanguoyu/Qwen4-35B-A3B-oQ4e-mtp-minirun

## Resumen

Qwen4-35B-A3B-oQ4e-mtp-minirun es un reempaquetado byte a byte del checkpoint cuantizado `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, que a su vez es una cuantizacion mixta de precision (oQ4e, generada con oMLX 0.8.5) del modelo base `Qwen/Qwen4-35B-A3B` del equipo Qwen (Alibaba Cloud). El repositorio no introduce ninguna recuantizacion ni cambio numerico: cada byte de peso es identico al del checkpoint fuente, solo reordenado en el formato de contenedor propietario `qwen4_moe_container` version 1 que consume el runtime Minirun.

El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, orientado a ejecucion en hardware Apple Silicon mediante streaming desde disco. La relevancia de este repositorio es que permite ejecutar un MoE de 35B en equipos con memoria unificada limitada (el autor reporta funcionamiento con tan solo 0,45 GB de huella pico en un M1 Pro de 32 GB) leyendo los pesos bajo demanda desde un disco externo.

Este checkpoint conserva la cabeza de prediccion multi-token (MTP) del modelo original, lo que habilita decodificacion especulativa. La torre de vision ha sido eliminada del contenedor (333 tensores, 893.142.496 bytes), por lo que este artefacto es exclusivamente de texto. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capa de prediccion multi-token (MTP) |
| Parametros totales | 35B (aproximado, segun nombre del modelo base) |
| Parametros activos | 3B (aproximado, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits mixta (oQ4e, generada con oMLX 0.8.5); sin recuantizacion en este repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `qwen4_moe_container` v1 (archivos `.tile`, `.rowpage`, `.bin`); no es safetensors ni GGUF |
| Tamano del repositorio | 34,4 GB (34.382.716.928 bytes) en 167 archivos de datos y 43 directorios |
| Capas | 40 (`layer00` a `layer39`) |
| Tensores conservados | 2.927 (se excluyen 333 tensores de la torre de vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, donde cada capa contiene expertos enrutados almacenados como tiles independientes (`-gate.tile`, `-up.tile`, `-down.tile`, un tile por experto). Incluye una tabla de embeddings n-grama almacenada como paginas de filas (`ple01-ngram.rowpage`), una cabeza de salida almacenada en tiles de 512 filas y una capa MTP dedicada con tensores densos y expertos enrutados propios. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion de este artefacto es el formato de contenedor: cada proyeccion de experto enrutado se almacena como un tile contiguo (valores empaquetados, escalas y sesgos juntos), lo que permite una lectura secuencial por experto. Cada tensor se alinea a limites de 16 KiB. El `manifest.json` (2.221.033 bytes) registra para cada uno de los 2.927 tensores su shard, offset, longitud, SHA-256 y su ubicacion en este repositorio, permitiendo verificar la integridad del reempaquetado. La presencia de la capa MTP sugiere soporte para decodificacion especulativa en el runtime.

## Capacidades

- Generacion de texto autoregresiva (unica modalidad; la torre de vision fue eliminada).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B (no verificado en este artefacto).
- Prediccion multi-token mediante la capa MTP incluida en el contenedor.
- Ejecucion con presupuesto de memoria configurable: desde modo "floor" (nada en memoria, lectura por token desde disco) hasta mantener pesos densos de capa y cabeza de salida en RAM.
- Verificabilidad de pesos mediante tablas de digests SHA-256 por tensor, por tile y por cada 1.024 paginas de filas.
- Soporte de tool calling, agentes, capacidades multilingues o modos especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon con memoria limitada: el runtime Minirun lee los pesos desde un disco externo bajo un presupuesto de RAM configurable, permitiendo ejecutar un MoE de 35B en un MacBook Pro M1 Pro de 32 GB con 0,45 GB de huella pico.
- Despliegue en portatiles con menos de 16 GB de memoria unificada: al no requerir cargar el modelo completo, el artefacto hace viable un modelo de 34,4 GB en equipos que no podrian alojarlo en RAM.
- Pruebas de reproducibilidad de cuantizaciones: el manifest permite verificar byte a byte que el repack coincide con el checkpoint fuente de mlx-community, util para auditar pipelines de cuantizacion.
- Investigacion sobre decodificacion especulativa: la capa MTP incluida permite experimentar con prediccion multi-token sin necesidad de recuantizar el modelo.
- Escenarios offline o air-gapped: al ser un contenedor autocontenido con digests, puede distribuirse en disco y validarse localmente sin acceso a red.
- Prototipado de aplicaciones de texto en entornos de desarrollo con hardware de consumo, aceptando latencias de aproximadamente 1,45 a 2,15 segundos por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor unicamente reporta mediciones de rendimiento de inferencia:

| Medicion | Valor |
|---|---|
| Hardware de prueba | MacBook Pro M1 Pro, 32 GB, disco externo |
| Coincidencia de tokens con mlx-vlm | 37/37 en pregunta corta; 16/16 en prompt de 3.018 tokens |
| Latencia por token (pesos densos y cabeza en memoria) | 1,45 s |
| Huella pico (pesos densos y cabeza en memoria) | 2,7 GB |
| Latencia por token (modo floor, nada en memoria) | 2,15 s |
| Huella pico (modo floor) | 0,45 GB |

## Requisitos de hardware

- VRAM/RAM: no requiere cargar el modelo completo; el runtime opera con presupuestos desde 0,45 GB (floor) hasta 2,7 GB o mas segun los pesos que se mantengan en memoria.
- Almacenamiento: 34,4 GB para el repositorio completo; el archivo de datos mayor mide 12.850.503.680 bytes.
- GPU recomendadas: Apple Silicon (probado en M1 Pro con 32 GB de memoria unificada). No hay informacion sobre compatibilidad con A100, H100 o RTX 4090.
- GPU de consumo: el formato esta disenado para Apple Silicon; no se documenta soporte para GPUs NVIDIA consumer.
- Opciones de despliegue: exclusivamente el runtime Minirun (https://minirun.dev); no es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato de contenedor propietario.
- Latencia y throughput: 1,45 s/token con 2,7 GB de huella y 2,15 s/token con 0,45 GB en M1 Pro de 32 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp-minirun (este) | 35B totales / 3B activos | no disponible | Contenedor Minirun | Apache 2.0 | Minirun (Apple Silicon) |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B totales / 3B activos | no disponible | MLX | Apache 2.0 | mlx-vlm (Apple Silicon) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors | Apache 2.0 | Multiples (vLLM, TGI, etc.) |

La diferencia principal frente al checkpoint de mlx-community es el formato de almacenamiento: este repositorio prioriza el streaming desde disco con presupuesto de memoria acotado, mientras que el original esta pensado para carga en memoria unificada. El modelo base ofrece mayor portabilidad de runtime al usar safetensors estandar.

## Limitaciones y advertencias

- Sin capacidades de vision: la torre de vision fue eliminada del contenedor (333 tensores excluidos), por lo que no procesa imagenes.
- Formato propietario: solo funciona con el runtime Minirun; no es cargable por vLLM, llama.cpp, Ollama, TGI ni MLX directamente.
- Rendimiento limitado: 1,45 a 2,15 segundos por token en M1 Pro es adecuado para uso interactivo pero no para produccion de alto throughput.
- Dependencia de almacenamiento: en modo floor cada token lee desde disco, por lo que la velocidad del disco externo condiciona la latencia.
- Sesgos y alucinaciones: no hay informacion especifica sobre sesgos del modelo base ni sobre tasas de alucinacion en la informacion proporcionada.
- Idiomas y contexto: no disponible; no se documentan la ventana de contexto ni los idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B; conviene revisar los terminos del modelo base antes de desplegar en produccion.
- Verificacion: aunque el manifest permite auditar la integridad byte a byte, la calidad numerica depende del checkpoint fuente de mlx-community, no de este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nanguoyu/Qwen4-35B-A3B-oQ4e-mtp-minirun
- Checkpoint fuente: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Minirun: https://minirun.dev
