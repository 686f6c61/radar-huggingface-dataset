# kingjones777/Qwen3.5-4B-Post-Reasoning-SuperRoc-GGUF

## Resumen

Qwen3.5-4B-Post-Reasoning-SuperRoc-GGUF es una cuantizacion GGUF del modelo richmondsin/Qwen3.5-4B-Post-Reasoning, publicada por el usuario kingjones777. El objetivo no es entrenar un modelo nuevo, sino ofrecer un build optimizado para el motor de inferencia local Super Roc sobre los chips AMD Strix Halo (Ryzen AI Max+ 395, gfx1151), empleando el formato de pesos ROCm-FP4 desarrollado por el equipo ROCmFPX.

El binario pesa 2,43 GB y almacena 4.205.751.296 parametros con una mezcla de 4 y 6 bits que promedia 4,61 bits por peso. Segun la model card, alcanza 3218,7 tok/s en procesamiento de prompt y 67,37 tok/s en generacion sobre un Ryzen AI Max+ 395 con 128 GB, con una perplejidad de 9,51 en un documento tecnico en ingles de 11 000 tokens (contexto 4096), practicamente identica al Q4_K_M estandar del mismo modelo (9,47).

Su interes radica en que demuestra que un modelo de 4B con ventana de 131 072 tokens puede ejecutarse a velocidad de lectura en hardware AMD de consumo con memoria unificada, algo que hasta ahora requeria cuantizaciones menos agresivas o GPUs discretas de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivada de la familia Qwen3.5 (no se detalla configuracion interna en la model card) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131 072 tokens (en la configuracion de referencia de Super Roc) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso) en capas feed-forward y atencion; Q6_K en embedding de entrada; Q8_0 y FP32 en capas recurrentes, normas y escalas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico fichero: Qwen3.5-4B-Post-Reasoning-Q4_0-ROCmFP4-FAST-imatrix.gguf) |

Datos adicionales del fichero: tamano del repositorio 2,4 GB, SHA256 05a8f3fe056d1c035c02035c3ad69ce4dae497763132d421d17c3dd1bcf3dcbe, creado el 24 de noviembre de 2026 y actualizado el 27 de diciembre de 2026. Cuenta con 525 descargas y 0 likes en el Hub.

## Arquitectura y entrenamiento

La model card no describe el proceso de entrenamiento del modelo base: se limita a indicar que deriva de richmondsin/Qwen3.5-4B-Post-Reasoning mediante cuantizacion (base_model_relation: quantized). No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones tecnicas del propio modelo original. La mencion a "capas recurrentes" en la tabla de precision sugiere una arquitectura hibrida con componentes recurrentes, pero no se aporta detalle adicional.

Lo que si se documenta es la cuantizacion: ROCmFP4 es un formato de 4 bits disenado para GPUs AMD que usa una escala por cada 32 pesos, logrando 4,25 bits por peso. Se aplica a capas feed-forward y de atencion (1,89 GB), mientras que el embedding de entrada se conserva en Q6_K (0,52 GB) y las capas recurrentes, normas y escalas en Q8_0 o FP32 (4 MB cada bloque). El fichero usa calibracion imatrix y una variante etiquetada como FAST. El resultado es una media de 4,61 bits por peso y 2,42 GB de pesos, con una degradacion de perplejidad de solo 0,04 puntos frente al Q4_K_M de referencia.

## Capacidades

- Generacion de texto conversacional, segun el tag conversational y el pipeline text-generation.
- Modo de razonamiento conmutable: la model card indica que se activa por peticion mediante chat_template_kwargs.enable_thinking, y recomienda desactivarlo en la orden de despliegue por defecto.
- Soporte de tool calling: la model card reporta 7/8 en tool calls obligatorios y 7/8 en modo automatico.
- Cache de prompt eficiente: en el segundo turno de conversacion se reutilizan 6961 de 6986 tokens del prompt.
- Contexto largo: la configuracion de referencia carga 131 072 tokens.
- Generacion de codigo: se reporta una velocidad media de 68 tok/s en dos prompts de codigo, aunque no se aportan benchmarks de calidad.
- Multilingue: no se especifica la lista de idiomas; el unico dato empirico es la perplejidad medida sobre un documento en ingles.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: con Super Roc y 131 072 tokens de contexto, el modelo mantiene conversaciones multi-turno largas en un Ryzen AI Max+ 395 sin GPU discreta, reutilizando la cache de prompt entre turnos.
- Generacion de codigo asistida en IDE: los 68 tok/s en prompts de codigo permiten autocompletado y generacion de funciones con latencia percibida baja, siempre que el entorno sea Strix Halo o una GPU RDNA compatible con el build de previsualizacion.
- Agentes con llamadas a herramientas: el 7/8 en tool calls obligatorios y automaticos lo hace apto para pipelines de funcion calling en local, aunque la tasa de exito no es perfecta y conviene validar las llamadas.
- Procesamiento de documentos extensos: la ventana de 131 072 tokens y la perplejidad de 9,51 sobre un documento tecnico de 11K tokens permiten resumir, extraer entidades o responder preguntas sobre manuales y normativas largas en una sola pasada.
- Prototipado de razonamiento con modo think conmutable: activar enable_thinking por peticion permite alternar entre respuestas rapidas y trazas de razonamiento segun la tarea, sin recargar el modelo.
- Despliegue en portatiles y mini-PCs con memoria unificada: al ocupar 2,42 GB de pesos, cabe sobradamente en equipos de 32 GB o 64 GB de RAM compartida, lo que facilita asistentes offline en entornos sin GPU dedicada.
- Servidor local compatible con API OpenAI: el tag endpoints_compatible y la orden superroc serve con --served-model-name indican que puede exponerse como endpoint compatible para integrar en aplicaciones existentes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad (documento tecnico de 11K tokens, contexto 4096) | 9,51 |
| Perplejidad del Q4_K_M estandar del mismo modelo | 9,47 |
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 3218,7 |
| Prompt tok/s (p8k) | 3289,3 |
| Generacion tok/s (p1k) | 67,37 |
| Generacion tok/s (p8k) | 59,3 |
| Generacion de codigo (media de 2 prompts) | 68,0 tok/s |
| Tool calls (obligatorio / automatico) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / total) | 6961 / 6986 tokens |
| Contexto cargado | 131 072 tokens |
| Drafter | desactivado |

Medido en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.3, una peticion a la vez, el 24 de noviembre de 2026. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 2,42 GB de pesos en disco; en ejecucion hay que sumar la cache KV para el contexto elegido, que crece de forma lineal con la longitud (la card carga hasta 131 072 tokens, sin detallar el consumo exacto de memoria).
- Hardware principal: Ryzen AI Max+ 395 (gfx1151, linea Strix Halo), con 128 GB en la configuracion medida.
- Hardware secundario: build de previsualizacion AMD Preview 1 para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). No hay cifras de rendimiento publicadas para esos chips.
- GPUs NVIDIA: la model card no menciona soporte; ROCmFP4 es un formato especifico de AMD, por lo que no se puede garantizar su ejecucion en CUDA.
- Offload a memoria del sistema: si la GPU tiene menos memoria que el modelo, Super Roc puede mantener algunas capas en RAM a costa de perder velocidad.
- Motores de despliegue: Super Roc (motor de referencia), Lemonade como cliente (configuracion llamacpp.rocm_bin apuntando a /opt/superroc/lemonade) y, por herencia de llama.cpp/ggml, potencialmente otros clientes compatibles con GGUF si soportan los tipos de tensor ROCmFP4 (no confirmado).
- Throughput: 3218,7-3289,3 tok/s en prompt processing y 59,3-68,0 tok/s en generacion segun la tabla anterior.
- Consumo de un solo fichero: el modelo se distribuye como un unico GGUF con SHA256 publicado para verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| kingjones777/Qwen3.5-4B-Post-Reasoning-SuperRoc-GGUF | 4,21B | 131 072 tokens | GGUF, ROCmFP4 + Q6_K + Q8_0 (4,61 bpp) | Apache-2.0 | Optimizado para Strix Halo y Super Roc |
| richmondsin/Qwen3.5-4B-Post-Reasoning | 4,21B (presumiblemente) | No disponible | Pesos originales (no disponible) | No disponible | Modelo base sin cuantizar |
| Q4_K_M estandar del mismo modelo | 4,21B | No disponible | GGUF Q4_K_M | Apache-2.0 | Perplejidad 9,47, ligeramente mejor que la version ROCmFP4 (9,51) |

No se dispone de datos sobre modelos comparables de otros fabricantes con los que confrontar contexto, rendimiento y licencia; la comparativa queda restringida a las variantes de cuantizacion y al modelo base mencionados en la model card.

## Limitaciones y advertencias

- Sesgos: no se ha documentado analisis de sesgos en la model card; al provenir de una cuantizacion de un modelo base no descrito, los sesgos del original no estan caracterizados.
- Alucinacion: no hay datos de tasas de alucinacion; la perdida de precision por cuantizacion (delta de 0,04 en perplejidad) es pequena, pero las tareas de razonamiento largo y tool calling pueden degradarse con mayor facilidad.
- Tool calling imperfecto: 7/8 en ambas modalidades implica que una de cada ocho llamadas puede fallar, lo que obliga a validar las ejecuciones en produccion.
- Compatibilidad de hardware muy restringida: el formato ROCmFP4 es propio de AMD y el motor Super Roc esta ajustado a Strix Halo; otras GPUs AMD solo tienen un build de previsualizacion sin cifras de rendimiento y no hay soporte documentado para NVIDIA.
- Idiomas: no se publica la lista de idiomas soportados; la unica evaluacion empirica es en ingles, por lo que el comportamiento en castellano u otros idiomas no esta verificado.
- Licencia: Apache-2.0 permite uso comercial con atribucion, pero se hereda cualquier restriccion del modelo base richmondsin/Qwen3.5-4B-Post-Reasoning, cuya licencia no aparece en la informacion disponible.
- Metadatos del Hub incompletos: los propios autores advierten que Hugging Face no reconoce los tipos de tensor ROCmFP4 y que la etiqueta de precision del repositorio puede mostrar un numero distinto al real del fichero.
- Modo de razonamiento: la configuracion recomendada lo desactiva por defecto; activarlo cambia latencia y consumo de tokens, y no hay valores de referencia publicados con think on.
- Medidas de rendimiento limitadas: las cifras son de una unica peticion, sin batching ni concurrencia, con drafter desactivado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-Post-Reasoning-SuperRoc-GGUF
- Modelo base: https://huggingface.co/richmondsin/Qwen3.5-4B-Post-Reasoning
- Motor Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1 (otras GPUs AMD): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue para reportar resultados en otras GPUs: https://github.com/kingjones30/superroc/issues/4
- Documentacion de integracion con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Repositorio ROCmFPX: https://github.com/charlie12345/ROCmFPX
