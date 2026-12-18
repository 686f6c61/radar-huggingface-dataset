# bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt

## Resumen

Este repositorio distribuye `Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp` en formato Basalt, un empaquetado de un solo fichero de 28,45 GiB pensado para los forks de Basalt orientados a GPUs Ada Lovelace (RTX 40, `sm_89`). El modelo subyacente es `Qwen/Qwen4-35B-A3B`, un modelo MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos, sobre el que se ha aplicado abliteration (eliminacion de la direccion de rechazo en 78 matrices de pesos) y una cabeza especifica para tailandes (Wisp v3.7, de centillex) orientada a seguir instrucciones y generar codigo en ese idioma.

No es un modelo nuevo: no se ha entrenado, fusionado ni recuantizado nada salvo 20 tensores pequenos. El paquete es autocontenido e incluye la torre de vision (`vision/mmproj`) y la tabla de n-gramas IQ4_NL dentro de la seccion `gguf`, de modo que no requiere el shard 2 ni el mmproj del repositorio GGUF original. Su relevancia practica reside en que permite ejecutar un MoE de 35B con cuantizacion IQ3_XXS y contexto declarado de 262.144 tokens en una GPU consumer de 12 GB, con decodificacion de 131-157 tok/s en pruebas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); empaquetado en formato Basalt model file v2 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B, MoE) |
| Longitud de contexto | 262.144 tokens (configuracion `--max-context 262144` en las pruebas del autor) |
| Tipos de cuantizacion | IQ3_XXS en el fichero principal; expertos en GSQ-RCO i-quants mixtos; tabla de n-gramas IQ4_NL; cabeza tailandesa Wisp v3.7 en Q6_K; KV cache `int8` o `k8v4` (K int8 / V 4 bits) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`, v2), fichero unico de 30.546.932.385 bytes (28,45 GiB), 19 secciones; derivado de GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos. El paquete Basalt conserva los bytes del GGUF de origen: secciones `dense`, `experts` (con cuantizacion GSQ-RCO mixta de tipo i-quant), `mtp/*`, `dflash2`, `vision/*` y `hc8`. El autor indica explicitamente que no ha entrenado, fusionado ni recuantizado el modelo, salvo 20 tensores pequenos; los expertos, la abliteration y la cabeza tailandesa provienen del GGUF original.

La abliteration la realizo SC117 proyectando fuera una direccion de rechazo en 78 matrices de pesos. La cabeza tailandesa Wisp v3.7, de centillex, se copio byte a byte desde `centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF` y anade un canal anti-espiral para evitar que el razonamiento (etiquetas think) se repita hasta llenar el contexto. La conversion se hizo con el conversor de Basalt-RTX40 v0.3.12 (`--compat-bf16 --ignore-meta wisp`, secciones tomadas del paquete anterior) y la verificacion `--verify` resulto correcta con 1022 tensores. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles y tailandes, con modo de razonamiento mediante etiquetas think.
- Generacion de codigo: en las pruebas del autor, 10/12 en tareas de codigo en tailandes y 9-11/12 en tareas Python con thinking desactivado.
- Capacidades de vision: el paquete incluye la torre de vision (`vision/*`) y se carga con `--vision dynamic`; no se ha vuelto a probar la vision con la version v3.7.
- Seguimiento de instrucciones en tailandes: 17/18 en el conjunto de instrucciones tailandesas de la version v3.7.
- Tareas agenticas y multi-paso: 14/16 en el conjunto dificil y 12/12 en el normal; una prueba de estres con un agente Hermes sobre un espacio de trabajo de novela tailandesa de 30 capitulos (unos 173.000 tokens) paso 6/6 ejecuciones sin bucles de razonamiento.
- Recuperacion en contexto largo: prueba needle a 233.000 tokens con 12 codigos (8 en ingles y 4 en tailandes) con resultado 12/12 en todas las ejecuciones.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de audio.

## Casos de uso

- Atencion al cliente en tailandes e ingles: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto y mantiene el seguimiento de instrucciones en tailandes (17/18 en las pruebas del autor), lo que permite arrastrar historial largo sin truncar.
- Analisis de documentos extensos: con 12/12 en la prueba needle a 233.000 tokens, es adecuado para localizar datos concretos en contratos, informes o expedientes de cientos de miles de tokens.
- Generacion de codigo en produccion: obtiene 9-11/12 en tareas Python con thinking desactivado y 10/12 en tareas de codigo en tailandes; puede integrarse en pipelines de revision o generacion de codigo en entornos con GPU de 12 GB.
- Agentes autonomas sobre repositorios o espacios de trabajo grandes: la prueba con Hermes sobre 173.000 tokens de lectura paso 6/6 sin bucles, gracias al canal anti-espiral de Wisp v3.7.
- Procesamiento de imagenes con texto: la torre de vision incluida permite tareas de vision-lenguaje, aunque la version v3.7 no se ha revalidado en este aspecto.
- Despliegue en estaciones de trabajo con RTX 40: al caber en 12 GB con cuantizacion IQ3_XXS y ofrecer 131-157 tok/s de decodificacion, es viable para asistentes locales en equipos consumer.
- Investigacion sobre modelos sin rechazo (abliterated): util para estudiar comportamiento de modelos con la direccion de rechazo eliminada, siempre con salvaguardas propias.

## Benchmarks y rendimiento

Datos publicados por el autor (RTX 4070 Ti 12 GB, Basalt-RTX40 v0.3.12, 2 ejecuciones por prueba):

| Prueba | v3.7 (este fichero) | v3.3 (anterior) |
|---|---|---|
| Prefill, prompt de 233K tokens | 6.189 / 6.149 tok/s (37,8 / 38,1 s) | 5.952 / 5.893 tok/s (39,5 / 40,3 s) |
| Decodificacion a 233K, seguimiento en caliente | 149,4 / 146,7 tok/s | 144,2 / 123,0 tok/s |
| Needle a 233K (12 codigos) | 12/12, 12/12 | 12/12, 12/12 |
| Instrucciones en tailandes (18) / codigo (12) / rechazos (8) | 17 / 10 / 0 | 18 / 10 / 0 |
| Tareas agenticas, conjunto dificil (16) / normal (12) | 14 / 12 | 13 / 12 |
| Suites de guardia de escritura tailandesa: completa 500 / think 100 / fuzz 120 | 487 / 97 / 118 | no ejecutado |

Rendimiento por motor (mismo fichero, mismas flags, 2 ejecuciones intercaladas):

| Motor | Carga el fichero | Generacion corta (8 prompts) | Decodificacion a ~233K ctx |
|---|---|---:|---:|
| Basalt-RTX40 `main` tras PR #9 | Si | 157 tok/s | 131 tok/s |
| Basalt-RTX40 v0.3.6 | Si | 122 tok/s | 112 tok/s |
| Basalt-Ada v0.7.2-ada.6, `--kv int8` | Si | 119 tok/s | 104 tok/s |
| Basalt-Ada v0.7.2-ada.6, `--kv k8v4` | Si | 127 tok/s | 121 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el fichero ocupa 28,45 GiB en disco, pero las pruebas se realizaron en una RTX 4070 Ti de 12 GB con `--vram-reserve-mib 1536`, `--ple-io ram` y `--kv-resident 20480`, lo que implica descarga parcial de parametros a RAM del sistema.
- GPU recomendadas: RTX 4070 Ti 12 GB (probada por el autor); cualquier GPU Ada Lovelace (`sm_89`, serie RTX 40) es compatible con los forks Basalt-RTX40 y Basalt-Ada. No se ha probado en Blackwell ni en el Basalt upstream.
- GPU consumer: si cabe en RTX 40 de 12 GB mediante cuantizacion IQ3_XXS y descarga a RAM; se requiere RAM del sistema suficiente para los pesos no residentes.
- Opciones de despliegue: Basalt-RTX40 (v0.3.6 o posterior; `main` tras PR #9 es mas rapido) y Basalt-Ada (v0.7.2-ada.6 o posterior), ambos con CUDA Toolkit 13 y Python 3.12+. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: prefill de 233K tokens en 37,8-38,1 s (6.149-6.189 tok/s); decodificacion de 104-157 tok/s segun motor y formato de KV cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fichero (Qwen4-35B-A3B abliterated GSQ-RCO IQ3_XXS TH-Wisp Basalt) | 35B totales / 3B activos | 262.144 tokens | 131-157 tok/s decodificacion; needle 12/12 a 233K | Apache 2.0 | Hugging Face, formato Basalt |
| `Qwen/Qwen4-35B-A3B` (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| `bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF` | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, GGUF en varios shards |
| `centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF` | 35B totales / 3B activos | no disponible | no disponible | no disponible en la informacion | Hugging Face, GGUF |

## Limitaciones y advertencias

- El modelo esta abliterated: SC117 proyecto fuera una direccion de rechazo en 78 matrices de pesos, por lo que responde a peticiones que el modelo original rechaza. El autor advierte de la responsabilidad del usuario y recomienda anadir salvaguardas propias antes de exponerlo a terceros.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo de razonamiento puede entrar en bucles repetitivos, mitigados parcialmente por el canal anti-espiral de Wisp v3.7.
- Idiomas limitados a tailandes e ingles; no se documenta soporte de otros idiomas.
- El fichero v3.7 no se ha vuelto a probar en Basalt-Ada (la version v3.3 si cargaba en ambos forks) ni en Basalt upstream o Blackwell.
- Requiere CUDA Toolkit 13 y Python 3.12+, y solo es compatible con los forks Basalt-RTX40 y Basalt-Ada; no hay soporte documentado en los motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).
- La vision no se ha revalidado con la version v3.7; los datos de rendimiento de las tablas de motores corresponden al fichero v3.3 y a versiones anteriores de los motores.
- Licencia Apache 2.0: permite uso comercial, pero la abliteration anula las salvaguardas del modelo original, lo que traslada al desplegador la responsabilidad sobre el contenido generado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt
- Repositorio GGUF de origen: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF
- Repositorio de la cabeza tailandesa Wisp: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Basalt (upstream): https://github.com/jesdga95/basalt
- Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
- Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
- PR #9 de Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40/pull/9
- Issue #38 de Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada/issues/38
