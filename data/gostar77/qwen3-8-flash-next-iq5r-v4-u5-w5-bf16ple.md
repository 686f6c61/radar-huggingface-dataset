# gostar77/qwen3.8-flash-next-iq5r-v4-u5-w5-bf16ple

## Resumen

Qwen3.8-Flash-Next IQ5R (Radiance) es una cuantizacion de alta fidelidad del checkpoint BF16 Qwen/Qwen3.8-Flash-Next, publicada por el usuario gostar77 bajo el formato propietario Radiance RAD2. Se trata de un artefacto de 175 GiB compuesto por 51.489 pesos, derivado directamente del modelo original mediante una receta mixta de GPTQ y RTN sobre una arquitectura de mezcla de expertos (MoE). El modelo base pertenece a la familia Qwen3.8-Flash-Next, desarrollada por Alibaba Qwen, e incorpora componentes SSM (state space model) en el tronco, un bloque MTP (multi-token prediction) para decodificacion especulativa y pesos de vision en BF16.

La relevancia de esta publicacion es doble: por un lado, demuestra que es posible comprimir un MoE de gran tamano manteniendo una fidelidad distribucional alta respecto al BF16 de referencia (KL medio de 0,10565 y 92,50% de acuerdo top-1); por otro, introduce una comparativa publica y reproducible contra otras cuantizaciones del mismo modelo base (IQR-V4 de StillDeadcode y W5), con intervalos de confianza bootstrap sobre HumanEval, MATH-500 y BFCL v3 simple.

El modelo no es un modelo nuevo entrenado desde cero, sino un artefacto de inferencia cuantizado. Requiere el runtime Radiance 2.3.0 o superior (con soporte para U5-trellis en gate/up y W5NL group-64 en down fusionado en `main`) y no es compatible con llama.cpp, vLLM ni Ollama. Su licencia es la Qwen Community License 1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes SSM en el tronco y bloque MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | no disponible (el repo declara 51.489 pesos y 175 GiB en formato RAD2) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ U5 trellis (gate/up de expertos enrutados), GPTQ W5NL group-64 (down), GPTQ U5 calibrado (attn_qg, ssm_inz), I8 (resto de lineales del tronco), BF16 (10 expertos protegidos, PLE, vision), GPTQ U4/W4NL y RTN (bloque MTP draft) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (other) |
| Formato de pesos | Radiance RAD2 (artefacto propietario, 51.489 pesos) |
| Modelo base | Qwen/Qwen3.8-Flash-Next (BF16) |
| Tamano del repo | 188,0 GB |
| Runtime requerido | Radiance 2.3.0+ (kernels combinados 466-469 para IQ5R e IQR-V4; Radiance 1.7.0 para W5) |
| Descargas / likes | 14 / 5 |

## Arquitectura y entrenamiento

El artefacto deriva del checkpoint BF16 Qwen3.8-Flash-Next, un modelo de lenguaje con arquitectura de mezcla de expertos que combina capas transformer clasicas con componentes SSM (state space model) en el tronco, ademas de un bloque MTP (multi-token prediction) destinado a decodificacion especulativa. La cuantizacion no modifica la topologia del modelo: redistribuye la precision de los pesos segun su sensibilidad.

La receta de cuantizacion es mixta y calibrada. Los expertos enrutados del tronco usan GPTQ U5 con trellis en gate/up y GPTQ W5NL con grupo de 64 en down; diez expertos protegidos permanecen en BF16. Las proyecciones `attn_qg` y `ssm_inz` del tronco reciben GPTQ U5 calibrado, mientras que el resto de lineales del tronco usan la ruta I8 de la receta. Los pesos PLE y de vision se mantienen en BF16. El bloque MTP draft usa GPTQ U4/W4NL donde se capturo calibracion y codificaciones RTN en el resto. La calibracion se realizo sobre un dataset publicado de 24.816 ficheros RADGRAM2 para el tronco y expertos, mas 518 ficheros Gram validados (y seis alias de entrada compartida) para el bloque MTP draft. El texto de calibracion en bruto no se incluye.

La innovacion tecnica principal es el uso de codificaciones trellis (U5) y W5NL con grupo de 64 para reducir el error de cuantizacion en los expertos, manteniendo a la vez un subconjunto de expertos en BF16 como proteccion. El bloque MTP permanece sin validar segun el autor: en una prueba corta de escritura, la respuesta con especulacion difirio de la respuesta sin especulacion (43/102 tokens draft aceptados), por lo que no se reporta paridad.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento extendido: el autor evalua con `enable_thinking` activado y `reasoning_effort` en `xhigh`, lo que indica soporte de etiquetas think y razonamiento de varios pasos.
- Generacion de codigo: evaluado sobre los 164 problemas completos de HumanEval con ejecucion de tests oficiales sobre la funcion extraida (152/164 correctos).
- Razonamiento matematico: evaluado sobre los 500 problemas de test de MATH-500, comparando la ultima respuesta en `\boxed{}` tras normalizacion (423/500 correctos).
- Tool calling / function calling: evaluado sobre las 400 llamadas simples de BFCL v3, con esquemas JSON Schema normalizados (`dict`→`object`, `float`→`number`, `tuple`→`array`, `any`→`string`).
- Capacidades de vision: el artefacto conserva los pesos de vision en BF16, por lo que el modelo base mantiene su capacidad multimodal (no evaluada en la model card).
- Decodificacion especulativa mediante bloque MTP draft: disponible pero no validada segun el autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de contexto largo: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el artefacto sirve como referencia reproducible para comparar recetas GPTQ mixtas (U5 trellis + W5NL group-64) frente a alternativas como IQR-V4 o W5, usando las metricas distribucionales (KL, acuerdo top-1, PPL) y de tarea (HumanEval, MATH-500, BFCL) publicadas.
- Generacion de codigo en pipelines internos: con 92,7% en HumanEval y soporte de tool calling, el modelo puede integrarse en asistentes de codigo o generadores de tests siempre que el entorno de ejecucion sea Radiance 2.3.0+ y se acepte la licencia Qwen Community.
- Razonamiento matematico asistido: util para resolver problemas de competicion o verificar derivaciones, dado el 84,6% en MATH-500 con decodificacion greedy y modo thinking xhigh; requiere limite de tokens generosos (el propio autor observo 42/500 respuestas truncadas a 4.096 tokens).
- Agentes con function calling: las 400 llamadas simples de BFCL v3 con 89,0% de acierto permiten usar el modelo como planificador de herramientas en flujos multi-paso, enviando esquemas JSON normalizados al servidor.
- Investigacion sobre decodificacion especulativa: el bloque MTP draft incluido permite experimentar con aceptacion de tokens draft frente a generacion sin especulacion, aunque el autor advierte que la paridad no esta validada.
- Despliegue en hardware de gama alta con requisitos de memoria estrictos: al ocupar 175 GiB en RAD2 (frente al BF16 original), reduce el footprint en aproximadamente un orden de magnitud, lo que facilita servir el modelo en nodos con 2 GPUs de 80 GB en tensor parallel 2 (configuracion usada en las evaluaciones).
- Comparacion de fidelidad distribucional: el corpus de 64 documentos empaquetados (chat, codigo, tool-use y matematicas) y los ficheros de evaluacion permiten auditar la degradacion respecto al BF16 de referencia en 106.851 posiciones.

## Benchmarks y rendimiento

Metricas distribucionales (sin especulacion, vocabulario completo, contra BF16 de referencia; PPL BF16 = 5,1333):

| Modelo | KL medio | Acuerdo top-1 con BF16 | PPL |
|---|---:|---:|---:|
| Este IQ5R | 0,10565 | 92,50% | 5,2482 (+2,24%) |
| StillDeadcode IQR-V4 | 0,11941 | 91,90% | 5,1442 (+0,21%) |

Ranking de tareas (prompts desempaquetados, greedy, KV BF16, sin especulacion, thinking xhigh, limite 4.096 tokens):

| Modelo | HumanEval | MATH-500 | BFCL simple | Media macro | Runtime |
|---|---:|---:|---:|---:|---|
| Este IQ5R | 152/164 (92,7%) | 423/500 (84,6%) | 356/400 (89,0%) | 88,8% | Radiance combined-466-469 |
| StillDeadcode IQR-V4 | 151/164 (92,1%) | 420/500 (84,0%) | 358/400 (89,5%) | 88,5% | Radiance combined-466-469 |
| W5 | 149/164 (90,9%) | 421/500 (84,2%) | 355/400 (88,8%) | 87,9% | Radiance v1.7.0 |

Intervalos bootstrap al 95% (10.000 remuestreos, semilla 20261116):

| Modelo | HumanEval | MATH-500 | BFCL simple | Media macro |
|---|---:|---:|---:|---:|
| Este IQ5R | 88,4–96,3% | 81,4–87,8% | 85,8–92,0% | 86,7–90,7% |
| StillDeadcode IQR-V4 | 87,8–95,7% | 80,6–87,2% | 86,5–92,5% | 86,4–90,5% |
| W5 | 86,0–95,1% | 81,0–87,4% | 85,5–91,8% | 85,7–90,0% |

Los intervalos se solapan en todas las tareas y en la media macro, por lo que el orden por estimacion puntual no constituye un ranking separado. El autor reporta truncamientos por el limite de 4.096 tokens: 15/164 en HumanEval y 42/500 en MATH-500 para este IQ5R; 13/164 y 44/500 para IQR-V4; 17/164 y 49/500 para W5. Los errores de generacion se dejan sin puntuar, no se cuentan como fallo.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 188 GB; el artefacto RAD2 declarado es de 175 GiB. Las evaluaciones se ejecutaron con TP=2 y KV en BF16, lo que implica al menos 2 GPUs de 80 GB (A100/H100) para servir el modelo.
- GPU recomendadas: A100 80 GB o H100 80 GB en configuracion tensor parallel 2. No hay datos publicados para configuraciones de una sola GPU.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en ninguna GPU consumer actual en su totalidad; no se documenta una variante mas pequena.
- Opciones de despliegue: exclusivamente el runtime Radiance 2.3.0+ (kernels combinados 466-469 para IQ5R e IQR-V4; Radiance 1.7.0 para W5). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor menciona un parche de runtime historico contra los commits `2a2b7563` / `e52f8a0b` y que la receta se incluye por procedencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MATH-500 | BFCL simple | Licencia | Runtime |
|---|---|---:|---:|---:|---:|---|---|
| Este IQ5R (gostar77) | no disponible | no disponible | 92,7% | 84,6% | 89,0% | Qwen Community 1.0 | Radiance 2.3.0+ |
| StillDeadcode IQR-V4 | no disponible | no disponible | 92,1% | 84,0% | 89,5% | no disponible | Radiance combined-466-469 |
| W5 (gostar77) | no disponible | no disponible | 90,9% | 84,2% | 88,8% | Qwen Community 1.0 | Radiance 1.7.0 |

Las tres variantes derivan del mismo checkpoint BF16 Qwen3.8-Flash-Next. Las diferencias en las metricas de tarea caen dentro de los intervalos bootstrap solapados, por lo que no se puede afirmar superioridad estadistica de ninguna. En la metrica distribucional, IQR-V4 obtiene mejor PPL (+0,21% frente a +2,24% de este IQ5R) pero peor KL medio y acuerdo top-1; el autor no dispone de comparacion W5 frente a IQ5R porque el baseline W5 no arranco en el intento.

## Limitaciones y advertencias

- El bloque MTP (decodificacion especulativa) no esta validado: en una prueba corta la respuesta con especulacion difirio de la respuesta sin especulacion (43/102 tokens draft aceptados). No debe asumirse paridad.
- El limite de generacion de 4.096 tokens provoco truncamientos en una parte relevante de las evaluaciones (15/164 en HumanEval y 42/500 en MATH-500 para este IQ5R), lo que puede infraestimar el rendimiento real en tareas que requieren razonamiento largo.
- La evaluacion de MATH-500 compara la ultima respuesta en `\boxed{}` tras normalizacion, no una equivalencia simbolica completa; puede haber falsos positivos y negativos.
- La evaluacion de BFCL normaliza tipos JSON Schema (`dict`→`object`, `float`→`number`, `tuple`→`array`, `any`→`string`) y desenvuelve tipos almacenados como objeto, por lo que el servidor recibe siempre el mismo esquema; los resultados no son directamente comparables con evaluaciones que usen esquemas distintos.
- Las metricas son distribucionales y de tarea sobre un conjunto limitado; no sustituyen una evaluacion en el dominio de produccion.
- El artefacto solo es servible con Radiance 2.3.0+ (o 1.7.0 para W5); no hay soporte en vLLM, llama.cpp, Ollama ni TGI, lo que limita su portabilidad.
- Licencia Qwen Community 1.0: es necesario revisar sus terminos para uso comercial, ya que no es una licencia permisiva tipo Apache 2.0 o MIT.
- El autor no publica los traces locales completos ni el texto de calibracion en bruto; solo los ficheros de evaluacion y hashes SHA-256 de los ficheros fuente.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento multilingue del modelo base en la documentacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; aplican los riesgos habituales de los modelos de lenguaje de gran tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gostar77/qwen3.8-flash-next-iq5r-v4-u5-w5-bf16ple
- Variante referenciada en la model card: https://huggingface.co/gostar77/qwen3.8-flash-next-iq5r-v4-u5-w5-bf16ple-radiance
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Dataset de calibracion (tronco y expertos): https://huggingface.co/datasets/gostar77/qwen3.8-flash-next-radiance-q5-w5dn64-grams
- Calibracion del bloque MTP draft: https://huggingface.co/datasets/gostar77/qwen3.8-flash-next-radiance-q5-w5dn64-grams/tree/main/mtp-draft-calibration
- Comparativa StillDeadcode IQR-V4: https://huggingface.co/StillDeadcode/qwen3.8-next-flash-iqr-v4
- Baseline W5: https://huggingface.co/gostar77/qwen3.8-flash-next-radiance-q5-w5dn64-bf16ple
- Licencia: https://huggingface.co/gostar77/qwen3.8-flash-next-iq5r-v4-u5-w5-bf16ple-radiance/blob/main/LICENSE
