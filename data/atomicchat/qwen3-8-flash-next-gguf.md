# AtomicChat/Qwen3.8-Flash-Next-GGUF

## Resumen
AtomicChat/Qwen3.8-Flash-Next-GGUF es la publicacion de cuantizaciones GGUF (formato para llama.cpp) de Qwen3.8-Flash-Next, el primer lanzamiento con pesos abiertos de la arquitectura que Qwen emplea en Qwen4. El modelo base lo desarrolla Qwen y las cuantizaciones las firma AtomicChat, con matriz de importancia (imatrix) propia y un corpus de calibracion publicado. El modelo es un MoE multimodal de aproximadamente 177.000 millones de parametros (176.943.899.520 segun los metadatos del Hub), orientado a generacion de texto y vision.

La relevancia de esta ficha es doble. Por un lado, abre a equipos sin cluster la ejecucion local de un modelo de ~177B con vision: la cuantizacion `AD-4.27bpw` ocupa 94,5 GB en disco con solo 56,1 GB en memoria. Por otro, introduce un mecanismo poco habitual en el ecosistema abierto: 51B de los 177B de parametros son una tabla de busqueda n-gram que reside en SSD y se lee en cada pasada, lo que el autor reporta como ejecucion con vision a 36 tok/s en un portatil MacBook con 64 GB de memoria (chip M5 Max). Con 1.063.607 descargas y 208 likes a 26 de diciembre de 2026, es una de las cuantizaciones mas descargadas de su semana. Licencia `qwen-community-1.0`, que conviene revisar con detalle antes de uso comercial.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal con tabla de busqueda n-gram; arquitectura heredada de Qwen4, segun el autor |
| Parametros totales | 176.943.899.520 (~177B) |
| Parametros activos | no disponible (el autor indica que los expertos tocan ~6B por token) |
| Longitud de contexto | no disponible (las mediciones citadas usan 4096 tokens; el preset por defecto menciona 1.024 tokens de configuracion) |
| Tipos de cuantizacion | GGUF con imatrix propia: `AD-3.84bpw-IQ4_XS-M64`, `AD-4.27bpw-Q4_K_M-M64`, `AD-5.00bpw-Q5_K_M-M64` |
| Idiomas soportados | no disponible |
| Licencia | `qwen-community-1.0` (licencia del modelo base; contenida en el repo de Qwen/Qwen3.8-Flash-Next) |
| Formato de pesos | GGUF, repartido en tres ficheros por build (`-00001-of-00003`, `-00002-of-00003` y `-00003-of-00003.gguf` solo para la tabla n-gram) |
| Tamano del repositorio | 242,7 GB |
| Cuantizado por | AtomicChat |

## Arquitectura y entrenamiento
El informe del cuantizador describe una arquitectura MoE híbrida con dos componentes diferenciados. Los pesos propiamente dichos suman unos 126B parametros y se reparten en expertos que, por token, activan del orden de 6B parametros, con el trafico de memoria que ello implica. El bloque restante, 51B parametros, no son pesos en sentido estricto sino una tabla de busqueda n-gram: el modelo aplica un hash a los ultimos tres tokens y obtiene un punter do a 16 filas de 160 valores cada una, es decir, unos 2,7 KB por token, leidos una vez por pasada sobre una tabla de 39 GB on SSD. La ratio de lectura es de 1 entre 13 millones, a direccion determinista, lo que a 36 tok/s equivale a unos 3 MB/s de lecturas aleatorias: algo que NVMe resuelve en menos de 100 microsegundos frente a un presupuesto de 28 ms por token. El autor subraya que esta tabla es la que permite hacer offload a disco sin colapsar, a diferencia de los expertos, que se moverian a trafico de gigabytes.

Un detalle de implementacion importante: en Apple Silicon la tabla debe ir en su propio shard GGUF, porque llama.cpp entrega a Metal el mmap completo de cualquier shard que contenga tensores de GPU. Por eso los builds se recortaron el 29 de octubre de 2026 a tres ficheros por cuantizacion (pesos en dos, cortados a 45 GB, y tabla en el tercero). Requiere una build de llama.cpp con soporte de Qwen3.8-Flash-Next. Sobre los datos de entrenamiento del modelo base, la composicion del dataset, el uso de RLHF o DPO y las innovaciones de decodificacion, la informacion disponible no detalla nada: no disponible. La model card solo menciona un preset "Adaptive v2" de inferencia, orientado a mejorar el resultado en problemas aritmeticos manteniendo un contexto de trabajo corto.

## Capacidades
- Generacion de texto conversacional multi-turno (`pipeline_tag: text-generation`, conversacional).
- Vision: el autor reporta ejecucion "con vision" en el MacBook M5 Max, coherente con la etiqueta `multimodal`.
- Razonamiento y matematicas: se citan 192/200 aciertos en 200 problemas GSM8K en ingles con el preset Adaptive v2.
- Razonamiento multi-paso: el preset v2 actua sobre problemas con cuatro a ocho calculos en la solucion de referencia.
- Uso como backend en llama.cpp y en Atomic Chat, con ejecucion local y offline.
- Variante sin rechazos por separado: `AtomicChat/Qwen3.8-Flash-Next-Uncensored-GGUF`, con builds propios y un adaptador LoRA para los quants de este repositorio.
- Ids en el tag: `endpoints_compatible`, lo que indica compatibilidad con endpoints de inferencia tipo OpenAI (no se detalla el alcance).
- Tool calling, function calling y soporte explicito de agentes: no disponible en la informacion proporcionada.

## Casos de uso
- Ejecucion local en portatil Apple Silicon: cargar la cuantizacion `AD-4.27bpw` (56,1 GB en memoria, 94,5 GB en SSD) en un equipo con 64 GB de memoria unificada, dejando la tabla n-gram en el tercer shard. Es el escenario disenado por el autor y el unico con cifras publicadas de throughput (36 tok/s).
- Asistente multimodal offline: analisis de imagenes y conversacion sobre ellas sin salida a red, apoyandose en las capacidades de vision y en el backend llama.cpp; interesante para entornos con datos sensibles o sin conectividad.
- Copiloto de calculo y resolucion de problemas aritmeticos: el preset Adaptive v2 reporta 192/200 en GSM8K, con un mecanismo pensado para contextos cortos (1.024 tokens), adecuado para asistentes de formulacion paso a paso en educacion o para tareas de estimacion.
- Escritorio de IA con memoria limitada: maquinas donde no cabe el modelo completo (la suma de pesos supera la RAM disponible) pero si el subconjunto de pesos mas la pagina en disco. Requiere NVMe y una build con soporte de la arquitectura.
- Backend de pruebas A/B entre cuantizaciones: usar los tres builds publicados (`IQ4_XS` 3,84 bpw, `Q4_K_M` 4,27 bpw y `Q5_K_M` 5,00 bpw) para medir el impacto en KLD o perplejidad antes de desplegar en produccion, dado que el autor publica la metrica de referencia.
- Despliegue de generacion de texto en un endpoint compatible con el servicio: el tag `endpoints_compatible` permite encajar el GGUF en un endpoint propio para tareas internas de generacion y resumen; no hay documentacion sobre tool calling, asi que el alcance queda acotado a generacion y chat.
- Investigacion sobre arquitecturas con tabla n-gram: el caso del bloque de 51B parametros leido desde disco interesa a quien evalua diseños de memoria computacional en modelos abiertos, especialmente comparando latencia de tabla frente a expertos.

## Benchmarks y rendimiento
El autor publica metricas de fidelidad de la cuantizacion frente al BF16 del modelo base. Se midieron sobre un unico conjunto de referencia, un unico corpus (87 fragmentos a 4096 de contexto) y una sola maquina, con perplejidad BF16 de 4,0445 ± 0,0216. El autor advierte de que las cifras no son comparables si cambian la referencia, el texto o la longitud de contexto.

| Build | En memoria | En SSD | Total | KLD media | Igual top-1 | Ratio PPL |
|---|---|---|---|---|---|---|
| `AD-3.84bpw-IQ4_XS-M64` | 45,8 GB | 39,1 GB | 84,9 GB | 0,2277 | 82,68% | 1,102 |
| `AD-4.27bpw-Q4_K_M-M64` | 56,1 GB | 38,4 GB | 94,5 GB | 0,0842 | 89,49% | 1,026 |
| `AD-5.00bpw-Q5_K_M-M64` | 56,1 GB | 54,4 GB | 110,5 GB | 0,0837 | 89,55% | 1,026 |

Dato adicional de razonamiento: con el preset Adaptive v2, `AD-4.27bpw` respondio 192/200 problemas GSM8K (en ingles, con cuatro a ocho calculos de referencia) en 448,5 segundos, frente a 185/200 en 632,2 segundos con la configuracion estandar de 1.024 tokens. El texto de la model card se corta en ese punto, por lo que no hay mas cifras disponibles.

## Requisitos de hardware
- VRAM o memoria unificada: 45,8 GB para `AD-3.84bpw-IQ4_XS`, 56,1 GB para `AD-4.27bpw-Q4_K_M` y 56,1 GB para `AD-5.00bpw-Q5_K_M` (el autor excluye la tabla n-gram, que permanece en SSD).
- Almacenamiento: 84,9 GB, 94,5 GB y 110,5 GB de ficheros respectivamente; se recomienda NVMe por la latencia de lectura aleatoria de la tabla (menos de 100 microsegundos frente a 28 ms por token).
- Equipos confirmados: Apple M5 Max con 64 GB de memoria, ejecutando `AD-4.27bpw` con vision a 36 tok/s; el desglose de memoria reportado es 57.344 MiB totales, con 43.720 MiB de modelo en MTL0 y 37.265 MiB en host.
- GPU dedicadas recomendadas: no disponible; el autor no publica una lista de tarjetas verificadas. Con 56 GB de memoria para los pesos, encajan en tarjetas de 80 GB (A100/H100) con margen, pero no hay cifras de prueba para confirmarlo.
- Consumer GPU: no hay datos publicados. Los 45,8 GB minimos en memoria descartan tarjetas de 24 GB y de 32 GB unitarias.
- Despliegue: llama.cpp con soporte de Qwen3.8-Flash-Next y la aplicacion Atomic Chat. No se documentan recetas para vLLM, Ollama ni TGI.
- Restriccion especifica de Apple Silicon: la tabla necesita su propio shard. Si se intercala con tensores de GPU, llama.cpp asigna el mmap completo a Metal y el primer decode falla con `kIOGPUCommandBufferCallbackErrorOutOfMemory`.
- Throughput reportado: 36 tok/s en M5 Max con 64 GB. No se publican cifras para GPU dedicada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (base, BF16) | ~177B (MoE) | no disponible | PPL 4,0445 ± 0,0216 en el corpus de referencia | `qwen-community-1.0` | Hugging Face: Qwen/Qwen3.8-Flash-Next |
| AtomicChat/Qwen3.8-Flash-Next-GGUF (este) | ~177B (MoE) | no disponible | KLD 0,0842 con `Q4_K_M`; 192/200 en GSM8K | `qwen-community-1.0` | Hugging Face y Atomic Chat |
| AtomicChat/Qwen3.8-Flash-Next-Uncensored-GGUF | ~177B (MoE) | no disponible | no disponible | no disponible | Hugging Face y Atomic Chat |
| AtomicChat/Qwen3.8-27B-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face y Atomic Chat |

No hay en la informacion disponible resultados de otros modelos abiertos de tamano comparable (misma categoria, ~150-200B MoE multimodal) con los que hacer una comparativa numerica; la tabla cubre los artefactos de la misma familia.

## Limitaciones y advertencias
- Requiere una version reciente de llama.cpp con soporte de Qwen3.8-Flash-Next. Builds sin ese soporte no cargaran la arquitectura.
- En Apple Silicon, un shard mal construido provoca OOM en el primer decode; hay que usar los tres ficheros oficiales sin re-encarpetar la tabla.
- El modelo necesita SSD NVMe. La guia de disco excede la memoria de la maquina en el caso de 64 GB (94,5 GB totales frente a 56,1 GB en memoria), asi que el rendimiento depende de la latencia de almacenamiento.
- La cuantizacion `AD-4.27bpw` es preferible a la de 5,00 bpw segun el propio autor (KLD 0,0842 frente a 0,0837) por ser 16,0 GB mas pequena; la de 3,84 bpw degrada notablemente (KLD 0,2277 y ratio de PPL 1,102) y solo se recomienda cuando la memoria es critica.
- Las metricas de fidelidad no son comparables fuera del corpus, referencia y longitud de contexto empleados (87 fragmentos, 4096 tokens, BF16 PPL 4,0445).
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de seguridad del modelo base en la informacion disponible.
- Sesgos e idiomas: el campo de idiomas figura como no disponible y la evaluacion GSM8K se hizo en ingles, por lo que el rendimiento en castellano no esta medido.
- Licencia: `qwen-community-1.0` es una licencia propietaria de comunidad, no Apache-2.0 ni MIT; debe revisarse antes de cualquier uso comercial, redistribucion o despliegue en producto.
- La variante Uncensored elimina los rechazos, lo que traslada al operador la responsabilidad sobre el contenido generado.
- La model card de este repositorio esta truncada en su parte final, de modo que el ultimo apartado con resultados no esta completo.
- Tool calling y agentes no documentados: no asumir su funcionamiento en produccion sin valida.

## Enlaces
- Repositorio GGUF: https://huggingface.co/AtomicChat/Qwen3.8-Flash-Next-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Corpus de calibracion: https://huggingface.co/datasets/AtomicChat/calib-corpora
- Variante Uncensored: https://huggingface.co/AtomicChat/Qwen3.8-Flash-Next-Uncensored-GGUF
- Repositorio hermano 27B GGUF: https://huggingface.co/AtomicChat/Qwen3.8-27B-GGUF
- Aplicacion Atomic Chat: https://atomic.chat/
- Codigo fuente Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (antes Twitter): https://x.com/atomic_chat_hq
- API en AIMLAPI: https://aimlapi.com/models/qwen3-8-flash
