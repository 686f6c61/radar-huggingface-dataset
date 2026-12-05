# gerlanss/Qwen4-35B-A3B-ExpertsFirst-GGUF

## Resumen

Qwen4-35B-A3B-ExpertsFirst-GGUF es una cuantizacion experimental en formato GGUF del checkpoint Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de la familia Qwen. El trabajo lo firma el usuario independiente gerlanss (Gerlan), que parte del checkpoint original publicado por el equipo Qwen y aplica una matriz de importancia local, cuantizacion mixta y un reempaquetado de tensores por rol que denomina ExpertsFirst. El objetivo declarado es permitir la inferencia local de un modelo MoE de gran tamano en una GPU de consumo con 12 GB de VRAM y 32 GB de RAM de sistema, en concreto una RTX 3060.

La relevancia de esta publicacion es practica: demuestra una ruta de despliegue de un MoE multimodal de aproximadamente 55.500 millones de parametros totales en hardware de gama media, combinando cuantizaciones agresivas (IQ2_XS, IQ2_S, IQ4_NL, Q8_0) con un runtime parcheado que permite compartir memoria host para las 40 capas MoE. El resultado reportado es de 50,33 tokens/s en decodificacion en frio y 59,36 tokens/s de mediana en caliente, con 65.536 tokens de capacidad de contexto y cache KV en Q8.

Se trata de un artefacto de cuantizacion, no de un modelo nuevo: hereda arquitectura, capacidades y limitaciones del checkpoint base Qwen4-35B-A3B, y anade las restricciones propias de un empaquetado no estandar que requiere un runtime especifico (RustingStrata) y unos nombres de fichero concretos. La licencia declarada es Apache 2.0, heredada del checkpoint fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal, 40 capas MoE |
| Parametros totales | 55.518.065.792 (segun safetensors del checkpoint base) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | 65.536 tokens de capacidad en el preset de referencia |
| Tipos de cuantizacion | IQ2_XS (gate y up de expertos enrutados), IQ2_S (down de expertos), IQ4_NL (tabla de embeddings por capa), Q8_0 (proyector de vision), cache KV en Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards, 23,59 GB en total) mas proyector de vision separado de 614 MB en Q8_0 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas MoE y capacidad multimodal (pipeline image-text-to-text), del que este repositorio solo redistribuye los pesos cuantizados. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del checkpoint Qwen original, que no se incluye en la informacion proporcionada.

La innovacion tecnica de esta publicacion esta en el empaquetado y el runtime, no en el entrenamiento. El autor aplica una matriz de importancia local (imatrix) para guiar la cuantizacion, asigna precisiones distintas por rol de tensor (IQ2_XS para gate y up, IQ2_S para down) y reparte los tensores en tres shards: el primero con 75 tensores de expertos enrutados, el segundo con 45 tensores de expertos mas el resto de pesos, y el tercero con la tabla de embeddings por capa de 11,52 GB en IQ4_NL. Los dos primeros shards suman 12,07 GB y son los que se cargan en la arena de memoria en la prueba local. El runtime RustingStrata, en su build parcheado con el arreglo de host-share para CUDA, habilita el reparto de memoria host en las 40 capas MoE, lo que permite ejecutar el modelo con VRAM insuficiente para alojar todos los pesos. El preset de referencia desactiva MTP (multi-token prediction) y usa un solo request concurrente con 4 hilos.

## Capacidades

- Generacion de texto conversacional y razonamiento, heredadas del checkpoint Qwen4-35B-A3B.
- Procesamiento de imagen y texto (image-text-to-text) mediante el proyector de vision separado en Q8_0.
- Modo de razonamiento configurable: el benchmark de referencia se ejecuta con razonamiento desactivado, lo que implica que el modelo soporta activarlo.
- Capacidad multilingue: no disponible en detalle; depende del checkpoint base.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Servidor compatible con API OpenAI en http://127.0.0.1:18786/v1 a traves del runtime RustingStrata, con el tag endpoints_compatible del repositorio.

## Casos de uso

- Inferencia local de un MoE multimodal en una RTX 3060 de 12 GB: el empaquetado ExpertsFirst y el host-share del runtime permiten cargar los shards de expertos en RAM de sistema y mantener el resto en VRAM, de modo que un equipo de gama media puede ejecutar un modelo de ~55.500 millones de parametros totales sin GPU de datacenter.
- Procesamiento de documentos largos con contexto extendido: el preset de referencia configura 65.536 tokens de capacidad y el benchmark usa un prompt de 32.744 tokens, por lo que el modelo es adecuado para resumir o extraer informacion de contratos, informes o expedientes que no caben en ventanas de 8K o 16K.
- Asistentes conversacionales con cache de prompt: la reutilizacion de 32.739 tokens de prompt en las ejecuciones en caliente reduce el tiempo hasta el primer token a 0,201 s de mediana, lo que hace viable un chatbot con un system prompt y un contexto documental fijos que se reutilizan entre turnos.
- Analisis de imagenes con descripcion textual: al ser un modelo image-text-to-text con proyector de vision dedicado, sirve para tareas de captioning, extraccion de datos de capturas o clasificacion visual acompanada de justificacion textual, ejecutandose el proyector en CPU si se activa STRATA_VISION_CPU.
- Entornos de desarrollo y pruebas sin conectividad: al ejecutarse con un binario local y pesos descargados, permite prototipar flujos multimodales en maquinas aisladas o con requisitos de soberania de datos, sin depender de APIs externas.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye benchmark.json con hash del ejecutable y mediciones por ejecucion, lo que lo convierte en un banco de pruebas reproducible para estudiar el impacto de IQ2_XS, IQ2_S e IQ4_NL en velocidad y calidad dentro de un MoE.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones locales de velocidad de decodificacion, no resultados de calidad en benchmarks academicos.

| Metrica | Valor |
|---|---|
| Entorno | Windows 11 Pro, Intel Core i7-9700F, 32 GB RAM, RTX 3060 12 GB |
| Runtime | RustingStrata v1.5.1 con parche de host-share CUDA |
| Contexto configurado | 65.536 tokens, cache KV Q8, 1 request, 4 hilos, host share 2, MTP desactivado |
| Prompt de prueba | 32.744 tokens, generacion de 256 tokens, razonamiento desactivado |
| Decodificacion en frio | 50,33 tokens/s, TTFT 34,58 s |
| Decodificacion en caliente (mediana de 3) | 59,36 tokens/s, TTFT 0,201 s |
| Muestras en caliente | 63,81 / 58,42 / 59,36 tokens/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12 GB cubren los dos primeros shards (12,07 GB) con el reparto de memoria host activado; el tercer shard (11,52 GB de embeddings en IQ4_NL) y el proyector de vision (614 MB) requieren planificacion adicional de memoria.
- RAM de sistema: 32 GB en la configuracion de referencia, necesarios para alojar la parte del modelo que no cabe en VRAM mediante host-share.
- GPU recomendadas: RTX 3060 12 GB es el objetivo declarado y probado; GPUs con mas VRAM (RTX 4090 24 GB, A100 40/80 GB, H100) permitirian reducir el host-share o aumentar contexto y concurrencia, aunque no hay mediciones publicadas para ellas.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con 32 GB de RAM, segun la prueba del autor.
- Opciones de despliegue: RustingStrata (build parcheado con host-share para Windows, instalador o ZIP portable) es el runtime soportado; el empaquetado no estandar y los nombres de shard hacen inviable su uso directo en llama.cpp, Ollama, vLLM o TGI sin reconversion.
- Latencia y throughput: 50,33 tokens/s en frio y 59,36 tokens/s de mediana en caliente con un solo request; el TTFT en frio de 34,58 s refleja el coste de procesar 32.744 tokens de prompt sin cache.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del checkpoint base Qwen4-35B-A3B ni de sus alternativas en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros totales | Contexto | Formato | Licencia | Despliegue en 12 GB VRAM |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ExpertsFirst-GGUF (este) | 55.518.065.792 | 65.536 (preset) | GGUF mixto, 3 shards | Apache 2.0 | Si, con RustingStrata y host-share |
| Qwen4-35B-A3B (checkpoint base) | 55.518.065.792 | no disponible | safetensors | Apache 2.0 | No sin cuantizar |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto experimental (v0.1) publicado por un autor independiente, sin proceso de validacion por parte del equipo Qwen; no es una release oficial.
- Requiere un runtime especifico (RustingStrata) y una build parcheada con el arreglo de host-share CUDA; el flujo documentado esta orientado a Windows y no se describe soporte para Linux o macOS.
- Los nombres de fichero y el preset strata.toml deben respetarse; descargar los shards por separado o renombrarlos puede romper la carga.
- La cuantizacion IQ2_XS e IQ2_S en los expertos es muy agresiva y puede degradar la calidad respecto al checkpoint original; no se han publicado evaluaciones de calidad que cuantifiquen esa perdida.
- El benchmark de velocidad usa un unico request concurrente y 4 hilos, por lo que el throughput agregado en produccion no esta caracterizado.
- El TTFT en frio de 34,58 s con prompts largos es elevado para casos de uso interactivos sin cache de prompt.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica especifica de este empaquetado; deben asumirse los del checkpoint base, no documentados aqui.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribucion indicada en NOTICE y verificar las condiciones del checkpoint fuente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gerlanss/Qwen4-35B-A3B-ExpertsFirst-GGUF
- Checkpoint base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision concreta del checkpoint fuente: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Build parcheada para Windows (host-share 1.5.2.1): https://github.com/gerlanss/RustingStrata/releases/tag/windows-host-share-1.5.2.1
- Ficheros auxiliares del repositorio: strata.toml, benchmark.json, benchmark-prompt.txt, LICENSE y NOTICE (incluidos en el propio repositorio de Hugging Face)
