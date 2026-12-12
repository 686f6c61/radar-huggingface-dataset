# gostar77/qwen4-35b-a3b-iq5r-df2-radiance

## Resumen

Qwen4-35B-A3B IQ5R es una cuantización de 5 bits del modelo multimodal Qwen4-35B-A3B de Qwen (Alibaba), empaquetada en contenedores `.rad` para el motor de inferencia radiance, orientado a GPUs AMD con arquitectura RDNA4 y ROCm. El trabajo lo publica el usuario gostar77 y combina GPTQ con códigos trellis (TCQ-16) sobre los expertos enrutados, manteniendo la tabla PLE en BF16 completo. Se distribuye en dos variantes que comparten pesos idénticos y difieren solo en el drafter: MTP nativo de Qwen y DFlash2 de RadixArk.

El modelo base es un MoE multimodal de 35.000 millones de parámetros totales y 3.000 millones activos, con ventana de contexto de 262.144 tokens (entrenado hasta 1M). La cuantización reduce el peso en GPU a unos 25 GiB por fichero, ya que 38,15 GiB de la tabla PLE se leen desde RAM del host, lo que permite ejecutarlo en hardware de consumo de gama alta con suficiente memoria de sistema.

La relevancia de esta ficha es doble: por un lado documenta una cuantización de muy baja pérdida (KL medio de 0,1648 frente a BF16), y por otro expone el ecosistema radiance/ROCm para modelos MoE grandes en GPUs AMD, un nicho con escasa cobertura. El repo tiene 8 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención, GatedDeltaNet (GDN), shared expert y hyper-connections; torre de visión incluida |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | 262.144+ tokens (entrenado a 1M) |
| Tipos de cuantizacion | IQ5R: expertos enrutados a 5 bits (TCQ-16, codebook `mad`, FWHT-128, escalas f32 por fila, GPTQ contra Hessianos por experto, tcq_gain 1.16); trunk en int8 rotado (FWHT-128, escala bf16 por fila y 128 de K); router, hyper-connections, norms, gates GDN, embedding, tabla PLE y torre de visión en BF16; sin FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (radiance); dos ficheros: `qwen4-35b-a3b-iq5r-mtp.rad` (63,64 GiB) y `qwen4-35b-a3b-iq5r-df2.rad` (63,31 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos por token, que incorpora atención estándar, capas GatedDeltaNet (GDN) y mecanismos de hyper-connection (`hc_down/up/inject/norm`) en la residual. Incluye un shared expert, tabla PLE (n-gram) y torre de visión, lo que lo convierte en un modelo image-text-to-text. El contexto nativo es de 262.144 tokens, con entrenamiento hasta 1M.

La cuantización IQ5R se construye con GPTQ calibrado sobre generaciones del propio modelo, aplicando códigos trellis TCQ-16 con codebook `mad` y transformada FWHT-128 sobre los expertos enrutados (20,16 GiB, 5,375 bits por peso con escalas). El trunk (atención, GDN, shared expert y lm_head) se cuantiza a int8 rotado con GPTQ donde existe Hessiano y RTN con búsqueda de escala en el resto; las activaciones también son int8. Se preservan en BF16 el router, las hyper-connections, todas las normas, las puertas y convolución de GDN, el embedding de tokens, la tabla PLE (38,15 GiB, leída desde RAM del host) y la torre de visión. No se usa FP8 en ningún punto.

Los dos ficheros difieren únicamente en el drafter de decodificación especulativa: la variante `-mtp` usa el bloque MTP nativo de Qwen con los pesos actualizados el 2026-12-07 (commit `e45bb952`), con proyecciones de entrada, router, normas y hyper-connections en BF16, atención/shared expert/expertos enrutados en int8 RTN con FWHT-128, y una copia de 2 bits de la cabeza que preselecciona 8 candidatos y los reordena contra la cabeza int8. La variante `-df2` integra el drafter RadixArk DFlash2 (`block_size=8`, 7 tokens por pasada) en int8 RTN con FWHT-128. El autor indica que MTP es más rápido que DFlash2 en prosa, con 8 streams y en la mayoría de decodificaciones de contexto largo, y está igualado en código corto.

## Capacidades

- Generación de texto y razonamiento multietapa, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento image-text-to-text: la torre de visión se mantiene en BF16, por lo que conserva capacidad multimodal.
- Generación de código y matemáticas (capacidad del modelo base; no se aportan benchmarks específicos en la información disponible).
- Decodificación especulativa mediante MTP nativo o DFlash2, con ganancia de throughput según el tipo de carga.
- Contexto largo: 262.144+ tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en GPUs AMD RDNA4: el formato `.rad` y el motor radiance están diseñados específicamente para ROCm y RDNA4, lo que permite desplegar un MoE de 35B en hardware AMD de consumo de gama alta con unos 25 GiB en GPU y el resto en RAM del host.
- Documentos de contexto largo: con 262.144+ tokens de ventana, el modelo puede procesar contratos, informes o bases de código completas en una sola pasada sin truncado agresivo.
- Análisis de imágenes con descripción textual: la torre de visión en BF16 permite tareas image-text-to-text como captioning, VQA o extracción de información de capturas y diagramas.
- Generación de código asistida: el modelo base está orientado a código; la variante `-mtp` mantiene rendimiento equiparable en código corto y puede integrarse en asistentes de IDE o pipelines de revisión.
- Prototipado e investigación en cuantización: la documentación de KL frente a BF16, con controles de int8-KV y de batch de prefill, sirve como referencia metodológica para evaluar otras cuantizaciones.
- Despliegue con decodificación especulativa en producción: la variante `-df2` permite comparar el drafter DFlash2 frente a MTP en cargas de prosa, código y contexto largo para elegir el más adecuado por caso.
- Evaluación de modelos MoE en entornos con memoria limitada: al residir la tabla PLE en RAM, el modelo cabe en configuraciones con GPU de 24-32 GiB y suficiente memoria de sistema, algo inviable con cuantizaciones que mantienen toda la tabla en VRAM.

## Benchmarks y rendimiento

Calidad medida como KL frente a BF16 sobre 223 documentos retenidos, 651.762 posiciones puntuadas, en radiance 2.6.0 (top-128 + cola):

| Run | Mean KL | Median KL | p99 | p99.9 | Top-1 agree | Stable-position mean KL | PPL vs BF16 |
|---|---|---|---|---|---|---|---|
| IQ6R (67,2 GiB) | 0,1566 | 0,00403 | 3,23 | 11,86 | 91,15 % | 0,01386 | 1,000x |
| IQ5R (este repo, 63,3 GiB) | 0,1648 | 0,00470 | 3,38 | 11,83 | 90,75 % | 0,01495 | 1,002x |
| StillDeadcode IQ8R-v4 (54,5 GiB) | 0,1570 | 0,00391 | 3,28 | 11,84 | 91,19 % | 0,01181 | 0,988x |
| StillDeadcode IQ8R (54,2 GiB) | 0,1689 | 0,00448 | 3,52 | 12,21 | 90,77 % | 0,01443 | 0,986x |
| keptn KTQ-v1 m523 (43,8 GiB) | 0,1726 | 0,00504 | 3,55 | 12,07 | 90,52 % | 0,01446 | 0,997x |
| rkcth IQ4.3R-RCO (41,6 GiB) | 0,1848 | 0,00687 | 3,60 | 12,02 | 89,77 % | 0,01886 | 1,010x |
| Control: BF16 + KV int8 | 0,1366 | 0,00309 | 2,89 | 11,01 | 91,95 % | 0,00146 | - |
| Control: BF16, prefill batch 4096 | 0,0023 | 0,00000 | 0,05 | 0,38 | 99,63 % | 0,00031 | - |
| Control: BF16 rerun | 0,0000 | 0 | 0 | 0 | 100 % | 0 | - |

El autor advierte que el modelo es inusualmente sensible a cualquier cambio: mantener pesos BF16 y solo cuantizar el KV cache a int8 ya produce un KL medio de 0,137, la mayor parte del camino hasta los 0,157-0,169 de las cuantizaciones. La columna "stable positions" (61 % de posiciones que el control int8-KV mueve menos de 0,01) es la clasificación más limpia. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 25 GiB en GPU por fichero; los 38,15 GiB de la tabla PLE se leen desde RAM del host, por lo que se necesita memoria de sistema suficiente (idealmente 64 GiB o más).
- GPU recomendadas: AMD RDNA4 con ROCm (el motor radiance está orientado a esta arquitectura); no se documenta soporte para NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en GPUs AMD RDNA4 de gama alta con 24-32 GiB de VRAM, siempre que el sistema tenga RAM suficiente para la tabla PLE.
- Opciones de despliegue: motor radiance (versión 2.5.0 para construcción, 2.6.0 para medición); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; el autor indica cualitativamente que MTP es más rápido que DFlash2 en prosa, con 8 streams y en la mayoría de decodificaciones de contexto largo, y está igualado en código corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Mean KL vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IQ5R (este repo) | 35B totales / 3B activos | 262.144+ | 63,3-63,6 GiB | 0,1648 | Apache 2.0 | Hugging Face (radiance) |
| IQ6R (gostar77) | 35B / 3B | 262.144+ | 67,2 GiB | 0,1566 | Apache 2.0 | Hugging Face (radiance) |
| StillDeadcode IQ8R-v4 | 35B / 3B | 262.144+ | 54,5 GiB | 0,1570 | Apache 2.0 | Hugging Face |
| keptn KTQ-v1 m523 | 35B / 3B | 262.144+ | 43,8 GiB | 0,1726 | Apache 2.0 | Hugging Face |
| rkcth IQ4.3R-RCO | 35B / 3B | 262.144+ | 41,6 GiB | 0,1848 | Apache 2.0 | Hugging Face |

Todas las alternativas son cuantizaciones del mismo modelo base Qwen4-35B-A3B, por lo que la comparación relevante es de tamaño, pérdida de calidad y ecosistema de inferencia. IQ5R ocupa más espacio que IQ8R-v4 pero ofrece una pérdida ligeramente mayor en KL medio; su ventaja es la variante MTP actualizada y el soporte nativo para radiance/RDNA4.

## Limitaciones y advertencias

- La cuantización IQ5R introduce una pérdida de calidad medible: KL medio de 0,1648 frente a 0,1566 de IQ6R y 0,1570 de IQ8R-v4; para aplicaciones sensibles a la fidelidad, IQ6R está más cerca de BF16 por 3,9 GiB adicionales.
- El modelo base es inusualmente sensible a perturbaciones: incluso el control con pesos BF16 y KV int8 produce KL medio de 0,137, por lo que parte de la pérdida observada no es atribuible exclusivamente a la cuantización.
- Requiere el motor radiance y GPUs AMD RDNA4 con ROCm; no hay soporte documentado para NVIDIA, vLLM, llama.cpp u otros runners, lo que limita su portabilidad.
- La tabla PLE reside en RAM del host: el rendimiento depende del ancho de banda de memoria del sistema y de la cantidad de RAM disponible.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el del modelo base.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingüe antes de producción.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B por si impone condiciones adicionales.
- Repo con muy poca adopción (8 descargas, 1 like): no hay validación comunitaria extensa de los resultados reportados.
- El PPL reportado para IQ8R está por debajo de BF16 porque el corpus de respuestas fue generado por el propio IQ8R; el autor recomienda comparar por KL, no por PPL.

## Enlaces

- Hugging Face: https://huggingface.co/gostar77/qwen4-35b-a3b-iq5r-df2-radiance
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Cuantización IQ6R del mismo autor: https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-radiance
- StillDeadcode IQ8R-v4: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- StillDeadcode IQ8R: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iq8r-rtn
- keptn KTQ-v1: https://huggingface.co/keptn/qwen4-35b-a3b-ktq
- rkcth IQ4.3R-RCO: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4.3R-RCO
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
