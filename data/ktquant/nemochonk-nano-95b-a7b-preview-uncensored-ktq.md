# ktquant/nemochonk-nano-95B-a7b-preview-uncensored-ktq

## Resumen
NemoChonk-Nano-95B-A7B-Uncensored en formato KTQ-v1 es una recuantizacion comunitaria, desarrollada por ktquant, del checkpoint OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored. Se trata de un modelo Mixture-of-Experts de aproximadamente 95.000 millones de parametros totales con unos 7.000 millones activos por token, orientado a tareas de imagen-texto (image-text-to-text) y con una torre de vision Pixtral en BF16. El autor distribuye cuatro builds trellis-coded MXFP4 (denominados HEPH) optimizados para el runtime radiance sobre GPU AMD RDNA 4 (`gfx1201`), lo que convierte esta ficha en un caso de uso muy especifico para despliegues ROCm en hardware AMD.

La relevancia practica del checkpoint radica en el equilibrio entre tamano y fidelidad: los cuatro ficheros (`m382`, `m357`, `m332` y `m313`) caben al 100 % en VRAM en configuraciones de dos tarjetas de 32 GiB con tensor parallelism 2, manteniendo capacidades de KV FP8 superiores al millon de tokens. El paquete incluye ademas una cabeza borrador MTP (multi-token prediction) de 98.304 filas en 2 bits, pensada para acelerar la decodificacion.

El modelo deriva de una variante "abliterated" y "uncensored", es decir, con los mecanismos de rechazo suavizados o eliminados en el ajuste. La licencia declarada es `mistral-5-ecosystem-open-weight-license`, lo que obliga a revisar con detalle las condiciones de uso comercial antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de tipo transformer, con torre de vision Pixtral en BF16 y cabeza borrador MTP en 2 bits |
| Parametros totales | Aproximadamente 95B (denominacion 95B-A7B del checkpoint base) |
| Parametros activos | Aproximadamente 7B (denominacion A7B) |
| Longitud de contexto | No disponible (el checkpoint permite mas de 1M de tokens de KV en cache FP8 con TP2; capacidad nominal de contexto no indicada) |
| Tipos de cuantizacion | MXFP4 trellis-coded (KTQ-v1, HEPH) en los expertos enrutados; otros componentes en BF16/8 bits segun el fichero; variantes m382, m357, m332 y m313 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Formato propio KTQ (radiance / ktq-v1), consumido por el runtime radiance y el plugin radiance-ktq |

Tabla de builds disponibles:

| Fichero | Tamano exacto | Pesos por tarjeta (TP2) | Capacidad KV FP8 (TP2) | Uso recomendado |
|---|---:|---:|---:|---|
| m382 | 50,56 GiB (54,29 GB) | 23,1 GiB | 1,10M | Maxima calidad (-17,7 % de KL frente a h406) |
| m357 | 47,93 GiB (51,47 GB) | 21,8 GiB | 1,32M | Mejor equilibrio general (-19,8 % de KL frente a h382) |
| m332 | 45,31 GiB (48,65 GB) | 20,5 GiB | 1,54M | Mas VRAM para contexto multisession |
| m313 | 43,34 GiB (46,54 GB) | 19,5 GiB | 1,70M | Maximo margen de VRAM en 2x 32 GiB |

## Arquitectura y entrenamiento
El modelo base es un MoE de aproximadamente 95.000 millones de parametros totales con unos 7.000 millones activos por token, combinado con una torre de vision Pixtral que se mantiene en BF16 durante la inferencia. Sobre esa base, ktquant aplica una cuantizacion propietaria KTQ-v1 con codificacion trellis sobre MXFP4 (HEPH), que comprime los expertos enrutados manteniendo las escalas incluidas en el conteo de bits por peso. La model card indica que estos builds sustituyen a los anteriores `h382` y `h406`, con mejor fidelidad al checkpoint original y mayor velocidad de decodificacion a igual tamano.

El checkpoint incorpora una cabeza borrador MTP de 98.304 filas en 2 bits para decodificacion especulativa (multi-token prediction), integrada en el runtime radiance. La evaluacion de calidad se realiza contra una referencia golden nativa en MXFP4 de 58,80 GiB generada desde el checkpoint OpenUncensored original, midiendo divergencia KL sobre vocabulario completo de 262.144 tokens con cache KV en BF16 exacto y `tp-wire: exact`. No se proporcionan datos sobre el dataset de preentrenamiento, numero de tokens, composicion ni sobre procesos de RLHF o DPO del modelo base; el ajuste "abliterated/uncensored" sugiere que se elimino o suavizo el rechazo mediante tecnicas de abliteration, aunque el detalle tecnico no esta documentado en la informacion disponible.

Herramientas y dependencias obligatorias indicadas por el autor: `stilldeadcode/radiance:2.13.0` y el plugin `radiance-ktq` version `ktq-2.13.0-r0.7.10` o superior (recomendada `ktq-2.13.0-r0.7.13`).

## Capacidades
- Generacion de texto multimodelo (image-text-to-text): el modelo acepta imagenes y texto, gracias a la torre Pixtral en BF16.
- Razonamiento y conversacion de multiples turnos con ventanas de contexto superiores al millon de tokens efectivos en cache KV FP8 (TP2).
- Capacidad de borrador especulativo mediante la cabeza MTP integrada, orientada a reducir latencia de decodificacion.
- Variante "uncensored/abliterated", es decir, sin los filtros de rechazo habituales del modelo original.
- Compatibilidad con el runtime radiance y ROCm sobre AMD RDNA 4 (`gfx1201`), con soporte de tensor parallelism 2.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible (no documentado en la informacion proporcionada).
- Idiomas: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso
- Analisis visual de documentos en AMD RDNA 4: el modelo combina torre de vision Pixtral con un MoE grande, y con `m382` en 2x 32 GiB permite procesar imagenes con contexto largo en un entorno ROCm sin depender de CUDA.
- Asistentes conversacionales de contexto extendido: la capacidad de KV FP8 superior a 1M de tokens en TP2 permitira mantener historiales largos y documentos completos en una misma sesion, siempre que se use un fichero con mayor margen de VRAM como `m332` o `m313`.
- Investigacion en seguridad y alineacion: la naturaleza abliterada del checkpoint lo hace util como objeto de estudio para comparar comportamientos con y sin filtros de rechazo, y para evaluar la eficacia de las tecnicas de abliteration.
- Generacion aumentada por recuperacion multimodal: el modelo puede procesar imagenes y texto recuperado de una base vectorial, integrandolo en un pipeline RAG que tambien maneje capturas y figuras.
- Evaluacion de cuantizaciones: la model card publica metricas de KL frente a la referencia nativa MXFP4, lo que permite usar estos ficheros como caso de estudio reproducible para comparar tecnicas trellis-coded frente a cuantizaciones tradicionales (por ejemplo `uncensored-iq8r-rtn`).
- Despliegue en laboratorios con hardware AMD: al estar optimizado para RDNA 4 (`gfx1201`), encaja en equipos de investigacion con dos tarjetas de 32 GiB que no dispongan de GPUs NVIDIA de clase H100 o A100.
- Generacion especulativa de alta velocidad: la cabeza MTP de 98.304 filas en 2 bits permite acelerar la decodificacion en cargas de texto largo donde el cuello de botella es la latencia por token.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de cuantizacion (divergencia KL frente a una referencia nativa MXFP4), que se reproducen a continuacion.

Calidad sobre `wikitext-2-raw-v1` (292.285 posiciones, 488 documentos, KV BF16, `tp-wire: exact`):

| Modelo | Tamano exacto | KLD medio | Delta frente a ref | Top-1 | PPL (ratio) |
|---|---:|---:|---:|---:|---:|
| Referencia nativa MXFP4 | 58,80 GiB | 0,000000 | +0,000000 | 100,00 % | 7,8144 (1,0000x) |
| `uncensored-iq8r-rtn` | 55,02 GiB | 0,005128 | +0,005128 | 96,75 % | 7,8159 (1,0001x) |
| `ktq-v1-m382` (HEPH) | 50,56 GiB | 0,005943 | +0,005943 | 96,64 % | 7,8242 (1,0013x) |
| `ktq-v1-h406` (legado) | 53,07 GiB | 0,007219 | +0,007219 | 96,16 % | 7,8300 (1,0019x) |
| `ktq-v1-m357` (HEPH) | 47,93 GiB | 0,008212 | +0,008212 | 96,10 % | 7,8384 (1,0031x) |
| `ktq-v1-h382` (legado) | 50,70 GiB | 0,010238 | +0,010238 | 95,56 % | 7,8540 (1,0049x) |
| `ktq-v1-m332` (HEPH) | 45,31 GiB | 0,011633 | +0,011633 | 95,34 % | 7,8673 (1,0068x) |
| `ktq-v1-m313` (HEPH) | 43,34 GiB | 0,014949 | +0,014949 | 94,75 % | 7,8890 (1,0095x) |

Calidad sobre `eval160_v2_4k` (250.364 posiciones, 160 documentos, 39 fuentes, KV BF16, `tp-wire: exact`):

| Modelo | Tamano exacto | KLD medio (39 fuentes) | Top-1 | PPL (ratio) | KLD 34 fuentes limpias (Top-1) |
|---|---:|---:|---:|---:|---:|
| Referencia nativa MXFP4 | 58,80 GiB | 0,000000 | 100,00 % | 4,9590 (1,0000x) | 0,000000 (100,00 %) |
| `ktq-v1-m382` (HEPH) | 50,56 GiB | 0,020565 | 96,80 % | 4,9630 (1,0008x) | 0,006785 (97,39 %) |
| `ktq-v1-m357` (HEPH) | 47,93 GiB | 0,025147 | 96,35 % | 4,9941 (1,0071x) | 0,008989 (96,97 %) |
| `ktq-v1-m332` (HEPH) | 45,31 GiB | 0,029686 | 95,82 % | 5,0015 (1,0086x) | 0,012473 (96,47 %) |
| `ktq-v1-m313` (HEPH) | 43,34 GiB | 0,035222 | 95,29 % | 4,9935 (1,0070x) | 0,016008 (95,95 %) |

Nota del autor: las tablas de KL se midieron con KV BF16 exacto y `tp-wire: exact`. La configuracion recomendada para velocidad usa KV FP8 y el wire comprimido `wht6`. En textos largos, `wht6` incremento el KL de `m332` en un 26 % (de 0,0043 a 0,0055), aproximadamente lo mismo que bajar al siguiente fichero de menor tamano. Para maxima calidad se recomienda `tp-wire: exact`, a costa de un 5 a 8 % de lentitud en prompts con PCIe 4.0 x16.

## Requisitos de hardware
- Diseno objetivo: GPU AMD RDNA 4 (`gfx1201`) con ROCm y el runtime radiance `stilldeadcode/radiance:2.13.0` mas el plugin `radiance-ktq` `ktq-2.13.0-r0.7.10` o superior.
- VRAM recomendada: 2x 32 GiB en TP2 para caber al 100 % en VRAM. Los pesos por tarjeta oscilan entre 19,5 GiB (`m313`) y 23,1 GiB (`m382`), dejando margen para cache KV FP8 de 1,10M a 1,70M tokens.
- Torre de vision Pixtral: se mantiene en BF16 y el autor indica que se aloja en RAM de host fijada (pinned host RAM). No se especifica el tamano exacto de esa reserva.
- Cabeza MTP: se incluye en los ficheros y ocupa el espacio de 98.304 filas en 2 bits.
- GPU consumer: no disponible para NVIDIA; el runtime radiance no esta orientado a CUDA. No se indica soporte para tarjetas AMD de gama consumer RDNA 4.
- Latencia y throughput: el autor menciona que `tp-wire: exact` ralentiza los prompts un 5-8 % frente al wire `wht6` con PCIe 4.0 x16; no se publican cifras de tokens por segundo.
- Opciones de despliegue: radiance (runtime oficial). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Calidad (KLD vs ref) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Referencia nativa MXFP4 (`OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`) | 58,80 GiB | No disponible | 0,000000 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| `uncensored-iq8r-rtn` | 55,02 GiB | No disponible | 0,005128 (wikitext) | no disponible | en la misma comparativa del autor |
| `ktq-v1-h406` (legado) | 53,07 GiB | No disponible | 0,007219 (wikitext) | no disponible | sustituido por los builds HEPH |
| `ktq-v1-h382` (legado) | 50,70 GiB | No disponible | 0,010238 (wikitext) | no disponible | sustituido por los builds HEPH |
| `ktq-v1-m382` (este modelo) | 50,56 GiB | >1M tokens KV FP8 (TP2) | 0,005943 (wikitext) | mistral-5-ecosystem-open-weight-license | Hugging Face |

No se dispone de comparacion frente a otros modelos de la misma categoria (MoE de ~95B con vision) fuera de los propios builds del autor. No disponible.

## Limitaciones y advertencias
- Variante "uncensored/abliterated": los filtros de rechazo estan suavizados o eliminados, lo que implica riesgo elevado de generar contenido dañino, sesgado o inapropiado. Requiere politicas de moderacion adicionales en cualquier despliegue real.
- Riesgo de alucinacion: como todo modelo generativo de gran tamano, especialmente en contextos multimodales, la fidelidad factual no esta garantizada por la cuantizacion; el autor reporta degradacion de KL creciente a medida que baja el tamano del fichero (`m313` es el mas degradado).
- Calidad de la cuantizacion: `m313` presenta un KLD medio de 0,014949 frente a la referencia en wikitext y un 94,75 % de top-1, lo que puede suponer perdida perceptible en tareas sensibles.
- Wire comprimido `wht6`: el propio autor advierte que en textos largos incrementa el KL hasta un 26 % en `m332`, equiparable a bajar un nivel de fichero.
- Dependencia estricta de software: requiere radiance 2.13.0 y `radiance-ktq` 2.13.0-r0.7.10 o superior; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Hardware: soporte limitado a GPU AMD RDNA 4 con ROCm; no hay datos para NVIDIA ni para GPUs consumer.
- Licencia: `mistral-5-ecosystem-open-weight-license` con etiqueta `license: other`; es imprescindible revisar las condiciones (atribucion, restricciones comerciales, uso aceptable) antes de un despliegue en produccion, sobre todo por la naturaleza uncensored del modelo.
- Idiomas: no disponibles; no se confirma cobertura multilingue.
- Longitud de contexto nominal: no disponible; la cifra de mas de 1M se refiere a capacidad de cache KV FP8, no al limite de contexto entrenado.
- Inexistencia de benchmarks de tareas (MMLU, HumanEval, etc.): no se puede comparar su rendimiento funcional con otros modelos solo con los datos publicados.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ktquant/nemochonk-nano-95B-a7b-preview-uncensored-ktq
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Runtime radiance (repositorio): https://codeberg.org/StillDeadcode/radiance
- Releases del plugin radiance-ktq: https://git.stilldeadco.de/ktquant/radiance-ktq/releases/tag/ktq-2.13.0-r0.7.13
