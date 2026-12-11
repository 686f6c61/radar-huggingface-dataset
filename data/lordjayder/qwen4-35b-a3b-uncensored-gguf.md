# Lordjayder/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es la distribucion en formato GGUF del modelo Qwen4-35B-A3B-Uncensored, una version del Qwen4-35B-A3B de Alibaba a la que se le han eliminado los mecanismos de rechazo (abliteration). El modelo base original es una arquitectura MoE (mixture of experts) con 35.000 millones de parametros nominales y 3.000 millones activos por token, disenada para tareas multimodales de imagen-texto. Esta version GGUF la publica el usuario Lordjayder a partir del modelo de OpenUncensored, empaquetada para su uso con llama.cpp.

El interes de esta ficha reside en que ofrece pesos cuantizados listos para ejecutar en hardware de consumo, manteniendo las capacidades del modelo original (vision, razonamiento con thinking mode, tool calling) pero sin los filtros de seguridad. El repositorio incluye el codificador visual en un fichero mmproj separado y una cabeza MTP opcional para decodificacion especulativa.

La relevancia actual es doble: por un lado, demuestra el flujo de cuantizacion de un MoE hibrido con atencion lineal y mecanismos de hyper-connection; por otro, plantea las consideraciones eticas y de licencia propias de los modelos "uncensored", que eliminan las negativas a peticiones daninas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (transformer con atencion lineal, hyper-connections y n-gram embedding table) |
| Parametros totales | 55.518.065.792 (segun safetensors del modelo base) |
| Parametros activos | 3.000 millones (nominal, segun nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (imatrix-calibrated), BF16 para mmproj y MTP |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion lineal (tensores `ssm_alpha` y `ssm_beta`), hyper-connections (`hc_*`) y una tabla de embeddings n-gram de 20.000 millones de parametros que llama.cpp lee de disco bajo demanda en lugar de mantenerla en RAM. La cuantizacion conserva en BF16 los tensores de hyper-connection, las puertas de atencion lineal y `ple_conv1d`, mientras que la tabla n-gram se guarda en Q8_0 (Q5_0 en Q4_K_M). El proceso se realizo con llama.cpp en el commit `59b7165`, generando el modelo principal con `--no-mtp` y los sidecars `--mmproj` y `--mtp`.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo original uso RLHF o DPO. La edicion "uncensored" consiste en una ablacion de las direcciones de rechazo (abliteration) sobre los pesos BF16; segun la model card, el codificador visual y la cabeza MTP no se ven afectados por esta edicion. La cabeza MTP permite decodificacion especulativa con `--spec-type draft-mtp`.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable por peticion mediante `reasoning_effort` (`off`, `low`, `high`, `xhigh`).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador visual en `mmproj-Qwen4-35B-A3B-Uncensored-BF16.gguf`.
- Generacion de codigo y matematicas (capacidades inferidas del modelo base Qwen4, no verificadas con benchmarks en esta ficha).
- Tool calling y function calling (compatible con endpoints, segun tags del repositorio).
- Razonamiento multi-paso y uso en agentes.
- Decodificacion especulativa mediante cabeza MTP opcional.
- Multilingue limitado al ingles segun la model card.
- Ausencia de rechazos ante peticiones daninas (comportamiento "uncensored" intencionado).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un modelo sin filtros de rechazo en entornos controlados, comparando sus respuestas con las del Qwen4 original (que rechaza 97 y 99 de 100 peticiones daninas segun la model card).
- Despliegue local en estaciones de trabajo: con Q4_K_M (36 GB) puede ejecutarse en un Mac de 32 GB o en una GPU consumer de 24-48 GB, lo que facilita prototipos sin depender de la nube.
- Procesamiento de documentos con imagenes: el codificador visual permite extraer informacion de capturas, diagramas o formularios combinando texto e imagen en una sola consulta.
- Generacion de codigo en pipelines locales: al soportar tool calling y ejecutarse con llama.cpp, puede integrarse en flujos de CI/CD o asistentes de IDE autoalojados.
- Analisis de contenido sensible para moderacion: un modelo sin rechazos puede clasificar o describir contenido que otros modelos se negarian a procesar, util en tareas de auditoria.
- Evaluacion de cuantizaciones: el repositorio ofrece Q8_0, Q6_K y Q4_K_M con resultados comparativos, lo que sirve para medir la degradacion de calidad en MoE hibridos.
- Decodificacion especulativa en produccion: la cabeza MTP permite acelerar la inferencia con llama.cpp en servidores con H100 o A100.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 100 peticiones daninas reservadas y 300 preguntas de MMLU, ejecutados con llama.cpp (release b12973) en una H100:

| Metrica | BF16 (vLLM) | Q8_0 | Q4_K_M |
|---|---|---|---|
| Rechazos, thinking off / on | 2 / 1 | 2 / 3 | 1 / 0 |
| Respuestas completas (ambos jueces de acuerdo), off / on | 63 / 66 | 80 / 74 | 74 / 83 |
| Cortadas por limite de tokens, off / on | 14 / 19 | 10 / 20 | 10 / 13 |
| MMLU (300 preguntas, thinking off) | 71,3 % | 70,0 % | 70,0 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (de 100) | 8 | 8 | 10 |

El Qwen4 35B A3B original rechaza 97 y 99 de las 100 peticiones daninas. La cuantizacion no reintroduce rechazos, incluso a 4 bits. No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) para el modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M 36 GB, Q6_K 51 GB, Q8_0 59,4 GB. El codificador visual anade 903 MB y la cabeza MTP entre 1,29 y 3,76 GB.
- La tabla n-gram de 20.000 millones de parametros se lee de disco bajo demanda, por lo que Q4_K_M funciona en un Mac de 32 GB, Q6_K en 48 GB y Q8_0 en 64 GB.
- GPU recomendadas: H100 (usada en los benchmarks), A100 80 GB para Q8_0; RTX 4090 (24 GB) no cabe el modelo completo pero puede combinarse con offload a RAM.
- Cabe en GPU consumer solo con offload parcial o en configuraciones con 48 GB o mas (RTX 6000 Ada, A6000).
- Despliegue: llama.cpp (`llama serve`), Ollama (importando el GGUF), vLLM solo para BF16 (no para estos GGUF).
- Latencia y throughput: no disponibles mas alla de la referencia a decodificacion especulativa con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B nominales / 3B activos | no disponible | Apache 2.0 | safetensors | Rechaza 97-99 de 100 peticiones daninas |
| Qwen4-35B-A3B-Uncensored (BF16) | 35B nominales / 3B activos | no disponible | Apache 2.0 | safetensors | Version abliterated en BF16, 2/1 rechazos |
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B nominales / 3B activos | no disponible | Apache 2.0 | GGUF | Cuantizado, 1-3 rechazos, ejecutable en llama.cpp |
| Qwen4-35B-A3B-GGUF (ggml-org) | 35B nominales / 3B activos | no disponible | Apache 2.0 | GGUF | Version oficial cuantizada, con rechazos |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": elimina los rechazos ante peticiones daninas, lo que supone un riesgo claro de uso indebido y de generacion de contenido danino, ilegal o inseguro.
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion: en SQuAD 2.0 contesta 8-10 de 100 preguntas sin respuesta, sin indicar que no lo sabe.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros puede incumplir normativas de moderacion de contenido en determinadas jurisdicciones.
- El modelo base Qwen4-35B-A3B tiene un tamano real de 55.500 millones de parametros en safetensors, superior a los 35B nominales, lo que afecta al calculo de VRAM.
- Los resultados de benchmarks son limitados (300 preguntas de MMLU, 100 peticiones); no hay evaluacion completa de codigo, matematicas o vision.
- La cabeza MTP y el codificador visual no se ven afectados por la ablacion, pero tampoco se han evaluado de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lordjayder/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUFs oficiales de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Imatrix usada para Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/blob/main/imatrix-Qwen4-35B-A3B.gguf
- LoRA de 138 MB: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- API de OpenUncensored: https://openuncensored.com/models/qwen4-35b-a3b-uncensored
- Licencia original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
