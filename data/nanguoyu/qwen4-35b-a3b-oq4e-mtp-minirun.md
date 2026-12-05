# nanguoyu/Qwen4-35B-A3B-oQ4e-mtp-minirun

## Resumen

Qwen4-35B-A3B-oQ4e-mtp-minirun es un reempaquetado byte a byte del checkpoint cuantizado `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, que a su vez es una cuantizacion de precision mixta (oQ4e, generada con oMLX 0.8.5) del modelo base `Qwen/Qwen4-35B-A3B` del equipo Qwen (Alibaba Cloud). No se trata de un modelo nuevo ni de un reentrenamiento: es el mismo contenido numerico del checkpoint fuente, reorganizado en el formato de contenedor propietario `qwen4_moe_container` version 1 que consume el runtime Minirun.

El interes de esta publicacion es de infraestructura, no de modelado. Minirun esta disenado para ejecutar modelos grandes desde disco con un presupuesto de memoria configurable, lo que permite correr un modelo MoE de 35B parametros totales en hardware de Apple Silicon con 32 GB de RAM a costa de latencia alta (1,45 s por token con 2,7 GB de huella pico en un M1 Pro). El repositorio ocupa 34,4 GB y omite deliberadamente la torre de vision.

La relevancia es acotada: sirve a quien quiera reproducir inferencia de Qwen4-35B-A3B en Mac sin cargar el modelo completo en memoria, y a quien necesite auditar la integridad del repack mediante el manifiesto SHA-256 incluido. Para cualquier otro caso de uso conviene acudir al checkpoint original o a la cuantizacion MLX de la que deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (derivada de Qwen4-35B-A3B; detalles de capas no disponibles en la informacion proporcionada) |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit precision mixta (oQ4e, generada con oMLX 0.8.5); este repo no recuantiza |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `qwen4_moe_container` v1 (archivos `.tile`, `.bin`, `.rowpage`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen/Qwen4-35B-A3B`, un MoE con 35B parametros totales y 3B activos por token. La model card del repack no describe la arquitectura interna (numero de capas, dimension oculta, numero de expertos, funcion de activacion) ni los datos de entrenamiento, el numero de tokens procesados o las etapas de alineamiento (RLHF/DPO). Lo unico deducible de la estructura del contenedor es que existen 40 capas (`layer00` a `layer39`), cada una con proyecciones `gate`, `up` y `down` por experto enrutado, ademas de una capa de prediccion multi-token (`mtp00`) y una tabla de embeddings n-grama (`ple01`).

La innovacion tecnica de esta publicacion es el formato de almacenamiento, no el modelo. Cada proyeccion de experto enrutado se guarda como un tile contiguo (valores empaquetados, escalas y sesgos juntos), de modo que una lectura de disco recupera una proyeccion completa. La cabeza de salida se divide en tiles de 512 filas, y la tabla de embeddings n-grama se almacena en paginas de fila. Todos los demas tensores se copian enteros, alineados a fronteras de 16 KiB. El manifiesto `manifest.json` (2,2 MB) registra para cada uno de los 2.927 tensores conservados su shard de origen, offset, longitud y SHA-256, lo que permite verificar que el repack es byte a byte identico al fuente.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen4-35B-A3B.
- Prediccion multi-token (capa MTP incluida en el contenedor), que el runtime puede aprovechar para decodificacion especulativa.
- Razonamiento y generacion de codigo: capacidades propias del modelo base, no documentadas en esta model card.
- Tool calling y uso de agentes: no documentado en la informacion proporcionada.
- Capacidades multilingues: no documentadas.
- Vision: no disponible en este repositorio; la torre de vision fue eliminada (333 tensores, 893.142.496 bytes).
- Ejecucion desde disco con presupuesto de memoria configurable mediante Minirun.

## Casos de uso

- Inferencia local en Apple Silicon con RAM limitada: Minirun lee los pesos desde un disco externo y mantiene en memoria solo lo que el presupuesto permita. En un M1 Pro de 32 GB, con 0,45 GB de huella, genera a 2,15 s por token; con 2,7 GB, a 1,45 s. Es el escenario para el que se diseno el contenedor.
- Reproduccion y verificacion de inferencia: la model card documenta que Minirun genero los mismos token ids que `mlx-vlm` en las 37 pruebas de una pregunta corta y las 16 de un prompt de 3.018 tokens, lo que permite usar este repo como referencia de validacion de runtimes.
- Auditoria de integridad de cuantizaciones: el manifiesto con SHA-256 por tensor y por archivo permite comprobar que una cuantizacion no ha alterado pesos respecto al checkpoint fuente.
- Desarrollo y pruebas de runtimes alternativos: el formato de tiles contiguos por experto enrutado sirve como banco de pruebas para implementaciones de carga por streaming en MoE.
- Archivado offline en medios externos: al ser un unico contenedor de 34,4 GB con verificacion criptografica, es adecuado para distribuir el modelo en soportes fisicos sin conexion.
- Docencia e investigacion sobre tecnicas de memoria mapeada: el diseno de paginas de fila y tiles de 512 filas para la cabeza de salida es un ejemplo concreto de como estructurar pesos para acceso por bloques.

## Benchmarks y rendimiento

La model card solo reporta mediciones de latencia y huella de memoria, no resultados de calidad (MMLU, HumanEval, GSM8K u otros). No se han publicado resultados de benchmarks en la informacion disponible.

| Medicion | Entorno | Valor |
|---|---|---|
| Latencia por token (pesos densos y cabeza en memoria) | MacBook Pro M1 Pro, 32 GB, disco externo | 1,45 s |
| Huella pico de memoria (mismo modo) | MacBook Pro M1 Pro, 32 GB | 2,7 GB |
| Latencia por token (modo suelo, sin nada en memoria) | MacBook Pro M1 Pro, 32 GB | 2,15 s |
| Huella pico de memoria (modo suelo) | MacBook Pro M1 Pro, 32 GB | 0,45 GB |
| Coincidencia de token ids con mlx-vlm | Pregunta corta | 37/37 |
| Coincidencia de token ids con mlx-vlm | Prompt de 3.018 tokens | 16/16 |

## Requisitos de hardware

- Almacenamiento: 34,4 GB para el contenedor completo, preferiblemente en unidad externa segun el diseno de Minirun.
- VRAM/RAM: el modo suelo funciona con 0,45 GB de huella pico; el modo con pesos densos y cabeza en memoria requiere 2,7 GB. No es una cifra de VRAM de GPU, sino de memoria del proceso.
- GPU recomendadas: la unica configuracion medida es un Apple M1 Pro con 32 GB. No hay datos para A100, H100 ni RTX 4090, y el formato de contenedor esta pensado para el runtime Minirun, no para CUDA.
- GPU de consumo: el modelo base cuantizado a 4-bit ocupa 34,4 GB, por lo que no cabe en GPUs de consumo de 24 GB; en tarjetas de 48 GB o mas podria plantearse solo con runtimes compatibles, que no estan documentados para este formato.
- Despliegue: Minirun es el unico runtime documentado para este contenedor. Para vLLM, llama.cpp, Ollama o TGI habria que usar el checkpoint original o la cuantizacion MLX fuente.
- Latencia y throughput: 1,45-2,15 s por token en M1 Pro, es decir, menos de 1 token por segundo. No apto para interaccion en tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| nanguoyu/Qwen4-35B-A3B-oQ4e-mtp-minirun | 35B totales / 3B activos | no disponible | Contenedor Minirun | Apache 2.0 | Repack byte a byte, sin vision, ejecucion desde disco |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B totales / 3B activos | no disponible | Pesos MLX | Apache 2.0 | Checkpoint fuente, incluye torre de vision |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Safetensors (presumible) | Apache 2.0 | Modelo base sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la unica comparacion documentada es la equivalencia de token ids entre Minirun y mlx-vlm.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitacion de calidad, sesgo o alucinacion del modelo base Qwen4-35B-A3B se hereda sin cambios.
- La torre de vision ha sido eliminada, por lo que este repositorio no puede procesar imagenes aunque el modelo base sea multimodal.
- El formato de pesos es propietario (`qwen4_moe_container` v1) y solo lo lee Minirun; no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- La latencia de 1,45-2,15 s por token hace inviable el uso interactivo; esta pensado para escenarios por lotes o de experimentation con restricciones de memoria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el equipo Qwen; se recomienda verificar el manifiesto SHA-256 antes de confiar en el.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al modelo base; conviene revisar los terminos del proyecto Minirun para el runtime, que no se detallan en la model card.
- No hay informacion sobre idiomas soportados, longitud de contexto ni composicion del dataset de entrenamiento en la documentacion disponible.
- El modelo base esta fechado en 2026 y su model card no forma parte de la informacion proporcionada; los datos de arquitectura y entrenamiento deberian consultarse en el repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nanguoyu/Qwen4-35B-A3B-oQ4e-mtp-minirun
- Checkpoint fuente (MLX): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Revision del checkpoint fuente: 1818a053e7a73515b84be7661dd628c4db7e375f
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base citada en la licencia: 849378c8db0d4537b7c6731738147378729d8920
- Runtime Minirun: https://minirun.dev
