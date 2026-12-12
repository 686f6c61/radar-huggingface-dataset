# Gerlan/Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF

## Resumen

Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF es una cuantizacion experimental en formato GGUF del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, un modelo de mezcla de expertos (MoE) de la familia Qwen4 con 55.518.065.792 parametros totales y aproximadamente 3.000 millones de parametros activos por token (la designacion A3B indica 3B activos). El autor de la cuantizacion y del empaquetado es Gerlan, que parte del trabajo de cuantizacion previo del preset ExpertsFirst y aplica una mezcla de precisiones IQ2 para reducir el peso a 23,59 GB. El objetivo declarado es la inferencia local en una GPU de consumo con 12 GB de VRAM (RTX 3060) apoyandose en memoria de sistema.

El modelo resuelve el problema de ejecutar un MoE de gran tamano en hardware modesto mediante una distribucion por capas: los tensores de expertos enrutados se cuantizan a IQ2_XS e IQ2_S, la tabla de embeddings por capa se guarda en IQ4_NL y el proyector de vision va en un fichero separado Q8_0. El resultado es un modelo multimodal image-text-to-text con licencia Apache 2.0, pensado para un unico flujo de peticiones y con soporte de contexto de hasta 65.536 tokens en la configuracion de referencia.

La relevancia actual radica en que demuestra una ruta practica para servir un MoE de ~55B con calidad reducida pero funcional en una unica GPU consumer, usando el runtime RustingStrata en lugar de llama.cpp o vLLM. El modelo base es una variante "uncensored" (sin alineamiento restrictivo), lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, 40 capas MoE segun la model card; etiquetas "qwen4" y "experts-first" |
| Parametros totales | 55.518.065.792 (55,5B) |
| Parametros activos | Aproximadamente 3B (designacion A3B); no se detalla el reparto exacto por token |
| Longitud de contexto | 65.536 tokens (capacidad configurada en el preset de referencia) |
| Tipos de cuantizacion | Mezcla: IQ2_XS (gate y up de expertos enrutados), IQ2_S (down de expertos), IQ4_NL (tabla de embeddings por capa), Q8_0 (proyector de vision), cache KV Q8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards numerados + proyector de vision separado) |
| Tamano del repo | 24,2 GB (23,59 GB el modelo cuantizado; 614 MB el proyector de vision) |
| Modalidad | Image-text-to-text (multimodal, vision + texto) |
| Runtime recomendado | RustingStrata 1.6.1 o superior (preset strata.toml) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos con 40 capas MoE, segun la model card. La designacion A3B sugiere aproximadamente 3.000 millones de parametros activos por token sobre un total de 55,5B. El empaquetado ExpertsFirst reorganiza los tensores para priorizar la carga de expertos enrutados: el shard 1 contiene 75 tensores de expertos enrutados, el shard 2 contiene 45 tensores de expertos enrutados adicionales mas el resto de pesos, y el shard 3 contiene la tabla de embeddings por capa de 11,52 GB en IQ4_NL. Los dos primeros shards suman 12,07 GB y son los que se cargan en la arena de GPU en la prueba local.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otras fases de alineamiento del modelo base. La model card solo indica que los 78 tensores editados en el checkpoint OpenUncensored se cuantizaron desde los pesos BF16 del fork, mientras que los 804 tensores sin cambios reutilizan las cargas cuantizadas del build ExpertsFirst original. La innovacion tecnica destacable es la mezcla de precisiones por tipo de tensor (IQ2_XS, IQ2_S, IQ4_NL) y el uso del mecanismo de host share del runtime para repartir los 40 niveles MoE entre VRAM y RAM del sistema. El preset desactiva MTP (multi-token prediction) y fija un unico request concurrente.

## Capacidades

- Generacion de texto conversacional multi-turno, con modo de razonamiento desactivable (las pruebas se hicieron con reasoning disabled).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante un proyector de vision separado en Q8_0.
- Razonamiento de varios pasos y cadenas de pensamiento, sujeto a la variante "uncensored" del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- API compatible con el endpoint /v1 (formato OpenAI) a traves de RustingStrata en http://127.0.0.1:18787/v1.
- Sin filtros de alineamiento restrictivos por ser una variante uncensored.

## Casos de uso

- Inferencia local en estacion de trabajo con GPU consumer: el modelo cabe en una RTX 3060 de 12 GB combinando VRAM y 32 GB de RAM del sistema, con lo que un desarrollador puede ejecutar un MoE de 55B sin infraestructura de servidor. El throughput medido (50-67 tokens/s en decodificacion) es suficiente para prototipado interactivo.
- Analisis de documentos e imagenes en local: al ser image-text-to-text, permite extraer informacion de capturas, diagramas o PDFs renderizados sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Asistente conversacional de contexto largo: los 65.536 tokens de capacidad permiten mantener conversaciones o resumir documentos extensos en una sola ventana, con reutilizacion de cache de prompt (time to first token de 0,197 s en caliente).
- Experimentacion con modelos sin censura: investigadores que estudian el comportamiento de modelos sin alineamiento restrictivo pueden desplegar esta variante en local y comparar respuestas frente a versiones alineadas.
- Prototipado de pipelines multimodales: el endpoint compatible con /v1 permite integrar el modelo en aplicaciones existentes que ya hablan el protocolo OpenAI, sustituyendo el backend por RustingStrata.
- Evaluacion de tecnicas de cuantizacion extrema: la mezcla IQ2_XS/IQ2_S/IQ4_NL sirve como banco de pruebas para medir la perdida de calidad de un MoE a 2 bits en expertos, con datos de benchmark reproducibles incluidos en el repo.
- Generacion de codigo y matematicas en local: aunque no hay benchmarks publicados, el modelo base Qwen4 esta orientado a tareas de codigo y razonamiento; conviene validar la calidad tras la cuantizacion IQ2 antes de usarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye un benchmark de rendimiento de inferencia local:

| Metrica | Valor |
|---|---|
| Hardware | Windows 11 Pro, Intel Core i7-9700F, 32 GB RAM, RTX 3060 12 GB |
| Runtime | RustingStrata v1.5.1 con parche Windows CUDA host-share |
| Contexto configurado | 65.536 tokens, cache KV Q8, 1 request, 4 hilos, host share 2, MTP desactivado |
| Prompt de prueba | 32.744 tokens de texto, generacion de 256 tokens, reasoning desactivado |
| Decodificacion en frio (1 ejecucion) | 50,03 tokens/s, time to first token 34,78 s |
| Decodificacion en caliente (3 ejecuciones) | 65,32 tokens/s mediana, time to first token 0,197 s mediana |
| Muestras en caliente | 58,99 / 65,32 / 67,47 tokens/s |

## Requisitos de hardware

- VRAM estimada: 12 GB son suficientes en la configuracion de referencia, ya que los dos primeros shards (12,07 GB) se cargan en la arena de GPU y el resto se reparte via host share; el proyector de vision ocupa 614 MB adicionales.
- RAM del sistema: 32 GB en la prueba de referencia; el shard 3 (tabla de embeddings de 11,52 GB) y los tensores no residentes en VRAM deben caber en memoria del sistema.
- GPU recomendadas: RTX 3060 12 GB como minimo validado; GPUs con mas VRAM (RTX 4090 24 GB, A100 40/80 GB, H100) permitirian mantener mas capas en GPU y reducir el trafico por PCIe, aunque no hay mediciones publicadas para esos casos.
- Cabe en GPU consumer: si, en RTX 3060 12 GB con 32 GB de RAM; en GPUs de 8 GB probablemente no sin degradar el contexto o la cache.
- Opciones de despliegue: RustingStrata 1.6.1 o superior con el preset strata.toml incluido; no se documenta soporte para llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput: 34,78 s de time to first token en frio con un prompt de 32.744 tokens; 0,197 s en caliente por reutilizacion de cache; decodificacion de 50-67 tokens/s en un unico flujo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas. La comparacion se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF (este) | 55,5B totales, ~3B activos | 65.536 | Apache 2.0 | GGUF mixto IQ2/IQ4/Q8 | Variante uncensored, runtime RustingStrata |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 55,5B totales, ~3B activos | No disponible | Apache 2.0 | BF16 safetensors | Checkpoint de origen, requiere mas VRAM |
| Build ExpertsFirst original | 55,5B totales, ~3B activos | No disponible | Apache 2.0 | GGUF mixto | Mismos 804 tensores cuantizados reutilizados |
| Alternativas de la familia Qwen4 (no especificadas) | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- La cuantizacion IQ2_XS e IQ2_S en los expertos enrutados implica una perdida de calidad significativa frente al checkpoint BF16; no hay evaluaciones publicadas que cuantifiquen esa degradacion.
- El modelo base es una variante "uncensored": puede generar contenido sin los filtros de alineamiento habituales, lo que supone un riesgo para despliegues en produccion orientados al publico general.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion agresiva a 2 bits en los expertos.
- Idiomas soportados no documentados; no se garantiza un rendimiento equilibrado fuera del ingles y el chino.
- El preset de referencia limita a un unico request concurrente, 4 hilos y MTP desactivado; el throughput en escenarios multiusuario no esta medido.
- El time to first token en frio es alto (34,78 s con prompt de 32.744 tokens); la experiencia depende fuertemente de la reutilizacion de cache.
- El despliegue esta ligado al runtime RustingStrata y a un preset concreto; no se documenta compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored del modelo base puede incumplir politicas de plataformas o requisitos regulatorios del sector.
- El repositorio tiene 0 likes y 2.258 descargas en el momento de la consulta; es un artefacto experimental (v0.1) sin validacion comunitaria amplia.
- La model card menciona un comando de descarga con un identificador de repositorio distinto (gerlanss/...) del ID publicado (Gerlan/...), lo que puede causar errores al seguir las instrucciones al pie de la letra.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gerlan/Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF
- Checkpoint base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revision concreta del checkpoint base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- Runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Release RustingStrata 1.6.1: https://github.com/RustingStudio/RustingStrata/releases/tag/v1.6.1
- PR con el parche CUDA host-share para Windows: https://github.com/RustingStudio/RustingStrata/pull/227
- Apoyo al autor (Ko-fi): https://ko-fi.com/otimitare
