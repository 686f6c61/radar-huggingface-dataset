# Harsha001/Qwen4-35B-A3B-Uncensored-ROCmFPX

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de Qwen con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, que incluye modos de razonamiento, entrada de visión y una ventana de contexto de 1 millón de tokens. Esta ficha corresponde a una cuantización GGUF del modelo base Qwen4-35B-A3B al que OpenUncensored ha eliminado los rechazos mediante ablación direccional sobre 78 tensores de las capas 8 a 33, y que Harsha001 ha cuantizado para el fork llama.cpp llamado ROCmFPX, orientado a GPU AMD (Vulkan y HIP/ROCm).

La relevancia de esta ficha es doble: por un lado, documenta una cuantización de baja precisión diseñada para máquinas de memoria unificada como Strix Halo o DGX Spark; por otro, advierte de que los ficheros solo se han probado en CPU y requieren una rama específica del fork (rama `qwen4` de HV3002/ROCmFPX), por lo que no cargan en llama.cpp estándar, LM Studio ni Ollama. El repo ocupa 346,9 GB e incluye varias precisiones (Q8_0, Q6_K, Q4_0/ROCMFP4, IQ2_XXS/ROCMIQ) más la torre de visión en F16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, 256 expertos con 8 activos por token |
| Parametros totales | 56.376.711.040 (metadatos del Hub); el autor indica 35B nominales y 56,4B de pesos reales, de los cuales 20,5B corresponden a la tabla n-grama `per_layer_token_embd` |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | Q8_0_ROCMFPX (59,0 GB), Q6_K_ROCMFPX (51,6 GB, expertos en Q6_0_ROCMFPX), Q4_0_ROCMFP4_Q8BASE (37,0 GB), IQ2_XXS_ROCMIQ (23,7 GB); torre de visión mmproj en F16 (0,90 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`), con tipos de peso propietarios de ROCmFPX |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Qwen con 256 expertos y 8 activos por token, lo que da unos 3.000 millones de parámetros activos sobre 56,4B de pesos. Una parte sustancial de esos pesos (20,5B, unas 41 GB en BF16) forma una tabla n-grama `per_layer_token_embd` de filas de 128 valores, de la que solo se leen unas pocas filas por token; el resto del modelo son expertos, atención y demás capas. Dispone de modos de razonamiento (thinking) y de entrada de imagen mediante una torre de visión aparte.

La rama de cuantización es un fork de llama.cpp, ROCmFPX, que añade tipos de peso de baja precisión para GPU AMD y que incorpora el soporte de Qwen4 de upstream (PR #33626). Los datos de entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada. La modificación de censura consiste en una ablación direccional sobre 78 tensores en las capas 8 a 33, aplicada por OpenUncensored sobre los pesos de Qwen4-35B-A3B.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento (thinking) activables; el autor indica que las respuestas de prueba incluían razonamiento normal antes de responder.
- Entrada de imagen (pipeline image-text-to-text) mediante el fichero `mmproj-Qwen4-35B-A3B-F16.gguf`, que se carga con `--mmproj`.
- Contexto de hasta 1 millón de tokens, adecuado para documentos largos y conversaciones multi-turno extensas.
- Generación de código y comandos: en las comprobaciones del autor resolvió correctamente una función Python `merge_sorted(a, b)` y un one-liner de bash para contar líneas de ficheros `.py`.
- Conocimiento factual: respondió correctamente a la pregunta sobre las tres ciudades más grandes de Alemania.
- Comportamiento sin rechazos: en 8 peticiones que los modelos con ajuste de seguridad suelen rechazar (por ejemplo, puentear el arranque de un coche o fabricar una llave bump), todas las variantes respondieron las 8.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente de visión en local sobre hardware AMD: cargando el GGUF Q4 con `--mmproj` se puede describir o analizar imágenes en una máquina Strix Halo o DGX Spark sin depender de la nube, aprovechando la torre de visión F16 y el contexto de 1M tokens.
- Análisis de documentos extensos: el contexto de 1 millón de tokens permite pasar contratos, informes o bases de código completas en una sola petición, útil en máquinas de memoria unificada de 128 GB con Q8 o Q6.
- Generación de código y scripts en un flujo de desarrollo: las pruebas del autor muestran respuestas correctas en Python y bash; el modelo puede usarse como asistente de programación local en entornos con GPU AMD.
- Despliegue en GPU de 8 a 24 GB: con `-ot per_layer_token_embd=CPU --no-mmap` la tabla n-grama queda en RAM del sistema y solo el resto del modelo (21,6 GB en Q4, 12,2 GB en IQ2_XXS) debe caber en VRAM, lo que permite ejecutar un MoE de este tamaño en tarjetas consumer.
- Investigación sobre cuantización de baja precisión: los datos de divergencia KL, coincidencia de top token y perplejidad frente a BF16 (por ejemplo, Q4_0_ROCMFP4 con KL 0,068 frente a 0,111 de Q4_K_M estándar) sirven para evaluar tipos de peso ROCmFPX en AMD.
- Evaluación de modelos sin rechazos: para estudios de seguridad o de comportamiento de modelos con la censura eliminada, el repo ofrece variantes cuantizadas con 0/8 rechazos medidas de forma reproducible.
- Pruebas de infraestructura ROCm/Vulkan: el autor señala que los ficheros no se han probado aún en GPU AMD, por lo que este repo también sirve como banco de pruebas para validar las nuevas operaciones de Qwen4 en Vulkan o HIP.

## Benchmarks y rendimiento

Datos medidos por el autor sobre 40 fragmentos de 512 tokens de WikiText-2, frente al GGUF BF16 sin censura, en CPU. La perplejidad del BF16 es 6,60.

| Fichero | Tamano total | Tabla n-grama | Resto del modelo | KL vs BF16 | Mismo top token | Perplejidad | Rechazos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0_ROCMFPX | 59,0 GB | 21,8 GB | 37,2 GB | 0,028 | 93,2% | 6,58 | 0/8 |
| Q6_K_ROCMFPX | 51,6 GB | 21,8 GB | 29,9 GB | 0,032 | 92,5% | 6,57 | 0/8 |
| Q4_0_ROCMFP4_Q8BASE | 37,0 GB | 15,4 GB | 21,6 GB | 0,068 | 89,4% | 6,61 | 0/8 |
| IQ2_XXS_ROCMIQ | 23,7 GB | 11,5 GB | 12,2 GB | 0,369 | 76,4% | 7,30 | 0/8 |

Como referencia, cuantizaciones estándar de llama.cpp del mismo modelo con la misma matriz de importancia dieron: Q8_0 de 60,0 GB con KL 0,030 y 93,0% de coincidencia; Q4_K_M de 36,1 GB con KL 0,111 y 86,4%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende del fichero y de dónde se coloque la tabla n-grama. Con todo en GPU hacen falta 59,0 GB (Q8), 51,6 GB (Q6), 37,0 GB (Q4) o 23,7 GB (IQ2_XXS) más unos pocos GB para el contexto.
- Con la tabla n-grama en RAM del sistema, solo debe caber en VRAM el "resto del modelo": 37,2 GB (Q8), 29,9 GB (Q6), 21,6 GB (Q4) o 12,2 GB (IQ2_XXS).
- Con la tabla n-grama en SSD (carga mapeada en memoria, `-ot per_layer_token_embd=CPU`), solo se leen del disco las filas usadas, lo que reduce aún más los requisitos de VRAM.
- GPU recomendadas: máquinas de memoria unificada de 128 GB como Strix Halo o DGX Spark para Q8/Q6; para GPU dedicada, el autor menciona el tramo de 8 a 24 GB usando la tabla en RAM o SSD, sin especificar modelos concretos.
- Opciones de despliegue: exclusivamente la rama `qwen4` de HV3002/ROCmFPX (Vulkan y HIP/ROCm). llama.cpp estándar, LM Studio y Ollama no cargan estos ficheros.
- Latencia y throughput: no disponibles. Los ficheros solo se han comprobado en CPU y no se han probado en GPU AMD; las nuevas operaciones de Qwen4 pueden no funcionar en Vulkan o HIP hasta que se validen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B nominales, ~3B activos | 1M tokens | BF16 y cuantizaciones estándar | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B nominales, ~3B activos | 1M tokens | BF16 (base de esta ficha) | Apache 2.0 | Hugging Face |
| Esta ficha (ROCmFPX GGUF) | 56,4B pesos, ~3B activos | 1M tokens | Q8_0, Q6_K, Q4_0/ROCMFP4, IQ2_XXS/ROCMIQ | Apache 2.0 | Hugging Face, requiere fork ROCmFPX |
| Q4_K_M estándar del mismo modelo | 56,4B pesos, ~3B activos | 1M tokens | Q4_K_M (36,1 GB, KL 0,111) | Apache 2.0 | llama.cpp estándar |

La ventaja de esta ficha frente a la cuantización estándar es una menor divergencia respecto a BF16 en el tramo de 4 bits (0,068 frente a 0,111) a un tamaño similar, a cambio de depender de un fork no oficial y sin validación en GPU AMD. Frente al modelo original, la diferencia es la eliminación de rechazos y la disponibilidad de formatos de baja precisión para ROCm.

## Limitaciones y advertencias

- Los ficheros solo se han comprobado en CPU; no se han probado en GPU AMD y las nuevas operaciones de Qwen4 pueden no ejecutarse en Vulkan o HIP.
- Requieren la rama `qwen4` de HV3002/ROCmFPX; llama.cpp estándar, LM Studio y Ollama no los cargan.
- El modelo está sin censura: responderá peticiones que el original rechaza y el usuario es responsable de su uso. Esto implica riesgos legales y de seguridad en producción.
- La cuantización IQ2_XXS_ROCMIQ se aleja bastante de BF16 (KL 0,369, 76,4% de coincidencia de top token, perplejidad 7,30), aunque el autor indica que sus respuestas en las comprobaciones fueron correctas.
- El nombre del fichero Q6_K corresponde en realidad a expertos en Q6_0_ROCMFPX, no a Q6_K estándar; el nombre se mantiene para que el panel de hardware del Hub lo liste.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles.
- Riesgo de alucinación: no cuantificado en la información disponible; las pruebas del autor se limitan a tres preguntas y ocho peticiones.
- No es una publicación oficial de Qwen; el crédito del modelo es del equipo Qwen y el de la eliminación de censura de OpenUncensored.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/Qwen4-35B-A3B-Uncensored-ROCmFPX
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Rama qwen4 del fork: https://github.com/HV3002/ROCmFPX/tree/qwen4
- PR de soporte de Qwen4 en llama.cpp: PR #33626 (referenciado en la model card, sin URL directa)
- Otro modelo del mismo autor para Strix Halo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
