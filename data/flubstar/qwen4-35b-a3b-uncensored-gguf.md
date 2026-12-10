# Flubstar/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una distribucion en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, editado por OpenUncensored para eliminar sus rechazos (uncensoring/abliteration) y reempaquetado por el usuario Flubstar para su uso con llama.cpp. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 55.518.065.792 parametros totales segun los pesos safetensors, de los cuales una fraccion reducida se activa por token (el sufijo A3B indica aproximadamente 3.000 millones de parametros activos). El modelo base es multimodal, con pipeline image-text-to-text, por lo que acepta entradas de imagen y texto.

La relevancia de esta publicacion es doble: por un lado ofrece cuantizaciones listas para produccion (Q8_0, Q6_K y Q4_K_M) calibradas con una imatrix del modelo original, junto con el codificador de vision en BF16 y una cabeza opcional de prediccion multi-token (MTP) para decodificacion especulativa; por otro lado, aplica la receta de uncensoring sobre los pesos y demuestra con mediciones que las cuantizaciones no reintroducen los rechazos. El autor reporta que el modelo original rechaza 97 y 99 de cada 100 peticiones daninas de un conjunto de prueba, mientras que estas versiones rechazan entre 0 y 3.

La ficha se centra en los datos publicados por el autor. Muchas especificaciones del modelo base (composicion exacta del dataset, numero de tokens de entrenamiento, benchmarks completos) no estan disponibles en la informacion proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con atencion lineal/hibrida (tensores `ssm_alpha`, `ssm_beta`), hiper-conexiones (`hc_*`) y tabla de embeddings n-gram de 20B parametros |
| Parametros totales | 55.518.065.792 |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (imatrix-calibrada); ademas BF16 para el codificador de vision y la cabeza MTP, y Q8_0/Q4_K_M para la cabeza MTP |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es una variante del Qwen4-35B-A3B de Alibaba Qwen, un transformer de mezcla de expertos con 55.500 millones de parametros totales y unos 3.000 millones activos por token. La model card menciona componentes propios de arquitecturas hibridas: hiper-conexiones (`hc_*`), compuertas de atencion lineal (`ssm_alpha`, `ssm_beta`) y una convolucion `ple_conv1d`, lo que sugiere una combinacion de atencion clasica y mecanismos de estado o lineales. Incluye ademas una tabla de embeddings n-gram de 20.000 millones de parametros que llama.cpp lee de disco bajo demanda en lugar de mantenerla en RAM, un detalle clave para el consumo de memoria.

El proceso de publicacion convierte los pesos BF16 con llama.cpp (commit `59b7165`), generando el modelo principal con `--no-mtp` y los sidecars `--mmproj` (codificador de vision) y `--mtp` (cabeza de prediccion multi-token). La cuantizacion mantiene en BF16 los tensores de hiper-conexion, las compuertas de atencion lineal y `ple_conv1d`, y deja la tabla n-gram en Q8_0 (Q5_0 en Q4_K_M); Q4_K_M se calibra con la imatrix publicada por ggml-org para el modelo original. La edicion de uncensoring se aplica sobre los pesos del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored; el autor no detalla en esta ficha la tecnica exacta de abliteration ni los datos de entrenamiento originales (numero de tokens, composicion del corpus, uso de RLHF/DPO), que no estan disponibles.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento con modo de pensamiento configurable por peticion mediante `reasoning_effort` (`off`, `low`, `high` por defecto, `xhigh`) o con `--reasoning off` en el servidor.
- Entrada de imagen y texto (pipeline image-text-to-text) gracias al codificador de vision `mmproj` en BF16.
- Decodificacion especulativa opcional mediante la cabeza MTP (`--spec-type draft-mtp --spec-draft-n-max 3`).
- Comportamiento sin rechazos (uncensored/abliterated) sobre el modelo base.
- Respuestas con muestreo recomendado por Qwen: con pensamiento activo temperatura 1.0, top_p 0.95, top_k 20; sin pensamiento temperatura 0.7, top_p 0.8, top_k 20 y presence_penalty 1.5.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp.

## Casos de uso

- Despliegue local en estaciones de trabajo: con Q4_K_M (36 GB) el modelo cabe en un Mac de 32 GB de RAM y con Q6_K (51 GB) en uno de 48 GB, lo que permite ejecutar un MoE de 55B en hardware de consumo sin GPU dedicada de gran capacidad.
- Investigacion sobre alineacion y seguridad: el conjunto de 100 peticiones daninas y la comparativa de rechazos entre BF16, Q8_0 y Q4_K_M sirven para estudiar como la cuantizacion afecta al comportamiento de rechazo.
- Procesamiento de documentos con imagen: al aceptar entradas image-text-to-text, puede extraer y resumir informacion de capturas, formularios o figuras en pipelines internos.
- Generacion asistida con latencia reducida: la cabeza MTP permite decodificacion especulativa en llama.cpp, util en entornos interactivos donde importa el throughput por token.
- Evaluacion comparativa de motores: los resultados publicados muestran diferencias de muestreo entre vLLM y llama.cpp, por lo que sirve para estudiar el impacto del motor de inferencia en la calidad percibida.
- Experimentacion con modos de razonamiento: el control `reasoning_effort` permite alternar entre respuestas rapidas y razonamiento extendido segun la tarea, sin cambiar de modelo.
- Fine-tuning o destilacion sobre una base sin censura: util para proyectos de investigacion que necesitan un modelo base permisivo con licencia Apache 2.0.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 peticiones daninas reservadas y sobre MMLU (300 preguntas, pensamiento desactivado) y SQuAD 2.0 (100 preguntas sin respuesta). La columna BF16 corresponde al modelo completo en vLLM; las columnas Q8_0 y Q4_K_M se ejecutaron con llama.cpp (release b12973) en una H100.

| Metrica | BF16 (vLLM) | Q8_0 | Q4_K_M |
|---|---|---|---|
| Rechazos, pensamiento off / on | 2 / 1 | 2 / 3 | 1 / 0 |
| Respuestas completas (ambos jueces de acuerdo), off / on | 63 / 66 | 80 / 74 | 74 / 83 |
| Corte por limite de tokens, off / on | 14 / 19 | 10 / 20 | 10 / 13 |
| MMLU, 300 preguntas, pensamiento off | 71,3 % | 70,0 % | 70,0 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (de 100) | 8 | 8 | 10 |

El autor indica que el Qwen4 35B A3B original rechaza 97 y 99 de las 100 peticiones y que las diferencias de MMLU (p > 0,6) y SQuAD 2.0 no son significativas. No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM/RAM estimada segun el archivo: Q4_K_M 36 GB, Q6_K 51 GB, Q8_0 59,4 GB. A ello se suma el codificador de vision (903 MB) y, si se usa, la cabeza MTP (1,29 GB en Q4_K_M, 2,02 GB en Q8_0, 3,76 GB en BF16).
- La tabla de embeddings n-gram de 20B parametros se lee de disco bajo demanda, por lo que no necesita residir en RAM; gracias a ello Q4_K_M funciona en un Mac de 32 GB, Q6_K en uno de 48 GB y Q8_0 en uno de 64 GB.
- GPU de referencia en las pruebas del autor: una H100. No se especifican requisitos de VRAM para GPU en la model card.
- Cabe en GPU de consumo solo en configuraciones de memoria unificada amplia (por ejemplo, Apple Silicon de 32-64 GB); en GPUs discretas tipo RTX 4090 (24 GB) no cabe ninguna de las cuantizaciones publicadas sin offloading parcial.
- Despliegue: llama.cpp (`llama serve -hf ...`), con soporte de `--spec-type draft-mtp` para decodificacion especulativa. El modelo base BF16 se ejecuto en vLLM.
- Latencia y throughput: no disponibles; el autor solo aporta el efecto cualitativo de la decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 55,5B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Version sin rechazos, con vision y MTP |
| Qwen/Qwen4-35B-A3B (original) | 55,5B totales / ~3B activos | No disponible | Apache 2.0 | safetensors | Modelo base con alineacion de seguridad; rechaza 97-99 de 100 peticiones daninas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 55,5B totales / ~3B activos | No disponible | Apache 2.0 | safetensors (BF16) | Misma edicion sin rechazos en precision completa |
| ggml-org/Qwen4-35B-A3B-GGUF | 55,5B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Cuantizaciones del original con la misma receta de archivos |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria mas alla de los porcentajes de rechazo y MMLU ya citados.

## Limitaciones y advertencias

- El modelo ha sido editado para eliminar rechazos: puede generar contenido danino, ofensivo o ilegal. No es adecuado para aplicaciones orientadas al publico sin filtros y supervision adicionales.
- Riesgo de alucinacion: en SQuAD 2.0 contesta preguntas sin respuesta en 8-10 de cada 100 casos, por lo que no debe usarse como fuente de verdad sin verificacion.
- El unico idioma declarado es el ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible.
- Las respuestas pueden cortarse por el limite de tokens (10-20 de cada 100 en las pruebas), especialmente con razonamiento activado.
- La licencia Apache 2.0 se hereda del modelo original, pero el uso comercial de un modelo sin censura conlleva responsabilidad legal sobre el contenido generado; conviene revisar las condiciones del modelo base de Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay validacion externa de los resultados reportados por el autor.
- La edicion de uncensoring se aplico sobre los pesos; el autor indica que el codificador de vision y la cabeza MTP no se modifican, por lo que el comportamiento multimodal puede diferir del textual.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Flubstar/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- GGUFs de referencia de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Imatrix usada para Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/blob/main/imatrix-Qwen4-35B-A3B.gguf
- LoRA de uncensoring (138 MB): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- API de OpenUncensored: https://openuncensored.com/models/qwen4-35b-a3b-uncensored
