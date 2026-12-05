# Gerlan/Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF

## Resumen

Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF es una cuantizacion GGUF experimental de un checkpoint derivado de la familia Qwen4, concretamente del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un ajuste "sin censura" del modelo base Qwen4-35B-A3B. Lo publica el usuario Gerlan con el objetivo declarado de hacer viable la inferencia local de un modelo de mezcla de expertos (MoE) de gran tamano en una GPU de consumo, en concreto una RTX 3060 con 12 GB de VRAM y 32 GB de RAM de sistema.

La propuesta tecnica se apoya en dos ideas: un empaquetado "ExpertsFirst" que separa los tensores de los expertos enrutados en shards dedicados y los cuantiza de forma agresiva (IQ2_XS e IQ2_S), y un runtime especifico, RustingStrata, que permite descargar parte del calculo de las 40 capas MoE a memoria de host ("host share"). El resultado es un paquete de unos 23,59 GB repartido en tres shards mas un proyector de vision separado de 614 MB en Q8_0.

El modelo es multimodal (image-text-to-text) y esta pensado para conversacion y razonamiento con contexto largo (el preset de referencia configura 65.536 tokens). Es relevante para quienes quieren experimentar con un MoE grande en hardware modesto, pero conviene tratarlo como un artefacto experimental: cero descargas, cero likes, creado y actualizado el mismo dia y sin benchmarks publicados frente a modelos comparables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); 40 capas MoE segun el preset de referencia |
| Parametros totales | 55.518.065.792 (55,5 mil millones, dato de safetensors del modelo base) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 65.536 tokens (capacidad configurada en el preset RustingStrata) |
| Tipos de cuantizacion | IQ2_XS (proyecciones gate y up de expertos enrutados), IQ2_S (proyecciones down), IQ4_NL (tabla de embeddings por capa), Q8_0 (proyector de vision), cache KV en Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards + 1 fichero de proyector de vision) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de aproximadamente 55,5 mil millones de parametros totales, distribuido en 40 capas MoE segun la configuracion del preset. La nomenclatura "A3B" del nombre indica del orden de 3 mil millones de parametros activos por token, aunque este dato no se confirma de forma explicita en la informacion disponible. El modelo es multimodal: incorpora un proyector de vision que en este paquete se distribuye como fichero separado de 614 MB en Q8_0.

El proceso de entrenamiento del checkpoint original no se detalla en la informacion proporcionada: no se especifica el volumen de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion de esta version: 78 tensores modificados en el fork upstream se cuantizaron desde los pesos BF16 del fork, mientras que 804 tensores sin cambios reutilizan las cargas cuantizadas del build ExpertsFirst original. Los expertos enrutados se reparten en dos shards (75 tensores en el primero, 45 mas el resto de pesos en el segundo), y la tabla de embeddings por capa de 11,52 GB se aisla en un tercer shard en IQ4_NL. Los dos primeros shards suman 12,07 GB y son los que se cargan en la "arena" local en la prueba del autor.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de contexto largo (hasta 65.536 tokens en el preset de referencia).
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al proyector de vision incluido como fichero aparte.
- Razonamiento: el preset permite desactivar el modo de razonamiento ("reasoning disabled") para generacion directa.
- Ajuste "sin censura" (uncensored) sobre el checkpoint base, orientado a reducir rechazos en las respuestas.
- Compatibilidad declarada con endpoints tipo OpenAI (`endpoints_compatible`), con API en `http://127.0.0.1:18787/v1` bajo RustingStrata.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modo de razonamiento es configurable.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en GPU de consumo: el caso de uso central del paquete es ejecutar un MoE de 55,5B en una RTX 3060 de 12 GB combinando VRAM y RAM de sistema mediante el reparto de expertos a host. Sirve para experimentacion y prototipado sin acceso a GPUs de datacenter.
- Asistente conversacional con contexto largo: con 65.536 tokens de ventana configurados, permite mantener conversaciones o analizar documentos extensos en local, util para prototipos de atencion al cliente o analisis de textos largos.
- Analisis de imagenes con descripcion textual: el proyector de vision Q8_0 permite tareas de image-text-to-text, como descripcion de capturas, extraccion de informacion de documentos escaneados o catalogacion de imagenes.
- Investigacion sobre cuantizacion extrema: los formatos IQ2_XS e IQ2_S aplicados a expertos enrutados convierten este paquete en un banco de pruebas para estudiar la degradacion de calidad de MoE a 2 bits y el impacto del reparto host/GPU.
- Evaluacion comparativa de runtimes: al depender de RustingStrata y de un preset concreto, sirve para medir latencia, reutilizacion de cache de prompt y throughput en hardware modesto frente a otras soluciones (llama.cpp, vLLM).
- Despliegue de un modelo sin filtros para investigacion de seguridad: el ajuste uncensored permite estudiar comportamientos del modelo sin rechazos, en entornos controlados y con las salvaguardas adecuadas.
- Generacion de codigo y matematicas: no hay evidencia en la informacion disponible de rendimiento especifico en estas tareas; el modelo base Qwen4 es de proposito general, pero no se aportan datos que lo confirmen para este checkpoint.

## Benchmarks y rendimiento

El autor publica un benchmark local de inferencia (no de calidad del modelo) ejecutado en Windows 11 Pro, Intel Core i7-9700F, 32 GB de RAM y RTX 3060 de 12 GB, con RustingStrata v1.5.1, contexto de 65.536 tokens, cache KV en Q8, una peticion simultanea, 4 hilos, host share 2 y MTP desactivado. Prompt de 32.744 tokens, generacion de 256 tokens con razonamiento desactivado.

| Cache de prompt | Ejecuciones | Tokens/s de decodificacion | Tiempo hasta el primer token |
|---|---:|---:|---:|
| Fria (cold) | 1 | 50,03 | 34,78 s |
| Caliente (warm) | 3 | 65,32 (mediana) | 0,197 s (mediana) |

Muestras warm de decodificacion en orden de ejecucion: 58,99, 65,32 y 67,47 tokens/s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: el autor disena el paquete para 12 GB de VRAM (RTX 3060) con 32 GB de RAM de sistema; los dos primeros shards suman 12,07 GB y se apoyan en memoria de host para las 40 capas MoE.
- Disco: repositorio de 24,2 GB; conviene reservar espacio adicional para el runtime y la cache.
- GPU recomendadas: RTX 3060 12 GB como minimo documentado; GPUs con mas VRAM (RTX 4090, A100, H100) permitirian presumiblemente reducir el offload a host, aunque no se aportan mediciones para ellas.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB segun la prueba del autor, con el runtime RustingStrata y el preset incluido.
- Opciones de despliegue: RustingStrata v1.5.1 (runtime de referencia, con el preset `strata.toml`); no se confirma compatibilidad con llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput: 50,03 tokens/s en frio y 65,32 tokens/s de mediana en caliente; primer token en 34,78 s en frio y 0,197 s con cache de prompt reutilizada (32.739 de 32.744 tokens).
- Nota: la prueba aplico un limite de CPU del 60% mediante Windows Job Object al proceso Strata, y requirio un parche en el runtime para aceptar la direccion CUDA de memoria de host registrada cuando difiere de la de CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de este modelo frente a alternativas, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-OpenUncensored-ExpertsFirst (este) | 55,5B totales | 65.536 (preset) | Apache 2.0 | GGUF, runtime RustingStrata, 0 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 55,5B totales | no disponible | Apache 2.0 | safetensors/BF16, checkpoint fuente |
| Qwen4-35B-A3B (modelo original de la familia) | ~35B segun nomenclatura, no confirmado | no disponible | no disponible | no disponible |

La comparacion de rendimiento con otras alternativas de la misma categoria (por ejemplo, otros MoE cuantizados a 2-4 bits para hardware de consumo) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto experimental: creado el 2026-12-05 y actualizado el mismo dia, con 0 descargas y 0 likes; no hay evidencia de validacion por terceros.
- Cuantizacion extrema: los expertos enrutados usan IQ2_XS e IQ2_S (2 bits), lo que previsiblemente degrada la calidad respecto al checkpoint BF16; no se aportan mediciones de esa perdida.
- Dependencia de un runtime especifico: el preset esta pensado para RustingStrata v1.5.1 con un parche de Windows; no se confirma que funcione en llama.cpp, Ollama u otros motores.
- Requiere descargar los shards numerados juntos y mantener los nombres de fichero publicados; el incumplimiento de esta condicion puede impedir la carga.
- Modelo "uncensored": el ajuste reduce los rechazos, por lo que aumenta el riesgo de generar contenido inapropiado, danino o inexacto; requiere salvaguardas adicionales en cualquier despliegue real.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es esperable en modelos de este tamano y agravado por la cuantizacion a 2 bits.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento adecuado en castellano ni en otras lenguas.
- Sin datos de sesgos, evaluaciones de seguridad ni benchmarks de calidad publicados.
- Licencia Apache 2.0 permite uso comercial, pero el caracter experimental y la falta de validacion desaconsejan su uso en produccion sin evaluacion previa.
- El rendimiento medido (50-65 tokens/s) corresponde a una unica configuracion de hardware y a generacion con razonamiento desactivado; no es extrapolable a otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gerlan/Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF
- Checkpoint base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revision del checkpoint fuente citada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- Runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Preset de referencia: strata.toml (incluido en el repositorio)
- Datos del benchmark: benchmark.json (incluido en el repositorio)
- Prompt sintetico del benchmark: benchmark-prompt.txt (incluido en el repositorio)
- Licencia: LICENSE (incluido en el repositorio)
- Atribucion: NOTICE (incluido en el repositorio)
