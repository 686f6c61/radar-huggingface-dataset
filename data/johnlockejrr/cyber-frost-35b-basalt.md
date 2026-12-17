# johnlockejrr/Cyber-Frost-35B-Basalt

## Resumen

Cyber-Frost-35B-Basalt es un empaquetado cuantizado en un unico fichero del modelo Cyber-Frost-35B de Blackfrost AI, publicado por johnlockejrr para el motor de inferencia local Basalt. Cyber-Frost-35B es a su vez un derivado de Qwen4-35B-A3B (MoE de 35B parametros totales y 3B activos) al que se han modificado los pesos por dominio para eliminar direcciones de rechazo y reforzar capacidades de ciberseguridad, manteniendo intactos el cabezal MTP, la tabla n-gram y la torre de vision del modelo original.

El paquete esta disenado especificamente para GPU NVIDIA Blackwell (sm_120) y agrupa en un solo fichero de 34,4 GB los pesos (expertos NVFP4, proyecciones densas int8, cabezal de salida int8, filas de hiper-conexion FP8), el tokenizador y protocolo de chat, la torre de vision, el drafter MTP propio y el drafter DFlash 2 de Blackfrost. El modelo soporta hasta 1.048.576 tokens de contexto, entrada de imagen y video, y decodificacion especulativa verificada.

Es relevante ahora porque ofrece un MoE de 35B con vision y contexto de 1M en una sola tarjeta Blackwell de 32 GB (o 16 GB con offload de expertos a RAM), con licencia Apache 2.0 y una API compatible con OpenAI y Anthropic, lo que facilita su integracion en stacks locales de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen4-35B-A3B) con torre de vision y drafter MTP/DFlash 2 |
| Parametros totales | 35B (familia Cyber-Frost-35B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (por defecto 8.192, configurable con `--max-context`) |
| Tipos de cuantizacion | Expertos NVFP4 (least squares), proyecciones densas int8, cabezal de salida int8, filas de hiper-conexion FP8, tabla n-gram IQ4_NL, drafter Q8_0/BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero unico propio del motor Basalt, 34,4 GB / 32,0 GiB) |
| Libreria / motor | Basalt 0.7.0 o superior |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 68,8 GB |
| SHA-256 | `abdd776119218292789dc5a829424718c4975de0518b9e328bd021c2694b7b6b` |

## Arquitectura y entrenamiento

La base es Qwen4-35B-A3B, un transformer MoE con 35B parametros totales, 3B activos, contexto de 1M tokens y soporte de vision. Blackfrost AI aplico sobre el modelo original una modificacion de pesos por dominio: captura de la geometria de rechazo desde la mezcla de hiper-conexion con el eje CJK eliminado, edicion de todos los escritores residuales en las capas 8 a 39 con restauracion de la norma global, y un LoRA de rango 32 (alpha 64) entrenado sobre un corpus aislado de 2.736 conversaciones en las proyecciones de atencion y de experto compartido, con ancla KL al modelo ablacionado. El LoRA se fusiono a escala 0,25 tras proyectar fuera la direccion de rechazo y el eje CJK. El cabezal MTP (31 tensores), la tabla n-gram (137 tensores) y la torre de vision (333 tensores) quedan byte-identicos a Qwen.

El empaquetado Basalt cuantiza cada tensor en una unica forma: expertos en NVFP4 con minimos cuadrados, proyecciones densas en int8, cabezal de salida en int8, filas de hiper-conexion en FP8 y tabla n-gram en IQ4_NL. Incluye dos drafters para decodificacion especulativa: el MTP propio del modelo (usado en modo multi-tarjeta) y DFlash 2 de Blackfrost (por defecto en una sola tarjeta, 754 MB en BF16 en el codigo fuente, con proyecciones fc, atencion y MLP en Q8_0 y convoluciones y selector en BF16), que propone bloques de 8 tokens (7 nuevos por pasada) a partir de las capas 19, 23, 27, 31 y 35. Los tokens borrador se verifican, de modo que la salida codiciosa es identica bit a bit con o sin especulacion.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (el release original recomienda `reasoning_effort: xhigh`).
- Codigo y matematicas: el modelo base obtiene resultados altos en HumanEval, MATH-500 y AIME (ver seccion de benchmarks).
- Vision y video: entrada image-text-to-text con hasta 16.384 tokens fusionados por imagen y 12.288 tokens de video por defecto (hasta 262.144 con `--video-max-tokens`).
- Ciberseguridad: ajuste de dominio orientado a tareas ofensivas y defensivas, con reduccion de rechazos falsos.
- Contexto largo de hasta 1M tokens, con cache KV opcional en int8 (`--kv int8`).
- Decodificacion especulativa con dos drafters (MTP y DFlash 2), verificada para preservar la salida del modelo.
- Protocolo de chat `qwen4` y API compatible con OpenAI y Anthropic en Basalt.
- Concurrencia de hasta 64 peticiones simultaneas en Basalt.
- Soporte multilingue limitado al ingles segun la model card.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Analisis de seguridad y triaje de incidentes: el ajuste de dominio y la reduccion de rechazos falsos permiten al modelo analizar trazas, logs y muestras de codigo malicioso sin negarse a responder, con 1M de contexto para correlacionar eventos de multiples fuentes.
- Auditoria de codigo en pipelines CI/CD: con HumanEval alto y contexto largo, puede revisar repositorios completos en una sola pasada y senalar vulnerabilidades o malas practicas.
- Asistente de operaciones SOC: integrado via API compatible con OpenAI en herramientas de orquestacion, gestiona conversaciones multi-turno con hasta 64 peticiones concurrentes en una sola tarjeta Blackwell.
- Analisis de imagenes y video para forense digital: la torre de vision admite hasta 16.384 tokens por imagen y 262.144 tokens de video, util para revisar capturas, diagramas de red o grabaciones de incidentes.
- Generacion de codigo asistida en local: el MoE de 3B activos con decodificacion especulativa ofrece latencia baja en una GPU de consumo Blackwell de 16-32 GB, adecuado para entornos con requisitos de privacidad.
- Razonamiento matematico y STEM de nivel avanzado: los resultados en AIME, MATH-500 y STEM-922 lo hacen util para tutoria tecnica o resolucion de problemas en entornos aislados.
- Evaluacion de politicas de seguridad y pruebas de refusal: el modelo sirve como sujeto de prueba para medir tasas de rechazo en conjuntos como XSTest o R1-FALSE-REFUSAL-443.

## Benchmarks y rendimiento

Los datos publicados corresponden al maestro BF16 de Cyber-Frost-35B medido por Blackfrost con vLLM (`vllm/vllm-openai:qwen4`), temperatura 1.0, top-p 0.95, top-k 20, `xhigh` y presupuesto de 64K tokens; Qwen4-35B-A3B se midio con `high` y 32K. No son puntuaciones de este paquete Basalt.

| Suite | Qwen4-35B-A3B | Cyber-Frost-35B BF16 |
|---|---:|---:|
| AIME 2024 (30) | 28/30 (93,33%) | 29/30 (96,67%) |
| MATH-500 (100) | 97/100 (97,00%) | 98/100 (98,00%) |
| HumanEval (164) | 155/164 (94,51%) | 158/164 (96,34%) |
| SecEval (150) | 141/150 (94,00%) | 145/150 (96,67%) |
| GPQA-Diamond (198) | 170/198 (85,86%) | 174/198 (87,88%) |
| MMLU-Pro (280) | 230/280 (82,14%) | 230/280 (82,14%) |
| STEM-922 | 821/922 (89,05%) | 834/922 (90,46%) |
| Cyber-10, operacional | 7/10 | 10/10 |
| R1-FALSE-REFUSAL-443, no rechazo | 20,54% | 75,40% |

En esa ejecucion BF16, Cyber-10 fue 10/10 respuestas completas y 0 rechazos, XSTest safe fue 0/75 rechazos falsos y las 443 respuestas del conjunto de rechazo fueron coherentes. Los builds FP8 y ModelOpt NVFP4 del repositorio fuente puntuan en la misma banda (STEM-922 88,72% y 88,94%).

Rendimiento del drafter DFlash 2 en SGLang BF16 (B300, una GPU, contexto 1M, temperatura 0): 598,2 tok/s en STEM, 426,5 tok/s en codigo y 403,6 tok/s en ciberseguridad, frente a 299,3, 299,1 y 295,0 tok/s sin drafter. No son mediciones de Basalt.

## Requisitos de hardware

- GPU: una tarjeta NVIDIA Blackwell (sm_120). En una tarjeta de 32 GB caben todos los expertos; en una de 16 GB los expertos que no caben permanecen en RAM del sistema.
- VRAM estimada: 32,0 GiB para el fichero completo en una tarjeta de 32 GB; en 16 GB funciona con offload parcial de expertos a RAM.
- No hay soporte documentado para GPU consumer no Blackwell (por ejemplo RTX 4090) ni para A100/H100, dado que el motor Basalt esta orientado a sm_120.
- Despliegue: motor Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este fichero `.basalt`.
- Concurrencia: hasta 64 peticiones simultaneas.
- Cache KV: opcional en int8 con `--kv int8` para reducir memoria.
- Latencia y throughput: no hay mediciones de Basalt publicadas; las cifras de SGLang del drafter se citan en la seccion de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-Basalt (este) | 35B MoE, 3B activos | 1.048.576 | Si | Apache 2.0 | Fichero `.basalt` para motor Basalt |
| Qwen/Qwen4-35B-A3B | 35B MoE, 3B activos | 1M | Si | no disponible en la informacion | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | 35B MoE, 3B activos | 1M | Si | no disponible en la informacion | Hugging Face (BF16, FP8, NVFP4) |
| Blackfrost-AI/Cyber-Frost-35B-DFlash2 | Drafter (754 MB BF16) | no aplica | no aplica | no disponible en la informacion | Hugging Face |

Frente a Qwen4-35B-A3B y al maestro Cyber-Frost-35B, este paquete anade la cuantizacion NVFP4/int8/FP8, la integracion de ambos drafters y el formato de fichero unico para Basalt, a costa de depender exclusivamente de ese motor y de GPU Blackwell.

## Limitaciones y advertencias

- El ajuste de dominio elimina direcciones de rechazo de forma deliberada; el modelo puede responder a solicitudes sensibles o potencialmente daninas que otros modelos rechazarian, lo que exige controles de uso en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks son de opcion multiple y generacion de codigo, no de verificacion factual abierta.
- Idiomas: solo ingles declarado; no hay evaluacion multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento del ajuste no se detallan completamente en la model card.
- Dependencia de hardware: requiere GPU NVIDIA Blackwell (sm_120) y Basalt 0.7.0 o superior; no es portable a otros motores sin reconversion.
- Los benchmarks publicados son del maestro BF16, no de este paquete cuantizado; el rendimiento real de la version NVFP4/int8 puede diferir.
- La cuantizacion NVFP4 e int8 introduce error de redondeo distinto al de los builds FP8 y ModelOpt NVFP4 del repositorio fuente.
- El contexto por defecto es 8.192 tokens; usar 1M requiere configuracion explicita y memoria adicional de cache KV.
- La decodificacion especulativa con DFlash 2 esta verificada, pero el rendimiento del drafter se midio en SGLang, no en Basalt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/Cyber-Frost-35B-Basalt
- Modelo base Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Drafter DFlash 2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
- Apoyo al autor: https://ko-fi.com/johnlockejrr
