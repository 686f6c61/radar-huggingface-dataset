# gerlanss/Qwen4-35B-A3B-ExpertsFirst-IQ2-Mixed-GGUF

## Resumen

Qwen4-35B-A3B-ExpertsFirst-IQ2-Mixed-GGUF es una cuantizacion GGUF experimental del checkpoint Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de tipo image-text-to-text. La publica el usuario gerlanss bajo licencia Apache 2.0, y su proposito es permitir la inferencia local de un modelo de gran tamano en hardware de consumo modesto: concretamente, una RTX 3060 de 12 GB de VRAM junto con 32 GB de RAM de sistema.

El artefacto no es un modelo nuevo, sino un empaquetado especifico de pesos cuantizados en precision mixta (IQ2_XS, IQ2_S, IQ4_NL y Q8_0 segun el rol del tensor) que suma 23,59 GB repartidos en tres shards mas un proyector de vision separado de 614 MB. El checkpoint base declara 55.518.065.792 parametros totales en safetensors, aunque el nombre comercial del modelo indica 35B con aproximadamente 3B activos por token, una discrepancia que conviene tener presente.

Su relevancia actual es practica: demuestra que un MoE multimodal de esta escala puede ejecutarse en una GPU consumer de gama media-baja mediante offload selectivo de expertos enrutados a memoria de sistema, con velocidades de decodificacion de entre 50 y 59 tokens por segundo medidas por el propio autor. Es, por tanto, una ficha orientada a quien quiera reproducir ese despliegue, no a quien busque un modelo de referencia para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal image-text-to-text; 40 capas MoE segun la model card |
| Parametros totales | 55.518.065.792 (dato de safetensors del checkpoint base); el nombre del modelo indica 35B |
| Parametros activos | aproximadamente 3B (segun el sufijo A3B del nombre); no disponible el desglose oficial |
| Longitud de contexto | 65.536 tokens de capacidad en el preset de benchmark publicado; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ2_XS (gate y up de expertos enrutados), IQ2_S (down de expertos enrutados), IQ4_NL (tabla de embeddings por capa), Q8_0 (proyector de vision); KV cache en Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres shards numerados mas un fichero separado de proyector de vision) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con componentes multimodales: el pipeline declarado es image-text-to-text y el paquete incluye un proyector de vision independiente en Q8_0 de 614 MB. La model card confirma 40 capas MoE y describe la separacion entre tensores de expertos enrutados (gate, up y down) y el resto de pesos del modelo, incluida una tabla de embeddings por capa de 11,52 GB. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion de este artefacto no esta en el entrenamiento sino en el empaquetado y el runtime. El autor aplica una matriz de importancia local (imatrix) al checkpoint original y despues reempaqueta los tensores cuantizados por rol, de modo que los dos primeros shards (12,07 GB) contienen exclusivamente expertos enrutados y caben en la VRAM de la GPU, mientras el resto de pesos y la tabla de embeddings se sirven desde memoria de sistema. El runtime empleado, RustingStrata 1.6.1, habilita host share para las 40 capas MoE, y el preset desactiva MTP (multi-token prediction) y limita la ejecucion a una peticion simultanea con 4 hilos.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag conversational y el preset de servidor compatible con API OpenAI en http://127.0.0.1:18786/v1.
- Procesamiento de imagen y texto combinados (image-text-to-text), con proyector de vision dedicado en Q8_0.
- Razonamiento: el benchmark se ejecuto con reasoning desactivado, lo que implica que el modelo base dispone de un modo de razonamiento activable; su comportamiento cualitativo no esta documentado en la informacion disponible.
- Capacidad de contexto largo: el preset reserva 65.536 tokens y el benchmark utilizo prompts de 32.744 tokens.
- Reutilizacion de cache de prompt (prompt caching), con reuso de 32.739 tokens en ejecuciones en caliente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio esta vacio.

## Casos de uso

- Inferencia local en estacion de trabajo con GPU de 12 GB: el paquete esta disenado explicitamente para una RTX 3060 con 32 GB de RAM, de modo que un desarrollador puede servir el modelo en su propia maquina sin alquilar GPU en la nube. El reparto de shards por rol permite cargar solo los expertos en VRAM y dejar el resto en RAM.
- Procesamiento de documentos largos con componente visual: con 65.536 tokens de contexto y proyector de vision, encaja en tareas de extraccion y resumen sobre PDF escaneados o capturas de pantalla, enviando el prompt completo en una sola peticion.
- Prototipado de asistentes conversacionales con API compatible OpenAI: el preset expone un endpoint /v1 en localhost, por lo que se puede apuntar un cliente existente al servidor sin cambiar codigo y validar flujos multi-turno antes de migrar a infraestructura mayor.
- Evaluacion comparativa de cuantizaciones agresivas: sirve como banco de pruebas para medir la perdida de calidad de IQ2_XS e IQ2_S frente al checkpoint original, usando el mismo prompt sintetico de 32.744 tokens y el mismo protocolo de decodificacion publicado.
- Analisis de imagenes en entornos con requisitos de soberania del dato: al ejecutarse integramente en local, es adecuado para clasificar o describir imagenes que no pueden salir de la red corporativa.
- Experimentacion academica con MoE y offload: el desglose por capas y por tipo de tensor permite estudiar el impacto del host share en latencia y throughput, con datos de referencia de 34,58 s de time to first token en frio y 0,201 s en caliente.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones locales de inferencia del autor, no benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K u otros no estan disponibles). Entorno: Windows 11 Pro, Intel Core i7-9700F, 32 GB de RAM, RTX 3060 de 12 GB, RustingStrata v1.5.1, contexto de 65.536 tokens, KV cache Q8, una peticion simultanea, 4 hilos, host share 2, MTP desactivado. Prompt de 32.744 tokens, generacion de 256 tokens, razonamiento desactivado.

| Cache de prompt | Ejecuciones | Decodificacion (tokens/s) | Time to first token |
|---|---:|---:|---:|
| Fria | 1 | 50,33 | 34,58 s |
| Caliente | 3 | 59,36 (mediana) | 0,201 s (mediana) |

Las muestras en caliente, en orden de ejecucion, fueron 63,81, 58,42 y 59,36 tokens/s. El limite del 60 % de CPU via Windows Job Object aplicado por el lanzador del benchmark condiciona estas cifras y debe tenerse en cuenta al compararlas con otros despliegues.

## Requisitos de hardware

- VRAM: los dos primeros shards suman 12,07 GB y se cargan en la GPU; el resto de pesos, incluida la tabla de embeddings de 11,52 GB, se sirve desde RAM de sistema. Presupuesto realista: 12 GB de VRAM mas 32 GB de RAM.
- GPU recomendadas: RTX 3060 de 12 GB es el objetivo declarado y probado. Cualquier GPU con 12 GB o mas (RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100) permite aumentar el host share o reducir el offload, aunque no hay mediciones publicadas para esas configuraciones.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o superiores con al menos 32 GB de RAM de sistema.
- Opciones de despliegue: RustingStrata 1.6.1 o superior (runtime de referencia, con binario Windows x86_64 y preset strata.toml incluido). El uso con llama.cpp, Ollama, vLLM o TGI no esta documentado en la informacion disponible y el empaquetado por rol con shards numerados probablemente requiera el runtime especifico.
- Latencia y throughput: 50,33 tokens/s en frio y 59,36 tokens/s de mediana en caliente; time to first token de 34,58 s en frio y 0,201 s con cache de prompt, en el hardware indicado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones verificadas de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa se marca como no disponible. A modo de orientacion estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ExpertsFirst-IQ2-Mixed (este) | 55,5B totales declarados en safetensors; ~3B activos | 65.536 en preset | Apache 2.0 | GGUF por shards | Hugging Face, 1.227 descargas |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales; ~3B activos | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Alternativas de mismo tamano o tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cuantizacion muy agresiva: los expertos enrutados usan IQ2_XS e IQ2_S, lo que implica una perdida de calidad respecto al checkpoint original que no ha sido medida ni publicada. No se debe asumir paridad con el modelo base.
- Artefacto experimental: la propia model card lo etiqueta como experimental y version v0.1. No hay garantias de estabilidad ni de soporte a largo plazo.
- Dependencia de un runtime concreto: el despliegue documentado requiere RustingStrata 1.6.1 o superior y un preset propio. En Windows, la correccion de host share CUDA llego en la version 1.6.0; versiones anteriores no funcionaran correctamente.
- Una sola peticion simultanea: el preset de referencia limita la concurrencia a uno, con 4 hilos y MTP desactivado. El throughput agregado en escenarios multiusuario no esta medido.
- Time to first token alto en frio: 34,58 s con prompts de 32.744 tokens sin cache. Inadecuado para interacciones donde la primera respuesta deba ser inmediata sin calentamiento previo.
- Idiomas no declarados: el repositorio no especifica cobertura linguistica, por lo que el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas de sesgo, toxicidad o tasas de alucinacion para este empaquetado ni para el checkpoint base en la informacion disponible.
- Discrepancia de parametros: el nombre indica 35B pero safetensors declara 55,5B totales. Conviene verificar el desglose real antes de dimensionar infraestructura.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor incluye un fichero NOTICE que debe conservarse. La licencia del runtime RustingStrata es independiente y debe revisarse por separado.
- Soporte de tool calling, agentes y vision en produccion no documentado: el pipeline es image-text-to-text y el proyector existe, pero no hay evaluaciones de calidad multimodal publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gerlanss/Qwen4-35B-A3B-ExpertsFirst-IQ2-Mixed-GGUF
- Checkpoint base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision concreta del checkpoint base citada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Release RustingStrata 1.6.1: https://github.com/RustingStudio/RustingStrata/releases/tag/v1.6.1
- Pull request con la correccion de host share CUDA en Windows: https://github.com/RustingStudio/RustingStrata/pull/227
- Preset de ejecucion: strata.toml (incluido en el repositorio)
- Datos del benchmark: benchmark.json (incluido en el repositorio)
- Prompt sintetico del benchmark: benchmark-prompt.txt (incluido en el repositorio)
- Licencia: LICENSE (incluido en el repositorio)
- Atribucion: NOTICE (incluido en el repositorio)
