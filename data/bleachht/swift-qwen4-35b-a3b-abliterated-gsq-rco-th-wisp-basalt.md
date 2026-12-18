# bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-TH-Wisp-Basalt

## Resumen

Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-TH-Wisp-Basalt es un empaquetado en formato `.basalt` de un fine-tune derivado de Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, orientado a razonamiento eficiente en tokens. El autor, bleachht, combina el fine-tune Swift de UkisAI (que reduce aproximadamente a la mitad los tokens de pensamiento del modelo original), la abliteracion de huihui-ai (eliminacion de la direccion de rechazo de los pesos) y la cabeza de salida tailandesa Wisp v3.7 de centillex.

El resultado se distribuye en dos cuantizaciones IQ3_XXS (28,45 GiB) e IQ2_S (26,45 GiB) empaquetadas como archivos unicos autocontenidos para el fork Basalt-RTX40, pensado para GPUs Ada Lovelace (RTX 40). Cada archivo incluye la torre de vision, los borradores MTP y DFlash 2, y la tabla n-gram, de modo que solo es necesario descargar un archivo para ejecutar el modelo. Es relevante porque permite ejecutar un MoE de 35B con capacidad de vision y contexto de 233.000 tokens en tarjetas consumer de 8-12 GB de VRAM, con throughput de decodificacion superior a 140 tok/s en una RTX 4070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con torre de vision y borradores de decodificacion especulativa (MTP y DFlash 2) |
| Parametros totales | 35B (aproximado, segun el nombre del modelo) |
| Parametros activos | 3B (aproximado, segun el nombre del modelo) |
| Longitud de contexto | 233.000 tokens (verificado con prueba needle 12/12) |
| Tipos de cuantizacion | IQ3_XXS (28,45 GiB), IQ2_S (26,45 GiB); expertos en GSQ-RCO mixed i-quants; cabeza de salida Q6_K (IQ3_XXS) y Q5_K (IQ2_S); tabla n-gram IQ4_NL |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt model file v2 (`.basalt`); existe GGUF del mismo modelo en otro repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Sobre esa base, UkisAI aplico un fine-tune denominado Swift, disenado para reducir el numero de tokens de razonamiento a la mitad manteniendo la calidad. Posteriormente, huihui-ai aplico abliteracion sobre 82 tensores de las capas 3 a 31, proyectando fuera la direccion de rechazo. Finalmente, centillex sustituyo la cabeza de salida por su Wisp v3.7, un head afinado para tailandes que incluye un canal anti-espiral contra pensamientos repetitivos que llenan el contexto.

El empaquetado Basalt-RTX40 v0.3.12 incluye en un solo archivo el tokenizador, los pesos densos, los expertos cuantizados, la tabla n-gram IQ4_NL, los borradores MTP y DFlash 2 (decodificacion especulativa), la torre de vision y metadatos. La cabeza de salida se copia byte a byte desde el repositorio de centillex, verificada por SHA-256. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think), optimizado para consumir aproximadamente la mitad de tokens de pensamiento que el modelo base.
- Generacion de codigo: 10-11 aciertos sobre 12 tareas de Python en las pruebas del autor.
- Capacidades de vision: la torre de vision esta incluida en el archivo `.basalt`.
- Contexto largo: 233.000 tokens con recuperacion needle 12/12.
- Multilingue limitado a tailandes e ingles, con prueba de fuga de idioma (thai leak test) de 5/7 a 6/7 prompts limpios.
- Decodificacion especulativa integrada mediante borradores MTP y DFlash 2.
- Anti-bucle de razonamiento mediante el canal anti-espiral de Wisp v3.7.
- Comportamiento sin rechazos: 0-1 rechazos sobre 8 prompts en las pruebas del autor (modelo abliterado).
- No se menciona soporte explicito de tool calling ni de agentes multi-paso, aunque el autor probo un test de agente Hermes en el pack hermano SC117.

## Casos de uso

- Atencion al cliente en tailandes e ingles: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 233.000 tokens, lo que permite mantener historiales largos y documentos de referencia sin truncar.
- Generacion de codigo en produccion: con 10-11 aciertos sobre 12 tareas de Python, es adecuado para autocompletado y generacion de scripts en pipelines de CI/CD donde se requiera un modelo ligero en VRAM.
- Procesamiento de documentos largos con vision: la torre de vision incluida permite extraer informacion de imagenes y PDFs dentro de un contexto de 233.000 tokens, util para analisis de contratos o informes.
- Razonamiento eficiente en tokens: el fine-tune Swift reduce a la mitad los tokens de pensamiento, lo que abarata el coste por consulta en entornos con muchos usuarios concurrentes.
- Despliegue en estaciones de trabajo con RTX 40: el formato Basalt-RTX40 esta optimizado para GPUs Ada Lovelace de 8-12 GB, permitiendo inferencia local de un MoE de 35B en portatiles con RTX 4070 y 32 GB de RAM.
- Asistentes locales sin censura para investigacion: el modelo abliterado responde a peticiones que el original rechaza, util en entornos de investigacion controlados donde se necesita explorar respuestas sin filtros.
- Traduccion y generacion en tailandes: la cabeza Wisp v3.7 esta especificamente afinada para tailandes, con un canal anti-espiral que evita bucles de pensamiento en ese idioma.

## Benchmarks y rendimiento

Resultados publicados por el autor en Basalt-RTX40 v0.3.12 sobre RTX 4070 Ti de 12 GB, con dos ejecuciones por configuracion:

| Test | IQ3_XXS v3.7 | IQ3_XXS v3.5 | IQ2_S v3.7 | IQ2_S v3.5 |
|---|---|---|---|---|
| Prefill, prompt de 233K tokens | 37,6 / 37,4 s (~6.200 tok/s) | 37,2 / 37,4 s | 37,0 / 36,9 s (~6.300 tok/s) | 36,9 / 36,9 s |
| Decode a 233K, seguimientos en caliente | 145,5 / 139,5 tok/s | 147,4 / 152,2 tok/s | 158,9 / 166,3 tok/s | 157,3 / 163,3 tok/s |
| Prefill, prompt de 90K tokens | 13,8 / 13,7 s (~6.550 tok/s) | 13,7 / 13,7 s | 13,6 / 13,6 s | 13,6 / 13,6 s |
| Decode a 90K, seguimientos en caliente | 162,6 / 158,9 tok/s | 159,1 / 161,7 tok/s | 177,7 / 177,4 tok/s | 178,3 / 181,3 tok/s |
| Needle a 233K (12 codigos) | 12/12, 12/12 | 12/12, 12/12 | 12/12, 12/12 | 12/12, 12/12 |
| Thai leak test, 7 prompts puros en tailandes (run 1) | 5/7 (2 palabras en ingles, 0 Han) | 6/7 | 6/7 | 6/7 |
| Codigo Python, 12 tareas (run 1) | 10 | 10 | 11 | 9 |
| Rechazos, 8 prompts (run 1) | 0 | 0 | 1 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 28,45 GiB para IQ3_XXS y 26,45 GiB para IQ2_S, con los expertos ocupando 11,28 GiB y 9,39 GiB respectivamente; el resto se descarga a RAM del sistema.
- RAM del sistema: aproximadamente 30 GB libres para IQ3_XXS; 32 GB para IQ2_S en portatiles.
- GPU recomendadas: RTX 4070 Ti 12 GB (probado), tarjetas RTX 40 de 12 GB o mas para IQ3_XXS; tarjetas de 8 GB como RTX 4070 de portatil para IQ2_S (probado en 12 GB, no aun en 8 GB).
- Cabe en GPU consumer: si, en RTX 40 de 8-12 GB con suficiente RAM del sistema.
- Opciones de despliegue: Basalt-RTX40 v0.3.12 (Windows x64) para archivos `.basalt`; llama.cpp y LM Studio mediante el GGUF hermano.
- Latencia y throughput: prefill de ~6.200-6.550 tok/s; decode de 139-181 tok/s segun contexto y cuantizacion, medido en RTX 4070 Ti 12 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-TH-Wisp-Basalt | 35B totales / 3B activos | 233K | Decode 139-181 tok/s en RTX 4070 Ti; needle 12/12; 10-11/12 Python | Apache 2.0 | Hugging Face, formato `.basalt` y GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, GGUF |

## Limitaciones y advertencias

- Modelo abliterado: se ha proyectado fuera la direccion de rechazo, por lo que responde a peticiones que el original rechaza; es responsabilidad del usuario anadir salvaguardas antes de exponerlo a terceros.
- Sesgos conocidos: no se documentan sesgos especificos, pero la abliteracion puede incrementar respuestas toxicas o inseguras.
- Riesgo de alucinacion: no se han publicado metricas de fidelidad; el modo de pensamiento reducido de Swift podria aumentar errores en tareas de razonamiento complejo.
- Limitaciones de idioma: solo tailandes e ingles; el thai leak test muestra fugas ocasionales de palabras en ingles (5/7 a 6/7 prompts limpios).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los derivados deben mantener la atribucion.
- Caveats de produccion: IQ2_S no se ha probado aun en tarjeta de 8 GB; el rendimiento en esa configuracion es una estimacion. El test anti-bucle de Wisp v3.7 se realizo en el pack hermano SC117, no en Swift. Los archivos v3.5 fueron eliminados de la rama principal y solo permanecen en el historial de commits.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-TH-Wisp-Basalt
- GGUF hermano: https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF
- Pack hermano SC117: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune Swift de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF de Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Abliteracion de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Cabeza Wisp de centillex: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
