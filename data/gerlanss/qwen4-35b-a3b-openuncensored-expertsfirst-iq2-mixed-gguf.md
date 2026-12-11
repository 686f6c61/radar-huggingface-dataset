# gerlanss/Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-IQ2-Mixed-GGUF

## Resumen

Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-IQ2-Mixed-GGUF es una cuantizacion GGUF de precision mixta publicada por el usuario gerlanss sobre el checkpoint comunitario OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez derivado de la familia Qwen4 en su variante MoE de 35B de parametros totales y 3B activos. El paquete esta disenado explicitamente para inferencia local en una GPU de consumo con 12 GB de VRAM (RTX 3060) y 32 GB de RAM de sistema, empleando un esquema de reparto entre VRAM y memoria anfitriona en las 40 capas MoE. El repositorio ocupa 24,2 GB y el artefacto principal ronda los 23,59 GB.

La relevancia de esta ficha es doble. Por un lado, demuestra que un MoE de 55.518.065.792 parametros reales (segun los safetensors del modelo base) puede ejecutarse en hardware de gama media mediante cuantizacion agresiva IQ2 combinada con una tabla de embeddings por capa en IQ4_NL. Por otro, el autor publica un benchmark reproducible con latencias y tasas de decodificacion concretas, algo poco habitual en cuantizaciones comunitarias. El modelo mantiene el pipeline image-text-to-text, por lo que conserva un proyector de vision separado.

La nomenclatura "OpenUncensored" indica que el checkpoint upstream ha sido ajustado para reducir los rechazos del modelo base, y "ExpertsFirst" hace referencia a un empaquetado que prioriza los tensores de expertos enrutados en los primeros shards para permitir el reparto VRAM/RAM. La licencia declarada es Apache 2.0, heredada del checkpoint fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 40 capas MoE, con proyector de vision |
| Parametros totales | 55.518.065.792 (dato de safetensors del modelo base); denominacion comercial 35B-A3B |
| Parametros activos | 3B (segun la denominacion A3B del modelo base) |
| Longitud de contexto | 65.536 tokens de capacidad en el preset de referencia (Q8 KV cache) |
| Tipos de cuantizacion | GGUF mixta: IQ2_XS (gate y up de expertos enrutados), IQ2_S (down de expertos), IQ4_NL (tabla de embeddings por capa), Q8_0 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en 3 shards (00001-of-00003 a 00003-of-00003) mas un fichero separado de proyector de vision de 614 MB |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 40 capas MoE, con gate y proyecciones up/down por experto enrutado. La cuantizacion de gerlanss trata de forma diferenciada los 78 tensores editados en el fork OpenUncensored, que se cuantizaron desde los pesos BF16 del fork, frente a los 804 tensores sin cambios, que reutilizan las cargas cuantizadas del build ExpertsFirst original. Los expertos enrutados se distribuyen en los dos primeros shards (75 tensores en el shard 1, 45 en el shard 2), mientras que el shard 3 contiene la tabla de embeddings por capa de 11,52 GB en IQ4_NL. El shard 1 y el shard 2 suman 12,07 GB y son los que se cargan en la arena de VRAM en la prueba local.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el checkpoint upstream. El ajuste "uncensored" del fork OpenUncensored tampoco documenta en la informacion proporcionada su metodologia de alineacion. La innovacion tecnica destacable de este paquete es el esquema de cuantizacion mixta combinado con el reparto host-share habilitado para las 40 capas MoE, que permite que los tensores de expertos residan parcialmente en RAM del sistema mientras la GPU mantiene los pesos criticos.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de prompts largos (hasta 65.536 tokens de capacidad en el preset de referencia).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de vision Q8_0 separado.
- Razonamiento y generacion de codigo, heredados de la familia Qwen4, aunque sin datos de benchmark publicados en este repositorio.
- Modo de razonamiento desactivable: el benchmark local se ejecuto con reasoning disabled, lo que sugiere que el modelo base expone un modo de pensamiento controlable.
- Comportamiento "uncensored": el checkpoint upstream reduce los rechazos, lo que amplia el rango de respuestas generadas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no declara idiomas.

## Casos de uso

- Inferencia local en estacion de trabajo con GPU de 12 GB: el paquete esta calibrado para una RTX 3060 con 32 GB de RAM, de modo que un desarrollador puede ejecutar un MoE de 55.500 millones de parametros en su equipo sin GPU de datacenter, aceptando una tasa de decodificacion de 50-65 tokens/s.
- Prototipado de asistentes conversacionales con contexto largo: con 65.536 tokens de capacidad y reutilizacion de cache de prompt (0,197 s de time to first token en caliente), es adecuado para iterar sobre prompts de decenas de miles de tokens sin recompilar el contexto en cada turno.
- Evaluacion de modelos sin censura en investigacion: el ajuste OpenUncensored permite estudiar el comportamiento del modelo en dominios donde el base rechaza responder, util para analisis de seguridad y de sesgos.
- Aplicaciones multimodales ligeras: el proyector de vision Q8_0 de 614 MB permite tareas image-text-to-text en el mismo equipo, aunque con el coste de cargar un fichero adicional.
- Despliegue de servidor compatible con API OpenAI: el preset arranca un endpoint en http://127.0.0.1:18787/v1, lo que facilita integrar el modelo en aplicaciones existentes que hablan el protocolo de OpenAI sin cambios de codigo.
- Pruebas de rendimiento y regresion en CI: el repositorio incluye benchmark.json con hash del ejecutable y mediciones por ejecucion, lo que permite comparar builds y configuraciones de cuantizacion de forma reproducible.
- Educacion y divulgacion sobre MoE: el desglose por shards y la separacion de tensores editados frente a reutilizados sirven como caso de estudio de cuantizacion selectiva y de gestion de memoria heterogenea.

## Benchmarks y rendimiento

El autor publica un benchmark local ejecutado en Windows 11 Pro, Intel Core i7-9700F, 32 GB de RAM y RTX 3060 de 12 GB, con RustingStrata v1.5.1, contexto de 65.536 tokens, cache KV en Q8, una peticion simultanea, 4 hilos, host share 2 y MTP desactivado. Cada ejecucion uso un prompt de texto de 32.744 tokens y genero 256 tokens con razonamiento desactivado.

| Cache de prompt | Ejecuciones | Tokens/s de decodificacion | Time to first token |
|---|---:|---:|---:|
| Fria | 1 | 50,03 | 34,78 s |
| Caliente | 3 | 65,32 (mediana) | 0,197 s (mediana) |

Las muestras de decodificacion en caliente, en orden de ejecucion, fueron 58,99, 65,32 y 67,47 tokens/s. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los dos primeros shards suman 12,07 GB y se cargan en la arena de VRAM; el resto se reparte a memoria anfitriona mediante host share en las 40 capas MoE. El preset esta ajustado a una GPU de 12 GB.
- RAM de sistema: 32 GB en la configuracion de referencia; el shard 3 (tabla de embeddings de 11,52 GB en IQ4_NL) y los tensores en host share residen en RAM.
- GPU recomendadas: RTX 3060 de 12 GB como minimo validado por el autor; GPUs con mas VRAM permiten reducir el host share y mejorar la latencia, aunque no se han publicado mediciones para otras tarjetas.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB con 32 GB de RAM de sistema, segun la prueba del autor.
- Opciones de despliegue: RustingStrata 1.6.1 o superior con el preset strata.toml incluido (endpoint compatible con API OpenAI en el puerto 18787). No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput: 50,03 tokens/s en frio y 65,32 tokens/s de mediana en caliente; time to first token de 34,78 s en frio y 0,197 s en caliente con reutilizacion de 32.739 tokens de prompt.
- Nota de plataforma: el preset de referencia es para Windows x64; el arreglo CUDA de host share para Windows esta incluido upstream desde RustingStrata 1.6.0 (PR #227).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La comparacion se limita a los aspectos documentados del propio paquete frente a su checkpoint fuente.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (IQ2 Mixed GGUF) | 55.518.065.792 totales, 3B activos | 65.536 (preset) | GGUF 3 shards + vision Q8_0 | Apache 2.0 | Hugging Face, 2.172 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (fuente) | 55.518.065.792 totales, 3B activos | no disponible | BF16 (checkpoint fuente) | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion IQ2_XS e IQ2_S en los expertos enrutados degrada la calidad respecto al checkpoint BF16; no se han publicado evaluaciones de perplexity ni de benchmarks que cuantifiquen esa perdida.
- El ajuste "uncensored" del checkpoint upstream implica un mayor riesgo de generar contenido danino, inexacto o inapropiado; no es adecuado para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la cuantizacion agresiva y por la ausencia de datos de evaluacion en el repositorio.
- El preset de referencia esta pensado para Windows x64 y RustingStrata; no se documenta soporte para Linux, macOS ni otros runtimes, lo que limita la portabilidad.
- El rendimiento medido (50-65 tokens/s) corresponde a una unica configuracion de hardware y a una sola peticion simultanea; no hay datos de concurrencia ni de throughput agregado.
- La licencia Apache 2.0 se hereda del checkpoint fuente, pero el autor no detalla obligaciones adicionales de atribucion mas alla del fichero NOTICE incluido.
- Los idiomas soportados no estan declarados, por lo que no puede garantizarse un rendimiento uniforme fuera del ingles.
- El repositorio registra 0 likes y 2.172 descargas en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- El contexto maximo de 65.536 tokens es una capacidad del preset, no necesariamente el maximo del modelo base, que no se documenta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gerlanss/Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-IQ2-Mixed-GGUF
- Checkpoint fuente: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revision concreta del checkpoint fuente: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- Runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Release RustingStrata 1.6.1: https://github.com/RustingStudio/RustingStrata/releases/tag/v1.6.1
- PR #227 (arreglo CUDA host share en Windows): https://github.com/RustingStudio/RustingStrata/pull/227
- Apoyo al autor: https://ko-fi.com/otimitare
