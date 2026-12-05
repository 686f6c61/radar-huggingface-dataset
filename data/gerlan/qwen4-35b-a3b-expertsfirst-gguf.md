# Gerlan/Qwen4-35B-A3B-ExpertsFirst-GGUF

## Resumen

Qwen4-35B-A3B-ExpertsFirst-GGUF es una cuantizacion experimental en formato GGUF del checkpoint Qwen4-35B-A3B, publicada por el usuario Gerlan bajo licencia Apache 2.0. El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen, con 55.518.065.792 parametros totales y una arquitectura que activa solo un subconjunto de expertos por token (la nomenclatura "A3B" sugiere aproximadamente 3.000 millones de parametros activos). El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada imagen y texto.

La contribucion principal de esta publicacion no es el modelo en si, sino el empaquetado "ExpertsFirst" y la cuantizacion mixta de precision disenada especificamente para ejecutarse en una GPU consumer de 12 GB de VRAM (RTX 3060) con 32 GB de RAM de sistema. El autor reorganiza los tensores por rol, separa los expertos enrutados en shards dedicados y aisla la tabla de embeddings por capa y el proyector de vision en ficheros independientes, permitiendo que el runtime cargue solo lo necesario en cada fase.

Es relevante ahora porque demuestra una via practica para servir un MoE de 55.000 millones de parametros en hardware de gama media mediante cuantizacion agresiva (IQ2_XS, IQ2_S, IQ4_NL), reparto host/GPU y un runtime especifico (RustingStrata) que habilita host share para las 40 capas MoE. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicacion reciente y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con proyector de vision |
| Parametros totales | 55.518.065.792 |
| Parametros activos | aproximadamente 3.000 millones (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | 65.536 tokens de capacidad en el preset de referencia |
| Tipos de cuantizacion | Mixta: IQ2_XS (gate y up de expertos), IQ2_S (down de expertos), IQ4_NL (tabla de embeddings), Q8_0 (proyector de vision), Q8 KV cache |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards + 1 fichero de proyector de vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: la informacion del repositorio confirma 40 capas MoE y un total de 120 tensores de expertos enrutados (75 en el shard 1, 45 en el shard 2). La nomenclatura "A3B" indica activacion de aproximadamente 3.000 millones de parametros por token, aunque el dato exacto de parametros activos no se detalla en la informacion disponible. El checkpoint incorpora un proyector de vision separado (614 MB en Q8_0), lo que confirma la modalidad image-text-to-text.

Sobre el entrenamiento del modelo base no se aporta informacion en esta publicacion: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o fases de alineamiento. La innovacion tecnica documentada corresponde al empaquetado de la cuantizacion: el autor aplica una importance matrix local, reparte los tensores por rol (expertos enrutados primero, resto de pesos despues, embeddings por capa en un shard dedicado) y aisla el proyector de vision. El runtime RustingStrata, en su version v1.5.1 con un parche para Windows, habilita host share para las 40 capas MoE, lo que permite que parte de los expertos residan en RAM de sistema mientras la GPU mantiene los tensores criticos. El preset desactiva MTP (multi-token prediction) y fija un solo request concurrente.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (tag "conversational").
- Procesamiento de entrada imagen-texto mediante proyector de vision dedicado.
- Razonamiento con modo desactivable: el benchmark se ejecuto con reasoning disabled, lo que implica que el modelo base soporta un modo de razonamiento activable.
- Mezcla de expertos con enrutamiento por token sobre 40 capas MoE.
- Compatibilidad con endpoints estilo OpenAI (`/v1`) a traves del runtime RustingStrata.
- Soporte de cache de prompt (reutilizacion de tokens de prompt en peticiones sucesivas).
- Capacidades de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Inferencia local de un MoE de 55.000 millones de parametros en una unica RTX 3060 de 12 GB: el empaquetado ExpertsFirst y el reparto host/GPU permiten ejecutar el modelo en hardware consumer, con un throughput medido de 50,33 tokens/s en frio y 59,36 tokens/s en caliente sobre prompts de 32.744 tokens.
- Procesamiento de documentos largos con cache de prompt: con 65.536 tokens de contexto y reutilizacion de 32.739 tokens de prompt, el tiempo al primer token cae de 34,58 s a 0,201 s, lo que lo hace adecuado para flujos de pregunta-respuesta repetida sobre el mismo corpus.
- Asistentes conversacionales con imagenes: el proyector de vision en Q8_0 permite tareas image-text-to-text en local, util para descripcion de capturas, extraccion de datos de documentos escaneados o asistencia sobre diagramas.
- Experimentacion e investigacion en cuantizacion: el repositorio documenta hashes del ejecutable, datos por ejecucion y un prompt sintetico de benchmark, lo que sirve como referencia reproducible para estudiar el impacto de IQ2_XS e IQ2_S en calidad y velocidad.
- Despliegue en estaciones de trabajo sin GPU de datacenter: el preset esta pensado para Windows 11 con 32 GB de RAM, por lo que encaja en entornos de desarrollo individuales donde no hay A100 ni H100.
- Prototipado de agentes con API compatible OpenAI: el servidor expone `http://127.0.0.1:18786/v1`, lo que permite conectar clientes existentes sin adaptadores propios.
- Evaluacion comparativa de runtimes GGUF: al estar empaquetado para RustingStrata, permite medir diferencias de rendimiento frente a llama.cpp u Ollama en el mismo hardware.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al benchmark local del autor, no a benchmarks academicos (MMLU, HumanEval, GSM8K no estan disponibles).

Entorno: Windows 11 Pro, Intel Core i7-9700F, 32 GB RAM, RTX 3060 12 GB, RustingStrata v1.5.1, contexto de 65.536 tokens, KV cache Q8, un request, 4 hilos, host share 2, MTP desactivado. Prompt de 32.744 tokens, generacion de 256 tokens con razonamiento desactivado.

| Cache de prompt | Ejecuciones | Tokens/s de decodificacion | Tiempo al primer token |
|---|---:|---:|---:|
| Frio | 1 | 50,33 | 34,58 s |
| Caliente | 3 | 59,36 (mediana) | 0,201 s (mediana) |

Muestras de decodificacion en caliente en orden de ejecucion: 63,81, 58,42 y 59,36 tokens/s. No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12 GB cubren los dos primeros shards (12,07 GB combinados) mas el proyector de vision de 614 MB; el shard de embeddings (11,52 GB en IQ4_NL) y parte de los expertos residen en RAM de sistema mediante host share.
- RAM de sistema: 32 GB en el entorno de referencia.
- GPU validadas: RTX 3060 12 GB (unica configuracion probada por el autor).
- GPU recomendadas por capacidad: RTX 3060 12 GB como minimo validado; RTX 4070 Ti, RTX 4080, RTX 4090, A100 y H100 deberian acomodar mas tensores en VRAM, aunque no hay mediciones publicadas para ellas.
- Cabe en GPU consumer: si, en RTX 3060 12 GB con 32 GB de RAM; en GPUs con mas VRAM el reparto host/GPU puede reducirse o eliminarse.
- Opciones de despliegue: RustingStrata v1.5.1 o superior con soporte Qwen4 y el parche de Windows para direcciones CUDA de memoria host registrada. El formato GGUF es compatible con llama.cpp, Ollama y otros runtimes GGUF, pero el empaquetado ExpertsFirst y el preset `strata.toml` estan disenados para RustingStrata; no se confirma compatibilidad con otros runtimes.
- Latencia y throughput: 50,33 tokens/s en frio y 59,36 tokens/s en caliente; TTFT de 34,58 s en frio y 0,201 s con cache de prompt, sobre el hardware de referencia.
- Limitacion de CPU: el launcher de benchmark aplico un limite del 60% via Windows Job Object, por lo que las cifras reflejan una CPU deliberadamente restringida.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-ExpertsFirst-GGUF (este) | 55.518.065.792 | ~3.000 millones (A3B) | 65.536 tokens (preset) | Apache 2.0 | GGUF (3 shards + vision) | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 55.518.065.792 | ~3.000 millones (A3B) | no disponible | Apache 2.0 | safetensors (checkpoint original) | Hugging Face |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion de rendimiento.

## Limitaciones y advertencias

- Cuantizacion agresiva: los expertos enrutados usan IQ2_XS e IQ2_S, niveles que degradan la calidad respecto al checkpoint original; no se han publicado evaluaciones de perdida de calidad (perplejidad, MMLU) en esta publicacion.
- Sin validacion comunitaria: 0 descargas y 0 likes; no hay reportes independientes de funcionamiento.
- Runtime especifico: el preset depende de RustingStrata v1.5.1 con un parche de Windows concreto; otras versiones o sistemas operativos pueden no funcionar sin ajustes.
- Rendimiento con un solo request: el preset fija concurrencia de 1, por lo que no es adecuado para servir multiples usuarios simultaneos sin cambios de configuracion.
- MTP desactivado en el preset de referencia, lo que renuncia a la aceleracion por multi-token prediction.
- Contexto efectivo limitado por RAM: aunque la capacidad es de 65.536 tokens, prompts largos con cache frio implican TTFT de decenas de segundos en el hardware de referencia.
- Idiomas soportados no documentados: no se puede garantizar calidad en castellano ni en otros idiomas distintos del ingles sin evaluacion propia.
- Tool calling y comportamiento agentico no documentados: no se confirma soporte nativo de function calling.
- Sesgos y alucinacion: no hay informacion sobre evaluaciones de sesgo ni tasas de alucinacion del modelo base en esta publicacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el runtime tienen sus propias condiciones; el autor incluye ficheros LICENSE y NOTICE que deben revisarse antes de redistribuir.
- El repositorio esta marcado como experimental (v0.1); no se recomienda para produccion sin pruebas de regresion propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gerlan/Qwen4-35B-A3B-ExpertsFirst-GGUF
- Checkpoint base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision concreta del checkpoint base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Preset de despliegue: `strata.toml` (incluido en el repositorio)
- Datos de benchmark: `benchmark.json` (incluido en el repositorio)
- Prompt sintetico de benchmark: `benchmark-prompt.txt` (incluido en el repositorio)
- Licencia: `LICENSE` (incluido en el repositorio)
- Atribucion: `NOTICE` (incluido en el repositorio)
