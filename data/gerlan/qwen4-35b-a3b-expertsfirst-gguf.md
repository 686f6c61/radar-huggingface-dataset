# Gerlan/Qwen4-35B-A3B-ExpertsFirst-GGUF

## Resumen

Qwen4-35B-A3B-ExpertsFirst-GGUF es una cuantizacion experimental en formato GGUF del checkpoint Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de tipo image-text-to-text. La publica el usuario Gerlan bajo licencia Apache 2.0, manteniendo la licencia del checkpoint original de Qwen. El objetivo declarado es permitir la inferencia local de un modelo MoE de gran tamano en hardware de consumo: concretamente, una RTX 3060 con 12 GB de VRAM y 32 GB de RAM de sistema.

La innovacion principal no esta en el modelo base sino en el empaquetado: los tensores cuantizados se reorganizan por rol ("ExpertsFirst"), de modo que los tensores de los expertos enrutados se agrupan en los primeros shards y el resto de pesos (incluida la tabla de embeddings por capa de 11,52 GB en IQ4_NL) se aisla en un tercer shard. Esto permite cargar selectivamente las partes calientes en VRAM y delegar el resto en memoria host, con un runtime parcheado que habilita host share para las 40 capas MoE.

El resultado es un artefacto de 23,59 GB que, segun el autor, alcanza 50,33 tokens/s en frio y una mediana de 59,36 tokens/s en caliente sobre el hardware citado, con 65.536 tokens de capacidad de contexto y cache KV en Q8. Es una publicacion de nicho, con 1.255 descargas y orientada a experimentation local mas que a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal image-text-to-text |
| Parametros totales | 55.518.065.792 (55,5 mil millones, segun safetensors del checkpoint base) |
| Parametros activos | 35B segun la denominacion del modelo base (dato no verificado en la informacion disponible) |
| Longitud de contexto | 65.536 tokens de capacidad en el preset de benchmark (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | Mixta: IQ2_XS (gate y up de expertos enrutados), IQ2_S (down de expertos), IQ4_NL (tabla de embeddings por capa), Q8_0 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards principales + 1 archivo separado de proyector de vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos de 55,5 mil millones de parametros totales y aproximadamente 35B activos por token, con capacidad multimodal (procesa imagen y texto y genera texto). La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card del checkpoint original de Qwen, que no se ha incluido en la informacion proporcionada.

La aportacion tecnica de esta ficha es el empaquetado ExpertsFirst y la cuantizacion mixta guiada por una importance matrix local. Los tensores de los expertos enrutados se reparten en dos shards (75 y 45 tensores respectivamente), con proyecciones gate y up en IQ2_XS y proyecciones down en IQ2_S. El tercer shard contiene la tabla de embeddings por capa de 11,52 GB en IQ4_NL, y el proyector de vision se distribuye aparte en un archivo Q8_0 de 614 MB. Los dos primeros shards suman 12,07 GB y son los que se cargan en la "arena" de VRAM en la prueba local. El runtime empleado, RustingStrata v1.5.1 (y posteriores), incorpora un parche de Windows que acepta la direccion de dispositivo CUDA devuelta para memoria host registrada cuando difiere de la direccion de CPU, lo que habilita el host share en las 40 capas MoE.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational" del repositorio.
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text), con proyector de vision separado en Q8_0.
- Razonamiento con modo de razonamiento desactivable: el benchmark se ejecuto con "reasoning disabled", lo que implica que el modelo base soporta un modo de razonamiento activable.
- Decodificacion especulativa mediante MTP (multi-token prediction), desactivada en el benchmark pero presente en el preset.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere exposicion via API compatible con OpenAI en el runtime RustingStrata (http://127.0.0.1:18786/v1).

## Casos de uso

- Inferencia local en GPU de consumo: el caso de uso central del artefacto. Con 12 GB de VRAM y 32 GB de RAM se puede servir un MoE de 55,5B totales gracias al reparto entre shards cargados en VRAM y pesos en memoria host, con decodificacion de aproximadamente 59 tokens/s en caliente.
- Asistentes conversacionales con contexto largo: el preset configura 65.536 tokens de contexto con cache KV en Q8, suficiente para mantener conversaciones multi-turno extensas o procesar documentos largos junto a imagenes en una sola sesion.
- Analisis de imagenes con descripcion textual: el proyector de vision en Q8_0 permite alimentar capturas, diagramas o fotografias y obtener descripciones o respuestas en texto, con el coste de vision delegado a CPU mediante la variable STRATA_VISION_CPU.
- Experimentacion e investigacion sobre cuantizacion MoE: el empaquetado ExpertsFirst y la mezcla IQ2_XS/IQ2_S/IQ4_NL sirven como banco de pruebas para estudiar el impacto de cuantizaciones agresivas en modelos con expertos enrutados y para validar tecnicas de offloading selectivo.
- Despliegue de bajo coste en estaciones de trabajo Windows: con el ejecutable oficial de RustingStrata y el preset incluido, se levanta un servidor compatible con la API de OpenAI en localhost, util para prototipos internos sin depender de la nube.
- Procesamiento por lotes de prompts largos con reutilizacion de cache: la diferencia entre el tiempo hasta el primer token en frio (34,58 s) y en caliente (0,201 s) con reutilizacion de 32.739 tokens hace viable reutilizar un mismo contexto largo para multiples consultas cortas.
- Evaluacion comparativa de runtimes: los datos de benchmark con hash del ejecutable y mediciones por ejecucion permiten reproducir y comparar el rendimiento de RustingStrata frente a otros backends GGUF en el mismo hardware.

## Benchmarks y rendimiento

Los unicos datos publicados son los del benchmark local del autor, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.), que no estan disponibles en la informacion proporcionada.

Entorno: Windows 11 Pro, Intel Core i7-9700F, 32 GB de RAM, RTX 3060 de 12 GB, RustingStrata v1.5.1 con parche de Windows, contexto de 65.536 tokens, cache KV Q8, una peticion simultanea, 4 hilos, host share 2, MTP desactivado. Prompt de 32.744 tokens, generacion de 256 tokens con razonamiento desactivado.

| Cache de prompt | Ejecuciones | Tokens/s de decodificacion | Tiempo hasta el primer token |
|---|---:|---:|---:|
| Frio | 1 | 50,33 | 34,58 s |
| Caliente | 3 | 59,36 (mediana) | 0,201 s (mediana) |

Muestras de decodificacion en caliente, en orden: 63,81, 58,42 y 59,36 tokens/s. En frio no se reutilizo ningun token del prompt; en caliente se reutilizaron 32.739 tokens por ejecucion.

## Requisitos de hardware

- VRAM: 12 GB es el minimo practico segun el autor; los dos primeros shards (12,07 GB) se cargan en la arena de VRAM y el resto se delega en memoria host.
- RAM de sistema: 32 GB en la configuracion de referencia; imprescindible para alojar el shard de embeddings de 11,52 GB y el resto de pesos no cargados en GPU.
- GPU recomendadas: RTX 3060 de 12 GB (probada). Cualquier GPU con 12 GB o mas de VRAM deberia poder ejecutar el preset; con 16-24 GB se podria reducir el offloading. No hay datos de rendimiento en A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB con 32 GB de RAM, con decodificacion cercana a 59 tokens/s en caliente.
- Opciones de despliegue: RustingStrata (runtime previsto por el autor, version 1.6.1 o superior en Windows x64; el fix de CUDA host share esta incluido upstream desde 1.6.0). El formato GGUF es compatible en teoria con otros backends GGUF, pero el empaquetado ExpertsFirst y el preset estan disenados para RustingStrata; no hay datos de funcionamiento en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: 34,58 s hasta el primer token en frio con 32.744 tokens de prompt; 0,201 s en caliente con cache; 50,33 tokens/s en frio y 59,36 tokens/s de mediana en caliente.

## Comparativa con modelos similares

No hay datos de benchmarks ni especificaciones de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. Como referencia estructural, se puede contrastar con el propio checkpoint base y con cuantizaciones GGUF convencionales del mismo modelo:

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gerlan/Qwen4-35B-A3B-ExpertsFirst-GGUF | 55,5B | 65.536 (preset) | GGUF mixto con reparto por rol | Apache 2.0 | Hugging Face, 1.255 descargas |
| Qwen/Qwen4-35B-A3B (base) | 55,5B | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF estandar del mismo base | 55,5B | no disponible | GGUF uniforme | Apache 2.0 | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Cuantizacion muy agresiva: los expertos enrutados usan IQ2_XS e IQ2_S, lo que degrada la calidad respecto al checkpoint original; no se han publicado evaluaciones de calidad (perplejidad, benchmarks) que cuantifiquen esa perdida.
- Artefacto experimental: el autor lo etiqueta explicitamente como experimental y version v0.1; no hay garantias de estabilidad ni de soporte a largo plazo.
- Dependencia de un runtime concreto: el preset y el reparto por shards estan pensados para RustingStrata; ejecutarlo en otros backends GGUF puede no funcionar o requerir ajustes no documentados.
- Entorno de referencia muy especifico: los datos de rendimiento provienen de una unica configuracion (Windows 11, i7-9700F, RTX 3060, RustingStrata v1.5.1 con parche); no son extrapolables a Linux, otras GPU ni otros runtimes.
- Una sola peticion simultanea en el benchmark: no hay datos de concurrencia ni de throughput agregado en produccion.
- Idiomas no declarados: el repositorio no especifica que idiomas soporta el modelo, lo que impide garantizar calidad multilingue.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones de fidelidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos: no disponible; no se documentan evaluaciones de sesgo.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar la atribucion (archivo NOTICE) y cumplir las condiciones del checkpoint base de Qwen.
- Nombres de archivo inconsistentes: la model card referencia `gerlanss/Qwen4-35B-A3B-ExpertsFirst-IQ2-Mixed-GGUF` y `Qwen4-35B-A3B-3060-ExpertsFirst-00001-of-00003.gguf`, mientras que el ID del repositorio es `Gerlan/Qwen4-35B-A3B-ExpertsFirst-GGUF`; conviene verificar los nombres reales antes de descargar.
- Vision delegada a CPU: con STRATA_VISION_CPU activado, el procesamiento de imagenes se ejecuta en CPU, lo que anade latencia en cargas con muchas imagenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gerlan/Qwen4-35B-A3B-ExpertsFirst-GGUF
- Checkpoint base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision concreta del checkpoint base citada por el autor: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Runtime RustingStrata (repositorio): https://github.com/RustingStudio/RustingStrata
- Release RustingStrata 1.6.1: https://github.com/RustingStudio/RustingStrata/releases/tag/v1.6.1
- Pull request con el fix de CUDA host share en Windows: https://github.com/RustingStudio/RustingStrata/pull/227
