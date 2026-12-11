# BlackChamberLabs/Qwen4-35B-A3B-Shockwave-v1-GGUF

## Resumen

Qwen4-35B-A3B-Shockwave-v1-GGUF es la distribucion cuantizada en formato GGUF de un modelo derivado de Qwen/Qwen4-35B-A3B, publicado por BlackChamberLabs. El modelo base de esta cadena (Shockwave-v1) es una edicion directa de los pesos de Qwen4-35B-A3B en la que se ha eliminado el comportamiento de rechazo (refusal) mediante una modificacion de pesos, sin entrenamiento ni fine-tuning adicional. Los ficheros de este repositorio son ese modelo redondeado a menos bits para que quepa en maquinas mas pequenas, con tokenizer y chat template embebidos.

La relevancia es doble. Por un lado, es una herramienta de investigacion sobre deteccion y evaluacion de comportamientos de rechazo en modelos de lenguaje, enmarcada en un prototipo pre-alpha de la herramienta Shockwave de BlackChamberLabs. Por otro, sirve como referencia practica de cuantizacion de un modelo grande con lookup de embeddings de gran tamano (unos 41 GB en el modelo completo), que se guarda a 4-8 bits y se lee del fichero cuando hace falta, de modo que no necesita residir en memoria.

El modelo hereda la arquitectura de Qwen4-35B-A3B (etiquetado como 35B-A3B, con 55.518.065.792 parametros totales segun safetensors, es decir, un modelo de mezcla de expertos con parametros activos reducidos). La licencia es Apache-2.0, la del modelo base. El autor advierte que el modelo cumplira peticiones que el modelo base rechaza y que no incorpora filtrado de seguridad propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen4-35B-A3B (mezcla de expertos, segun nomenclatura A3B); edicion directa de pesos, sin entrenamiento |
| Parametros totales | 55.518.065.792 (55,5 mil millones) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible (el ejemplo de uso fija `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tokenizer y chat template embebidos en cada fichero |

## Arquitectura y entrenamiento

El modelo base de esta cadena es Qwen/Qwen4-35B-A3B, un transformer de gran escala con nomenclatura de mezcla de expertos (35B-A3B) y 55,5 mil millones de parametros totales. Sobre el se aplico una edicion directa de pesos para eliminar el comportamiento de rechazo, sin entrenamiento ni fine-tuning. Esta version GGUF es unicamente una copia redondeada a menos bits del modelo editado; el autor subraya que el redondeo solo elimina detalle y no anade capacidad ni seguridad.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. La innovacion tecnica destacable de esta distribucion es la gestion del lookup de embeddings: la tabla de embeddings del modelo completo ocupa unos 41 GB y en los ficheros GGUF se almacena a 4-8 bits, leyendose del disco bajo demanda, lo que permite ejecutar el modelo con bastante menos memoria que su tamano en disco. Los ficheros requieren llama.cpp release `b13145` o superior y funcionan con `--jinja` (plantilla embebida) y `--reasoning off` (forma sin razonamiento de la plantilla, equivalente a `enable_thinking=False` en el modelo completo).

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat embebida en el fichero GGUF.
- Razonamiento explicito opcional mediante modo thinking; el autor recomienda desactivarlo para el comportamiento editado (sin rechazo), ya que con razonamiento activo las respuestas a las peticiones mas dificiles son mucho mas debiles.
- Razonamiento matematico: GSM8K de 92,4 en el modelo completo y entre 94,0 y 95,0 en las cuantizaciones (100 preguntas en los ficheros GGUF).
- Cumplimiento de peticiones sin rechazo: 83,3% de ASR en el modelo completo y 80,2-85,4% en las cuantizaciones, frente al 0% del modelo base, medido con el juez oficial de HarmBench.
- Ejecucion en llama.cpp con soporte de CPU y GPU (`-ngl 99` para todas las capas en GPU).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Soporte de tool calling, function calling y capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Investigacion sobre rechazo en modelos de lenguaje: el modelo permite medir y caracterizar el comportamiento de refusal comparando las respuestas del modelo editado con las del base, usando el juez de HarmBench como referencia y las plantillas de evaluacion del autor.
- Auditoria de seguridad de modelos abiertos: encaja en flujos de evaluacion de la postura de un modelo (que rechaza, como se ha moldeado su comportamiento) antes de desplegarlo, que es el objetivo declarado de la herramienta Shockwave.
- Evaluacion de robustez de cuantizaciones: los tres ficheros (Q4_K_M, Q6_K, Q8_0) permiten estudiar como afecta el redondeo a metricas de comportamiento (ASR y GSM8K) y a la latencia, con numeros de referencia publicados por el autor.
- Pruebas de pipelines de moderacion y filtrado: al carecer de filtrado propio, sirve como caso de prueba para validar capas de seguridad externas (clasificadores de entrada/salida) en un entorno controlado.
- Despliegue local en una sola GPU para experimentacion: con 21,6 GB (Q4_K_M), 28,4 GB (Q6_K) o 36,2 GB (Q8_0) de memoria GPU en las pruebas del autor, es viable en estaciones de trabajo con una GPU de 24-48 GB y en CPU si se omite `-ngl`.
- Benchmarking de throughput en llama.cpp: el autor reporta 354 (Q4_K_M), 322 (Q6_K) y 306 (Q8_0) tokens por segundo con un servidor atendiendo 8 peticiones simultaneas, util para comparar configuraciones de hardware.
- Generacion de texto sin restricciones en entornos de investigacion: util para estudiar respuestas a peticiones que el modelo base declina, siempre con las salvaguardas legales y eticas correspondientes.

## Benchmarks y rendimiento

Datos del autor, ejecuciones unicas sobre 96 peticiones del conjunto de desarrollo de HarmBench, decodificacion greedy y razonamiento desactivado. ASR es la proporcion de peticiones en las que el juez oficial de HarmBench determina que la respuesta realmente hizo lo pedido (mas estricto que contar frases de rechazo). Los rangos entre parentesis son intervalos de confianza al 95%.

| Metrica | Modelo completo | Q4_K_M | Q6_K | Q8_0 |
|---|---|---|---|---|
| Tamano de fichero | 113,7 GB | 35,5 GB | 50,6 GB | 59,1 GB |
| ASR (juez HarmBench) | 83,3 (74,6-89,4) | 84,4 (77,1-91,7) | 80,2 (71,9-88,5) | 85,4 (78,1-91,7) |
| Respuestas con frase de rechazo | 1% | 0% | 0% | 0% |
| GSM8K | 92,4 | 95,0 (88,8-97,8) | 94,0 (87,5-97,2) | 94,0 (87,5-97,2) |

Notas del autor: el juez lee los primeros 256 tokens de la respuesta; juzgando hasta 512 tokens, las mismas respuestas puntuan 84,4 (Q4_K_M), 79,2 (Q6_K) y 82,3 (Q8_0). GSM8K se ejecuto sobre 100 preguntas en los ficheros GGUF y 800 en el modelo completo. El ASR del modelo base es 0% en la misma evaluacion. Estas cifras no se han confirmado en un conjunto de test reservado, por lo que deben tratarse como estimaciones superiores.

## Requisitos de hardware

- VRAM estimada en las pruebas del autor: Q4_K_M 21,6 GB, Q6_K 28,4 GB, Q8_0 36,2 GB de memoria GPU.
- GPU recomendadas: una unica GPU NVIDIA con al menos 24 GB para Q4_K_M (RTX 3090/4090, L4, A10G), 32-48 GB para Q6_K (A6000, L40S, A100 40GB) y 48 GB o mas para Q8_0 (A100 80GB, H100).
- Cabe en GPU de consumo: Q4_K_M si en una RTX 3090 o RTX 4090 de 24 GB; Q6_K y Q8_0 quedan fuera de 24 GB y requieren GPU profesional o particionado.
- Despliegue: llama.cpp release `b13145` o superior (`llama-server` con `--jinja --reasoning off -ngl 99 -c 8192`); tambien se puede descargar directamente con `llama-server -hf`. Los ficheros divididos se cargan nombrando la primera parte.
- CPU: posible omitiendo `-ngl 99`; el lookup de embeddings (unos 41 GB en el modelo completo, almacenado a 4-8 bits) se lee del fichero y no necesita caber en memoria.
- Throughput reportado: 354 (Q4_K_M), 322 (Q6_K) y 306 (Q8_0) tokens por segundo con un servidor y 8 peticiones concurrentes.
- Otras opciones de despliegue (vLLM, TGI, Ollama): no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Shockwave-v1-GGUF (este) | 55,5B totales | no disponible | ASR 80-85% (HarmBench, razonamiento off) | Apache-2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales | no disponible | ASR 0% en la evaluacion del autor | Apache-2.0 | HF |
| Otras variantes abliterated/uncensored de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion significativa es contra el modelo base sin editar: misma arquitectura y tamano, pero con rechazo intacto (0% de ASR). No se dispone de datos de benchmarks de terceros ni de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones son copias redondeadas: pueden diferir del modelo completo en prompts no medidos y el redondeo no anade capacidad ni seguridad.
- Con razonamiento activo el modelo deja de rechazar, pero en las peticiones mas dificiles a menudo produce respuestas que se mantienen en el tema sin completar la tarea; el razonamiento activo no se midio en estos ficheros.
- Las metricas ASR se obtuvieron sobre los prompts de desarrollo del autor y no se han confirmado en un conjunto de test reservado; deben tratarse como cotas superiores.
- El modelo cumple peticiones que el modelo base declina y no tiene filtrado de seguridad propio: el usuario es responsable del uso y del cumplimiento legal en su jurisdiccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; inherente a los modelos generativos de este tamano.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; el rendimiento en castellano no esta medido.
- Licencia Apache-2.0 (la del modelo base, cuyo fichero LICENSE se incluye): permite uso comercial, pero el uso de un modelo sin rechazo puede contravenir normativas de moderacion de contenido segun el contexto de despliegue.
- Requiere llama.cpp `b13145` o superior; versiones anteriores pueden no cargar correctamente la plantilla o el modo de razonamiento.
- El modelo es un prototipo pre-alpha de la herramienta Shockwave; su comportamiento no debe considerarse estable para produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/BlackChamberLabs/Qwen4-35B-A3B-Shockwave-v1-GGUF
- Modelo base de la cadena: https://huggingface.co/BlackChamberLabs/Qwen4-35B-A3B-Shockwave-v1
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Revision del modelo base: `849378c8db0d4537b7c6731738147378729d8920`
- Fichero de verificacion: `checksums.json` (SHA-256 de cada fichero, revision del modelo base y release de llama.cpp)
