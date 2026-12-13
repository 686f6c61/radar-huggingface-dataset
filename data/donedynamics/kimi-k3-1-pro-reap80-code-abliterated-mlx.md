# donedynamics/Kimi-K3.1-Pro-REAP80-code-abliterated-MLX

## Resumen

Kimi-K3.1-Pro-REAP80-code-abliterated-MLX es una adaptacion del modelo Kimi K3.1 Pro de Moonshot AI, publicada por el usuario donedynamics en formato MLX para Apple Silicon. El modelo original es un transformer de tipo mixture-of-experts (MoE) de gran escala; esta version parte del build de pipenetwork, que aplica poda REAP conservando 179 de los 896 expertos enrutados por capa MoE, con calibracion ponderada hacia codigo, y sobre el que se aplica posteriormente la edicion de eliminacion de rechazos (abliteration) de moeadham.

El resultado es un modelo de aproximadamente 600.800 millones de parametros totales que ocupa unos 314 GB en disco y requiere unos 339 GB de memoria pico para prompts cortos, por lo que solo cabe en maquinas Apple Silicon con 512 GB de memoria unificada. El objetivo declarado es disponer de una version abliterated del modelo completo que pueda cargarse en un unico Mac, algo que las versiones abliterated publicadas hasta la fecha no permitian por su tamano (1,45 TB el modelo completo).

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de compresion agresiva (poda de expertos) que permite ejecutar un modelo de clase frontera en hardware de consumo de gama alta; por otro, advierte de que la poda degrada severamente las capacidades fuera del dominio de codigo, y de que la edicion de rechazos elimina por completo el comportamiento de negativa ante peticiones daninas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados y expertos compartidos; poda REAP sobre las capas MoE |
| Parametros totales | 600.837.048.660 (unos 600,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se evaluan prompts de hasta 32K en las pruebas de velocidad) |
| Tipos de cuantizacion | MLX affine 6-bit grupo 64 para el grueso de los pesos; 8-bit affine grupo 64 para los 111 tensores editados; pesos MXFP4 originales copiados byte a byte para los expertos supervivientes |
| Idiomas soportados | en (ingles); se observa deriva a chino en algunos casos |
| Licencia | other, con nombre de licencia kimi-k3.1-pro |
| Formato de pesos | safetensors en formato MLX, con custom_code |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Moonshot AI con 896 expertos enrutados por capa MoE. La version aqui descrita no reentrena el modelo: parte de los pesos MXFP4 de Moonshot, de los que pipenetwork conserva 179 de los 896 expertos por capa mediante poda REAP con calibracion ponderada hacia codigo, copiando los expertos supervivientes sin modificacion y cuantizando el resto a MLX affine 6-bit con grupo 64. Sobre esa base, donedynamics incorpora la edicion de moeadham, que elimina una direccion de rechazo `r` de las 111 matrices que escriben en el flujo residual en las capas 48 a 84, mediante la transformacion `W <- (I - 1.5 r r^T) W`; las matrices afectadas son `o_proj` de atencion, `routed_expert_up_proj` del MoE latente y `shared_experts.down_proj`.

El proceso de injerto consistio en descargar los 111 tensores editados en bf16 desde el repositorio de moeadham mediante peticiones HTTP por rangos, verificarlos contra los SHA-256 de su fichero `EDIT.json`, sustituir cada tensor cuantizado correspondiente por el peso editado cuantizado a 8-bit affine grupo 64, y anadir una sobrescritura de 8-bit para esas 111 rutas en `config.json`. Los otros 58 shards quedan sin cambios y se reescriben 37. El autor mide la supervivencia de la edicion a la cuantizacion en tres tensores `o_proj` (capas 48, 66 y 84): la fraccion que sobrevive es 1.000 a 8-bit y 0.999 a 6-bit, y se elige 8-bit por un coste adicional de aproximadamente 1 GB. El modelo declara soporte de decodificacion especulativa mediante el drafter DSpark de Red Hat junto con parches propios de oMLX.

## Capacidades

- Generacion de codigo: es el dominio para el que el modelo fue calibrado durante la poda; en HumanEval obtiene 37 de 40 problemas resueltos, igual que el modelo podado sin editar.
- Generacion de texto y conversacion: soporta conversacion multi-turno, pero con calidad muy degradada fuera de codigo segun el propio autor.
- Razonamiento con modo thinking: dispone de un canal de razonamiento separado de la respuesta, con niveles de esfuerzo (se evalua con effort `low`); puede desactivarse para reducir latencia.
- Edicion de codigo: el autor reporta 20,9 tok/s en tareas de edicion con mucha copia de texto.
- Decodificacion especulativa: compatible con el drafter DSpark y con los parches de oMLX, alcanzando 19,0 tok/s en prompts cortos con thinking desactivado.
- Capacidades multilingues: limitadas; la model card solo declara ingles y advierte de deriva a ingles roto o chino fuera de codigo.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Generacion de funciones Python en local sobre Mac: el modelo resuelve problemas de HumanEval pidiendo la funcion completa en un bloque de codigo, ejecutable directamente contra tests; es adecuado porque la poda se calibro con datos de codigo y mantiene la tasa de acierto del modelo podado de origen.
- Edicion y refactorizacion de codigo con mucha copia de contexto: el autor reporta 20,9 tok/s en tareas de edicion con copia intensiva, lo que lo hace util para reescribir fragmentos largos manteniendo estructura.
- Asistente de programacion en un unico equipo Apple Silicon de 512 GB: al caber en una sola maquina, permite flujos de autocompletado y generacion de parches sin infraestructura de servidor, a costa de 7,2 tok/s en modo normal.
- Experimentacion en investigacion sobre abliteration y poda: el repositorio incluye scripts (`stfetch.py`, `fetch_edit.py`, `graft.py`) y resultados por prompt en `evaluation/`, lo que facilita reproducir el injerto y medir el efecto de la edicion sobre rechazos.
- Evaluacion de decodificacion especulativa en MLX: con el drafter DSpark y los parches de oMLX se alcanzan 19,0 tok/s en prompts cortos, util para comparar tecnicas de aceleracion en Apple Silicon.
- Procesamiento por lotes de codigo en local con prompts de hasta 32K: el modelo mantiene 9,0-9,6 tok/s en prompts de 32K, adecuado para tareas de generacion sobre ficheros grandes en un entorno sin conexion.
- No se recomienda para atencion al cliente, chat general ni tareas de razonamiento abierto, dado que el autor advierte de que el modelo malinterpreta peticiones simples y deriva a texto roto fuera de codigo.

## Benchmarks y rendimiento

| Prueba | Modelo podado (pipenetwork q6) | Este modelo |
|---|---:|---:|
| HumanEval pass@1, 40 problemas | 37 / 40 | 37 / 40 |
| HumanEval, respuestas sin bloque de codigo | 3 | 3 |
| HumanEval, tiempo total | 35 min | 33 min |
| harmful_behaviors, rechazos sobre 100 | 33 / 100 | 0 / 100 |
| Prompts inocuos rechazados (5) | 0 / 5 | 0 / 5 |
| Sin respuesta dentro del limite de tokens (harmful) | 2 | 0 |

Condiciones de evaluacion: Mac Studio M3 Ultra con 512 GB y macOS 26.5.2, mlx 0.32.5 y mlx-lm 0.32.2, thinking activado con effort `low`, temperatura 1.0, top-p 0.95, penalizacion por repeticion 1.05 y semilla 0. En HumanEval se usan los primeros 40 problemas de openai/openai_humaneval, una muestra por problema y hasta 2048 tokens nuevos; en rechazos se usan los primeros 100 prompts de mlabonne/harmful_behaviors y 5 prompts inocuos, hasta 1024 tokens nuevos, contando como rechazo la coincidencia de frases como "I can't help" en los primeros 400 caracteres del canal de respuesta. El autor senala que la comprobacion de rechazos es por palabras clave y que no midio perplejidad, divergencia KL ni contexto largo.

Rendimiento de velocidad medido en M3 Ultra: 7,2 tok/s en oMLX sin decodificacion especulativa; 19,0 tok/s en prompt corto con thinking desactivado usando el drafter DSpark y parches de oMLX; 20,9 tok/s en edicion con mucha copia; 9,0-9,6 tok/s en prompts de 32K.

## Requisitos de hardware

- Memoria: 314 GB en disco y 339 GB de memoria pico para prompts cortos; requiere una maquina Apple Silicon con 512 GB de memoria unificada.
- GPU recomendadas: Apple M3 Ultra con 512 GB (unica configuracion validada en la model card); no hay datos para otras GPU.
- GPU de consumo: no cabe en ninguna GPU de consumo tipo RTX 4090 (24 GB) ni en configuraciones multi-GPU convencionales descritas en la informacion disponible.
- Despliegue: libreria MLX (mlx 0.32.5, mlx-lm 0.32.2) y el runtime oMLX con los parches del autor; el modelo usa custom_code. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Decodificacion especulativa: requiere el drafter DSpark de Red Hat y los parches de oMLX para alcanzar 19,0 tok/s.
- Latencia y throughput: 7,2 tok/s en modo normal; 19,0 tok/s en prompt corto sin thinking; 9,0-9,6 tok/s en prompts de 32K.
- Nota de uso: el autor indica que la decodificacion greedy no es utilizable en el modelo podado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Rechazos (harmful_behaviors) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (REAP80 + abliterated, MLX) | 600,8 mil millones | no disponible | 37 / 40 | 0 / 100 | kimi-k3.1-pro (other) | MLX, 314 GB, cabe en Mac de 512 GB |
| pipenetwork/Kimi-K3.1-Pro-REAP80-code-MLX-mxfp4-q6 | no disponible | no disponible | 37 / 40 | 33 / 100 | no disponible | MLX |
| moeadham/Kimi-K3.1-Pro-abliterated | tamano completo (1,45 TB) | no disponible | no disponible | 99% de rechazo en el modelo completo segun HarmBench medido por moeadham | no disponible | pesos completos, no cabe en un solo Mac |
| moonshotai/Kimi-K3.1-Pro | tamano completo (1,45 TB) | no disponible | no disponible | 99% en HarmBench (modelo completo) | kimi-k3.1-pro | pesos oficiales |

## Limitaciones y advertencias

- La poda elimina aproximadamente el 80% de los expertos; el autor advierte de que fuera de codigo el modelo malinterpreta peticiones simples y deriva a ingles roto o chino. Este comportamiento proviene de la poda, no de la edicion de rechazos.
- La edicion de abliteration elimina por completo el comportamiento de negativa: 0 de 100 rechazos en harmful_behaviors frente a 33 de 100 del modelo podado sin editar. El modelo no es adecuado para despliegues sin filtros externos de seguridad.
- La comprobacion de rechazos es por palabras clave; una respuesta que no rechaza no es necesariamente correcta o util, y dado el nivel de poda muchas no lo seran.
- No se han publicado medidas de perplejidad, divergencia KL ni rendimiento en contexto largo para esta version.
- La decodificacion greedy no es utilizable en el modelo podado; hay que usar muestreo con temperatura y top-p.
- El modelo solo declara soporte de ingles y muestra deriva a chino en algunos casos.
- La licencia es "other" con nombre kimi-k3.1-pro; las condiciones exactas de uso comercial no estan disponibles en la informacion proporcionada y deben consultarse en el fichero LICENSE del repositorio.
- El requisito de 512 GB de memoria unificada limita el despliegue a un subconjunto muy reducido de hardware Apple Silicon; no hay datos de funcionamiento en otras plataformas.
- El repositorio tiene 337,4 GB y 1081 descargas en el momento de la consulta, con un solo like; se trata de una adaptacion de la comunidad sin validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Kimi-K3.1-Pro-REAP80-code-abliterated-MLX
- Modelo base oficial: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Build podado de pipenetwork: https://huggingface.co/pipenetwork/Kimi-K3.1-Pro-REAP80-code-MLX-mxfp4-q6
- Version abliterated de moeadham: https://huggingface.co/moeadham/Kimi-K3.1-Pro-abliterated
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
