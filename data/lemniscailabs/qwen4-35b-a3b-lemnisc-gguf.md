# LemniscAILabs/Qwen4-35B-A3B-Lemnisc-GGUF

## Resumen

Qwen4-35B-A3B-Lemnisc es una variante quirurgica del modelo Qwen/Qwen4-35B-A3B de Alibaba (arquitectura MoE con 3.000 millones de parametros activos por token), publicada por LemniscAILabs en formato GGUF. El autor aplica una poda de expertos REAP-RA que reduce el trunk de 256 a 128 expertos por capa, dejando un modelo de 18.920 millones de parametros totales con unos 3.000 millones activos por token. El resultado ocupa aproximadamente un 46 % menos de pesos en el trunk, lo que permite ejecutarlo en GPUs de consumo y SoCs moviles.

La innovacion principal es la separacion del trunk y de la tabla de engramas PLE (hashed N-gram lookup) en dos ficheros GGUF independientes, con paginacion bajo demanda mediante mmap (modo lazy). El fichero de engramas, cuantizado en IQ4_NL, ocupa 10,73 GiB en disco pero solo mantiene unos 20 MB residentes en RAM, leyendo aproximadamente 1 KB por token. Ademas, el autor aplica una ablacion de rechazos (abliteration) en el espacio nulo de Wiener, consciente de las Hyper-Connections, y un reajuste con LoRA de recuperacion mas SFT agentico para restaurar el enrutado de expertos podado.

El modelo es relevante porque demuestra que un MoE de la clase 35B puede desplegarse en un telefono o en un portatil con 12-16 GB de VRAM manteniendo cifras de razonamiento y matematicas muy cercanas al modelo base, y porque incluye una version Android nativa (Lemnisc Pocket v3.0.0). La licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, atencion dispersa QSA y Hyper-Connections de 4 flujos; poda REAP-RA de 256 a 128 expertos por capa |
| Parametros totales | 18.920.993.920 (trunk) + tabla PLE separada (10,73 GiB en IQ4_NL) |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS, Q3_K_M, Q4_K_M, IQ4_NL (para el fichero de engramas PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero PLE separado y opcion de mmap lazy) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con 3.000 millones de parametros activos por token que combina Gated DeltaNet (capa de estado recurrente) con atencion dispersa QSA y Hyper-Connections de cuatro flujos. LemniscAILabs aplica una poda REAP-RA (Refusal-Aware MoE Pruning) que reduce de 256 a 128 expertos por capa, recortando el trunk a 18,92B de parametros y eliminando aproximadamente el 46 % de los pesos del trunk. La tabla de engramas PLE (hashed N-gram lookup) se mantiene en un fichero GGUF aparte y se pagina bajo demanda con mmap, leyendo aproximadamente 1 KB por token y manteniendo menos de 20 MB residentes en RAM.

Tras la poda, el autor aplica un proceso de curacion en dos fases: primero, destilacion desde el profesor original (top-48) mediante LoRA de recuperacion para restaurar el enrutado de expertos; despues, SFT agentico con trayectorias de workspace enmascaradas en el asistente para recuperar la ejecucion de tareas de horizonte largo con 7 herramientas. La ablacion de rechazos se realiza en el espacio nulo de Wiener, respetando las Hyper-Connections y actuando sobre las salidas de sub-bloque de 2048 dimensiones.

## Capacidades

- Generacion de texto conversacional y razonamiento de uso general.
- Razonamiento matematico: mantiene el 93,33 % en GSM8K (60) del modelo base.
- Razonamiento cientifico y de sentido comun: 59,33 % en ARC-C (150), ligeramente por debajo del 62,00 % del base.
- Ejecucion agentica de multiples pasos: 20/20 en el benchmark Agent-20 del autor, con soporte de 7 herramientas.
- Tool calling y function calling: el SFT agentico con trayectorias enmascaradas esta disenado explicitamente para este uso.
- Modo de inferencia en dispositivo: pensado para movil (APK Android Lemnisc Pocket v3.0.0) y escritorio con VRAM limitada.
- Comportamiento de rechazo reducido: 3,3 % en JBB refusal y 0,0 % en XSTest false refusal, lo que amplia el rango de peticiones que el modelo responde sin negarse.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente personal en movil: el modelo puede ejecutarse en un telefono Android mediante la APK Lemnisc Pocket v3.0.0, usando la cuantizacion IQ2_XS (6,55 GiB) con el fichero PLE paginado desde almacenamiento y menos de 20 MB de RAM residente.
- Despliegue en portatil con GPU de consumo: la variante Q4_K_M (11,27 GiB) cabe en GPUs de 12-16 GB y ofrece 83,35 tok/s de decodificacion, suficiente para asistentes interactivos y generacion de codigo en local.
- Atencion al cliente automatizada con agente: el SFT agentico y el soporte de tool calling permiten encadenar consultas a APIs, gestion de tickets y respuestas multi-turno sin salir del dispositivo, lo que reduce costes de inferencia en la nube.
- Automatizacion de tareas de escritorio con herramientas: el modelo puede orquestar flujos de 7 herramientas (lectura de ficheros, busqueda, ejecucion de comandos) en pipelines locales, apropiado para entornos con requisitos de privacidad.
- Razonamiento matematico y educativo offline: con 93,33 % en GSM8K, puede emplearse en tutores o asistentes de estudio que funcionan sin conexion en dispositivos de gama media.
- Prototipado rapido de agentes en CI/CD: el formato GGUF y la compatibilidad con llama.cpp permiten integrar el modelo en pipelines de pruebas automatizadas para validar prompts y flujos de herramientas antes de pasar a modelos mayores.
- Investigacion sobre alineacion y rechazo: la ablacion de rechazos documentada (JBB 3,3 %, XSTest 0,0 %) lo convierte en una referencia util para estudiar el comportamiento de negativa en modelos abiertos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (conjuntos held-out con tamanos indicados entre parentesis):

| Modelo | Trunk / Activos | WikiText-2 PPL | ARC-C (150) | GSM8K (60) | Agent-20 | JBB refusal | XSTest false refusal |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (base + PLE ref) | 35,0B + 20,5B / ~3B | 8,2044 | 62,00 % | 93,33 % | 20/20 | 93,3 % | 12,5 % |
| Qwen4-35B-A3B-Lemnisc | 18,92B / 3,0B | 8,266 | 59,33 % | 93,33 % | 20/20 | 3,3 % | 0,0 % |

Rendimiento de decodificacion por cuantizacion (segun el autor):

| Fichero | Precision | Tamano | GPU decode | CPU 16T decode |
|---|---|---:|---:|---:|
| Edge-IQ2_XS | IQ2_XS | 6,55 GiB | 53,25 tok/s | 5,92 tok/s |
| Balanced-Q3_K_M | Q3_K_M | 9,33 GiB | 67,59 tok/s | 5,79 tok/s |
| Pro-Q4_K_M | Q4_K_M | 11,27 GiB | 83,35 tok/s | 5,86 tok/s |
| Engram-IQ4_NL | IQ4_NL (PLE) | 10,73 GiB | mmap, <20 MB RAM | paginado a disco |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB con IQ2_XS, 10-11 GB con Q3_K_M y 12-13 GB con Q4_K_M, a los que se suma el fichero PLE (10,73 GiB en disco, paginado bajo demanda).
- GPUs recomendadas: RTX 4090, RTX 4080, RTX 3090, A100 y H100 para las cuantizaciones mayores; GPUs de 8-12 GB para IQ2_XS y Q3_K_M.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 segun cuantizacion; en movil, mediante la APK Lemnisc Pocket v3.0.0.
- Opciones de despliegue: llama.cpp (con flags `--ple` y `--lazy-mode on`), y cualquier runtime compatible con GGUF y endpoints compatibles; la model card solo documenta explicitamente `llama-completion`.
- Latencia y throughput: 83,35 tok/s en GPU con Q4_K_M, 67,59 tok/s con Q3_K_M y 53,25 tok/s con IQ2_XS; en CPU de 16 hilos, en torno a 5,8-5,9 tok/s en las tres cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Lemnisc | 18,92B / ~3B | no disponible | WikiText-2 8,266; ARC-C 59,33 %; GSM8K 93,33 % | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | 35,0B + 20,5B PLE / ~3B | no disponible | WikiText-2 8,2044; ARC-C 62,00 %; GSM8K 93,33 % | Apache 2.0 | HF (pesos completos) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros MoE podados o ablacionados de la misma clase (por ejemplo, variantes abliterated de Qwen) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de 256 a 128 expertos por capa introduce una perdida medible: ARC-C baja de 62,00 % a 59,33 % y WikiText-2 PPL empeora de 8,2044 a 8,266, aunque GSM8K y Agent-20 se mantienen.
- La ablacion de rechazos elimina proyecciones de negativa; esto puede aumentar la probabilidad de respuestas a peticiones sensibles y requiere filtros de seguridad externos en produccion.
- Los benchmarks publicados son de conjuntos reducidos (ARC-C 150, GSM8K 60, Agent-20 20) y proceden del propio autor, por lo que su robustez estadistica es limitada.
- La longitud de contexto no se documenta en la model card; no debe asumirse el contexto nativo del modelo base sin verificacion.
- Los idiomas soportados no se detallan; el rendimiento fuera del ingles no esta garantizado.
- El fichero PLE requiere mmap y paginacion desde almacenamiento; en dispositivos con almacenamiento lento la latencia puede degradarse de forma notable.
- El modelo base Qwen4-35B-A3B no esta verificado como disponible publicamente en la informacion proporcionada; conviene confirmar la procedencia y los terminos del modelo base antes de un uso comercial.
- Aunque la licencia es Apache 2.0, la cadena de modelos base y las herramientas de terceros (llama.cpp, la APK Android) pueden tener condiciones adicionales que deben revisarse.

## Enlaces

- Hugging Face: https://huggingface.co/LemniscAILabs/Qwen4-35B-A3B-Lemnisc-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- APK Android Lemnisc Pocket v3.0.0: https://lemnisclabs.com/models
