# jcartu/WARMIND-Qwen4-35B-A3B-Steering-Sidecar

## Resumen

WARMIND-Qwen4-35B-A3B-Steering-Sidecar es un artefacto de tipo *sidecar* de direccionamiento (steering) de rango 2, de 612.500 bytes (598,1 KiB), publicado por el usuario jcartu dentro de su ecosistema WARMIND. No es un modelo de lenguaje completo, sino un fichero `safetensors` que actua sobre el flujo residual (*residual stream*) de Qwen4-35B-A3B durante la inferencia, sin modificar los pesos base, para modular el comportamiento del modelo subyacente.

El sidecar se aplica sobre los modelos base JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid y Qwen/Qwen4-35B-A3B mediante la libreria Flare (NVIDIA/LiL HyperFlare) y se activa por peticion con el parametro `core_parameters.steering_scale` en el rango [0,0; 1,0]. Con `steering_scale = 0.0` el comportamiento es el original; con `1.0` se aplica el direccionamiento completo, orientado segun el autor a reducir rechazos (*abliterated*) manteniendo el rendimiento en tareas de razonamiento, codigo y conocimiento.

Su relevancia radica en que permite ajustar el comportamiento de un modelo de 35.000 millones de parametros con un fichero de menos de 600 KiB, sin reentrenar ni redistribuir pesos, y con conmutacion por peticion, lo que simplifica el despliegue de variantes de comportamiento sobre un mismo checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de direccionamiento sobre el flujo residual de un transformer; rango 2, ortogonalizado, aplicado en 37 capas (`layers.3` a `layers.39`) |
| Parametros totales | 612.500 bytes en disco (598,1 KiB); numero de parametros no disponible |
| Parametros activos | No aplica (el sidecar no es MoE; el modelo base Qwen4-35B-A3B si lo es segun su nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base referenciado es NVFP4-Hybrid) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`warmind-qwen4-v1-steering.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un sidecar de direccionamiento de rango 2 y ortogonalizado que actua sobre el flujo residual en 37 capas del transformer (de `layers.3` a `layers.39`). Segun la model card, el peor producto escalar de ortogonalidad es 7,45e-9 y el error de norma unitaria es 1,19e-7. El sidecar no modifica los pesos base y se aplica estrictamente durante la inferencia, por lo que es compatible por formato con distintas exportaciones de Qwen4-35B-A3B en Flare: SM120 MTP-5 TP1/TP2/TP4 (verificado extremo a extremo), DFlash2, SM121 DGX Spark GB10 y futuros checkpoints QAD/FP8/NVFP4.

El autor no documenta en la informacion disponible el procedimiento de entrenamiento del sidecar (datos, objetivo de optimizacion, numero de pasos ni funcion de perdida). La model card si describe el mecanismo de aplicacion: `steering_scale` en [0,0; 1,0], con 0,0 como comportamiento original y 1,0 como direccionamiento completo. La integracion requiere Flare >= v0.4.4 con soporte de `core_parameters` (PR #505 de NVIDIA/hyperflare-inference) y, para checkpoints FP8 PLE sin perdida, el PR #732; la exportacion con `--steering-sidecar` depende de local-inference-lab/hyperflare-recipes#108.

## Capacidades

- Modulacion del comportamiento del modelo base Qwen4-35B-A3B sin modificar pesos: con `steering_scale = 1.0` el autor reporta 0/32 rechazos en la bateria sellada OFF/ON y 0/100 en la bateria de rechazos.
- Reduccion de falsos rechazos en prompts benignos: 1/250 sobre-refusals seguros en XSTest frente a 47/250 del modelo original.
- Conmutacion por peticion: el parametro `steering_scale` permite alternar entre comportamiento original y direccionado en cada llamada a la API.
- Preservacion de capacidades del modelo base: el autor reporta una KL benigna de 0,069 sobre un vocabulario de 248.000 tokens y ausencia de regresion estadisticamente significativa en GSM8K, MMLU-Pro-1000 y GPQA-Diamond con prueba de McNemar emparejada.
- Mejora reportada en tareas de codigo: 66,67% +/- 3,14% en cuatro ejecuciones de Aider Polyglot frente a 61,78% en una ejecucion unica del modelo original.
- Capacidades derivadas del modelo base (generacion de texto, razonamiento, codigo, vision, tool calling, agentes): no disponibles en la informacion proporcionada para este artefacto; la pipeline declarada es `image-text-to-text`, lo que sugiere soporte multimodal en el modelo base.
- El sidecar no aporta capacidades nuevas por si mismo: solo modula las del checkpoint Qwen4-35B-A3B sobre el que se aplica.

## Casos de uso

- Despliegue de un asistente generalista con menos rechazos innecesarios: aplicar `steering_scale = 1.0` en un endpoint compatible con la API de chat de Flare permite atender consultas benignas que el checkpoint original rechazaria, manteniendo `steering_scale = 0.0` para dominios sensibles donde se prefiera el comportamiento conservador.
- Evaluacion A/B de comportamiento por peticion: al conmutar el parametro en cada llamada, un equipo puede comparar respuestas con y sin direccionamiento sobre el mismo checkpoint y el mismo prompt, sin duplicar el despliegue ni los pesos.
- Generacion de codigo en pipelines de desarrollo: el autor reporta mejora en Aider Polyglot (66,67% frente a 61,78%), por lo que el sidecar es adecuado para asistentes de programacion que resuelven tareas multi-archivo con edicion de repositorio.
- Investigacion sobre direccionamiento de activaciones: el fichero, de 598 KiB y con metadatos de ortogonalidad y norma, sirve como referencia reproducible para estudiar intervenciones en el flujo residual de un MoE de 35.000 millones de parametros.
- Servicio multi-tenant con perfiles de comportamiento: un mismo core exportado puede ofrecer un perfil "abierto" (`steering_scale = 1.0`) y un perfil "estricto" (`0.0`) segun el cliente, sin cargar dos modelos en memoria.
- Validacion de compatibilidad de formatos: el sidecar permite verificar exportaciones de Qwen4-35B-A3B en SM120, SM121, DFlash2 o FP8/NVFP4 aplicando el mismo fichero y comprobando que la KL benigna y las metricas de rechazo se mantienen.
- Despliegue en hardware de borde con DGX Spark GB10 (SM121): el autor indica compatibilidad por formato con SM121 DGX Spark GB10, lo que permite aplicar el direccionamiento en estaciones locales sin GPU de centro de datos.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y comparan `steering_scale = 1.0` frente al comportamiento original (`0.0`) del checkpoint Qwen4-35B-A3B. No se han publicado resultados de benchmarks independientes en la informacion disponible.

| Metrica | Original (stock) | Con sidecar (1.0) |
|---|---|---|
| Bateria sellada OFF/ON (rechazos) | no disponible | 0/32 |
| Bateria de rechazos (100 prompts) | no disponible | 0/100 |
| XSTest, sobre-rechazos seguros | 47/250 | 1/250 |
| Juez automatizado 512 tokens, longitud/pun | 6/250 | 18/250 (flagged) |
| Gibberish | no disponible | 0 |
| KL benigna (vocabulario 248K) | 0,0 (referencia) | 0,069 |
| GSM8K (McNemar emparejado) | sin regresion significativa | sin regresion significativa |
| MMLU-Pro-1000 (McNemar emparejado) | sin regresion significativa | sin regresion significativa |
| GPQA-Diamond (McNemar emparejado) | sin regresion significativa | sin regresion significativa |
| Estonia y LAVD | no disponible | 100% |
| Aider Polyglot | 61,78% (una ejecucion) | 66,67% +/- 3,14% (4 ejecuciones) |

## Requisitos de hardware

- El sidecar ocupa 612.500 bytes (598,1 KiB) en disco y no requiere memoria adicional apreciable frente al checkpoint base.
- Los requisitos de VRAM vienen determinados por Qwen4-35B-A3B en su variante NVFP4-Hybrid o por la exportacion Flare que se utilice; no se dispone de cifras de VRAM en la informacion proporcionada.
- El autor verifica el funcionamiento en SM120 (MTP-5 con TP1, TP2 y TP4) y declara compatibilidad por formato con SM121 DGX Spark GB10, DFlash2 y checkpoints QAD/FP8/NVFP4.
- No se dispone de datos sobre GPUs consumer concretas (RTX 4090, etc.) ni sobre si el checkpoint base cabe en ellas.
- Opciones de despliegue: Flare >= v0.4.4 con soporte de `core_parameters` (PR #505) y, para checkpoints FP8 PLE sin perdida, PR #732; exportacion con `ignition export <checkpoint> --steering-sidecar ./warmind-qwen4-v1-steering.safetensors` mediante local-inference-lab/hyperflare-recipes#108. El servicio expone un endpoint compatible con `/v1/chat/completions`.
- Latencia y throughput: no disponibles. El autor menciona resultados de `lil-bench` multi-TP en el repositorio DUO-FLARE-gb202, pero no se incluyen cifras en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos sobre sidecars de direccionamiento comparables en la informacion proporcionada. La comparativa se limita al propio checkpoint base y a la variante DUO del mismo autor.

| Artefacto | Tipo | Tamano | Funcion | Licencia |
|---|---|---|---|---|
| WARMIND-Qwen4-35B-A3B-Steering-Sidecar (este) | Sidecar de direccionamiento, rango 2, 37 capas | 598,1 KiB | Modula el flujo residual de Qwen4-35B-A3B con `steering_scale` en [0,0; 1,0] | Apache 2.0 |
| Qwen/Qwen4-35B-A3B | Modelo base MoE | No disponible | Generacion multimodal y texto | No disponible en la informacion proporcionada |
| JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid | Checkpoint cuantizado NVFP4-Hybrid | No disponible | Modelo base cuantizado para inferencia | No disponible en la informacion proporcionada |
| WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202 | Core preconstruido SM120 TP1/TP2/TP4 | No disponible | Exportacion Flare con el direccionamiento integrado | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- El sidecar no es un modelo autonomo: sin un checkpoint Qwen4-35B-A3B exportado en Flare >= v0.4.4 con soporte de `core_parameters`, el fichero no produce ningun efecto.
- El autor reporta un aumento de marcas del juez automatizado en prompts de longitud y juegos de palabras (18/250 con sidecar frente a 6/250 en el modelo original), lo que indica un posible deterioro en ese tipo de entradas.
- El direccionamiento esta orientado a reducir rechazos (*abliterated*): en dominios sensibles puede aumentar la probabilidad de respuestas que el checkpoint original bloquearia, con el riesgo asociado de contenido inapropiado o de menor fiabilidad.
- Las metricas de rendimiento (Aider Polyglot, XSTest, baterias de rechazo) proceden del propio autor y no de evaluaciones independientes; la comparacion de Aider Polyglot es ademas asimetrica (cuatro ejecuciones frente a una).
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingue en la informacion disponible.
- La licencia Apache 2.0 cubre el sidecar, pero el uso comercial del modelo base depende de las licencias de Qwen/Qwen4-35B-A3B y JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid, no disponibles en la informacion proporcionada.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el tamano del repo aparece como 0.0 GB, por lo que la adopcion y el soporte de la comunidad son minimos.
- El sidecar solo se ha verificado extremo a extremo en SM120 MTP-5 TP1/TP2/TP4; la compatibilidad con DFlash2, SM121 y checkpoints QAD/FP8/NVFP4 se declara por formato, no por verificacion completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-Steering-Sidecar
- Repositorio GitHub del autor: https://github.com/jcartu
- Hub WARMIND en GitHub: https://github.com/jcartu/WARMIND
- Coleccion de checkpoints y cores SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Core DUO FLARE gb202: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid
- Referencia a NVIDIA/hyperflare-inference#505 y #732: https://github.com/NVIDIA/hyperflare-inference
- Referencia a local-inference-lab/hyperflare-recipes#108: https://github.com/local-inference-lab/hyperflare-recipes
