# gabxav/Qwen4-35B-A3B-Uncensored-W4A16-AutoRound

## Resumen

Qwen4-35B-A3B-Uncensored-W4A16-AutoRound es una cuantizacion de 4 bits (W4A16) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario gabxav. Se trata de un checkpoint derivado de la familia Qwen4 con arquitectura MoE (mixture of experts), en el que se han ablacionado las direcciones de rechazo en las capas 8 a 33 del modelo base, dando lugar a una variante "uncensored" o "abliterated". La cuantizacion emplea AutoRound con 200 iteraciones y formato compressed-tensors `pack-quantized`, pensada para servirse con vLLM.

El modelo resuelve el problema de desplegar una variante sin censura de Qwen4 en hardware de gama alta consumer, manteniendo velocidades de inferencia practicamente identicas a la cuantizacion estandar de referencia (ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound). La diferencia clave respecto a esa referencia es doble: el modelo base es la version abliterada y el conjunto de calibracion esta compuesto mayoritariamente por portugues de Brasil generado por el propio modelo, en lugar de texto web generico en ingles.

Aunque la nomenclatura del repositorio indica "35B-A3B", el recuento real de parametros en los tensores safetensors es de 6.440.814.743, un dato que conviene tener en cuenta al planificar el despliegue. El modelo soporta entrada de imagen y texto (pipeline image-text-to-text), dispone de modo de razonamiento con niveles de esfuerzo configurables y utiliza decodificacion especulativa mediante una capa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con DeltaNet, QSA indexer, hyper-connections y tabla N-gram (PLE/Engram) |
| Parametros totales | 6.440.814.743 (segun tensores safetensors); la nomenclatura del repo indica 35B-A3B |
| Parametros activos | no disponible (la nomenclatura sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de servicio); capacidad de KV de 150k tokens con 4 GB de cache |
| Tipos de cuantizacion | INT4 W4A16 (group 128, simetrica, AutoRound 200 iteraciones) para expertos enrutados, atencion y proyecciones DeltaNet; BF16 para routers, gates, normas, expertos compartidos y torre de vision; FP8 para tabla N-gram; INT4 para capa MTP |
| Idiomas soportados | Portugues (pt) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint BF16 OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de la familia Qwen4 con arquitectura MoE. La cuantizacion aplica AutoRound 0.17.0 sobre los expertos enrutados, la atencion y las proyecciones DeltaNet en INT4 con grupo de 128 y simetria, mientras que routers, gates, proyecciones `in_proj_a/b` de DeltaNet, el indexer QSA, las hyper-connections, los expertos compartidos, las normas y la torre de vision permanecen en BF16. La tabla N-gram (PLE/Engram) de 20.500 millones de entradas se conserva en FP8 con los bytes originales de Qwen, ya que la ablacion no toca la capa 1 donde reside esa tabla. La capa MTP se toma en INT4 del repositorio Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE, en version estandar no ablacionada; como solo genera borradores de tokens que el modelo principal verifica, no reintroduce rechazos.

El conjunto de calibracion consta de 256 secuencias de 2048 tokens: 130 filas con respuestas del propio modelo a 276 prompts sinteticos en portugues de Brasil (problemas aritmeticos, puzles logicos, explicaciones, chat casual, codigo, infraestructura y escritura, con bloques think generados a distintos niveles de `reasoning_effort`), 33 filas de respuestas a peticiones reales de un asistente de voz en portugues (no publicadas), 56 filas de NeelNanda/pile-10k y 37 filas de Wikipedia en portugues (20231101.pt). La cuantizacion tardo 106 minutos en una RTX 5090 con un pico de 100 GB de RAM de host, leyendo la tabla N-gram de 41 GB en BF16 mediante mmap en CPU sin cargarla en GPU. Se usaron AutoRound 0.17.0 y transformers 5.26.0.

## Capacidades

- Generacion de texto y razonamiento multi-paso con niveles de esfuerzo configurables mediante `reasoning_effort` (off, low, high, xhigh) en el chat template.
- Razonamiento aritmetico y resolucion de problemas verbales (tasas, tiempo, dinero, porcentajes) y puzles logicos.
- Generacion de codigo y respuestas sobre infraestructura.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con soporte de hasta 40 imagenes por prompt en la configuracion de vLLM indicada.
- Tool calling y function calling, con parser `qwen4` para tool calls y reasoning en vLLM.
- Decodificacion especulativa mediante capa MTP con `num_speculative_tokens` configurable.
- Capacidades multilingues en portugues e ingles.
- Modo sin censura: las direcciones de rechazo fueron ablacionadas en las capas 8 a 33, y en las pruebas del autor no rechazo ninguno de 40 prompts limite.
- Control de presupuesto de razonamiento mediante `thinking_token_budget` y `min_tokens`.

## Casos de uso

- Asistente de voz en portugues: el conjunto de calibracion incluye respuestas reales de un asistente de voz en portugues con definiciones de herramientas, por lo que el modelo esta ajustado para ese dominio y puede gestionar conversaciones multi-turno con tool calling.
- Atencion al cliente automatizada en portugues e ingles: la ventana de 131k tokens permite mantener contexto largo de conversacion y documentacion de producto, con latencia de primer token de 0,060 s en prompts cortos de tool calling.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines que requieran respuestas rapidas, con 316 tok/s de decodificacion en peticiones unicas de codigo.
- Razonamiento aritmetico y financiero: resolvio 6 de 6 repeticiones del problema de llenado de tanque y 6 de 6 del puzle de las cinco casas en las pruebas del autor, adecuado para calculos con tasas, descuentos y porcentajes.
- Procesamiento de documentos con imagenes: al aceptar hasta 40 imagenes por prompt, sirve para extraccion de informacion de capturas, formularios o graficos en flujos documentales.
- Despliegue en hardware consumer de gama alta: con 20,6 GiB de pesos en VRAM y unos 27,3 GB de proceso total con 4 GB de KV, cabe en una GPU de 32 GB como la RTX 5090, lo que permite prototipado local de un MoE cuantizado.
- Investigacion sobre alineacion y censura: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin rechazo y comparar con la version estandar en experimentos controlados.

## Benchmarks y rendimiento

Los datos disponibles son pruebas de humo del autor sobre una RTX 5090 con la misma imagen de vLLM, comparando con ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound. El propio autor advierte que las muestras son pequenas y no deben leerse como benchmarks formales.

| Metrica | AutoRound estandar | Este modelo |
|---|---:|---:|
| TTFT, prompt corto de tool calling (~2,4k tokens) | 0,060 s | 0,060 s |
| TTFT, reasoning low (p90) | 0,188 s (0,381) | 0,129 s (0,296) |
| Prefill, 60k tokens | 18.177 tok/s | 18.155 tok/s |
| Decodificacion, peticion unica (codigo / prosa) | 319 / 267 tok/s | 316 / 264 tok/s |
| Decodificacion tras 90k de contexto | 284 tok/s | 284 tok/s |
| 5 peticiones concurrentes, agregado | 959 tok/s | 1.002 tok/s |

| Prueba de razonamiento (3 ejecuciones a low y xhigh) | AutoRound estandar | Este modelo |
|---|---:|---:|
| Problema de llenado de tanque (respuesta 14:30) | 3/6 | 6/6 (una con respuesta final correcta pero desarrollo inconsistente) |
| Puzle logico de cinco casas (ambos ordenes) | 5/6 | 6/6 |
| Pregunta de descuento en portugues (R$ 34,50) | 6/6 | 5/6 (una ejecucion low dio R$ 35,00 tras 34 tokens de razonamiento) |

El autor senala que entre los dos modelos cambiaron simultaneamente el modelo base (ablacionado) y la calibracion (portugues, autogenerada), por lo que la prueba no permite atribuir la diferencia a uno u otro factor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos en inferencia: 20,6 GiB con la cuantizacion W4A16.
- Proceso completo con 4 GB de cache KV: aproximadamente 27,3 GB, cabe en una GPU de 32 GB.
- Capacidad de KV: 150.000 tokens con esa configuracion.
- GPU probada: RTX 5090 (32 GB). Para una GPU de 24 GB existe un lanzamiento con KV reducido en el repositorio de ultimaterex, no probado con este checkpoint.
- Almacenamiento: la tabla N-gram de 41 GB en BF16 se lee desde NVMe mediante `disk_offload` de vLLM y nunca se carga en GPU; el repositorio ocupa 42,3 GB.
- Tiempo de carga: aproximadamente 1 minuto con disco caliente.
- Despliegue: vLLM con la imagen day-0 `vllm/vllm-openai:qwen4` (el soporte de Qwen4 no estaba en una release estable en el momento de publicacion), con `--trust-remote-code`, `--enable-prefix-caching`, parser de tool calls y reasoning `qwen4`, y configuracion especulativa MTP.
- Throughput observado: 316 tok/s de decodificacion en peticion unica y 1.002 tok/s agregados con 5 peticiones concurrentes en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (gabxav) | 6.440.814.743 segun safetensors | 131.072 tokens | W4A16 AutoRound, calibracion en portugues, base abliterado | Apache 2.0 | Sin rechazos en 40 prompts limite segun el autor |
| ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound | no disponible | no disponible | W4A16 AutoRound, calibracion estandar | Apache 2.0 | Referencia de velocidad y layout; base no ablacionada |
| Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE | no disponible | no disponible | W4A16 con tabla PLE en FP8 | no disponible | Fuente de la capa MTP usada aqui |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | BF16 | no disponible | Modelo base abliterado en capas 8 a 33 |

## Limitaciones y advertencias

- La ablacion de rechazos en las capas 8 a 33 elimina los mecanismos de negativa del modelo, lo que implica que puede generar contenido inapropiado, danino o ilegal sin filtro; no es apto para aplicaciones orientadas al publico sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo de razonamiento extendido no lo elimina y puede aumentar la latencia.
- El conjunto de calibracion esta sesgado hacia portugues de Brasil y hacia las respuestas del propio modelo, lo que puede degradar el rendimiento en otros idiomas o dominios respecto a una calibracion generica.
- Los idiomas declarados son solo portugues e ingles; el rendimiento en castellano u otras lenguas no esta verificado.
- Las pruebas de razonamiento y rechazo del autor son muestras muy pequenas (3 a 6 ejecuciones por prueba) y no constituyen evidencia estadistica solida.
- El soporte de Qwen4 en vLLM requiere una imagen day-0 y `--trust-remote-code` para los archivos de tokenizer y processor del repositorio base; conviene auditar esos archivos antes de desplegar en produccion.
- La discrepancia entre el nombre "35B-A3B" y los 6.440.814.743 parametros reales de los tensores safetensors debe tenerse en cuenta al estimar requisitos y al comparar con otros modelos.
- La configuracion de 24 GB de VRAM no ha sido probada con este checkpoint.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterated puede conllevar obligaciones legales o de moderacion adicionales segun la jurisdiccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gabxav/Qwen4-35B-A3B-Uncensored-W4A16-AutoRound
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Cuantizacion de referencia: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound
- Fuente de la capa MTP: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
- Licencia del modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Dataset de calibracion: https://huggingface.co/datasets/NeelNanda/pile-10k
- Dataset de calibracion: https://huggingface.co/datasets/wikimedia/wikipedia
- Issue de vLLM sobre soporte Qwen4: https://github.com/vllm-project/vllm/issues/71659
