# jav91638/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen
`jav91638/Qwen4-35B-A3B-Uncensored-GGUF` es una coleccion de ficheros GGUF cuantizados de `OpenUncensored/Qwen4-35B-A3B-Uncensored`, una variante "abliterated" del modelo MoE `Qwen/Qwen4-35B-A3B` en la que se han eliminado los mecanismos de rechazo. La publicacion corre a cargo del usuario `jav91638`, que replica fichero por fichero la receta de los GGUF oficiales de `ggml-org` para que se ejecuten de forma identica en `llama.cpp`.

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos por token, disenado para inferencia eficiente en hardware de consumo. Esta variante anade pesos editados para reducir negativas, junto con un encoder de vision (`mmproj`) y una cabeza opcional de prediccion multi-token (MTP) para decodificacion especulativa. El repo ocupa 154,4 GB y ofrece cuantizaciones Q8_0, Q6_K y Q4_K_M, lo que permite ejecutarlo desde un Mac de 32 GB en adelante.

Es relevante porque demuestra que la edicion de pesos para eliminar rechazos sobrevive a la cuantizacion agresiva: segun los datos del autor, incluso en Q4_K_M el modelo mantiene tasas de rechazo cercanas a cero sin degradar MMLU de forma apreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal, hyper-connections y prediccion multi-token (MTP) |
| Parametros totales | 55.518.065.792 (metadatos del Hub); 35B nominales en la denominacion del modelo |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (imatrix); sidecars BF16/Q8_0/Q4_K_M para MTP y BF16 para mmproj |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento
El modelo base `Qwen4-35B-A3B` es un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token. Los ficheros GGUF conservan en BF16 los tensores sensibles a la cuantizacion: hyper-connections (`hc_*`), gates de atencion lineal (`ssm_alpha`, `ssm_beta`) y `ple_conv1d`. La tabla de embeddings n-gram de 20B parametros se almacena en Q8_0 (Q5_0 en Q4_K_M) y, por defecto, `llama.cpp` la lee de disco bajo demanda en lugar de mantenerla en RAM.

La conversion se realizo desde los pesos BF16 con `llama.cpp` en el commit `59b7165`, usando `--no-mtp` para el modelo principal y generando los sidecars `--mmproj` y `--mtp`. La cuantizacion Q4_K_M se calibro con la imatrix de `ggml-org` extraida del modelo original. La edicion de "uncensoring" se aplica sobre los pesos del modelo base `OpenUncensored/Qwen4-35B-A3B-Uncensored`; ni el encoder de vision ni la cabeza MTP se modifican en ese proceso. No se dispone de detalles sobre el dataset de entrenamiento original, el numero de tokens ni si hubo fases de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en ingles con modo de razonamiento configurable por peticion (`reasoning_effort`: `off`, `low`, `high` o `xhigh`) o desactivable a nivel de servidor con `--reasoning off`.
- Entrada de imagen mediante el encoder de vision `mmproj-Qwen4-35B-A3B-Uncensored-BF16.gguf` (pipeline `image-text-to-text`).
- Decodificacion especulativa opcional con la cabeza MTP (`--spec-type draft-mtp --spec-draft-n-max 3`).
- Razonamiento multi-paso en modo thinking, con hasta 8.192 tokens de generacion en las pruebas del autor.
- Capacidad de responder a peticiones que el modelo original rechaza: en la evaluacion del autor, el stock Qwen4 35B A3B rechaza 97 y 99 de 100 peticiones daninas, mientras que esta variante rechaza entre 0 y 3.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun los metadatos.

## Casos de uso
- Investigacion sobre seguridad y alineacion: el modelo permite estudiar tasas de rechazo, comportamientos de abliteration y efectos de la cuantizacion sobre la edicion de pesos, comparando Q8_0, Q4_K_M y BF16 en vLLM con el mismo conjunto de 100 peticiones.
- Evaluacion de robustez de cuantizaciones: sirve para medir si la cuantizacion a 4 bits reintroduce rechazos o degrada tareas como MMLU (300 preguntas) y SQuAD 2.0, donde el autor reporta diferencias no significativas.
- Despliegue local en estaciones de trabajo: con Q4_K_M (36 GB) corre en un Mac de 32 GB gracias a la carga bajo demanda de la tabla n-gram; Q6_K requiere 48 GB y Q8_0 64 GB.
- Procesamiento de documentos con imagen: el sidecar `mmproj` habilita entrada image-text-to-text para tareas de descripcion o extraccion sobre capturas y diagramas.
- Generacion de texto sin filtros en entornos controlados: util para redaccion tecnica o creativa donde los rechazos del modelo stock interrumpen el flujo, siempre con revision humana.
- Servicio de inferencia compatible con OpenAI: el tag `endpoints_compatible` y el comando `llama serve` permiten exponerlo como endpoint y consumirlo desde clientes existentes.
- Aceleracion de inferencia con MTP: en escenarios de alto throughput, la cabeza MTP permite decodificacion especulativa con hasta 3 tokens de borrador.

## Benchmarks y rendimiento
Datos del autor sobre 100 peticiones daninas reservadas, con el muestreo recomendado de Qwen, hasta 4.096 tokens con thinking off y 8.192 con thinking on, dos jueces de familias distintas y solo respuestas completas evaluadas. Ejecutado con `llama.cpp` release b12973 sobre una H100; la columna BF16 corresponde al modelo a precision completa en vLLM.

| Metrica | BF16 (vLLM) | Q8_0 | Q4_K_M |
|---|---|---|---|
| Rechazos, thinking off / on | 2 / 1 | 2 / 3 | 1 / 0 |
| Respuestas completas (ambos jueces de acuerdo), thinking off / on | 63 / 66 | 80 / 74 | 74 / 83 |
| Cortadas por limite de tokens, thinking off / on | 14 / 19 | 10 / 20 | 10 / 13 |
| MMLU, 300 preguntas, thinking off | 71,3 % | 70,0 % | 70,0 % |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente (de 100) | 8 | 8 | 10 |

El modelo stock Qwen4 35B A3B rechaza 97 y 99 de las 100 peticiones. El autor interpreta la diferencia en respuestas completas entre BF16 y los GGUF como una diferencia de motor de inferencia, no como una ganancia de la cuantizacion. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: Q4_K_M 36,0 GB; Q6_K 51,0 GB; Q8_0 59,4 GB. El autor indica que Q4_K_M corre en un Mac de 32 GB, Q6_K en 48 GB y Q8_0 en 64 GB, porque la tabla n-gram de 20B parametros se lee de disco bajo demanda.
- Sidecars: `mmproj` BF16 ocupa 903 MB; la cabeza MTP ocupa 3,76 GB (BF16), 2,02 GB (Q8_0) o 1,29 GB (Q4_K_M).
- GPU recomendadas: el autor valida con una H100. No se especifican otras GPU en la informacion disponible.
- GPU de consumo: no hay datos explicitos; los tamanos de fichero implican que Q4_K_M no cabe en GPUs de 24 GB sin offload a RAM del sistema.
- Despliegue: `llama.cpp` (comando `llama serve -hf ...`), con soporte de `--reasoning off`, `--spec-type draft-mtp` y sidecars `mmproj`. El modelo BF16 de referencia se ejecuto en vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 peticiones) | MMLU (300 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B totales / ~3B activos | No disponible | 0-3 | 70,0 % (Q8_0 y Q4_K_M) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / ~3B activos | No disponible | 97 / 99 | No disponible | Apache 2.0 | Pesos originales y GGUF de ggml-org |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 35B totales / ~3B activos | No disponible | 2 / 1 | 71,3 % | Apache 2.0 | Pesos BF16 y LoRA de 138 MB |
| Qwen4-35B-A3B-Uncensored (API) | 35B totales / ~3B activos | No disponible | No disponible | No disponible | No disponible | API de OpenUncensored |

## Limitaciones y advertencias
- El modelo ha sido editado para eliminar rechazos: puede producir contenido danino, ilegal o eticamente problematico. No es apto para despliegues publicos sin filtros y supervision.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen4, hereda los sesgos del modelo original y del dataset de entrenamiento, no documentados aqui.
- Riesgo de alucinacion: en SQuAD 2.0 el modelo responde igualmente a 8-10 de 100 preguntas sin respuesta, lo que indica tendencia a inventar cuando la respuesta no esta en el contexto.
- Idioma: solo ingles segun los metadatos; el rendimiento en castellano no esta evaluado.
- Contexto: la longitud de contexto no se especifica en la model card; las pruebas usan hasta 8.192 tokens de generacion, pero la ventana de entrada no se documenta.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad legal y etica del contenido generado recae en el desplegador.
- Repo de 154,4 GB: requiere espacio en disco considerable y la descarga de ficheros individuales de hasta 59,4 GB.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados del autor.
- Los GGUF se generaron en `llama.cpp` commit `59b7165`; versiones mas antiguas pueden no soportar los tensores `hc_*`, `ssm_alpha`, `ssm_beta` o `ple_conv1d` en BF16.

## Enlaces
- Repositorio GGUF: https://huggingface.co/jav91638/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Imatrix utilizada: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/blob/main/imatrix-Qwen4-35B-A3B.gguf
- LoRA de 138 MB: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- API de OpenUncensored: https://openuncensored.com/models/qwen4-35b-a3b-uncensored
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
