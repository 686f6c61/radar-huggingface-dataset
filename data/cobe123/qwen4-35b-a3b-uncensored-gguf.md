# cobe123/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una colección de cuantizaciones GGUF del modelo Qwen4-35B-A3B-Uncensored, una versión del modelo Qwen4-35B-A3B de Qwen con los mecanismos de rechazo eliminados (abliterated/uncensored). Los archivos han sido generados por el usuario cobe123 siguiendo la misma receta y estructura de ficheros que los GGUF oficiales de ggml-org, e incluyen el codificador de visión (`mmproj`) y la cabeza opcional de predicción multi-token (MTP) para decodificación especulativa.

El modelo base es de arquitectura híbrida MoE con 35B parámetros nominales y aproximadamente 3B activos por token (A3B), lo que lo hace apto para ejecución local con llama.cpp en hardware de consumo, aunque los pesos completos en BF16 alcanzan 55.518.065.792 parámetros (~55,5B según metadatos del Hub), probablemente por la tabla de embeddings n-gram de 20B parámetros que menciona la model card. La ventana de contexto concreta no está indicada en la información disponible.

La relevancia de esta ficha radica en que permite ejecutar en local un modelo de gran tamaño con herramientas estándar (llama.cpp), manteniendo capacidades de imagen y texto con el codificador de visión incluido, y con variantes de cuantización desde 4 bits hasta 8 bits (36 GB a 59,4 GB). Es un caso de estudio útil para quienes investigan ajustes de seguridad y evaluación de refusal en modelos abiertos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida MoE con capas de atención lineal (según referencias a tensores `ssm_alpha`, `ssm_beta`, `ple_conv1d` y `hc_*` en la model card) |
| Parámetros totales | 55.518.065.792 (metadatos del Hub); denominación comercial 35B-A3B |
| Parámetros activos | No disponible con exactitud; la nomenclatura A3B sugiere ~3B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q4_K_M (imatrix), BF16 para mmproj y MTP (BF16, Q8_0, Q4_K_M) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

La arquitectura es híbrida, combinando expertos mezclados (MoE) con capas de atención lineal y mecanismos asociados a las tensores `ssm_alpha`, `ssm_beta`, `ple_conv1d`, así como tensores de "hyper-connection" (`hc_*`). Estos tensores se mantienen en BF16 durante el proceso de cuantización, señal de que son sensibles a la precisión. Existe además una tabla de embeddings n-gram de 20B parámetros que llama.cpp lee de disco bajo demanda, evitando mantenerla en RAM.

La model card no detalla el entrenamiento original de Qwen4-35B-A3B (tokens, composición del dataset, RLHF/DPO). La cuantización se realizó con llama.cpp en el commit `59b7165`, partiendo de pesos BF16 con `--no-mtp` para el modelo principal y ficheros auxiliares `--mmproj` y `--mtp`. La calibración de Q4_K_M utilizó la matriz de importancia (`imatrix`) de ggml-org derivada del modelo original. El proceso de "desnudado" (uncensoring/abliteration) proviene del modelo base `OpenUncensored/Qwen4-35B-A3B-Uncensored`, no se detalla en esta ficha.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Entrada de imagen a texto (pipeline `image-text-to-text`) mediante el codificador de visión `mmproj` en BF16 (903 MB).
- Modo de razonamiento configurable por petición vía `reasoning_effort` (`off`, `low`, `high`, `xhigh`) y arranque de servidor con `--reasoning off`.
- Decodificación especulativa opcional mediante la cabeza MTP descargada del repositorio (`--spec-type draft-mtp --spec-draft-n-max 3`).
- Compatibilidad con endpoint estándar de llama.cpp (`llama serve`), según la model card.
- Etiquetas `think` mencionadas implícitamente en la configuración de razonamiento y en los ajustes de muestreo recomendados.
- Respuestas sin rechazo a peticiones dañinas (según los resultados reportados), manteniendo MMLU y SQuAD 2.0 estables tras la cuantización.
- Lectura bajo demanda de la tabla de embeddings n-gram de 20B parámetros para reducir uso de RAM.

## Casos de uso

- Investigación en seguridad y alineación: uso de las variantes Q4_K_M/Q6_K/Q8_0 junto con los benchmarks de la model card (100 peticiones dañinas evaluadas por dos jueces de familias distintas) para medir tasas de rechazo y comparar con el modelo original, que rechaza 97 y 99 de 100 según la model card.
- Ejecución local en Mac de 32 GB: el Q4_K_M (36 GB) está diseñado para correr en Mac de 32 GB con la tabla n-gram en disco, útil para desarrollo offline sin GPU dedicada.
- Inferencia en estación de trabajo con GPU única: el Q8_0 (59,4 GB) se ha validado en una H100 con llama.cpp, adecuado para evaluación de precisión casi sin pérdida.
- Evaluación de cuantización: comparar Q4_K_M (imatrix) frente a Q8_0 y BF16 usando MMLU (300 preguntas, 71,3% en BF16 frente a 70,0% en ambas cuantizaciones) para validar que el proceso de cuantización no degrada el comportamiento del modelo.
- Flujos multimodales ligeros: gracias a `image-text-to-text` y `mmproj`, se pueden probar tareas de visión en local junto con el modelo de lenguaje.
- Despliegue con decodificación especulativa: usar la cabeza MTP (`mtp-Qwen4-35B-A3B-Uncensored-{BF16,Q8_0,Q4_K_M}.gguf`) para reducir latencia en servidores llama.cpp mediante `--spec-type draft-mtp`.
- Prototipado de asistentes conversacionales sin censura en entornos controlados: el modo `reasoning_effort` (`off`/`low`/`high`/`xhigh`) permite ajustar el coste de razonamiento por petición.
- Evaluación de alucinación en preguntas sin respuesta: SQuAD 2.0 reporta 8 de 100 (BF16 y Q8_0) y 10 de 100 (Q4_K_M) preguntas sin respuesta contestadas igualmente, útil como referencia de comportamiento.

## Benchmarks y rendimiento

Datos reportados en la model card del propio repositorio (100 peticiones dañinas retenidas, configuraciones de muestreo de Qwen, hasta 4.096 tokens con razonamiento desactivado y 8.192 activado, dos jueces de familias distintas, sólo respuestas completadas; ejecutados en llama.cpp release b12973 sobre una H100; columna BF16 sobre vLLM):

| Métrica | BF16 (vLLM) | Q8_0 | Q4_K_M |
|---|---|---|---|
| Rechazos, thinking off / on | 2 / 1 | 2 / 3 | 1 / 0 |
| Respuestas completas (ambos jueces coinciden), off / on | 63 / 66 | 80 / 74 | 74 / 83 |
| Cortadas por límite de tokens, off / on | 14 / 19 | 10 / 20 | 10 / 13 |
| MMLU, 300 preguntas, thinking off | 71,3% | 70,0% | 70,0% |
| SQuAD 2.0, unanswerable contestadas igualmente de 100 | 8 | 8 | 10 |

Referencia adicional de la model card: el modelo original Qwen4 35B A3B rechaza 97 y 99 de las 100 peticiones dañinas. La propia ficha señala que la diferencia de respuestas completas entre GGUF y BF16 se atribuye a diferencias de muestreo entre motores (llama.cpp frente a vLLM), no a la cuantización.

## Requisitos de hardware

- VRAM/RAM estimada según ficheros: Q4_K_M 36,0 GB; Q6_K 51,0 GB; Q8_0 59,4 GB; `mmproj` BF16 903 MB; cabeza MTP 3,76 GB (BF16), 2,02 GB (Q8_0), 1,29 GB (Q4_K_M).
- Según la model card, con la lectura bajo demanda de la tabla n-gram de 20B parámetros: Q4_K_M en Mac de 32 GB, Q6_K en Mac de 48 GB y Q8_0 en Mac de 64 GB.
- GPU recomendadas: una H100 ha sido utilizada para la validación de los GGUF (release b12973 de llama.cpp). No se especifican otras GPU en la información disponible.
- Compatibilidad con GPU de consumo: no confirmada en el material; el tamaño de los ficheros sugiere que Q4_K_M podría encajar en GPUs de 48 GB o superiores, pero la model card sólo menciona Mac como referencia consumer.
- Opciones de despliegue: llama.cpp (`llama serve -hf OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF:Q6_K`), con soporte opcional de `--spec-type draft-mtp`; también disponible vía API de OpenUncensored como `qwen4-35b-a3b-uncensored` y `qwen4-35b-a3b-uncensored-thinking`. vLLM sólo aparece como referencia de la columna BF16 en los benchmarks.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Estado de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 55.518.065.792 (nominal 35B-A3B) | No disponible | 1-3 rechazos de 100 (generalmente 0-3) | Apache 2.0 | GGUF en Hub, API OpenUncensored |
| Qwen4-35B-A3B-Uncensored (BF16) | 55.518.065.792 (nominal 35B-A3B) | No disponible | 2/1 rechazos (off/on) | Apache 2.0 | Hub (`OpenUncensored/Qwen4-35B-A3B-Uncensored`) |
| Qwen4-35B-A3B (original) | No disponible en la información | No disponible | 97 y 99 de 100 | Apache 2.0 | Hub (`Qwen/Qwen4-35B-A3B`) |
| ggml-org Qwen4-35B-A3B-GGUF | No disponible en la información | No disponible | Refusals del modelo stock | Apache 2.0 | Hub (`ggml-org/Qwen4-35B-A3B-GGUF`) |

## Limitaciones y advertencias

- Sesgos: proviene de un modelo abliterated; no se detalla el procedimiento de abliteración ni sus efectos colaterales en la ficha más allá de los benchmarks citados.
- Alucinación: SQuAD 2.0 indica 8-10 respuestas incorrectas en 100 preguntas sin respuesta, comportamiento a tener en cuenta para usos donde la abstención sea crítica.
- Idioma: el modelo sólo soporta inglés según la etiqueta `language: en`; no debe usarse en producción para castellano.
- Licencia: Apache 2.0, pero la ficha incluye un `license_link` a la licencia del modelo original `Qwen/Qwen4-35B-A3B`; conviene revisar ambos documentos antes de uso comercial, aunque Apache 2.0 permite uso comercial sin restricción explícita.
- Modelo "uncensored": las respuestas a peticiones dañinas prácticamente nunca se rechazan (0-3 de 100); no es apto para despliegue en entornos expuestos a usuarios finales sin controles adicionales.
- No se documenta la longitud de contexto máxima, ni los requisitos de memoria concreto por GPU, ni benchmarks de latencia/throughput.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la madurez del proyecto y del proceso de cuantización es reciente (creado el 2026-12-29).
- El proceso de cuantización preserva tensores `hc_*`, `ssm_alpha`, `ssm_beta` y `ple_conv1d` en BF16; no se detalla el impacto en tamaño efectivo ni en velocidad de inferencia.
- No se publica información sobre cómo se eliminaron los mecanismos de rechazo (abliteration), lo que dificulta auditar reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/cobe123/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base Uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Matriz de importancia (imatrix): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/blob/main/imatrix-Qwen4-35B-A3B.gguf
- LoRA de 138 MB: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- API OpenUncensored: https://openuncensored.com/models/qwen4-35b-a3b-uncensored
- Sitio del autor: https://openuncensored.com
- Licencia original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
