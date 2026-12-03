# joebos/Second-1.1-2B-GGUF

## Resumen

Second-1.1-2B-GGUF es la distribucion cuantizada en formato GGUF de Second-1.1-2B, un modelo de lenguaje especializado en ajedrez desarrollado por el usuario joebos. El modelo base cuenta con 1.881.825.088 parametros (aproximadamente 1,88 mil millones) y esta disenado especificamente para tareas de revision y estudio de partidas de ajedrez, no para juego en vivo. Esta version GGUF emplea cuantizacion Q4_K_M y se distribuye ademas en tres fragmentos (shards) de menos de 500 MB cada uno, pensados para ejecucion en el navegador mediante wllama (WebAssembly).

La relevancia de esta ficha reside en su enfoque de despliegue: es un ejemplo de modelo pequeno optimizado para inferencia completamente del lado del cliente (client-side), sin necesidad de servidor, usando llama.cpp compilado a WebAssembly y almacenamiento OPFS en Chrome. El modelo base incluye pesos safetensors y adaptadores LoRA, y esta publicado bajo licencia Apache 2.0.

La model card declara un uso estrictamente orientado a revision post-partida y estudio, con un mecanismo de bloqueo (lock.ts) que impide su uso durante partidas en vivo o puzzles, lo que lo convierte en una herramienta de analisis y no en un asistente de juego competitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, sin detalle en la model card) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico publicado en este repo) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (monolitico y fragmentado en 3 shards), safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Second-1.1-2B: la model card no especifica si se trata de un transformer denso, la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO. Los tags del repositorio indican un modelo conversacional (conversational) orientado a generacion de texto, con especializacion en ajedrez.

El aspecto tecnico mas destacable de esta publicacion no es la arquitectura del modelo sino su pipeline de despliegue: la cuantizacion Q4_K_M produce un archivo monolitico de aproximadamente 1,2 GB y tres fragmentos de menos de 500 MB, dimensionados para permitir la descarga incremental y el cacheo en el navegador mediante OPFS (Origin Private File System) en Chrome. La ejecucion se realiza con wllama, un binding WebAssembly sobre llama.cpp. El modelo base dispone de pesos safetensors y adaptadores LoRA en el repositorio joebos/Second-1.1-2B.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a analisis de ajedrez.
- Revision post-partida: evaluacion de posiciones, errores y lineas alternativas segun el proposito declarado del modelo.
- Ejecucion en navegador sin backend mediante wllama y WebAssembly.
- Compatibilidad con llama.cpp, Ollama y LM Studio a traves del archivo GGUF monolitico.
- Soporte de cuantizacion Q4_K_M para reducir requisitos de memoria.
- Capacidad multilingue limitada al ingles segun el campo language de la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Revision de partidas en el navegador: un usuario puede cargar una partida terminada y obtener comentarios y evaluaciones sin instalar software ni enviar datos a un servidor, gracias a los shards de menos de 500 MB y al cacheo en OPFS.
- Extension de Chrome para estudio de ajedrez: el repositorio github.com/kleinebossie/second incluye una extension que integra el modelo y bloquea su uso durante partidas en vivo mediante lock.ts, lo que lo hace adecuado para entrenamiento y analisis posterior.
- Analisis offline en portatiles modestos: el archivo Q4_K_M de ~1,2 GB puede ejecutarse con llama.cpp en equipos sin GPU dedicada, lo que facilita el estudio en entornos con recursos limitados.
- Integracion en herramientas de ensenanza de ajedrez: el modelo puede generar explicaciones en ingles sobre errores tacticos y estrategicos en posiciones concretas, como complemento a un motor de analisis clasico.
- Prototipado de aplicaciones web de ajedrez sin backend: desarrolladores que quieran anadir comentarios generados por IA a una web de ajedrez pueden usar wllama y estos pesos para mantener toda la inferencia en el cliente.
- Despliegue local con Ollama o LM Studio: el GGUF monolitico permite probar el modelo rapidamente en flujos de trabajo de escritorio para evaluar su calidad antes de integrarlo en una aplicacion mayor.

## Benchmarks y rendimiento

La model card reporta resultados sobre un conjunto congelado denominado testset-1.1 (320 items, Reward v3). No se especifica la naturaleza exacta de las tareas ni la comparacion con otros modelos.

| Metrica | Resultado |
|---|---|
| Hard-Fail Rate | 2,81% (9/320) |
| Mean Reward | 0,9530 |
| Verdict Accuracy | 100,0% |
| Length in Target Band | 100,0% |
| Debiased Rubric (gemini-3.8-flash) | 3,60 / 5,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para los pesos Q4_K_M, mas overhead de contexto y runtime; en la practica, entre 1,5 y 2,5 GB de memoria total segun la longitud de contexto configurada (estimacion, no dato oficial).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) es suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, con holgura, dado el tamano de ~1,88 B de parametros y la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, wllama (WebAssembly en navegador Chrome con OPFS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables de otros modelos en la informacion proporcionada. A continuacion se ofrece una comparacion estructural basica con alternativas genericas de tamano similar, marcando como no disponible cualquier dato que no conste.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Second-1.1-2B-GGUF | ~1,88 B | no disponible | Apache 2.0 | Ajedrez, ejecucion en navegador |
| Alternativas generalistas de ~2 B | ~2 B (tipico) | no disponible | variable | Proposito general |
| Motores de ajedrez clasicos (Stockfish y similares) | no aplica (no neuronal o hibrido) | no aplica | GPL u otras | Analisis de ajedrez por busqueda |

La comparacion cuantitativa de rendimiento con modelos de la misma categoria no esta disponible.

## Limitaciones y advertencias

- El modelo esta entrenado y documentado unicamente en ingles; su uso en castellano no esta respaldado por la model card.
- Es un modelo pequeno (~1,88 B), por lo que cabe esperar mayor tasa de alucinacion en analisis complejos que en modelos de mayor tamano; no se han publicado evaluaciones de robustez al respecto.
- El uso esta restringido por diseno a revision post-partida y estudio: lock.ts falla de forma cerrada durante partidas en vivo y puzzles, por lo que no debe emplearse como asistente de juego.
- No se documentan sesgos especificos, pero al ser un modelo en ingles y especializado, su comportamiento fuera del dominio del ajedrez es incierto.
- La licencia Apache 2.0 permite uso comercial, pero la model card no detalla condiciones adicionales sobre el uso responsable en contextos de juego competitivo.
- Los benchmarks reportados (testset-1.1, Reward v3) son propios del autor y no equivalen a evaluaciones estandar independientes; la rubrica usa gemini-3.8-flash como evaluador, lo que introduce dependencia de un modelo externo.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con partidas o historiales largos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/joebos/Second-1.1-2B-GGUF
- Modelo base (safetensors y LoRA): https://huggingface.co/joebos/Second-1.1-2B
- Demo estatica en Space: https://huggingface.co/spaces/joebos/second-chess-demo
- Codigo fuente y extension de Chrome: https://github.com/kleinebossie/second
- wllama (runtime WebAssembly sobre llama.cpp): https://github.com/ngxson/wllama
