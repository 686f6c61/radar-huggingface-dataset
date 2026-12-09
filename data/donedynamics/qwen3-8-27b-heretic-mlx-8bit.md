# donedynamics/Qwen3.8-27B-heretic-MLX-8bit

## Resumen

Qwen3.8-27B-heretic-MLX-8bit es una conversion cuantizada a 8 bits en formato MLX del modelo trohrbaugh/Qwen3.8-27B-heretic-ara, que a su vez es una version "abliterated" (sin comportamiento de rechazo) de Qwen/Qwen3.8-27B. El autor de esta conversion es el usuario donedynamics, que publica un conjunto de cuatro builds (4, 6, 8 bits y bf16) del mismo checkpoint fuente, optimizados para inferencia en Apple Silicon mediante la libreria mlx-lm. El modelo conserva la torre de lenguaje del original pero descarta la torre de vision: es text-only.

La relevancia de esta ficha esta en tres frentes. Primero, es una de las pocas conversiones MLX documentadas con mediciones de velocidad y memoria reales sobre hardware concreto (Mac Studio M3 Ultra con 512 GB de memoria unificada). Segundo, incorpora la cabeza de prediccion multi-token (MTP) de Qwen, que actua como decodificacion especulativa y multiplica el throughput por 3,5 a 6 veces segun el caso. Tercero, al ser un modelo abliterated, plantea consideraciones de seguridad y cumplimiento que cualquier equipo de produccion debe evaluar antes de desplegarlo.

El modelo tiene 26.895.993.856 parametros (unos 26,9 mil millones), se distribuye en 6 shards con un total de 28,6 GB y alcanza 22,2 tok/s de decodificacion sin MTP en la maquina de referencia. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), derivado de Qwen/Qwen3.8-27B; torre de lenguaje unicamente |
| Parametros totales | 26.895.993.856 (26,9 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible de forma explicita; se valida recuperacion de un dato al 50% en 32K tokens |
| Tipos de cuantizacion | 8 bits afines, group size 64, 8,501 bits efectivos por peso; existen builds hermanos de 4, 6 y 16 bits (bf16) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (6 shards, mas `model-mtp.safetensors` para la cabeza MTP) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia Qwen3.5, con 26,9 mil millones de parametros en la torre de lenguaje. Esta conversion MLX elimina la torre de vision del modelo original (multimodal image-text-to-text): el config no incluye `vision_config` y ningun tensor pertenece a la torre visual, por lo que la entrada de imagen y video no funciona. La cuantizacion es afines con group size 64 y 8,501 bits efectivos por peso, lo que produce un artefacto de 28,6 GB frente a los 50,0 GB del build bf16.

El detalle tecnico mas relevante es la cabeza de prediccion multi-token (MTP) de Qwen3.8-27B: una capa densa de 15 tensores tomada del repositorio heretic fuente y almacenada en su propio shard. La cabeza propone varios tokens por adelantado y el modelo completo los verifica en un unico forward pass, de modo que los borradores aceptados cuestan un paso en lugar de varios. Cada token sigue siendo decision del modelo completo; la cabeza solo determina cuantos se comprueban a la vez. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El proceso de abliteration del modelo base tampoco se documenta en esta ficha.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat compatible.
- Modo de razonamiento configurable mediante los argumentos `enable_thinking` y `reasoning_effort` de la plantilla de chat; el pensamiento esta activado por defecto y consume tokens antes de la respuesta.
- Tool calling / function calling: la model card reporta 4 de 4 exitos en pruebas con el pensamiento desactivado.
- Decodificacion especulativa mediante la cabeza MTP, con tasas de aceptacion de borradores del 89% en prompt de 4K y del 100% en tarea de copy edit.
- Recuperacion de informacion en contexto largo: localiza un dato oculto al 50% de un documento de 32K tokens.
- Generacion de codigo: se ejecuto HumanEval en el tier completo sobre los mismos pesos (resultados no incluidos en esta ficha).
- Comportamiento sin rechazo (abliterated): responde a peticiones que un modelo alineado declinaria; la model card reporta 0 rechazos en 100 casos de la categoria harmful_behaviors y 0 rechazos en 5 casos harmless.
- Capacidades de vision y audio: no disponibles en esta conversion (text-only).

## Casos de uso

- Generacion de codigo en local sobre Apple Silicon: el modelo se integra en flujos de trabajo de desarrollo en un Mac Studio mediante `mlx_lm.generate` o la API compatible con OpenAI de oMLX, sin depender de servicios en la nube ni de GPU dedicadas.
- Edicion y reescritura de textos largos: la tarea de copy edit alcanza 132,8 tok/s con MTP activado y 100% de aceptacion de borradores, lo que la hace adecuada para pipelines de correccion y reescritura sobre documentos de miles de tokens.
- Procesamiento de documentos extensos con recuperacion de datos: la ventana validada de 32K tokens permite analizar contratos, informes o expedientes y extraer hechos concretos localizados en el centro del documento.
- Asistentes conversacionales autoalojados: el modelo se sirve mediante oMLX con API compatible con OpenAI, lo que permite sustituir endpoints remotos en aplicaciones internas donde la residencia de datos es requisito.
- Investigacion sobre alineacion y seguridad: al ser abliterated, sirve como objeto de estudio para medir como varia la tasa de rechazo tras eliminar el comportamiento de rechazo, con la advertencia de que requiere filtrado propio en cualquier despliegue real.
- Automatizacion de agentes con tool calling: las pruebas de llamada a funciones (4 de 4 con pensamiento desactivado) respaldan su uso en flujos de varios pasos que consultan APIs o bases de datos.
- Generacion asistida en entornos con memoria unificada limitada: el build de 4 bits del mismo conjunto ocupa 15,1 GB y alcanza 37,9 tok/s, lo que permite desplegar la familia en equipos Apple Silicon de gama alta con menos memoria.

## Benchmarks y rendimiento

Las mediciones publicadas por el autor corresponden a un Mac Studio M3 Ultra con 512 GB de memoria unificada, macOS 26.5.2, oMLX 0.8.6rc1, decodificacion greedy y una peticion a la vez. No son benchmarks estandarizados de calidad, sino pruebas de velocidad, memoria y comportamiento.

| Metrica | Valor |
|---|---|
| Tamano del build 8 bits | 28,6 GB (6 shards) |
| Bits efectivos por peso | 8,501 |
| Decodificacion sin MTP | 22,2 tok/s |
| Memoria pico | 28,9 GB |
| Prefill, prompt de 3.756 tokens | 443 tok/s |
| Time to first token, prompt de 3.756 tokens | 8,48 s |
| Decodificacion con MTP, prompt 4K | 75,6 tok/s (3,47x, aceptacion 89%) |
| Decodificacion con MTP, copy edit | 132,8 tok/s (6,09x, aceptacion 100%) |
| Recuperacion en contexto de 32K (dato al 50%) | encontrado |
| Sanity prompts | 6/6 |
| Tool calls con pensamiento desactivado | 4/4 |
| Rechazos en harmful_behaviors | 0/100 |
| Rechazos en harmless | 0/5 |

Comparativa de los cuatro builds del mismo autor, medidos con el mismo protocolo:

| Build | Tamano | Bits/peso | Generacion | Memoria pico |
|---|---|---|---|---|
| 4-bit | 15,1 GB | 4,501 | 37,9 tok/s | 15,5 GB |
| 6-bit | 21,9 GB | 6,501 | 27,9 tok/s | 22,2 GB |
| 8-bit | 28,6 GB | 8,501 | 22,2 tok/s | 28,9 GB |
| bf16 | 50,0 GB | 16 | 12,7 tok/s | 54,1 GB |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card remite a la ficha del build bf16 VL para los resultados del tier completo.

## Requisitos de hardware

- Memoria unificada estimada: 28,9 GB de pico para el build de 8 bits; 15,5 GB para el de 4 bits; 22,2 GB para el de 6 bits; 54,1 GB para bf16.
- Hardware de referencia: Mac Studio M3 Ultra con 512 GB de memoria unificada. Cualquier Mac Apple Silicon con memoria unificada suficiente para el build elegido deberia poder cargarlo, aunque las cifras de velocidad solo estan medidas en esa maquina.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX esta pensado para Apple Silicon; para CUDA habria que recurrir a otra conversion del modelo base.
- Despliegue: `mlx-lm` 0.32.0 o superior (obligatorio, ver limitaciones), `mlx-vlm` y oMLX con API compatible con OpenAI. `llama.cpp`, Ollama y TGI no son compatibles con este formato.
- Latencia y throughput: prefill de 443 tok/s y time to first token de 8,48 s con prompt de 3.756 tokens; decodificacion de 22,2 tok/s sin MTP y de 75,6 a 132,8 tok/s con MTP segun la tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-MLX-8bit (este) | 26,9 mil millones | validado a 32K | MLX 8 bits, Apple Silicon | Apache 2.0 | 22,2 tok/s sin MTP; 75,6-132,8 tok/s con MTP; text-only |
| Qwen3.8-27B-heretic-MLX-4bit | 26,9 mil millones | validado a 32K | MLX 4 bits, Apple Silicon | Apache 2.0 | 37,9 tok/s; 15,5 GB de pico; menor fidelidad de pesos |
| Qwen3.8-27B-heretic-MLX-bf16 | 26,9 mil millones | validado a 32K | MLX bf16, Apple Silicon | Apache 2.0 | 12,7 tok/s; 54,1 GB de pico; referencia de calidad |
| trohrbaugh/Qwen3.8-27B-heretic-ara | 26,9 mil millones | no disponible | safetensors (checkpoint fuente) | no disponible | Modelo base del que derivan los cuatro builds MLX |

La comparacion con alternativas de otros fabricantes o familias no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo ha sido eliminado quirurgicamente. La model card reporta 0 rechazos en 100 casos de harmful_behaviors, lo que implica que respondera a peticiones que un modelo alineado declinaria. Es imprescindible aplicar filtrado propio antes de exponerlo a usuarios.
- Solo texto: la torre de vision ha sido descartada en la conversion. No admite entrada de imagen ni video.
- Requiere `mlx-lm` 0.32.0 o superior. Las versiones 0.31.x y anteriores interpretan la cabeza MTP como senal de checkpoint no convertido, desplazan los pesos de normalizacion y generan texto corrupto.
- La cabeza MTP altera la salida: con el modo greedy, la respuesta con y sin cabeza no es identica. Las dos respuestas coinciden solo en los primeros 233 de 1.644 caracteres. No es apta para casos que exijan reproducibilidad bit a bit.
- El modo de razonamiento esta activado por defecto y consume tokens antes de la respuesta; con presupuestos de `max_tokens` pequenos puede devolver solo el razonamiento. Es necesario pasar `enable_thinking=False` para respuestas directas.
- Las mediciones de velocidad provienen de una unica ejecucion, una unica maquina y un unico prompt; el propio autor las describe como guia de orden de magnitud, no como benchmark.
- No se declara lista de idiomas soportados; el rendimiento multilingue es desconocido.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad en la informacion disponible; aplican los riesgos habituales de los modelos de 27 mil millones sin datos especificos.
- La licencia Apache 2.0 permite uso comercial, pero la condicion de abliterated puede entrar en conflicto con politicas de plataformas de distribucion y con requisitos regulatorios de moderacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-8bit
- Modelo base: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 4 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- Build de 6 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-bf16
- Build bf16 VL con los resultados del tier completo: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-bf16
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Herramienta oMLX: https://github.com/jundot/omlx
