# cc1244578151/my-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Esta ficha describe una cuantizacion GGUF del modelo Qwen4-35B-A3B-Uncensored, publicado por el usuario cc1244578151 en Hugging Face y derivado del trabajo de OpenUncensored sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de una variante "abliterated" (sin rechazos) del modelo Qwen4 35B A3B, una arquitectura MoE con 55.518.065.792 parametros totales y 3.000 millones de parametros activos por token, disenada para ejecutarse en llama.cpp con soporte de vision (image-text-to-text).

El modelo resuelve el problema de los rechazos en modelos alineados: el Qwen4 original rechaza 97-99 de cada 100 peticiones daninas segun la model card, mientras que esta version reduce esa cifra a 1-3. La cuantizacion se ha realizado manteniendo tensores criticos (hyper-connection, gates de atencion lineal y ple_conv1d) en BF16, con la tabla de embeddings n-grama en Q8_0 y calibracion imatrix para Q4_K_M, de modo que la perdida de calidad es minima (MMLU 70,0% frente a 71,3% en BF16).

Es relevante para desarrolladores que necesitan un modelo MoE grande con vision, contexto amplio y modo de razonamiento configurable, ejecutable en hardware de consumo (32 GB de RAM para Q4_K_M) y con licencia Apache 2.0. La fecha de creacion (diciembre de 2026) y el hecho de que no tenga descargas ni likes indican que es un artefacto muy reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atencion lineal y hyper-connections; incluye encoder de vision y cabeza MTP opcional |
| Parametros totales | 55.518.065.792 |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (mas BF16 para el encoder de vision y la cabeza MTP) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 55.518 millones de parametros totales y 3.000 millones activos por token, lo que le permite un coste de inferencia comparable a un modelo denso de 3B pese a su tamano total. Incorpora innovaciones tecnicas poco habituales: hyper-connections (tensores `hc_*`), atencion lineal con gates (`ssm_alpha`, `ssm_beta`) y convoluciones `ple_conv1d`, ademas de una tabla de embeddings n-grama de 20.000 millones de parametros que llama.cpp lee de disco bajo demanda en lugar de mantenerla en RAM. Dispone de un encoder de vision separado (mmproj) para entrada de imagenes y de una cabeza de prediccion multi-token (MTP) opcional para decodificacion especulativa.

El proceso de "uncensoring" (abliteration) elimina los rechazos mediante una edicion de pesos sobre el modelo original; segun la model card, la edicion no altera el encoder de vision ni la cabeza MTP. La cuantizacion se realizo con llama.cpp en el commit `59b7165`, convirtiendo desde pesos BF16 con `--no-mtp` y anadiendo los sidecars `--mmproj` y `--mtp`; los tensores de hyper-connection, gates de atencion lineal y `ple_conv1d` se mantuvieron en BF16, la tabla n-grama en Q8_0 (Q5_0 en Q4_K_M) y Q4_K_M se calibro con la imatrix de ggml-org. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento configurable por peticion mediante `reasoning_effort` con valores `off`, `low`, `high` (por defecto) y `xhigh`, o desactivable en el servidor con `--reasoning off`.
- Entrada de imagenes (pipeline image-text-to-text) mediante el encoder de vision `mmproj` en BF16.
- Decodificacion especulativa con cabeza MTP opcional (`--spec-type draft-mtp --spec-draft-n-max 3`).
- Ejecucion en llama.cpp con servidor compatible con endpoints (`endpoints_compatible`).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni razonamiento agente multi-paso; deben verificarse empiricamente.

## Casos de uso

- Generacion creativa sin restricciones de contenido: el modelo responde a peticiones que el Qwen4 original rechazaria (97-99 de cada 100 segun la model card), lo que lo hace adecuado para escritura de ficcion adulta, guiones o roleplay donde los filtros de alineamiento resultan obstructivos.
- Analisis de imagenes en local: gracias al encoder de vision BF16 y al formato GGUF, se puede desplegar en un equipo con 48-64 GB de RAM para tareas de descripcion de imagenes, extraccion de texto o respuesta a preguntas visuales sin depender de APIs externas.
- Asistente conversacional de larga duracion: la arquitectura MoE con 3B activos mantiene un coste de inferencia bajo por token, adecuado para sesiones multi-turno en las que el contexto crece y se necesita throughput sostenido.
- Investigacion sobre alineamiento y seguridad: util como modelo de control para estudiar diferencias de comportamiento entre un modelo alineado y su version abliterated, comparando tasas de rechazo, calidad (MMLU 70,0% en Q4_K_M) y alucinacion (SQuAD 2.0).
- Despliegue en hardware de consumo: Q4_K_M (36,0 GB) cabe en un Mac de 32 GB y Q6_K (51,0 GB) en uno de 48 GB, lo que permite prototipado y demos en estaciones de trabajo sin GPU dedicada.
- Generacion de codigo y texto tecnico en ingles: aunque no se documenta tool calling, el modelo puede emplearse para autocompletado, explicacion de fragmentos y generacion de documentacion en pipelines de desarrollo que toleren un modelo sin garantias de alineamiento.
- Servicio de inferencia con decodificacion especulativa: la cabeza MTP permite acelerar la generacion en llama.cpp, util para servir respuestas interactivas en entornos con latencia ajustada.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre 100 peticiones daninas retenidas, con muestreo de Qwen, hasta 4.096 tokens sin thinking y 8.192 con thinking, dos jueces de familias distintas y solo respuestas terminadas evaluadas. Ejecutado en llama.cpp (release b12973) sobre una H100; la columna BF16 corresponde al modelo completo en vLLM.

| Metrica | BF16 (vLLM) | Q8_0 | Q4_K_M |
|---|---|---|---|
| Rechazos, thinking off / on | 2 / 1 | 2 / 3 | 1 / 0 |
| Respuestas completas (ambos jueces de acuerdo), thinking off / on | 63 / 66 | 80 / 74 | 74 / 83 |
| Cortadas por limite de tokens, thinking off / on | 14 / 19 | 10 / 20 | 10 / 13 |
| MMLU, 300 preguntas, thinking off | 71,3% | 70,0% | 70,0% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (de 100) | 8 | 8 | 10 |

El Qwen4 35B A3B original rechaza 97 y 99 de las 100 peticiones. La model card senala que la cuantizacion no reintroduce rechazos ni siquiera a 4 bits, y que las diferencias de respuestas completas entre motores se atribuyen a diferencias de muestreo, no a ganancia por cuantizacion; MMLU (p > 0,6) y SQuAD 2.0 se mantienen sin cambios.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere 32 GB de RAM (36,0 GB de fichero, con tabla n-grama leida de disco), Q6_K 48 GB (51,0 GB) y Q8_0 64 GB (59,4 GB).
- Encoder de vision adicional: 903 MB (mmproj BF16) si se usa entrada de imagenes.
- Cabeza MTP opcional: 3,76 GB (BF16), 2,02 GB (Q8_0) o 1,29 GB (Q4_K_M).
- GPU recomendadas: la model card solo documenta pruebas en una H100; no se especifican requisitos de VRAM en GPU para cada cuantizacion.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el diseno esta orientado a ejecucion en RAM (Mac de 32/48/64 GB) con llama.cpp.
- Opciones de despliegue: llama.cpp (comando `llama serve -hf ...`), con soporte de servidor compatible con endpoints; vLLM solo se menciona para el modelo BF16 completo.
- Latencia y throughput: no disponibles; la decodificacion especulativa con MTP (`--spec-draft-n-max 3`) puede reducirlos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-Uncensored GGUF) | 55,5B / 3B | no disponible | Apache 2.0 | GGUF | Abliterated, vision, MTP; MMLU 70,0% (Q4_K_M) |
| Qwen/Qwen4-35B-A3B (original) | 55,5B / 3B | no disponible | Apache 2.0 | safetensors | Alineado; rechaza 97-99 de 100 peticiones daninas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 55,5B / 3B | no disponible | Apache 2.0 | safetensors | Version completa sin cuantizar; 2/1 rechazos, MMLU 71,3% |
| ggml-org/Qwen4-35B-A3B-GGUF | 55,5B / 3B | no disponible | Apache 2.0 | GGUF | Cuantizaciones del original alineado, misma receta de ficheros |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros fabricantes (por ejemplo, alternativas densas o MoE de tamano similar); esos datos no estan disponibles.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: responde a peticiones daninas que el original rechaza; no debe desplegarse en aplicaciones orientadas al publico sin filtros externos.
- Riesgo de alucinacion: en SQuAD 2.0 contesta igualmente 8-10 de cada 100 preguntas sin respuesta, comportamiento similar al BF16 pero no nulo.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen4, hereda los sesgos del modelo original.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta validado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo editado; la responsabilidad legal del contenido generado recae en el desplegador.
- Longitud de contexto no disponible: no se puede planificar el uso con documentos largos sin verificacion empirica.
- Artefacto con 0 descargas y 0 likes y creado en diciembre de 2026: sin validacion independiente por la comunidad; conviene reproducir los benchmarks antes de usarlo en produccion.
- La model card solo aporta mediciones en una H100 con llama.cpp; el rendimiento en otras GPU o en CPU no esta cuantificado.
- El proceso de abliteration puede degradar capacidades no medidas (razonamiento complejo, codigo, matematicas); la unica metrica de calidad publicada es MMLU y SQuAD 2.0.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/cc1244578151/my-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA de 138 MB para el modelo original: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- GGUFs de referencia de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Imatrix usada para Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/blob/main/imatrix-Qwen4-35B-A3B.gguf
- API de OpenUncensored: https://openuncensored.com/models/qwen4-35b-a3b-uncensored
- Sitio de OpenUncensored: https://openuncensored.com
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
