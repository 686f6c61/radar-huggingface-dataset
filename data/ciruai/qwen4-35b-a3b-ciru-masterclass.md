# ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS

## Resumen

Qwen4-35B-A3B-Ciru-MASTERCLASS es una distribucion cuantizada en GGUF del modelo base Qwen/Qwen4-35B-A3B, con arquitectura MoE (35.000 millones de parametros totales y 3.000 millones activos), publicada por el usuario ciruai y orientada de forma explicita al hardware AMD Strix Halo (GPU integrada gfx1151). El modelo conserva la modalidad image-text-to-text del original y se distribuye como un paquete de inferencia completo (pesos, kernel y motor Loom) en lugar de un simple fichero de pesos.

Su relevancia radica en despues de la cuantizacion: el autor afirma una cuantizacion "0-ULP lossless" con calibracion Col-GPTQ y descomposicion de Hessian por experto, acompanada de decodificacion especulativa DFlash2 (borrador hibrido Q4_K de 285,5 MiB, con seleccion adaptativa de anchura de verificacion en 16 slots) y soporte de MTP-3, ademas de un modo de vision con proyector BF16. Esto permite servir un MoE de 35B con ventana de contexto de hasta 1M en maquinas de 64 GB de memoria unificada, un escenario historicamente inviable en GPU de consumo.

El repositorio ocupa 62,8 GB, suma 43.845 descargas y se actualiza con frecuencia (ultima modificacion el 28 de diciembre de 2026). Se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); soporta atencion GDN, QSA y decodificacion especulativa MTP-3 y DFlash2 |
| Parametros totales | 35B (395.158.784 parametros reportados por metadatos del Hub) |
| Parametros activos | 3B (segun el sufijo A3B de la nomenclatura) |
| Longitud de contexto | Hasta 1M en los presets `vision-mtp-1m-c8` y `vision-dflash-1m-c8`; prefill por chunks de 16.384 tokens (opcion 8.192) |
| Tipos de cuantizacion | GGUF con cuantizacion hibride: nucleo G4 (Q4_K), Q8_0 PLE, Q16_32 para estado recurrente GDN en `.loom`; cuantizacion exacta tipo Col-GPTQ |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF + artefactos propios de Loom (`program/`, `model.json`, `engine/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. Sobre ese original, el autor aplica una cuantizacion calibrada por experto ("per-expert routed-cone MoE calibration") combinando Col-GPTQ exacto con descomposicion de Hessian, un `lm_head` optimizado para generacion de codigo y un projector de vision en BF16. El paquete incluye estado recurrente GDN comprimido a Q16_32 en ficheros `.loom` (reduccion de 1,882x, de 2,0 a 1,0625 MiB por capa y fila, equivalente a -28,1 MiB por slot y -900 MiB de GTT con 32 slots).

No se dispone de informacion sobre los datos de entrenamiento del modelo original (numero de tokens, composicion del corpus, uso de RLHF o DPO). La innovacion tecnica destacada del paquete es el stack de decodificacion especulativa (DFlash2 con borrador Q4_K de 285,5 MiB y anchura de verificacion seleccionada por logistic Dinkelbach en 16 slots; MTP-3 disponible para alta concurrencia), el prefill QSA exacto con union de hasta 2.048 bloques en lugar del limite de truncado de 640 del upstream, una penalizacion de presencia exacta de 248K tokens implementada como bitset, y un guard de bucle de tool calling que excluye la etiqueta think en el token 0 tras tres turnos consecutivos de tool call con razonamiento vacio. Segun la model card, el prefill de un prompt de 6.849 tokens se completa en 2,08 s.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento adaptativo (plantilla Qwen4 con etiquetas think activables via `reasoning_effort` y `enable_thinking`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con limite configurado de 768 imagenes por conversacion segun la actualizacion de diciembre de 2026.
- Tool calling y function calling estricto, con `tools[].function.strict`, `tool_choice` y `response_format: json_schema` aplicados por GPU mediante `@flash_next_apply_logit_mask`.
- Soporte de agentes y razonamiento multi-paso con cache de prefijo por agente (capacidad de 16 prefijos), cache de prefijo persistente en NVMe y endpoints `/v1/contexts` componibles.
- Generacion de codigo, validada en pruebas con paridad exacta a caracteres (437/437) y sesiones de needle en contexto largo.
- Contexto largo de hasta 1M tokens con recuperacion exacta de informacion enterrada (needle).
- Capacidades multilingues: no disponible.
- Decodificacion especulativa configurable (DFlash2 y MTP-3) y presets alternativos de prefill (16K y 8K chunks) y de memoria (opt-in de 64 GB).
- Vision con proyector BF16 integrado y preset `vision-dflash-64gb` para maquinas de 64 GB.

## Casos de uso

- Servicio local de un modelo MoE de 35B en un miniordenador AMD Strix Halo: el paquete esta calibrado especificamente para gfx1151 y Loom, ofreciendo decodificacion de 115-121 tok/s a `c=1` y mas de 418 tok/s agregados a `c=8` sin GPU discreta.
- Agente conversacional multi-turno con historial largo: la cache de prefijo de 16 slots y la persistent en NVMe logran el 99,1% de aciertos tras reinicio frio (6.785 de 6.849 tokens) y el 79,8% de tokens servidos desde cache en una replica de 12 turnos, lo que reduce la latencia por turno.
- Procesamiento de documentos extensos: la ventana de 1M tokens y el prefill QSA exacto permiten indexar y consultar prompts de decenas de miles de tokens (~3.850 tok/s en prefill a 66-79K tokens) con recuperacion exacta de datos.
- Analisis de imagenes en producto: el pipeline image-text-to-text con tope de 768 imagenes permite enviar lotes grandes de capturas o paginas escaneadas en una misma conversacion.
- Automatizacion de tool calls con salida JSON garantizada: el enmascarado de logits en GPU para `json_schema` y funciones estrictas elimina errores de formato en pipelines de integracion.
- Vigilancia y control de regresiones en decodificacion: la paridad bit a bit (0-ULP, `M=1..16` y paridad exacta a caracteres en codigo) es util para entornos donde se requiere reproducibilidad del mismo token ante la misma entrada.
- Inferencia de codigo dentro de un IDE local con el preset `vision-dflash-1m-c8` y el nucleo G4 con `lm_head` optimizado para programacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos medidos que aparecen en la model card son de rendimiento de inferencia:

| Metrica | Valor reportado | Contexto |
|---|---|---|
| Decode a `c=1` | 121,25 tok/s (+5,17%) | Preset `vision-mtp-1m-c8` en Sozo, tras compresion GDN Q16_32 |
| Decode agregado a `c=8` | 418,41 tok/s (+13,07%) | Mismo preset, tras compresion GDN Q16_32 |
| Prefill 16-20K tokens | 3.941 tok/s | `vision-dflash-1m-c8` (chunks 16K) |
| Prefill 33-45K tokens | 3.920 tok/s | Idem |
| Prefill 66-79K tokens | 3.868 tok/s | Idem |
| Prefill 16-20K tokens (8K) | 3.893 tok/s | `vision-dflash-1m-c8-prefill8k` |
| Prefill QSA exacto | 6.849 tokens en 2,08 s | Union de hasta 2.048 bloques |
| Paridad de codigo greedy | 437/437 exactas a caracteres | Prueba de compresion GDN |
| Aciertos de cache NVMe | 6.785 / 6.849 tokens (99,1%) | Cold-restart con `--prefix_cache_dir` |

No se indican comparaciones con modelos similares en las fuentes disponibles.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repo ocupa 62,8 GB; el preset por defecto `vision-dflash-1m-c8` asume maquina de 64 GB o superior, mientras que `vision-dflash-1m-c8-prefill8k` libera unos 11 GiB de memoria de trabajo. Existe un preset opt-in `vision-dflash-64gb` disenado para 64 GB.
- GPU objetivo principal: AMD Strix Halo (iGPU gfx1151). Es un caso de despliegue atipico por estar afinado para una GPU integrada con memoria compartida y no para GPU discreta.
- GPU discreta: no se documentan requisitos para NVIDIA o AMD dGPU en la informacion disponible.
- Cabe en consumer GPU: no disponible para RTX 4090 o similares; el tamaño del paquete de 62,8 GB excede la VRAM de una RTX 4090 (24 GB) sin cuantizacion adicional.
- Opciones de despliegue: motor Loom (version `0.3.0+ciru.5`, fork con parches 0001-0007), con presets `vision-mtp-1m-c8`, `vision-dflash-1m-c8`, `vision-dflash-1m-c8-prefill8k`, `vision-dflash-64gb`, `he-fast-c32` y `he-fast-c64`. El formato GGUF permitiria otros runners, pero la model card solo documenta Loom.
- Latencia y throughput estimados: 121,25 tok/s decodificacion en `c=1` y 418,41 tok/s agregados a `c=8` en un Strix Halo; prefill de 3,75-3,94k tok/s. A 8K prefill se reporta una penalizacion de 1-3% en velocidad de prefill bruto.
- Consumo de estado: el estado GDN comprimido reduce el GTT en 900 MiB con 32 slots frente a la version sin compresion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS | 35B totales / 3B activos | Hasta 1M | No disponible (solo ttok/s locales: 121 tok/s c=1) | Apache 2.0 | GGUF + Loom, orientado a AMD Strix Halo |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face |
| Otras cuantizaciones GGUF del mismo modelo base | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | No disponible |

No se dispone de datos comparativos publicados con modelos alternativos de la misma categoria en la informacion proporcionada. El unico punto de comparacion documentado en la model card es la paridad frente al modelo BF16/W8 de referencia (por ejemplo, reproducibilidad del fallo de bucle de tool call en la plantilla de pensamiento adaptativo).

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento del modelo base; los idiomas soportados no estan disponibles.
- El modelo es una cuantizacion GGUF del original, con perdida declarada nula por el autor ("0-ULP lossless"), pero esa afirmacion proviene de mediciones del propio autor y no de verificacion externa.
- La model card documenta un fallo de induccion en contexto: tras tres o mas turnos consecutivos de tool call con razonamiento vacio puede predecirse la etiqueta think en el token 0 y repetirse tool calls previos. Se mitiga con un guard en los kernels, pero el fallo existe en el modelo de referencia BF16/W8.
- La cadena de herramientas (Loom `0.3.0+ciru.5`, parches propietarios y calibracion por experto) es desarrollada por un solo autor; el soporte y la continuidad del proyecto dependen de su mantenimiento.
- El paquete esta orientado a AMD Strix Halo y gfx1151. Otros backends pueden necesitar conversion o no estar soportados, y no hay documentacion sobre su funcionamiento en NVIDIA, Apple Silicon o CPU.
- Los ficheros propietarios `.loom` y `.loomkv` no son un formato estandar; portarlos a otros motores requeriria trabajo adicional.
- El tamano del repositorio (62,8 GB) y la necesidad de memoria unificada de 64 GB o mas limitan el despliegue en equipos de gama media.
- Los presets de contexto 1M, si bien estan configurados, consumen memoria de cache por slot; en entornos con concurrencia alta conviene verificar el consumo real por stream.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la atribucion del modelo base y de los componentes del motor Loom antes de distribuir productos derivados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe de investigacion v5.2 -> v5.7 -> v6.0: https://rcs.ciru.ai/research/ciru-masterclass
- Motor Loom (referenciado en la model card, sin URL directa proporcionada): no disponible
