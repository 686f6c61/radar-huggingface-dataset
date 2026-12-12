# nanguoyu/Qwen4-35B-A3B-oQ4e-mtp-minirun

## Resumen

Qwen4-35B-A3B-oQ4e-mtp-minirun es un repositorio de pesos derivado de Qwen4-35B-A3B, el modelo Mixture-of-Experts de la familia Qwen desarrollado por el equipo Qwen de Alibaba Cloud. No se trata de un modelo nuevo ni de un reentrenamiento: es un reempaquetado byte a byte del checkpoint cuantizado de mlx-community (Qwen4-35B-A3B-oQ4e-mtp, cuantizacion mixta oQ4e generada con oMLX 0.8.5) en el formato de contenedor que lee Minirun, una herramienta de inferencia orientada a Apple Silicon. El autor del repositorio es el usuario nanguoyu.

La relevancia de esta publicacion es practica mas que cientifica. El modelo base tiene 35.000 millones de parametros totales con 3.000 millones activos por token (arquitectura MoE), y este contenedor reorganiza los pesos para que la inferencia funcione con un presupuesto de memoria muy ajustado leyendo desde disco. Segun la model card, en un MacBook Pro con M1 Pro y 32 GB se obtuvieron los mismos token ids que el codigo del publicador (mlx-vlm) con una latencia de 1,45 s por token con 2,7 GB de pico en memoria, y 2,15 s por token con solo 0,45 GB cuando no se retiene nada en memoria.

El contenedor ocupa 34,4 GB en 85 ficheros de datos repartidos en 43 directorios, e incluye la capa de prediccion multi-token (MTP) del modelo original. La torre de vision queda excluida del repack (333 tensores, 893.142.496 bytes), por lo que el contenedor es solo de texto. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capa de prediccion multi-token (MTP); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 35.000 millones (segun el nombre del modelo base) |
| Parametros activos | 3.000 millones (segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits mixta (oQ4e, generada con oMLX 0.8.5); el repack no recuantiza |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `qwen4_moe_container` version 2 (ficheros `-experts.bundle`, `-deterministic.bin`, `.tile`, `.rowpage`); no es safetensors ni GGUF |
| Tamano del repositorio | 53,5 GB en Hugging Face; 34.381.373.440 bytes (34,4 GB) de datos en 85 ficheros |
| Fichero de datos mayor | 12.850.503.680 bytes |
| Tensores conservados | 2.927 tensores del origen (excluida la torre de vision) |
| Capas | 40 (`layer00` a `layer39`) mas `ple01`, `global00` y `mtp00` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos en el que cada token activa aproximadamente 3.000 millones de parametros de un total de 35.000 millones. La model card del repack no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base, que no se incluye en la informacion proporcionada. Lo que si se deduce de la estructura del contenedor es que el modelo incorpora una tabla de embeddings n-gram (`ple01-ngram.rowpage`), un cabezal de salida (`global00-head.tile`) y una capa de prediccion multi-token (`mtp00`) con expertos enrutados propios.

La innovacion tecnica de este repositorio no esta en el modelo sino en el formato de almacenamiento. Cada experto enrutado se guarda como un unico registro co-localizado en `-experts.bundle` con sus proyecciones `gate`, `up` y `down` (valores empaquetados, escalas y sesgos) contiguas y alineadas a 16 KiB, de modo que un experto equivale a una sola lectura de disco. El cabezal de salida se almacena en teselas de 512 filas y la tabla de embeddings n-gram en paginas de fila. El `manifest.json` (2.219.733 bytes) registra para cada tensor su shard, offset, longitud y SHA-256 de origen, ademas de su ubicacion en el repositorio, lo que permite verificar que el repack es byte a byte identico al checkpoint fuente. Los ficheros `config.json`, `encoding_qwen4.py`, `generation_config.json` y `tiktoken.model` se copian sin modificar del origen.

## Capacidades

- Generacion de texto autoregresiva con decodificacion multi-token: la presencia de la capa `mtp00` indica soporte de prediccion especulativa de varios tokens, aunque el rendimiento concreto no esta documentado en la informacion disponible.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B; no se detallan en la model card del repack.
- Inferencia con presupuesto de memoria configurable: Minirun permite fijar cuanta memoria retener (desde cero hasta mantener en memoria los pesos densos por capa y el cabezal de salida).
- Lectura bajo demanda desde disco: en el modo de minima memoria, cada token lee del disco solo los expertos y tensores que necesita.
- Verificabilidad criptografica: SHA-256 por tensor, por fichero, por experto en las cabeceras de los bundles y por cada 1.024 paginas en el fichero de paginas de fila.
- Capacidades de vision: no disponibles en este contenedor, ya que la torre de vision se excluye deliberadamente.
- Soporte de tool calling, agentes y capacidades multilingues: no documentado en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon con memoria limitada: el caso de uso central del repositorio. En un M1 Pro de 32 GB se ejecuta el modelo con un pico de 0,45 GB de memoria y 2,15 s por token en el modo de minima retencion, lo que permite correr un MoE de 35.000 millones en equipos donde no cabria en RAM.
- Prototipado y evaluacion de modelos grandes en portatiles: investigadores que quieran probar el comportamiento de Qwen4-35B-A3B sin acceso a GPU de datacenter pueden usar este contenedor con Minirun sobre un SSD externo, aceptando la latencia de 1,45 s por token en modo con pesos densos en memoria.
- Verificacion de integridad de checkpoints cuantizados: el `manifest.json` con SHA-256 por tensor permite auditar que una cuantizacion o un repack no ha alterado los bytes originales, util en pipelines de publicacion de modelos.
- Sistemas con almacenamiento rapido y RAM escasa: entornos tipo edge o embebidos con NVMe y poca memoria pueden beneficiarse del diseno de lectura por experto co-localizado, que minimiza las lecturas por token.
- Experimentacion con decodificacion multi-token: la inclusion de la capa MTP permite estudiar tecnicas de prediccion especulativa sobre el checkpoint original sin reentrenar.
- Reproduccion de resultados del publicador: la model card confirma que Minirun genera los mismos token ids que mlx-vlm en las pruebas realizadas (37 tokens en una pregunta corta y 16 en un prompt de 3.018 tokens), lo que sirve como base para validar implementaciones alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las mediciones de inferencia del autor en un MacBook Pro M1 Pro de 32 GB:

| Escenario | Memoria retenida | Pico de memoria | Latencia por token |
|---|---|---|---|
| Pesos densos por capa y cabezal en memoria | Si | 2,7 GB | 1,45 s |
| Minima retencion (lectura total desde disco) | No | 0,45 GB | 2,15 s |

La prueba de correccion consistio en comparar los token ids generados por Minirun con los de mlx-vlm: coincidencia total en 37 tokens (pregunta corta) y 16 tokens (prompt de 3.018 tokens).

## Requisitos de hardware

- Almacenamiento: 34,4 GB de datos mas metadatos; el repositorio completo en Hugging Face ocupa 53,5 GB. Se recomienda SSD (idealmente NVMe o Thunderbolt) porque el modo de minima memoria lee del disco en cada token.
- Memoria: el modo de minima retencion funciona con un pico de 0,45 GB; el modo con pesos densos y cabezal en memoria requiere 2,7 GB de pico. El presupuesto es configurable en Minirun.
- Hardware validado: MacBook Pro con Apple M1 Pro y 32 GB de RAM, con el contenedor en una unidad externa.
- GPU dedicadas (A100, H100, RTX 4090): no hay datos en la informacion disponible sobre su uso con este contenedor; el formato esta disenado para Minirun en Apple Silicon.
- Cabe en GPU de consumo: no disponible; el formato de contenedor no es compatible con llama.cpp, vLLM, TGI ni Ollama segun la informacion proporcionada.
- Opciones de despliegue: Minirun (formato nativo); el checkpoint fuente puede usarse con mlx-vlm, que sirvio como referencia de correccion.
- Latencia: 1,45-2,15 s por token en el hardware medido; no hay datos de throughput agregado ni de latencia en otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp-minirun (este) | 35B / 3B | no disponible | 4 bits mixta (oQ4e) | Apache 2.0 | Contenedor Minirun |
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible | Original (BF16 u otro, no disponible) | Apache 2.0 | safetensors (presumible, no confirmado) |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp (origen) | 35B / 3B | no disponible | 4 bits mixta (oQ4e) | Apache 2.0 | Formato MLX |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de calidad con alternativas de la misma categoria; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitacion de calidad, sesgo o alucinacion del Qwen4-35B-A3B original se hereda intacta, ya que el repack no modifica ningun byte de los pesos.
- Sin vision: la torre de vision se excluye del contenedor (333 tensores, 893.142.496 bytes), por lo que no puede procesar imagenes aunque el modelo base pudiera.
- Formato propietario: el contenedor `qwen4_moe_container` version 2 solo lo lee Minirun; no es utilizable directamente con vLLM, llama.cpp, Ollama, TGI ni otras herramientas habituales.
- Dependencia de disco: en el modo de minima memoria, cada token implica lecturas de disco; un almacenamiento lento degradara la latencia mucho mas alla de los 2,15 s medidos en el M1 Pro.
- Latencia alta para uso interactivo: 1,45-2,15 s por token es adecuado para experimentacion por lotes o prototipado, no para chat en tiempo real.
- Idiomas y contexto no documentados: la model card no especifica la ventana de contexto ni la cobertura linguistica; hay que consultar la documentacion del modelo base.
- Sin datos de benchmarks de calidad ni de sesgos: no se puede evaluar el rendimiento relativo frente a alternativas con la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el aviso de copyright de Alibaba Cloud (2026) debe conservarse; el fichero `LICENSE` se copia sin modificar del modelo base.
- Popularidad baja: 97 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nanguoyu/Qwen4-35B-A3B-oQ4e-mtp-minirun
- Checkpoint fuente (mlx-community): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Revision del checkpoint fuente: b2ba2a33a33b9885ec2795ad418bcf54735499d1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base citada en la licencia: 849378c8db0d4537b7c6731738147378729d8920
- Minirun: https://minirun.dev
