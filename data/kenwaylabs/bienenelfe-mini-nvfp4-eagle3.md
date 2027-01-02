# kenwaylabs/Bienenelfe-Mini-NVFP4-EAGLE3

## Resumen

Bienenelfe-Mini-NVFP4-EAGLE3 es un modelo auxiliar de decodificacion especulativa (drafter) desarrollado por kenwaylabs para acelerar la inferencia de su modelo principal Bienenelfe-Mini-NVFP4. Implementa el metodo EAGLE-3 y predice hasta 3 tokens por delante, que el modelo principal verifica antes de aceptarlos, de modo que la calidad de las respuestas se mantiene intacta. No es un modelo de chat autonomo: solo funciona en combinacion con Bienenelfe-Mini-NVFP4 bajo vLLM.

Con 197.184.384 parametros y un unico archivo de pesos de 395 MB, el drafter aporta una mejora de velocidad de hasta 1,37x con un solo usuario y prompts cortos en una RTX 3090, segun las mediciones del autor. En cargas con muchos usuarios concurrentes (128 o mas) la ganancia practicamente desaparece (1,01x), por lo que su utilidad esta acotada a escenarios de baja concurrencia.

La version 3, publicada el 31 de diciembre de 2026, se reentreno con 20.169 conversaciones largas y limita su atencion a los ultimos 2.048 tokens, corrigiendo la regresion de la version 1 con prompts largos (0,79x con 32.000 tokens) y mejorando en torno a un 1,5 % a la version 2 con prompts cortos. El modelo se distribuye con licencia Apache 2.0 y solo cubre aleman e ingles, en linea con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa EAGLE-3 (modelo auxiliar sobre transformer) |
| Parametros totales | 197.184.384 |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens (ventana de atencion efectiva del drafter en la version 3) |
| Tipos de cuantizacion | no disponible (el drafter se distribuye en pesos de 395 MB; no se detalla el esquema de cuantizacion) |
| Idiomas soportados | aleman, ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un unico archivo de 395 MB; repo total de 1,2 GB) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en EAGLE-3. Su funcion es proponer hasta 3 tokens candidatos por paso, que el modelo principal Bienenelfe-Mini-NVFP4 valida; el modelo principal sigue siendo el que decide, por lo que no se introduce perdida medible de calidad (diferencia de -0,1 puntos porcentuales sobre 1.060 preguntas con 8 respuestas cada una, intervalo de confianza del 95 % de [-0,6, +0,3]). El drafter se integra en vLLM mediante el backend de especulacion con `method: eagle3`, `num_speculative_tokens: 3` y muestreo probabilistico.

La version 3 se entreno adicionalmente con 20.169 conversaciones largas y atiende unicamente a los ultimos 2.048 tokens. Ese cambio corrigio el comportamiento de la version 1, que hacia al modelo principal mas lento con prompts largos (0,79x con 32.000 tokens y un usuario) porque el drafter procesaba todo el texto a la vez; la version 2 ya mejoraba la version 1 pero era aproximadamente un 1,5 % mas lenta que la version 3 en prompts cortos. Con prompts de 32.000 tokens, la tasa de acierto del primer token propuesto sube al 40 % aproximadamente (frente al 20 % de la version 1), aunque sigue por debajo del 50 % que se obtiene con prompts cortos.

## Capacidades

- Decodificacion especulativa para el modelo Bienenelfe-Mini-NVFP4: predice hasta 3 tokens por adelantado que el modelo principal verifica.
- Ajuste dinamico del numero de tokens especulativos segun el tamano de lote: 3 para 1-2 usuarios, 2 para 3-16 usuarios y 1 para 17 o mas, configurable en vLLM y gestionado automaticamente por el servidor en ejecucion.
- No admite tool calling, function calling ni comportamiento de agente por si mismo: esas capacidades residen en el modelo principal.
- No soporta vision, audio ni-generation multimodal.
- No dispone de modo de razonamiento propio; el parser de razonamiento y de tool calls (`bienenelfe1`) asociado se configura a nivel del servidor para el modelo principal.
- Idiomas: aleman e ingles, heredados del modelo base.

## Casos de uso

- Asistentes de chat individuales con prompts cortos: con un solo usuario, el drafter eleva la velocidad de 227 a 312 tokens/s en una RTX 3090 (1,37x), el escenario que el autor identifica como el de mayor ganancia.
- Resolucion de problemas matematicos en produccion de baja concurrencia: con prompts de tipo problema de matematicas, la velocidad pasa de 230 a 377 tokens/s (1,64x), adecuado para aplicaciones interactivas de un solo usuario o pequenas oficinas.
- Traduccion aleman-ingles en tiempo real: con prompts de traduccion el rendimiento sube de 229 a 329 tokens/s (1,44x), util para herramientas internas con pocos usuarios simultaneos.
- Generacion de respuestas con fuentes o documentos de referencia (preguntas con fuentes): la velocidad sube de 221 a 333 tokens/s (1,51x), escenario relevante para asistentes de conocimiento con un usuario por GPU.
- Servicios de resinmenes o resumen de texto con baja concurrencia: el drafter aporta una mejora de 1,21x (218 a 264 tokens/s), util para procesar documentacion en lotes pequenos interactivos.
- Demos y prototipos en una unica GPU consumer RTX 3090: el drafter cabe en 395 MB de VRAM y ofrece mejoras visibles en percepcion de fluidez para usuarios individuales de habla alemana o inglesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del drafter de forma independiente; la card proporciona mediciones de velocidad y una prueba de degradacion de calidad. Se recogen a continuacion.

Rendimiento en una RTX 3090 (limite de 240 W por tarjeta), tokens/s del servidor completo:

| Usuarios simultaneos | Sin drafter | Con drafter | Aceleracion | Primer token |
|---|---|---|---|---|
| 1 | 227 | 312 | 1,37x | 18 ms -> 22 ms |
| 8 | 1.384 | 1.596 | 1,15x | 26 ms -> 39 ms |
| 32 | 3.264 | 3.476 | 1,06x | 40 ms -> 56 ms |
| 128 | 6.319 | 6.398 | 1,01x | 77 ms -> 114 ms |
| 256 (2x 3090) | 12.680 | 12.848 | 1,01x | 76 ms -> 114 ms |
| 1 (prompt de 4.000 tokens) | 212 | 237 | 1,12x | 164 ms -> 164 ms |
| 8 (prompt de 4.000 tokens) | 1.039 | 1.047 | 1,01x | 157 ms -> 177 ms |
| 1 (prompt de 32.000 tokens) | 135 | 142 | 1,05x | 1,6 s -> 1,7 s |
| 8 (prompt de 32.000 tokens) | 263 | 271 | 1,03x | 1,7 s -> 1,8 s |

Aceleracion con un usuario en una tarjeta, segun el tipo de prompt:

| Tipo de prompt | Sin drafter | Con drafter | Aceleracion |
|---|---|---|---|
| Problemas de matematicas | 230 | 377 | 1,64x |
| Preguntas con fuentes | 221 | 333 | 1,51x |
| Traduccion aleman-ingles | 229 | 329 | 1,44x |
| Chat mixto en ingles | 230 | 311 | 1,35x |
| Preguntas cortas | 231 | 309 | 1,34x |
| Chat mixto en aleman | 230 | 302 | 1,31x |
| Resumenes | 218 | 264 | 1,21x |

Pruebas de calidad (1.060 preguntas, 8 respuestas cada una, extraidas de MMLU-Pro, MMLU-ProX en aleman, GSM8K y MGS):

| Modo | Sin drafter (%) | Con drafter (%) | Diferencia [IC 95 %] |
|---|---|---|---|
| Razonamiento (`medium`) | 76,0 | 76,2 | +0,2 [-0,4, +0,8] |
| Sin razonamiento | 66,0 | 65,6 | -0,4 [-1,2, +0,4] |
| Ambas | 71,0 | 70,9 | -0,1 [-0,6, +0,3] |

Notas de medicion del autor: los prompts provienen de Spec-Bench y MT-Bench-DE (ajenos a las fuentes de entrenamiento del drafter; una de 560 preguntas se descarto por solaparse); los promedios se calculan sobre cuatro ejecuciones (dos para prompts de 4k y 32k); las ejecuciones repetidas con prompts cortos difieren hasta un 6 %; con 128 usuarios en una tarjeta los rangos con y sin drafter se solapan.

## Requisitos de hardware

- VRAM adicional: 395 MB por el archivo de pesos del drafter, que debe caber en la misma GPU que el modelo principal.
- Reduccion de KV cache: alrededor de 0,75 millones de tokens frente a 2,19 millones en una tarjeta de 24 GB; la mayor parte de esa reduccion se debe a los CUDA graphs que vLLM registra para cada numero de tokens especulativos.
- Hardware probado: unicamente dos RTX 3090 con `aleph-alpha-inference>=4` y vLLM con `VLLM_KV_CACHE_LAYOUT=BLNHC`, `--moe-backend marlin` y `--kv-cache-dtype fp8`. Otros GPUs y versiones pueden comportarse de forma distinta.
- Encaje en GPU consumer: si, probado en RTX 3090 (24 GB), siempre que el modelo principal Bienenelfe-Mini-NVFP4 tambien quepa con la configuracion indicada.
- Opciones de despliegue: vLLM (unica opcion documentada por el autor); no se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia: el primer token aumenta de 18 a 22 ms con un usuario y de 77 a 114 ms con 128 usuarios; throughput de 312 tokens/s con un usuario en RTX 3090 con prompts cortos.
- Requisito critico de configuracion: `--kv-cache-dtype fp8` debe mantenerse; con KV cache en BF16 el modelo principal alcanzo solo el 30 % de su velocidad con 128 usuarios en RTX 3090, incluso sin drafter. Sin `VLLM_KV_CACHE_LAYOUT=BLNHC` el servidor arranca lento o agota la memoria.

## Comparativa con modelos similares

No se dispone de datos publicados comparables de otros drafters EAGLE-3 para el modelo Bienenelfe-Mini-NVFP4 en la informacion proporcionada. La comparativa natural es contra el propio modelo base y sus versiones anteriores del drafter.

| Modelo | Parametros | Contexto | Aceleracion maxima (1 usuario) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bienenelfe-Mini-NVFP4-EAGLE3 (este) | 197.184.384 | 2.048 tokens de atencion del drafter | 1,37x (1,64x en matematicas) | apache-2.0 | Hugging Face (kenwaylabs) |
| Bienenelfe-Mini-NVFP4 (modelo base, sin drafter) | no disponible en esta ficha | no disponible en esta ficha | 1,00x (referencia) | no disponible en esta ficha | Hugging Face (kenwaylabs) |
| EAGLE3 v1 (version historica) | no disponible | no disponible | Regresion a 0,79x con 32k tokens | apache-2.0 | Historial de versiones de esta pagina |
| EAGLE3 v2 (version historica) | no disponible | no disponible | ~1,5 % mas lenta que v3 en prompts cortos | apache-2.0 | Historial de versiones de esta pagina |

## Limitaciones y advertencias

- Solo funciona junto con Bienenelfe-Mini-NVFP4: no es un modelo autonomo de chat ni de generacion de texto.
- Concurrencia alta: con 128 usuarios en una tarjeta la aceleracion es indistinguible de la ausencia de drafter (1,01x); con 256 usuarios en dos tarjetas ocurre lo mismo.
- Prompts largos: con 32.000 tokens y un usuario la aceleracion baja a 1,05x; la tasa de acierto del primer token propuesto es de aproximadamente el 40 % frente a cerca del 50 % en prompts cortos.
- Coste de memoria: consume 395 MB de VRAM y reduce la KV cache disponible de 2,19 a 0,75 millones de tokens en una tarjeta de 24 GB, mayoritariamente por los CUDA graphs de vLLM.
- Penalizacion de latencia inicial: el primer token llega mas tarde (22 frente a 18 ms con un usuario; 114 frente a 77 ms con 128).
- Validacion limitada: solo probado en RTX 3090 y con la version de motor indicada; otros entornos pueden mostrar comportamientos distintos o requerir configuracion adicional.
- Requisitos de configuracion estrictos: sin `VLLM_KV_CACHE_LAYOUT=BLNHC` el arranque falla o es lento; con KV cache en BF16 el rendimiento cae drasticamente.
- Cobertura linguistica limitada a aleman e ingles; no se han publicado evaluaciones en castellano.
- Riesgo de alucinacion: el modelo principal valida cada token propuesto, por lo que no se observa degradacion medible de calidad en las pruebas del autor (diferencia de -0,1 puntos porcentuales), pero no se han publicado evaluaciones independientes.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales documentadas; no se detalla si el modelo base impone condiciones distintas.
- Mediciones del propio autor, no auditadas externamente; las ejecuciones repetidas varian hasta un 6 % en prompts cortos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenwaylabs/Bienenelfe-Mini-NVFP4-EAGLE3
- Modelo base: https://huggingface.co/kenwaylabs/Bienenelfe-Mini-NVFP4
- Seccion de velocidad del modelo base: https://huggingface.co/kenwaylabs/Bienenelfe-Mini-NVFP4#speed
