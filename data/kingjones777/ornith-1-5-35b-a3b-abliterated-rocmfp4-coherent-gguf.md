# kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-COHERENT-GGUF

## Resumen

Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-COHERENT-GGUF es una cuantizacion GGUF en formato ROCmFP4 (ftype 102) del modelo Ornith-1.5-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 34.660.610.688 parametros totales y aproximadamente 3.000 millones de parametros activos por token (segun la nomenclatura A3B). El modelo base lo desarrolla ornith-ai; la version "abliterated" (sin mecanismos de rechazo) la produce huihui-ai, y la cuantizacion BF16 intermedia la publica PocketAiHub. Este repositorio, mantenido por kingjones777, anade unicamente la escalera de cuantizacion ROCmFP4/ROCmFPX, un binario dual con backends Vulkan y ROCm, y mediciones de rendimiento.

La relevancia del modelo radica en su enfoque: es una cuantizacion de 4 bits (4,58 BPW, 18,5 GiB) disenada especificamente para hardware AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) que conserva la cabeza de salida y los embeddings de tokens en q6_K, algo inusual en variantes de 4 bits. Segun las mediciones del autor, alcanza 64,51 tok/s de decodificacion en Vulkan y 56,38 tok/s en ROCm, con un prefill de 395 tok/s en ROCm y una ventana de contexto cargada de 131.072 tokens. Requiere un build de llama.cpp con soporte ROCmFPX (tipos ggml 100-119), por lo que no es compatible con llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 34.660.610.688 (~34,7 B) |
| Parametros activos | ~3 B (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | 131.072 tokens (cargado y medido por el autor) |
| Tipos de cuantizacion | ROCmFP4 / ROCmFPX (ftype 102), Q4_0 con cabeza de salida y embeddings en q6_K; otras variantes de la familia no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (unico archivo, 18,5 GiB, 4,58 BPW) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de 34,7 B de parametros totales con aproximadamente 3 B activos por token, segun la convencion de nombres A3B. La model card de este repositorio no documenta la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion ni funcion de enrutamiento), ni los datos de entrenamiento, numero de tokens, composicion del dataset o si se empleo RLHF o DPO. Tampoco se detalla el proceso de abliteration aplicado por huihui-ai, mas alla de que elimina los mecanismos de rechazo del modelo original.

La innovacion tecnica de este repositorio es la cuantizacion ROCmFP4/ROCmFPX: un esquema de 4 bits que utiliza tipos de tensor ggml 100-119, fuera del rango estandar de llama.cpp (0-43). El archivo protege la cabeza de salida (`output.weight`) y los embeddings de tokens (`token_embd.weight`) en q6_K, lo que segun el autor mejora la coherencia frente a otras variantes de 4 bits de la misma familia. El binario permite alternar entre los backends Vulkan y ROCm mediante un flag en tiempo de ejecucion (`-dev`), sin recompilar.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento opcional: la model card indica que las etiquetas think pueden activarse por peticion mediante `chat_template_kwargs.enable_thinking`; en el comando de ejemplo se desactiva con `--think off`.
- Tool calling / function calling: el autor reporta 7/8 en llamadas requeridas y 7/8 en modo automatico.
- Uso en bucles agenticos y tareas multi-paso, con recomendacion explicita de aplicar `--repeat-penalty 1.05 --repeat-last-n 256` para evitar bucles de repeticion.
- Generacion de codigo: el autor mide 70,0 tok/s de media en dos prompts de codigo.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub figura como no disponible).
- Vision: no soportada por este build, aunque el comando de ejemplo referencia un archivo `mmproj` F16; la tabla de mediciones indica explicitamente "Vision: unsupported by this build".
- Modelo "uncensored" / abliterated: sin mecanismos de rechazo, segun los tags y la descripcion del autor.

## Casos de uso

- Chat local en hardware Strix Halo: el modelo esta optimizado para Ryzen AI Max+ 395 con 128 GB de memoria unificada, donde alcanza 64,51 tok/s en Vulkan y 56,38 tok/s en ROCm, lo que permite conversaciones interactivas fluidas sin GPU dedicada.
- Bucles agenticos en Vulkan: el autor recomienda esta variante precisamente para chat y agentes en Vulkan, por su mayor velocidad de decodificacion (+14,4 % sobre ROCm) y su estabilidad (0 truncamientos en 48 pruebas de 400 tokens en ambos backends).
- Generacion de codigo asistida: con 70,0 tok/s medidos en prompts de codigo y soporte de tool calling, es adecuado para asistentes de programacion locales integrados en editores o pipelines de CI/CD.
- Procesamiento de documentos largos: la ventana de contexto de 131.072 tokens y el prefill de 395 tok/s en ROCm permiten resumir o analizar documentos extensos, con cache de prompt eficiente (6.962 de 6.986 tokens cacheados en el segundo turno medido).
- Despliegue con Lemonade: el autor documenta una ruta de instalacion mediante `lemonade pull` y `lemonade chat`, orientada a usuarios que quieran una interfaz sencilla sobre el backend Super Roc.
- Experimentacion con modelos sin censura: para investigacion sobre comportamiento de modelos abliterated, evaluacion de sesgos o generacion de contenido sin filtros, siempre dentro de las obligaciones legales y eticas del usuario.
- Inferencia en memoria unificada con presupuesto ajustado: con 18,5 GiB para el archivo y 20-21 GiB de VRAM/GTT a 32K de contexto, cabe en configuraciones de 32 GB o superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las mediciones del autor son de rendimiento de inferencia, no de calidad:

| Metrica | Valor |
|---|---|
| Decodificacion (Vulkan) | 64,51 tok/s |
| Decodificacion (ROCm) | 56,38 tok/s |
| Mejora de Vulkan sobre ROCm | +14,4 % |
| Prefill (ROCm) | 395 tok/s |
| Prefill (Vulkan) | 249 tok/s |
| Prompt tok/s (p1k) | 1738,8 |
| Prompt tok/s (p8k) | 1835,3 |
| Generacion tok/s (p1k) | 69,92 |
| Generacion tok/s (p8k) | 64,48 |
| Generacion de codigo | 70,0 tok/s (media de 2 prompts) |
| Tool calls (requeridas / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6.962 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Tiempo de carga | 3 s |
| Pruebas de truncamiento | 0 en 48 (Vulkan), 0 en 48 (ROCm) |

Las mediciones se realizaron en un Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.0, una peticion a la vez, el 23-11-2026.

## Requisitos de hardware

- VRAM/GTT estimada: 18,5 GiB para el archivo de pesos; aproximadamente 20-21 GiB a 32K de contexto. La ejecucion con 131.072 tokens de contexto requiere memoria adicional no cuantificada en la model card.
- GPU recomendadas: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB, que es el hardware de referencia. No hay mediciones publicadas para GPUs NVIDIA ni para otras AMD.
- GPU de consumo: no hay datos sobre compatibilidad con RTX 4090 u otras GPUs de consumo; el modelo esta orientado a memoria unificada de gran capacidad.
- Opciones de despliegue: Super Roc (motor del autor, con comandos `superroc serve`), llama-server con build ROCmFPX (Vulkan o ROCm) y Lemonade. llama.cpp estandar no puede cargar el archivo por los tipos ggml 100-119.
- Latencia y throughput: ver tabla de benchmarks; 3 s de carga, 64,51 tok/s de decodificacion en Vulkan y 395 tok/s de prefill en ROCm.
- Nota de estabilidad: la variante hermana de 9B falla la prueba de truncamiento en Vulkan (8/48, 17 %); esta variante de 35B la supera en ambos backends.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-COHERENT (este) | 34,7 B totales / ~3 B activos | 131.072 | 64,51 tok/s Vulkan, 56,38 tok/s ROCm (Strix Halo) | Apache-2.0 | GGUF, 18,5 GiB |
| Ornith-1.5-35B-A3B (base) | 34,7 B / ~3 B activos | no disponible | no disponible | no disponible en la informacion | no disponible |
| Huihui-Ornith-1.5-35B-A3B-abliterated | 34,7 B / ~3 B activos | no disponible | no disponible | no disponible en la informacion | no disponible |
| PocketAiHub/Ornith-1.5-35B-A3B-Abliterated-GGUF (BF16) | 34,7 B / ~3 B activos | no disponible | no disponible | no disponible en la informacion | GGUF, fuente de esta cuantizacion |

No hay datos de benchmarks de calidad ni de rendimiento para los modelos base y abliterated en la informacion disponible, por lo que la comparativa se limita a la relacion de derivacion y al formato.

## Limitaciones y advertencias

- Requiere un build de llama.cpp con soporte ROCmFPX (tipos ggml 100-119); llama.cpp estandar falla al cargar el archivo con "invalid ggml type 101".
- Vision no soportada en este build, pese a la referencia a un archivo `mmproj` en el comando de ejemplo.
- Riesgo de bucles de repeticion: con los controles de repeticion por defecto (`repeat_penalty=1.0`, `dry_multiplier=0.0`), una decodificacion greedy puede entrar en un bucle sin fin en tareas agenticas; el autor recomienda `--repeat-penalty 1.05 --repeat-last-n 256`, con un coste medido de 7-11 % de throughput.
- DRY sampling corrompe tareas de checksum/hash: el autor midio DRY alterando un sha256 que el modelo debia reproducir; no debe usarse en ese tipo de trabajo.
- Modelo abliterated: la eliminacion de mecanismos de rechazo implica que puede generar contenido sensible sin filtros; el usuario es responsable de su uso y de cumplir la legislacion aplicable.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks de calidad publicados.
- Idiomas soportados: no disponibles.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion y aviso correspondientes; no obstante, el modelo deriva de un modelo base cuyas condiciones no se detallan en la informacion disponible.
- Mediciones limitadas a un unico hardware (Ryzen AI Max+ 395, 128 GB) y una peticion simultanea; el rendimiento en otros entornos no esta verificado.
- El autor declara explicitamente que el trabajo de abliteration y del modelo base no es suyo, sino de huihui-ai, PocketAiHub y ornith-ai.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-COHERENT-GGUF
- Modelo base (ornith-ai): https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Version abliterated (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Cuantizacion BF16 de origen (PocketAiHub): https://huggingface.co/PocketAiHub/Ornith-1.5-35B-A3B-Abliterated-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Perfil de Carlo Pasquale: https://github.com/charlie12345
- Perfil de Donato Capitella: https://github.com/kyuz0
