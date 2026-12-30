# j-llm/Ling-3.3-flash-hVQ-564B-one-dgx

## Resumen

Ling-3.3-flash-hVQ-564B-one-dgx es un paquete experimental de generación de texto publicado por el usuario j-llm que adapta el checkpoint MoE disperso Ling-3.3-flash (564B parámetros lógicos) de inclusionAI para ejecutarse en una única NVIDIA DGX Spark (GB10, ARM64, sm_121a). El modelo conserva los 34.816 expertos enrutados del original y los comprime mediante cuantización vectorial híbrida (hVQ, apoyo DQV3) hasta 115,91 GB (107,95 GiB), un 79,55 % menos que los 566,68 GB de los shards FP8 originales, con 1,6428 bits efectivos por peso.

La propuesta es inusual: en lugar de reducir el número de expertos, agrupa cada 8 pesos de experto enrutado y los codifica con un índice de libro de códigos (12 bits en las capas L04–63 y 13 bits en L64–71). El repositorio incluye su propio runtime nativo en C/C++ y CUDA/PTX con NEON para ARM64, CUDA Graphs y decodificación especulativa. Está etiquetado como experimental y su propia model card advierte de que la comprobación de paridad numérica frente a una referencia en Python falló, por lo que las cifras de tareas son diagnósticas y la retención de precisión frente al FP8 no se ha medido.

Es relevante ahora porque demuestra una vía práctica de llevar modelos MoE de escala de cientos de miles de millones de parámetros a hardware de escritorio o de borde con 128 GB de memoria unificada, a costa de un ciclo de evaluación aún incompleto y de un formato de pesos propietario que exige el runtime incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con cuantizacion vectorial hVQ (DQV3); 72 capas, de ellas 68 capas MoE |
| Parametros totales | 564.465.283.888 elementos logicos de peso (excluyendo tensores de escala FP8) |
| Parametros activos | Aproximadamente 24,96B por token |
| Longitud de contexto | Configuracion de runtime verificada de 8.192 tokens; la longitud nativa del modelo base no se indica en la informacion disponible |
| Tipos de cuantizacion | hVQ: indice de 12 bits por vector 8D (4.096 entradas) en L04–63 y 13 bits por vector 8D (8.192 entradas) en L64–71; tronco, embeddings, indexers y pesos de vision en precision mixta; 1,6428 BPW efectivos (1,5216 BPW solo en el banco enrutado) |
| Idiomas soportados | Ingles (en), japones (ja) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | 72 ficheros de pesos comprimidos propietarios hVQ (115.911.049.168 bytes) mas metadatos ling33_core_quant_meta.json; tamano total del repo 115,9 GB; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ling-3.3-flash, un MoE disperso de 564B parametros logicos con 34.816 expertos enrutados repartidos en 68 capas MoE (72 capas en total) y unos 24,96B parametros activos por token. Sobre ese checkpoint, j-llm aplica una cuantizacion vectorial propia: los pesos de los expertos enrutados se agrupan en vectores de 8 dimensiones y cada vector se sustituye por el indice de una entrada de libro de codigos. Las 60 capas L04–63 usan codigos de 12 bits con 4.096 entradas (91,0123 GB) y las 8 capas L64–71 usan codigos de 13 bits con 8.192 entradas (13,1419 GB). El tronco con precision mixta, embeddings, indexers, pesos de vision y metadatos ocupan 11,7570 GB y se conservan en los 72 ficheros.

El payload incluye un runtime nativo escrito en C/C++ y CUDA que usa rutinas NEON de ARM64 para cargar y reempaquetar pesos, kernels CUDA/PTX para el computo de expertos, CUDA Graphs para decodificacion y decodificacion especulativa cuando hay un draft disponible. No se detallan en la informacion proporcionada los datos de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO; se trata de un procedimiento de cuantizacion post-entrenamiento sobre el modelo base, no de un entrenamiento nuevo. La comprobacion de paridad numerica del runtime nativo v4.0 frente a una referencia en Python con los mismos pesos comprimidos resultó fallida, lo que queda reconocido por el autor.

## Capacidades

- Generacion de texto en ingles, japones y chino.
- Conversacion multi-turno con ventana de contexto configurable (verificada hasta 8.192 tokens en runtime).
- Razonamiento de tipo code/funciones, segun las tareas reportadas en la model card: programacion, llamadas a funciones y chat.
- Soporte de tool calling / function calling: el autor incluye llamadas a funciones entre las tareas de evaluacion de velocidad.
- Pesos de vision incluidos en el paquete, aunque la model card indica que las entradas de imagen no se han verificado.
- Decodificacion especulativa con draft opcional y CUDA Graphs para acelerar el decode.
- Capacidades agenticas de varios pasos: no verificadas ni evaluadas en la informacion disponible.

## Casos de uso

- Inferencia local en un DGX Spark o hardware GB10 de 128 GB: el paquete esta pensado para ejecutar el MoE completo en una maquina sin cluster multigpu, usando el runtime incluido.
- Generacion de codigo en entornos sin conexion: el modelo base puntua bien en tareas de programacion (se citan 731/945 aciertos en seleccion multiple en una mezcla de tareas), y el paquete puede integrarse en pipelines local de asistencia a programadores.
- Asistente conversacional en japones, chino e ingles con contexto moderado: util donde los casos de uso no superan los 8.192 tokens y se prioriza mantener el modelo completo por privacidad de datos.
- Evaluacion e investigacion de cuantizacion vectorial: el repositorio incluye metadatos de cuantizacion, ficheros SHA-256 y un benchmark end-to-end, util para reproducir tecnicas de compresion a bits efectivos inferiores a 2.
- Prototipos de tool calling y function calling en scripting local: la decodificacion especulativa permite acelerar respuestas cortas en tareas de eleccion y generacion estructurada.
- Despliegue de demostracion en hardware de borde con ARM64 (NEON) y GPU integrada: al no depender de frameworks generales, el runtime es un ejemplo de despliegue ligero para equipos con memoria unificada.
- Enseñanza y reproducion de tecnicas de codificacion de libros: el paquete sirve de base para comparar codificacion de 12 y 13 bits en capas profundas frente a capas superficiales.

## Benchmarks y rendimiento

La model card no publica benchmarks de modelos de referencia (MMLU, HumanEval, GSM8K) con puntuaciones formales; conserva unicamente cifras medicas internas de la implementacion:

| Medida | Resultado |
|---|---|
| Peso total del paquete | 115,91 GB / 107,95 GiB |
| Bits efectivos por peso | 1,6428 BPW (1,5216 BPW en el banco enrutado) |
| Decode mediano, entrada 128 tokens (v4.1) | 31,92 tok/s |
| Decode mediano, entrada 1.024 tokens (v4.1) | 13,63 tok/s |
| Prefill p50, entrada 128 tokens | 182,14 tok/s |
| Prefill p50, entrada 1.024 tokens | 221,11 tok/s |
| Tokens draft aceptados / propuestos | 276/276 (entrada 128); 8/50 (entrada 1.024) |
| Rendimiento en tarea real (364 peticiones, v4.0, incluye prefill) | 14,07 tok/s de salida |
| Tiempo de carga del modelo | Aproximadamente 96,35 s |
| Evaluacion de seleccion multiple (4 tareas, en y ja/zh, few-shot=0) | 731/945 (77,35 %) |

Las cifras son diagnosticas segun el propio autor y no demuestran una mejora sobre un despliegue FP8. La prueba de paridad numerica frente a la referencia Python fallo, y la retencion de precision frente al FP8 esta sin medir.

## Requisitos de hardware

- GPU/equipo objetivo: NVIDIA DGX Spark con GB10, ARM64 y sm_121a, probado con CUDA 13.0.88 y GCC 13.3.0; requiere al menos 120 GB de disco libre para descargar y compilar.
- Memoria: dado el paquete de 115,91 GB, se necesita memoria unificada o VRAM del orden de 108 GiB o mas; se mencionan 12 paginas de swap-in y 129 de swap-out durante las pruebas, es decir, no hay margen cero.
- GPU recomendadas: DGX Spark (unidad de memoria unificada). No se reportan pruebas en A100, H100, RTX 4090 ni otras GPU de consumidor; no disponible.
- Opciones de despliegue: solo el runtime nativo incluido en el repo (ling33-hvq-run), construido con make; el autor pide usar el runtime incluido para este formato de pesos. No hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el throughput reportado ronda los 14 tok/s de salida en tarea real y hasta 31,92 tok/s en decode corto.
- Se recomienda detener otras tareas GPU grandes durante la carga; el modelo tarda unos 96 s en cargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-hVQ-564B-one-dgx | 564,5B totales / ~24,96B activos | 8.192 (runtime) | Decode 13,63–31,92 tok/s en DGX Spark; 77,35 % en seleccion multiple | MIT | Hugging Face, runtime incluido |
| inclusionAI/Ling-3.3-flash (FP8) | 564,5B totales / ~24,96B activos | no disponible | no disponible | no disponible en la fuente | Hugging Face, 566,68 GB en 53 shards FP8 |
| Modelos MoE de ~24B activos con GGUF (p. ej. alternativas tipo Mixtral/Mixtral 8x22B) | ~141B totales / ~39B activos | no disponible | no disponible | no disponible | GGUF, llama.cpp y vLLM |

Los dos primeros son el mismo modelo en dos formatos; el FP8 requiere 566,68 GB y varias GPU, mientras que hVQ ocupa 115,91 GB en un solo DGX Spark, a cambio de una precision sin medir y un runtime propietario. No hay en la informacion proporcionada datos comparativos de modelos de terceros de la misma categoria, por lo que la comparacion con otras alternativas queda no disponible.

## Limitaciones y advertencias

- Checkpoint experimental: la comprobacion de paridad numerica del runtime nativo v4.0 frente a una referencia en Python con los mismos pesos comprimidos fallo; los resultados de tareas son diagnosticos.
- La retencion de precision frente al modelo original en FP8 no esta medida, ya que el FP8 no se evaluo en las mismas condiciones.
- El formato de pesos es propietario y solo funciona con el runtime incluido; no hay compatibilidad declarada con vLLM, llama.cpp, Ollama, TGI ni safetensors/GGUF.
- Solo se ha verificado la generacion de texto en 72 capas y hasta 8.192 tokens de contexto; la entrada de imagen y los contextos mas largos estan fuera de la evaluacion pese a que los pesos de vision estan presentes.
- El modelo solo declara tres idiomas: ingles, japones y chino. El comportamiento en castellano no se ha evaluado.
- La evaluacion de seleccion multiple se realizo sin ejemplos (few-shot=0) y con cuatro muestras; no hay datos de otras tareas (codigo, matemáticas, razonamiento) formales.
- El rendimiento medido se obtiene con prompts sinteticos deterministas y batch 1; la aceptacion del draft cae drasticamente con entradas de 1.024 tokens (8/50), por lo que la ganancia de la decodificacion especulativa depende del caso.
- El sistema registro intercambio (swap) durante carga e inferencia, por lo que el margen de memoria es ajustado.
- Riesgos habituales de modelos generativos: alucinacion y sesgos del corpus de entrenamiento del modelo base, no descritos en la informacion disponible.
- Licencia MIT: permite uso comercial sin restricciones declaradas, pero al tratarse de un paquete de terceros conviene revisar los terminos del modelo base de inclusionAI.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/j-llm/Ling-3.3-flash-hVQ-564B-one-dgx
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Runtime de ejemplo (v4.0): https://huggingface.co/j-llm/Ling-3.3-flash-hVQ-564B-one-dgx/blob/8b0c4d166218be194d112aeb279bae31ba7ac254/engine/runtime/ling33_cli.cu
- Instrucciones de runtime: https://huggingface.co/j-llm/Ling-3.3-flash-hVQ-564B-one-dgx/blob/main/engine/runtime/README_RUNTIME.md
- Registro de mediciones: https://huggingface.co/j-llm/Ling-3.3-flash-hVQ-564B-one-dgx/blob/main/measurements/results.json
- Otros enlaces (papers, blogs, demos): no disponible
