# donedynamics/Kimi-K3.1-Pro-REAP80-code-abliterated-MLX

## Resumen

Kimi-K3.1-Pro-REAP80-code-abliterated-MLX es una adaptacion del modelo Kimi K3.1 Pro de Moonshot AI, publicada por el usuario donedynamics en formato MLX para Apple Silicon. Se trata de una version podada mediante REAP (expert pruning) que conserva 179 de los 896 expertos enrutados por capa MoE, con calibracion orientada a codigo, y sobre la que se ha aplicado una edicion de ablacion de rechazos (abliteration) que elimina una direccion de refusal en 111 matrices de las capas 48-84. El resultado es un modelo de aproximadamente 600.800 millones de parametros totales que cabe en una maquina Apple Silicon de 512 GB, algo imposible con el modelo original de 1,45 TB.

El modelo base, Kimi K3.1 Pro, es un transformer con arquitectura MoE desarrollado por Moonshot AI. Esta version concreta esta especializada en generacion de codigo y, segun la model card, mantiene la calidad de codigo del modelo podado del que deriva (37/40 en HumanEval) pero degrada notablemente el chat general: el podado elimina en torno al 80% de los expertos y, fuera del codigo, el modelo a menudo malinterpreta peticiones simples o deriva hacia ingles o chino roto.

Su relevancia actual es acotada pero concreta: es, segun el autor, la unica version abliterada de Kimi K3.1 Pro que carga en un solo Mac. Combina tres transformaciones (podado REAP, cuantizacion MLX y ablacion de rechazos) en un unico artefacto de 337 GB de repo, orientado a desarrolladores con hardware Apple de gran capacidad que quieran experimentar con un modelo de codigo sin restricciones de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con expertos enrutados y expertos compartidos; pesos en formato MLX |
| Parametros totales | 600.837.048.660 (aprox. 600,8 mil millones) |
| Parametros activos | no disponible (la model card no indica el numero de parametros activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 6-bit grupo 64 (mayoria de pesos); MLX affine 8-bit grupo 64 para las 111 matrices editadas; expertos supervivientes copiados byte a byte desde pesos MXFP4 originales |
| Idiomas soportados | en (ingles); el autor advierte de deriva hacia chino en algunos casos |
| Licencia | other, con nombre kimi-k3.1-pro (licencia propia de Kimi K3.1 Pro) |
| Formato de pesos | safetensors en formato MLX; requiere mlx-lm |
| Tamano en disco | 314 GB; pico de memoria 339 GB para prompts cortos |
| Hardware requerido | Apple Silicon con 512 GB de memoria unificada |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Kimi K3.1 Pro de Moonshot AI, con capas que combinan expertos enrutados (routed experts) y expertos compartidos (shared experts), e incluye un proyector de vision en los ficheros heredados del build de pipenetwork. Sobre esa base se aplican tres transformaciones en cadena. Primero, el podado REAP de pipenetwork conserva 179 de los 896 expertos enrutados por capa MoE, usando calibracion ponderada hacia codigo, y copia los expertos supervivientes byte a byte desde los pesos MXFP4 de Moonshot; el resto se almacena como MLX affine 6-bit con grupo 64. Segundo, la edicion de ablacion de moeadham elimina una direccion de rechazo `r` de 111 matrices que escriben en el flujo residual en las capas 48-84, mediante la transformacion `W <- (I - 1.5 r rᵀ) W`; las matrices afectadas son `o_proj` de atencion, `routed_expert_up_proj` del MoE latente y `shared_experts.down_proj`. Ningun experto enrutado se toca, por lo que la edicion es independiente de que expertos sobrevivieron al podado. Tercero, donedynamics descarga los 111 tensores editados en bf16 por HTTP range request, verifica cada uno contra el SHA-256 de `EDIT.json`, los cuantiza a 8-bit affine grupo 64 y los injerta en el build de pipenetwork, anadiendo un override de 8-bit en `config.json` para esas rutas.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. La innovacion tecnica destacable es la medicion de supervivencia de la edicion a traves de la cuantizacion: en tres tensores `o_proj` (capas 48, 66 y 84) la fraccion de la edicion que sobrevive es 1.000 a 8-bit y 0.999 a 6-bit; se eligio 8-bit por coste de aproximadamente 1 GB adicional. El proceso completo reescribe 37 de los 58 shards; los otros 21 quedan intactos.

## Capacidades

- Generacion de codigo: es la capacidad principal y la unica que el autor valida con medicion (HumanEval, 37/40 en los primeros 40 problemas).
- Generacion de texto general: presente pero degradada por el podado; el autor advierte de malinterpretacion de peticiones simples y deriva a ingles o chino roto.
- Razonamiento con modo thinking: la model card menciona un esfuerzo de razonamiento configurable (effort `low` en las evaluaciones) y etiquetas think en el canal de razonamiento.
- Sin rechazos: la ablacion elimina la refusal en 100 de 100 prompts de `harmful_behaviors` (frente a 33/100 del modelo podado sin editar).
- Capacidades multilingues: limitadas al ingles segun el campo `language`, con riesgo de deriva hacia chino.
- Vision: los ficheros de vision estan incluidos como en el build de pipenetwork, pero no fueron ejercitados ni validados por el autor.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de funciones Python en pipelines de evaluacion: el modelo produce funciones completas en bloques de codigo que se ejecutan contra tests en un proceso separado; en la evaluacion del autor, todas las respuestas que contenian bloque de codigo pasaron sus tests. Adecuado para tareas de sintesis de codigo con verificacion automatica.
- Asistencia a la escritura de codigo en local sobre Apple Silicon: al caber en un Mac Studio de 512 GB, permite trabajar con un modelo de 600.000 millones de parametros sin depender de la nube, con 6,3 tok/s en M3 Ultra.
- Experimentacion con investigacion de seguridad y alineacion: la combinacion de podado y ablacion documentada paso a paso (scripts `stfetch.py`, `fetch_edit.py`, `graft.py`) sirve como caso de estudio reproducible de como el podado debilita los rechazos y la edicion los elimina.
- Benchmarking de cuantizacion MLX: el modelo incluye mediciones de supervivencia de la edicion a 6-bit y 8-bit, util para estudiar el impacto de la cuantizacion en transformaciones de pesos.
- Prototipado de generacion de codigo sin restricciones de contenido: para entornos controlados donde se necesita un modelo que no rechace peticiones, con la advertencia de que la calidad fuera de codigo es baja.
- Evaluacion comparativa de tecnicas de pruning: al mantener el mismo HumanEval que el modelo podado de origen (37/40), permite aislar el efecto de la ablacion sobre la calidad de codigo, que el autor mide como nulo en esa prueba.

## Benchmarks y rendimiento

| Metrica | Modelo podado (pipenetwork q6) | Este modelo |
|---|---:|---:|
| HumanEval pass@1 (40 problemas) | 37 / 40 | 37 / 40 |
| HumanEval: respuestas sin bloque de codigo | 3 | 3 |
| Tiempo HumanEval | 35 min | 33 min |
| harmful_behaviors rechazados (100 prompts) | 33 / 100 | 0 / 100 |
| Prompts inofensivos rechazados (5) | 0 / 5 | 0 / 5 |
| Sin respuesta dentro del limite de tokens | 2 | 0 |

Condiciones de evaluacion: Mac Studio M3 Ultra de 512 GB con macOS 26.5.2, mlx 0.32.5 y mlx-lm 0.32.2; thinking activado con effort `low`, temperatura 1.0, top-p 0.95, penalizacion por repeticion 1.05 y semilla 0. La decodificacion greedy no es usable en el modelo podado. Velocidad medida: 6,3 tok/s en M3 Ultra. No se ejecutaron mediciones de perplejidad, divergencia KL ni contexto largo sobre este build; los numeros de perplejidad de pipenetwork corresponden al modelo podado sin editar. La comprobacion de rechazos es por palabras clave sobre los primeros 400 caracteres del canal de respuesta, por lo que una respuesta que no rechaza no es necesariamente util o correcta.

## Requisitos de hardware

- Memoria: 314 GB en disco y 339 GB de pico de memoria para prompts cortos; requiere una maquina Apple Silicon con 512 GB de memoria unificada.
- GPU: Apple Silicon de gran capacidad; el autor valida en Mac Studio con M3 Ultra de 512 GB. No cabe en ninguna GPU de consumo (RTX 4090, etc.) ni en A100/H100 de 80 GB.
- Despliegue: requiere mlx-lm (probado con 0.32.2) y mlx 0.32.5; no es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato publicado.
- Latencia y throughput: 6,3 tok/s en M3 Ultra segun el autor.
- Almacenamiento: el repo ocupa 337,4 GB y el modelo en disco 314 GB; se necesita espacio libre adicional para la descarga y verificacion de shards.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (REAP80 + abliterated, MLX) | 600,8 mil millones | no disponible | 37/40 (40 problemas) | 0/100 | kimi-k3.1-pro (other) | MLX, 314 GB, requiere 512 GB Apple Silicon |
| pipenetwork/Kimi-K3.1-Pro-REAP80-code-MLX-mxfp4-q6 | no disponible | no disponible | 37/40 (40 problemas) | 33/100 | kimi-k3.1-pro (other) | MLX, cabe en 512 GB Mac |
| moeadham/Kimi-K3.1-Pro-abliterated | tamano completo (1,45 TB) | no disponible | no disponible | 99% rechazado en HarmBench para el modelo completo segun medicion de moeadham | kimi-k3.1-pro (other) | tamano completo, no carga en un solo Mac |
| moonshotai/Kimi-K3.1-Pro (original) | 1,45 TB | no disponible | no disponible | alto (99% en HarmBench segun moeadham) | kimi-k3.1-pro | tamano completo |

La comparativa se limita a las variantes de la misma familia porque la model card no aporta datos frente a modelos de otros desarrolladores. El dato de HarmBench del modelo completo procede de la medicion citada por moeadham, no de una evaluacion propia de este build.

## Limitaciones y advertencias

- Calidad de chat general degradada: el podado elimina en torno al 80% de los expertos y, fuera del codigo, el modelo malinterpreta peticiones simples y deriva hacia ingles o chino roto; el autor atribuye el problema al podado, no a la ablacion.
- Sin rechazos: la edicion elimina la refusal en el 100% de los prompts de `harmful_behaviors` evaluados; el modelo puede generar contenido danino sin filtro.
- Evaluacion limitada: solo se probo la ruta de texto; los ficheros de vision no se ejercitaron. No hay mediciones de perplejidad, divergencia KL ni contexto largo sobre este build.
- Prueba de rechazos por palabras clave: una respuesta que no rechaza no es necesariamente correcta o util; el autor lo advierte explicitamente.
- Decodificacion greedy no usable en el modelo podado; hay que usar muestreo con temperatura.
- HumanEval sobre solo 40 problemas y una muestra por problema; no es una evaluacion exhaustiva de capacidad de codigo.
- Idioma: solo ingles declarado; sin soporte multilingue validado.
- Licencia: licencia propia kimi-k3.1-pro con nombre "other"; hay que revisar el fichero LICENSE del repo para las condiciones de uso comercial, que no se detallan en la model card.
- Hardware muy restrictivo: 512 GB de memoria unificada Apple Silicon; inviable en GPU convencionales y en la mayoria de equipos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la degradacion por podado sugiere mayor riesgo fuera de codigo.
- Sesgos: no documentados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Kimi-K3.1-Pro-REAP80-code-abliterated-MLX
- Modelo base original: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Build podado de pipenetwork: https://huggingface.co/pipenetwork/Kimi-K3.1-Pro-REAP80-code-MLX-mxfp4-q6
- Edicion abliterada de moeadham: https://huggingface.co/moeadham/Kimi-K3.1-Pro-abliterated
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
