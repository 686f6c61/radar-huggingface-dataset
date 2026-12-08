# Myric/MiniCPM5-15B-A2.5B-APEX-GGUF

## Resumen

MiniCPM5-15B-A2.5B-APEX-GGUF es una coleccion de cuantizaciones GGUF de alta calidad del modelo openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario Myric. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 15.002.556.640 parametros totales y 2.500 millones de parametros activos por token, desarrollado por OpenBMB. Esta publicacion no contiene pesos nuevos: redistribuye tres niveles de cuantizacion APEX (5.5, 4.5 y 3.5 bits por peso) construidos a partir de los pesos BF16 originales, junto con la matriz de importancia (imatrix) usada para generarlos y el drafter DSpark para decodificacion especulativa.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 15B con contexto de 524.288 tokens en hardware de consumo, reduciendo el peso en disco de 15,97 GB (Q8_0 oficial) a 10,13 GB (APEX 5.5) o 6,60 GB (APEX 3.5). El autor aporta ademas un benchmark agentico de 42 tareas sobre llama.cpp que documenta el impacto real de cada nivel de cuantizacion en tareas de codigo con tool calling.

El modelo base esta orientado a conversacion, tool calling nativo y generacion de codigo, con soporte declarado de ingles y chino. La licencia Apache-2.0 se hereda del modelo original y permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.500 millones (2.5B) por token |
| Longitud de contexto | 524.288 tokens (262.144 configurados en el benchmark) |
| Tipos de cuantizacion | APEX 5.5 bpw, APEX 4.5 bpw, APEX 3.5 bpw (mas Q8_0 oficial externo) |
| Idiomas soportados | Ingles y chino (segun model card del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con drafter DSpark GGUF separado e imatrix BF16) |

Datos arquitectonicos adicionales del modelo base: 28 capas, dimension oculta de 2048, 160 expertos enrutados con top-16 mas un experto compartido.

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 28 capas y un total de 160 expertos enrutados, de los cuales se activan los 16 mejores por token mas un experto compartido. Esta configuracion produce una relacion de activacion de aproximadamente 1:6 (2.5B activos sobre 15B totales), lo que reduce el coste computacional por token a costa de un mayor uso de memoria. La dimension oculta es de 2048 y el contexto nativo alcanza los 524.288 tokens.

Esta publicacion concreta no entrena el modelo: solo lo cuantiza. El autor detalla el proceso de asignacion de tipos de cuantizacion mediante un script `dynamic_apex.py` con 307 entradas, partiendo de los pesos BF16 originales (no del Q8_0 oficial). Se preservan 111 de 111 tensores en F32 en cada nivel, incluyendo 27 routers `ffn_gate_inp`, 27 sesgos `exp_probs_b.bias` y 57 capas de normalizacion. La imatrix empleada es BF16, con 271 fragmentos de 512 tokens y ponderacion hacia codigo. El autor declara cero discrepancias entre la receta y los tensores efectivamente empaquetados en los tres niveles.

La innovacion practica mas destacable es la inclusion del drafter DSpark (862 MB, modelo separado) para decodificacion especulativa, que no se fusiona en los archivos de cuantizacion sino que se sirve en paralelo con llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 524.288 tokens.
- Tool calling nativo (function calling) con soporte del bucle de herramientas en llama.cpp mediante `--jinja`.
- Razonamiento agentico multi-paso, validado en el benchmark del autor con un bucle real de OpenCode sobre 42 tareas.
- Generacion de codigo y resolucion de tareas de ingenieria de software con verificacion mediante `pytest`.
- Modo de razonamiento configurable (el benchmark usa `reasoning high`).
- Capacidades multilingues limitadas a ingles y chino segun la model card del modelo base.
- Decodificacion especulativa opcional mediante el drafter DSpark incluido.
- No se declaran capacidades de vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Agentes de codificacion autonomos: el modelo puede operar en bucles de tool calling sobre repositorios reales, como demuestra el benchmark de 42 tareas con OpenCode, ejecutando ediciones y verificando con `pytest`. El nivel APEX 5.5 completo 42/42 tareas con 253 pruebas superadas.
- Asistencia en IDE y autocompletado contextual: con 524.288 tokens de contexto puede cargar archivos completos o varios modulos de un proyecto y mantener coherencia entre ellos, algo inviable en modelos con ventanas de 8K-32K.
- Atencion al cliente automatizada multi-turno: la ventana de contexto larga permite conservar historiales extensos y documentacion de producto en la misma sesion, con tool calling para consultar sistemas internos.
- Procesamiento de documentos largos en ingles o chino: resumen, extraccion y pregunta-respuesta sobre contratos, informes o bases de codigo de cientos de miles de tokens en una sola pasada.
- Despliegue en estaciones de trabajo con GPU de consumo: el nivel APEX 3.5 (6,60 GB) o 4.5 (8,34 GB) permite servir el modelo en GPUs de 12-16 GB de VRAM, con la advertencia de perdida de calidad del nivel 3.5.
- Pipelines de CI/CD con verificacion automatica: integrado via llama.cpp con `--jinja`, el modelo puede generar parches y ejecutar pruebas en un runner, usando el nivel APEX 5.5 como compromiso calidad/tamano.
- Evaluacion comparativa de cuantizaciones: los archivos `.recipe` y la imatrix publicados permiten reproducir o auditar la asignacion de tipos por tensor, util para equipos que investigan tecnicas de cuantizacion.

## Benchmarks y rendimiento

El autor publica un unico benchmark: una suite agentica de 42 tareas de codificacion ejecutada sobre un GB10 (119 GB de memoria unificada), un solo slot, llama.cpp `74e7f4465` con backend `minicpm5_moe`, contexto de 262.144, KV en f16, `-b/-ub 1024`, temperatura 1.0, top_p 0.95, limite de salida de 32.768 tokens y razonamiento alto. Cada tarea se califica con una ejecucion fresca de `pytest` con credito parcial.

| Nivel | Tamano | Tareas completadas | Pruebas recogidas | Tokens de salida | Tiempo de tarea | Vacios |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (oficial) | 15,97 GB | 41/42* | 239 | 310.809 | 7.064 s | 0 |
| APEX 5.5 | 10,13 GB | 42/42 | 253/253 | 294.228 | 4.752 s | 0 |
| APEX 4.5 | 8,34 GB | 41/42* | 239 | 353.530 | 7.441 s | 0 |
| APEX 3.5 | 6,60 GB | 39/42† | 169 | 427.116 | 6.385 s | 3 |

\* Q8_0 y APEX 4.5 alcanzaron el limite de 3.600 s en `btree_insert_delete` sin recoger pruebas; APEX 5.5 supero esa tarea con 14/14 pruebas en 1.386 s. Deben contarse como 41/42 completadas, no como aprobado en esa tarea.

† APEX 3.5 agoto el limite de 32.768 tokens de salida en `buddy_allocator`, `backtracking_regex` y `btree_insert_delete`; supero 169/169 pruebas en las 39 tareas calificables.

Desglose de APEX 5.5 por subconjunto: general 25/25, hard 59/59, frontier 142/142, tier4a 27/27, con pico de contexto de 113.517 de 262.144 tokens y cero liberaciones de slot truncadas. El autor senala que APEX 4.5 es mas verboso y lento que 5.5 pese a ser mas pequeno (353.530 frente a 294.228 tokens de salida), y que 3.5 es el nivel mas debil y verboso. No se publican resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,6 GB para APEX 3.5, 8,3 GB para APEX 4.5 y 10,1 GB para APEX 5.5 solo en pesos; hay que sumar la cache KV, que con contexto de 262.144 y KV en f16 resulta significativa y no se cuantifica en los datos aportados.
- El benchmark se ejecuto en un GB10 con 119 GB de memoria unificada, un unico slot y contexto de 262.144, por lo que las cifras de latencia corresponden a ese hardware.
- GPU recomendadas: el nivel APEX 5.5 cabe en GPUs de 16 GB o mas (RTX 4080, RTX 4090, RTX 5080, A4000 de 16 GB) si se limita el contexto; los niveles 4.5 y 3.5 caben en GPUs de 12 GB (RTX 3060 de 12 GB, RTX 4070) con contexto reducido.
- Para contexto completo de 524.288 tokens se necesita memoria muy superior a la de consumo; no se dispone de cifras oficiales de VRAM para esa configuracion.
- Despliegue: llama.cpp con soporte `minicpm5_moe` y los ajustes recomendados `--jinja --min-p 0`. El drafter DSpark se sirve como GGUF separado para decodificacion especulativa. No se mencionan otros motores (vLLM, TGI, Ollama) en la informacion disponible.
- Throughput y latencia: en el benchmark, APEX 5.5 proceso 294.228 tokens de salida en 4.752 s de tiempo de tarea agregado sobre 42 tareas; no se aportan tokens por segundo por slot.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---:|---:|---|---|---|
| MiniCPM5-15B-A2.5B APEX 5.5 (esta ficha) | 15B | 2,5B | 524.288 | Apache-2.0 | GGUF 10,13 GB | 42/42 tareas en suite agentica del autor |
| MiniCPM5-15B-A2.5B Q8_0 (oficial) | 15B | 2,5B | 524.288 | Apache-2.0 | GGUF 15,97 GB | 41/42 tareas, sin ganancia sobre APEX 5.5 |
| MiniCPM5-15B-A2.5B APEX 3.5 | 15B | 2,5B | 524.288 | Apache-2.0 | GGUF 6,60 GB | 39/42 tareas, 3 vacios por limite de salida |

No se dispone en la informacion proporcionada de datos de benchmarks comparables frente a otros modelos MoE de tamano similar (por ejemplo, familias Qwen MoE o Mixtral), por lo que la comparativa se limita a los niveles de cuantizacion del mismo modelo base. Cualquier comparacion con alternativas externas requeriria ejecutar la misma suite sobre esos modelos.

## Limitaciones y advertencias

- El nivel APEX 3.5 es explicitamente el "brazo de riesgo de calidad": empuja los expertos intermedios a IQ2_XXS y provoco tres vacios por limite de tokens de salida en el benchmark del autor. No se recomienda para produccion sin validacion propia.
- APEX 4.5 resulto mas verboso y lento que APEX 5.5 en la suite del autor, pese a ocupar menos espacio; el ahorro de 1,79 GB no se traduce en mejor rendimiento.
- Los benchmarks proceden del autor de la cuantizacion, no de OpenBMB, y se ejecutaron sobre una unica plataforma (GB10) y un unico harness (OpenCode); no son directamente extrapolables a otros entornos.
- El modelo base solo declara soporte de ingles y chino; el rendimiento en castellano no esta documentado y debe validarse antes de usarlo en produccion en espanol.
- Riesgo de alucinacion inherente a los modelos generativos; el modo de razonamiento alto y el tool calling no eliminan este riesgo en tareas de codigo o datos factuales.
- El contexto configurado en el benchmark fue de 262.144 tokens, la mitad del maximo de 524.288; el comportamiento a contexto completo no esta validado en los datos aportados.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad de las cuantizaciones; conviene auditar los tensores F32 preservados si el despliegue es critico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre estos archivos.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/Myric/MiniCPM5-15B-A2.5B-APEX-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a esta publicacion.
