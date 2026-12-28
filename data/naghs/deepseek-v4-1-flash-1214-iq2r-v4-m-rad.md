# naghs/DeepSeek-V4.1-Flash-1214-IQ2R-V4-M-rad

## Resumen

DeepSeek-V4.1-Flash-1214-IQ2R-V4-M-rad es una cuantizacion de muy baja precision (mayoritariamente 2 bits) del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario naghs en Hugging Face. El artefacto se distribuye en formato `.rad`, el formato propio del runtime Radiance, y esta pensado para ejecutar el modelo base en entornos con memoria muy limitada manteniendo una fidelidad razonable respecto al original.

La variante "M" (segunda version, revision del 26 de diciembre de 2026) aplica un esquema mixto de cuantizacion sobre los expertos enrutados de una arquitectura MoE: los expertos `gate_up` y `down` usan codigos de 2 bits sobre un trellis computado con rotacion Hadamard de 128 y GPTQ, pero en 17 de las 40 capas la mitad `down` de cada experto usa 3 bits en lugar de 2. Ademas, 9.984 de los 14.976 expertos trellis fueron reajustados sobre texto mas amplio, lo que reduce la divergencia KL frente a la API de DeepSeek de 0,1599 a 0,1428 nats.

Su relevancia practica es doble: demuestra que es posible comprimir un modelo MoE de gran escala a unos 342 GiB (367,6 GB) con una caida de calidad medible pero acotada, y proporciona una metodologia de evaluacion reproducible (KL sobre top-20 de log-probabilidades, acuerdo top-1, perplejidad) que permite comparar cuantizaciones agresivas de forma objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision, drafter DSpark y mecanismo Engram; modelo base DeepSeek-V4.1-Flash-1214 |
| Parametros totales | no disponible (el modelo base no detalla el conteo en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: IQ2R-V4 (2 bits, trellis computado, escala f32 por fila, rotacion Hadamard de 128, GPTQ) en expertos enrutados; 3 bits en la mitad `down` de capas 6-11, 14, 15 y 24-32; `iq2_xxs` en expertos de capa 0; `iq4_nl` en expertos del drafter DSpark (bloques 40-42); `q6_K`/`q5_K` en atencion; `q6_K`/`q8_0` en expertos compartidos; `q6_K` en `engram_kv`, `token_embd` y `output`; tabla Engram en FP8 E4M3 con escalas e8m0; normas, routers, compresores, indexers, pesos de hiperconexion y lineales del drafter en f32 o bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (Radiance), dividido en 8 partes de menos de 50 GB; tamano total 367.592.218.624 bytes (342,35 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo mezcla de expertos con al menos 40 capas (0-39) y 384 expertos enrutados por capa, segun se desprende de la descripcion de la cuantizacion. Incorpora ademas una torre de vision (pipeline `image-text-to-text`), un drafter DSpark en los bloques 40-42 para decodificacion especulativa y un mecanismo denominado Engram con una tabla `per_layer_token_embd` almacenada en FP8 E4M3 con escalas e8m0. Los expertos enrutados se cuantizan con codigos de 2 bits sobre un trellis computado, una escala f32 por fila, rotacion Hadamard de 128 y GPTQ; los 256 expertos mas usados de cada capa se ajustan sobre sus propias entradas de calibracion.

La seleccion de las 17 capas que reciben 3 bits en la mitad `down` se hizo midiendo cuanto reduce cada par de capas la divergencia KL al subir esa mitad a 3 bits. Segun el autor, dar 3 bits a las capas 2-39 solo reducia la KL otros 0,008 nats, y con 25 capas la velocidad en un chat bajaba a unos 60 tok/s. La capa 0 se deja en `iq2_xxs` porque, con expertos trellis tambien en esa capa, la KL bajaba un 1,3% pero en Radiance 2.13.0 la respuesta a un prompt podia variar ligeramente segun lo que el servidor hubiera respondido antes; con `iq2_xxs` en la capa 0, un conjunto de prompts repetido en distinto orden sobre dos cargas dio siempre el mismo resultado. La segunda version reajusto 9.984 de los 14.976 expertos trellis (los mas usados) sobre texto mas amplio, y el nombre de archivo incluye `m2` para distinguirla de la primera (revision `8c4dffa9`).

## Capacidades

- Generacion de texto y continuacion de secuencias: el modelo base es un LLM de gran escala; la cuantizacion conserva el comportamiento de generacion con una fidelidad medida frente a la API de DeepSeek.
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de vision esta incluida en el artefacto, con lineales tal como se distribuyen y normas en f32.
- Razonamiento y codigo: el autor reporta un resultado de 81,8% en Terminal-Bench 2.1 (72 de 88 tareas, un intento por tarea, 26 de diciembre de 2026), lo que indica capacidad para tareas agenticas de terminal.
- Decodificacion especulativa: incluye el drafter DSpark, aunque el autor senala que no lo usa porque la especulacion resulto mas lenta en su configuracion.
- Capacidades multilingues: no disponible; la model card no detalla idiomas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento: la evaluacion frente a la API de DeepSeek se hizo con "reasoning off"; no se documenta un modo de pensamiento explicito para esta cuantizacion.

## Casos de uso

- Ejecucion local de un modelo MoE de gran escala en un unico servidor: con 342,35 GiB en disco y un formato pensado para Radiance, el modelo puede cargarse en maquinas con 8 GPU de 48 GB o 4 GPU de 80-96 GB, algo inviable con los pesos en bf16.
- Evaluacion comparativa de tecnicas de cuantizacion: el artefacto incluye metricas reproducibles (KL media, mediana, percentiles 99 y 99,9, acuerdo top-1 y perplejidad) frente a la API de DeepSeek y frente a una build casi a precision completa, lo que lo convierte en referencia para estudiar el impacto de 2 bits en MoE.
- Investigacion sobre ajuste de expertos: el metodo de reajustar los expertos mas usados sobre sus propias entradas de calibracion (9.984 de 14.976 en la segunda version) es directamente replicable en otros modelos MoE.
- Tareas agenticas de terminal en entornos con recursos acotados: el 81,8% en Terminal-Bench 2.1 sugiere que la cuantizacion mantiene capacidad suficiente para automatizacion de tareas de linea de comandos, siempre que se acepte la perdida de fidelidad medida.
- Analisis de documentos con imagen: al incluir la torre de vision, puede usarse para tareas image-text-to-text en las que el coste de memoria impide desplegar el modelo original.
- Servicio de chat de baja concurrencia: el autor mide 61,7 tok/s en decodificacion con un chat y 130,4 tok/s con 8 chats simultaneos, cifras adecuadas para uso interactivo interno mas que para servicio publico de alto trafico.
- Reproduccion de resultados de investigacion: la licencia MIT y la publicacion de las revisiones permiten auditar y reproducir las mediciones de KL y velocidad.

## Benchmarks y rendimiento

Calidad frente a la API de DeepSeek (via OpenRouter, enrutado solo a DeepSeek, reasoning off; 96 pasajes de WikiText-2 continuados hasta 1.024 tokens, 28.194 posiciones en 95 respuestas; KL en nats sobre el top-20 de la referencia mas un cubo para el resto):

| Metrica | IQ2_XXS build | IQ2R-V4 build | Primera version | Este archivo |
|---|---|---|---|---|
| KL media | 0,2927 | 0,1949 | 0,1599 | 0,1428 |
| KL mediana | 0,0104 | 0,0016 | 0,0013 | 0,0008 |
| Percentil 99 | 3,622 | 2,736 | 2,291 | 2,030 |
| Percentil 99,9 | 6,274 | 5,279 | 4,507 | 4,629 |
| Acuerdo top-1 | 85,49% | 88,91% | 89,95% | 90,64% |
| Perplejidad sobre respuestas de DeepSeek (DeepSeek: 1,245) | 1,679 | 1,509 | 1,459 | 1,442 |
| Decodificacion, un chat | 68,4 tok/s | 64,8 tok/s | 63,3 tok/s | 61,7 tok/s |
| Decodificacion, 8 chats a la vez | 140,8 tok/s | 145,2 tok/s | 133,3 tok/s | 130,4 tok/s |
| Tamano de archivo | 370,8 GB | 357,8 GB | 367,6 GB | 367,6 GB |

Frente a la primera version, la KL media baja 0,017 nats (intervalo del 95%: 0,012 a 0,022, remuestreado por respuesta) y el acuerdo top-1 sube 0,7 puntos (0,3 a 1,0). El peor 0,1% de las posiciones no mejoro. Las velocidades de las dos ultimas columnas se midieron juntas el 26 de diciembre de 2026; las dos primeras, uno o dos dias antes.

Calidad frente a una build casi a precision completa del propio autor (expertos enrutados en `q8_0`, pesos densos en bf16; 161.261 posiciones de prosa, codigo, documentacion y respuestas de chat):

| KL media | IQ2_XXS build | IQ2R-V4 build | Primera version | Este archivo |
|---|---|---|---|---|
| Todo el texto | 0,1494 | 0,0969 | 0,0813 | 0,0730 (-10% frente a la primera version) |
| Prosa (respuestas de DeepSeek) | 0,3328 | 0,2282 | 0,1883 | 0,1699 |
| Codigo, documentacion y chat | 0,0568 | 0,0306 | 0,0273 | 0,0241 |

El autor advierte que este segundo test no es un conjunto de prueba intacto: las capas de 3 bits se eligieron sobre ese texto, la parte de prosa coincide con las respuestas de DeepSeek del primer test y algunos textos de codigo y documentacion comparten pasajes con el texto de calibracion.

Benchmark de tarea: Terminal-Bench 2.1, 81,8% (72 de 88 tareas, un intento cada una, 26 de diciembre de 2026).

## Requisitos de hardware

- VRAM estimada: el archivo ocupa 342,35 GiB (367,6 GB) en disco; en inferencia hay que anadir la cache KV, los estados de atencion y los pesos no cuantizados (normas, routers, compresores, indexers, hiperconexion y lineales del drafter en f32/bf16), por lo que el requisito real supera los 342 GiB.
- GPU recomendadas: el autor no las detalla; por el tamano, encaja en nodos con 8 GPU de 48 GB (por ejemplo A6000/L40S) o 4 GPU de 80-96 GB (A100/H100), siempre que el runtime Radiance soporte el reparto.
- GPU de consumo: no cabe en ninguna GPU consumer actual (ni RTX 4090 de 24 GB ni variantes de 32 GB); haria falta descarga en disco y offload, no documentado.
- Opciones de despliegue: Radiance 2.13.0 es el runtime de referencia (formato `.rad`); no se mencionan conversiones a GGUF, vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: 61,7 tok/s en decodificacion con un chat y 130,4 tok/s con 8 chats simultaneos, medidos por el autor en su configuracion (no especificada). La decodificacion especulativa con el drafter DSpark resulto mas lenta en su setup.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL media vs API DeepSeek) | Velocidad (1 chat / 8 chats) | Tamano | Licencia |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | referencia (0) | no disponible | no disponible | no disponible |
| IQ2_XXS build (naghs) | mismo base | no disponible | 0,2927 | 68,4 / 140,8 tok/s | 370,8 GB | MIT |
| IQ2R-V4 build (naghs) | mismo base | no disponible | 0,1949 | 64,8 / 145,2 tok/s | 357,8 GB | MIT |
| Primera version de este archivo | mismo base | no disponible | 0,1599 | 63,3 / 133,3 tok/s | 367,6 GB | MIT |
| Este archivo (M, v2) | mismo base | no disponible | 0,1428 | 61,7 / 130,4 tok/s | 367,6 GB | MIT |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad medible: la KL media frente a la API de DeepSeek es 0,1428 nats y el acuerdo top-1 es del 90,64%; en el percentil 99,9 la KL sube a 4,629, es decir, existe una cola de posiciones donde la cuantizacion se desvia notablemente.
- Perplejidad superior a la del original: 1,442 frente a 1,245 sobre las respuestas de DeepSeek.
- El segundo test de calidad no es un conjunto limpio: las capas de 3 bits se eligieron sobre ese texto y parte de los datos de calibracion comparten pasajes con el test, por lo que las cifras de codigo y documentacion pueden estar optimistas.
- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; la cuantizacion a 2 bits puede incrementarlo en la cola de baja probabilidad.
- Idiomas: no disponible; no se especifican idiomas soportados ni calidad por idioma.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 puede tener condiciones propias que no se detallan aqui.
- Dependencia de runtime: el formato `.rad` solo es utilizable con Radiance; no hay conversion documentada a formatos estandar.
- Reproducibilidad dependiente de version: el autor documenta un problema de determinismo en Radiance 2.13.0 con expertos trellis en la capa 0, resuelto dejando esa capa en `iq2_xxs`; otras versiones del runtime podrian comportarse distinto.
- El drafter DSpark se incluye pero el autor no lo usa; su comportamiento en produccion no esta validado.
- Requisito de memoria muy alto (mas de 342 GiB) pese a la cuantizacion de 2 bits, lo que limita el despliegue a hardware de servidor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naghs/DeepSeek-V4.1-Flash-1214-IQ2R-V4-M-rad
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build IQ2R-V4: https://huggingface.co/naghs/DeepSeek-V4.1-Flash-1214-IQ2R-V4-rad
- Build IQ2_XXS (incluye el metodo de evaluacion completo): https://huggingface.co/naghs/DeepSeek-V4.1-Flash-1214-IQ2_XXS-rad
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
