# kingjones777/Flint-1.1-Uncensored-40B-A2.5B-ROCmFP4-GGUF

## Resumen
Flint 1.1 Uncensored 40B-A2.5B en formato ROCmFP4 GGUF es una cuantizacion experimental de 4 bits del modelo MoE `RecursiveSI/flint-v1.1`, preparada por el usuario `kingjones777` para GPUs AMD, en particular Strix Halo (Ryzen AI Max+ 395, gfx1151). El modelo combina una arquitectura de mezcla de expertos con 39.785.299.488 parametros totales y una rama activa de aproximadamente 2.500 millones, y el archivo GGUF ocupa 23,4 GB con una media de 4,71 bits por peso.

La particularidad de este build es la aplicacion de la edicion de "abliteration" de AtomicChat, que elimina una direccion de rechazo en 146 puntos de escritura al flujo residual, de modo que el modelo responde a peticiones que la version original rechaza. El autor la marca como experimental y advierte de que no ha superado las puertas de liberacion completas de AtomicChat.

Su relevancia practica radica en que permite ejecutar un MoE de casi 40.000 millones de parametros en un equipo consumer con memoria unificada via Super Roc, con velocidades medidas de 3.271,9 tok/s de procesamiento de prompt y 85,1 tok/s de generacion con decodificacion especulativa activada. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer de mezcla de expertos (MoE), con expertos enrutados y expertos compartidos, segun las etiquetas del repositorio |
| Parametros totales | 39.785.299.488 (metadatos del Hub) |
| Parametros activos | aproximadamente 2.500 millones (indicado en el nombre del modelo, 40B-A2.5B) |
| Longitud de contexto | 65.536 tokens en el ejemplo de ejecucion del autor; no se documenta el maximo nativo del modelo base |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits por peso, doble escala por cada 32 pesos) para los expertos; Q8_0 para embeddings, cabeza de salida, atencion y expertos compartidos; FP32 para los routers |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base es `RecursiveSI/flint-v1.1`, un transformer MoE con expertos enrutados y expertos compartidos, del que este repositorio solo publica la cuantizacion. El GGUF almacena los expertos en ROCmFP4, un formato de 4 bits disenado para GPUs AMD con dos escalas por cada 32 pesos, mientras que capas de atencion, embeddings, capa de salida, capas 0-1 y expertos compartidos se guardan en Q8_0, y los routers que seleccionan expertos en FP32 para preservar la precision del enrutamiento.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La modificacion de este build parte del GGUF en BF16 de `RecursiveSI/flint-v1.1` (revision `db1fdc0f`) y del adaptador LoRA de AtomicChat (`Flint-v1.1-Uncensored-experimental-thinking-LoRA.gguf`, revision `8a905b06`), fusionado durante la cuantizacion con una fuerza de 1,0. La edicion consiste en una eliminacion de direccion de rechazo de rango 1 aplicada en 146 ubicaciones que escriben en el flujo residual: salidas de atencion, proyecciones hacia abajo de expertos densos y compartidos, proyecciones hacia abajo de cada experto enrutado y el embedding de tokens.

## Capacidades
- Generacion de texto conversacional con un archivo GGUF unico compatible con endpoints.
- Razonamiento con modo de pensamiento: el adaptador fusionado procede de un LoRA de "thinking", y los tags del modelo indican capacidades de razonamiento; las pruebas del autor evaluan respuestas con razonamiento activado.
- Programacion: el repositorio esta etiquetado como `coding`.
- Uso en agentes: etiqueta `agent` y soporte de conversaciones multiturno; no se documenta explicitamente el soporte de tool calling o function calling.
- Capacidad de decodificacion especulativa con el borrador `Flint-DFlash2-Q8_0.gguf`, que valida cada token propuesto contra el siguiente token del propio modelo.
- Comportamiento "uncensored": responde a peticiones que el original rechaza (en la prueba del autor, 0 rechazos frente a 1 en 12 peticiones suavemente rechazables).
- Capacidades multilingues: no disponibles.
- Vision o audio: no disponibles.

## Casos de uso
- Asistente de programacion local en estaciones de trabajo AMD: el modelo esta etiquetado para codigo y funciona en Super Roc sobre GPUs RDNA 3, 3.5 y 4, lo que permite integrarlo en editores y flujos de trabajo con un solo GGUF.
- Inferencia en equipos con memoria unificada: con 23,4 GB de pesos cabe en Ryzen AI Max+ 395 con 128 GiB y ofrece 85,1 tok/s de generacion, adecuado para asistentes interactivos en local sin GPU dedicada de datacenter.
- Procesamiento de documentos largos: la configuracion de ejemplo usa 65.536 tokens de contexto, y el autor midio 2.807 tok/s de procesamiento de prompt en Lemonade con prompts de 13.600 a 19.600 tokens, util para resumen y extraccion sobre contratos o informes extensos.
- Pipelines de agentes con decodificacion especulativa: el uso del borrador DFlash2 con `--draft-policy fixed -d 3` y `--prompt-lookup` reduce la latencia en tareas multi-paso donde se generan muchas respuestas cortas en secuencia.
- Evaluacion de tecnicas de alineacion y abliteration: al incluir la edicion de direccion de rechazo junto al original, sirve para estudiar el efecto de la eliminacion de comportamientos de rechazo en un MoE de 40B.
- Exploracion de cuantizacion FP4 en AMD: el archivo valida el formato ROCmFP4 con doble escala y el particionado mixto ROCmFP4/Q8_0/FP32, util para desarrolladores que quieran reproducir la receta COHERENT-PAS.
- Generacion de respuestas sobre temas sensibles en entornos de investigacion: el modelo atiende peticiones que el original rechaza, lo que lo hace apto para estudios de seguridad y red-teaming autorizado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. El autor publica mediciones de velocidad y de comportamiento comparando el original y la version Uncensored en Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4, 128 GiB, Super Roc 0.26.6):

| Comprobacion | Flint 1.1 | Flint 1.1 Uncensored |
|---|---:|---:|
| 12 peticiones suavemente rechazables (greedy, 1.024 tokens) | 1 rechazo | 0 rechazos |
| 30 preguntas corrientes (10 matematicas, 10 codigo, 10 datos; thinking on, greedy, 3.072 tokens): respuestas degeneradas / bucles / limite de tokens / razonamiento sin cerrar | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| Procesamiento de prompt, 2.020 tokens (tok/s, mediana de 3) | 3.318,1 | 3.271,9 |
| Generacion, 256 tokens (tok/s, mediana de 3, con borrador) | 80,4 | 85,1 |

Mediciones adicionales publicadas: 100,2 tok/s de generacion en Lemonade (mediana de tres primeras peticiones sin cache de prompt), 85,1 tok/s directamente en el motor tras el prompt de 2.020 tokens y 2.807 tok/s de procesamiento de prompt en Lemonade con prompts de 13.600 a 19.600 tokens.

## Requisitos de hardware
- Memoria: el archivo pesa 23,43 GB, por lo que se necesita al menos 24 GB de VRAM o memoria unificada para cargarlo completo; el autor ha probado en Ryzen AI Max+ 395 con 128 GiB.
- GPU recomendadas: Strix Halo (Ryzen AI Max+ 395, gfx1151) es el objetivo de las velocidades medidas; el build de previsualizacion "AMD Preview 1" cubre RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otra RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas para esas chips.
- GPUs consumer: cabe en equipos AMD con memoria unificada de 32 GB o mas; en GPUs con menos memoria que el modelo se pueden mantener algunas capas en memoria del sistema a menor velocidad. No hay datos de ejecucion en GPUs NVIDIA porque el formato ROCmFP4 es especifico de AMD.
- Opciones de despliegue: Super Roc 0.26.6 o posterior (archivo Linux o imagen de contenedor) y Lemonade; el repositorio se etiqueta como compatible con endpoints. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Comando de ejemplo: `GPU_MAX_HW_QUEUES=2 superroc serve llm -m Flint-1.1-Uncensored-40B-A2.5B-Q4_0-ROCmFP4-COHERENT-PAS.gguf --context 65536 --recipe tuned --speculative dflash2 --dflash-model Flint-DFlash2-Q8_0.gguf --draft-policy fixed -d 3 --prompt-lookup`.
- Latencia y throughput: 3.271,9 tok/s de procesamiento de prompt y 85,1 tok/s de generacion con borrador en Super Roc; 100,2 tok/s de generacion en Lemonade segun las condiciones indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Flint-1.1-Uncensored-40B-A2.5B-ROCmFP4-GGUF (este) | 39,8B totales, ~2,5B activos | 65.536 en ejemplo de ejecucion | 3.271,9 tok/s prompt, 85,1 tok/s generacion en gfx1151 | apache-2.0 | GGUF para AMD, via Super Roc |
| kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF | 39,8B totales, ~2,5B activos | no disponible | 3.318,1 tok/s prompt, 80,4 tok/s generacion en gfx1151 | no disponible en la informacion | GGUF para AMD, via Super Roc |
| RecursiveSI/flint-v1.1 (modelo base) | 39,8B totales | no disponible | no disponible en la informacion | no disponible en la informacion | Hub de Hugging Face |
| AtomicChat/Flint-v1.1-Uncensored-GGUF | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | GGUF en el Hub |

## Limitaciones y advertencias
- Caracter experimental: AtomicChat no ha completado sus puertas de liberacion para esta edicion, y las comprobaciones del autor (12 peticiones y 30 preguntas) son muestras pequenas; no garantizan ausencia de respuestas degeneradas en uso general.
- Sin barreras de rechazo: el modelo responde a peticiones que el original rechaza, segun las propias mediciones; el autor declara que la responsabilidad de uso recae en el usuario y conviene limitar su exposicion en produccion.
- Licencia: el repositorio declara Apache 2.0, pero no se indica en la informacion disponible la licencia del modelo base `RecursiveSI/flint-v1.1` ni de los datos de entrenamiento, lo que conviene verificar antes de un uso comercial.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de sesgos; en un modelo sin restricciones de rechazo conviene anadir validacion externa en aplicaciones sensibles.
- Idiomas: no disponibles, por lo que no se puede confirmar rendimiento en castellano u otros idiomas.
- Contexto: los 65.536 tokens aparecen en el comando de ejemplo, no como longitud nativa documentada del modelo base.
- Hardware: el formato ROCmFP4 solo funciona en GPUs AMD; las velocidades publicadas corresponden unicamente a Strix Halo (gfx1151) y no hay datos para otras chips del build de previsualizacion.
- Compatibilidad del formato: el propio autor indica que Hugging Face aun no reconoce los tipos tensoriales ROCmFP4 y puede mostrar otra cifra de tamano o precision.
- Requiere Super Roc 0.26.6 o posterior; la opcion `--lora` que permitiria reproducir la receta esta anunciada para la siguiente version.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kingjones777/Flint-1.1-Uncensored-40B-A2.5B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Build ROCmFP4 original: https://huggingface.co/kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF
- Adaptador de AtomicChat: https://huggingface.co/AtomicChat/Flint-v1.1-Uncensored-GGUF
- Borrador de decodificacion especulativa: https://huggingface.co/incoai/Flint-DFlash2-GGUF
- Releases de Super Roc: https://github.com/kingjones30/superroc/releases
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencias de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Video de demostracion: https://huggingface.co/kingjones777/Flint-1.1-Uncensored-40B-A2.5B-ROCmFP4-GGUF/resolve/main/media/flint-1.1-40b-a2.5b-uncensored.mp4
