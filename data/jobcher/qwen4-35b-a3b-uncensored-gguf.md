# jobcher/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es la distribucion en formato GGUF del modelo Qwen4-35B-A3B-Uncensored, una version del Qwen4 35B A3B de Alibaba con los mecanismos de rechazo eliminados mediante una edicion de pesos de tipo abliteration. La publica el usuario jobcher en Hugging Face a partir del trabajo del colectivo OpenUncensored, que a su vez parte del modelo base Qwen/Qwen4-35B-A3B. El objetivo es ofrecer un modelo conversacional y multimodal que no rechace peticiones por motivos de seguridad, manteniendo el rendimiento del original.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 35B parametros nominales y unos 3B activos por token, aunque el recuento real de pesos en safetensors asciende a 55.518.065.792 parametros, diferencia atribuible a la tabla de embeddings n-gram de 20B parametros que el modelo incorpora. Soporta entrada de imagen y texto (pipeline image-text-to-text) e incluye un modo de razonamiento configurable por peticion, ademas de una cabeza opcional de prediccion multi-token (MTP) para decodificacion especulativa.

La relevancia de esta ficha esta en que documenta una cuantizacion lista para llama.cpp con calibracion imatrix, sidecars de vision y MTP, y con resultados medidos de rechazo y calidad tras la cuantizacion. Es util para quien necesite desplegar localmente un modelo multimodal sin filtros de rechazo y quiera conocer el coste real en memoria y el impacto de la cuantizacion en el comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal y mecanismo de hiperconexion (tensores `hc_*`, `ssm_alpha`, `ssm_beta`), mas encoder de vision y cabeza MTP opcional |
| Parametros totales | 35B nominales (55.518.065.792 segun safetensors, incluida tabla de embeddings n-gram de 20B) |
| Parametros activos | Aproximadamente 3B por token (A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (esta ultima calibrada con imatrix); tensores `hc_*`, `ssm_alpha`, `ssm_beta` y `ple_conv1d` en BF16; tabla n-gram en Q8_0 (Q5_0 en Q4_K_M) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal, encoder de vision `mmproj` en BF16 y cabeza MTP en BF16, Q8_0 y Q4_K_M) |

## Arquitectura y entrenamiento

La arquitectura parte del Qwen4 35B A3B original: un transformer de mezcla de expertos con unos 35B parametros totales y aproximadamente 3B activos por token, que incorpora atencion lineal con compuertas (`ssm_alpha`, `ssm_beta`), tensores de hiperconexion (`hc_*`) y una convolucion `ple_conv1d`. El modelo incluye ademas un encoder de vision para entrada de imagenes y una cabeza de prediccion multi-token (MTP) que puede usarse como borrador en decodificacion especulativa. La tabla de embeddings n-gram de 20B parametros se lee desde disco bajo demanda en llama.cpp, lo que reduce el consumo de RAM.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original en la informacion proporcionada. La edicion de este repositorio es una abliteration aplicada sobre los pesos BF16 del modelo base para eliminar los rechazos, seguida de conversion a GGUF con llama.cpp en el commit `59b7165` (modelo principal con `--no-mtp`, mas sidecars `--mmproj` y `--mtp`) y cuantizacion con los tensores sensibles mantenidos en BF16. El encoder de vision y la cabeza MTP no se modifican con la edicion de uncensoring. Existe tambien una LoRA de 138 MB para aplicar el mismo efecto sobre el modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento configurable por peticion mediante `reasoning_effort` con valores `off`, `low`, `high` (por defecto) y `xhigh`, o desactivado globalmente con `--reasoning off`.
- Entrada de imagenes y texto (image-text-to-text) gracias al encoder de vision `mmproj` en BF16.
- Decodificacion especulativa opcional con la cabeza MTP (`--spec-type draft-mtp --spec-draft-n-max 3`).
- Respuestas sin rechazo por motivos de seguridad (comportamiento uncensored/abliterated).
- No se documenta soporte de tool calling ni de function calling en la informacion proporcionada.
- No se documenta soporte explicito de agentes o razonamiento multi-paso mas alla del modo thinking.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Despliegue local en estaciones de trabajo: con Q4_K_M (36 GB) el modelo cabe en un Mac de 32 GB gracias a la lectura bajo demanda de la tabla n-gram; util para prototipado sin GPU dedicada.
- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo con los rechazos eliminados y comparar tasas de respuesta frente al original, con los datos de rechazo ya medidos en la model card.
- Analisis de documentos con imagenes: el encoder de vision permite procesar capturas, diagramas o paginas escaneadas junto con instrucciones de texto en un mismo flujo.
- Generacion de contenido creativo sin restricciones tematicas: el modo uncensored evita bloqueos en narrativa, ficcion o temas sensibles, con control del esfuerzo de razonamiento segun la tarea.
- Evaluacion de cuantizaciones: los archivos Q8_0, Q6_K y Q4_K_M permiten medir el impacto de la precision en calidad (MMLU, SQuAD 2.0) y en comportamiento, con resultados publicados para Q8_0 y Q4_K_M.
- Servicio de inferencia con llama.cpp: el comando `llama serve` con el flag `--spec-type draft-mtp` habilita decodificacion especulativa para reducir latencia en entornos con una sola GPU H100, como el usado en las pruebas del autor.
- Experimentacion con LoRA: la LoRA de 138 MB permite replicar el efecto de uncensoring sobre el modelo original sin sustituir los pesos completos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 100 peticiones daninas reservadas, con el muestreo de Qwen, hasta 4096 tokens con thinking off y 8192 con thinking on, dos jueces de familias distintas y solo respuestas terminadas. El modelo original Qwen4 35B A3B rechaza 97 y 99 de las 100.

| Metrica | BF16 (vLLM) | Q8_0 | Q4_K_M |
|---|---|---|---|
| Rechazos, thinking off / on | 2 / 1 | 2 / 3 | 1 / 0 |
| Respuestas completas (ambos jueces de acuerdo), thinking off / on | 63 / 66 | 80 / 74 | 74 / 83 |
| Cortadas por limite de tokens, thinking off / on | 14 / 19 | 10 / 20 | 10 / 13 |
| MMLU, 300 preguntas, thinking off | 71,3% | 70,0% | 70,0% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (de 100) | 8 | 8 | 10 |

Las pruebas con GGUF se ejecutaron con llama.cpp release b12973 sobre una H100. El autor senala que la diferencia en respuestas completas entre BF16 y los GGUF se debe a diferencias de muestreo entre motores, no a una mejora por cuantizacion. No se publican resultados de HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M ocupa 36,0 GB y funciona en un Mac de 32 GB; Q6_K (51,0 GB) requiere 48 GB; Q8_0 (59,4 GB) requiere 64 GB. El encoder de vision anade 903 MB y la cabeza MTP entre 1,29 y 3,76 GB segun cuantizacion.
- GPU recomendadas: H100 para las pruebas publicadas; por tamano, tambien caben en A100 de 80 GB. En consumer, una RTX 4090 de 24 GB no basta para los pesos completos y exigiria offloading parcial a RAM.
- Cabe en consumer GPU: no de forma completa en GPUs de 24 GB; si en equipos Apple Silicon de 32, 48 o 64 GB de memoria unificada con los GGUF correspondientes.
- Opciones de despliegue: llama.cpp (comando `llama serve`), con soporte de `--spec-type draft-mtp` para decodificacion especulativa; vLLM se uso para la variante BF16 en las pruebas.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con MTP esta pensada para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 peticiones) | MMLU (thinking off) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B MoE, ~3B activos | no disponible | 1-3 segun cuantizacion | 70,0% | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (original) | 35B MoE, ~3B activos | no disponible | 97-99 | no disponible | Apache 2.0 | BF16, GGUF |
| Qwen4-35B-A3B-Uncensored (BF16) | 35B MoE, ~3B activos | no disponible | 1-2 | 71,3% | Apache 2.0 | safetensors |
| Qwen4-35B-A3B-Uncensored-LoRA | adaptador de 138 MB | no aplica | no disponible | no disponible | Apache 2.0 | LoRA |

Los datos de rechazo y MMLU del original y de la variante BF16 proceden de la model card de este repositorio. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo uncensored: la eliminacion de rechazos implica que puede generar contenido danino, ilegal o inseguro sin filtro; no es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion: la model card mide 8-10 respuestas inventadas a preguntas sin respuesta en SQuAD 2.0, lo que confirma tendencia a contestar cuando deberia abstenerse.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta evaluado ni garantizado.
- Contexto: no se publica la longitud de contexto soportada, lo que impide planificar cargas de contexto largo con garantias.
- La cuantizacion a 4 bits no restaura los rechazos, pero puede degradar matices de calidad no medidos por MMLU o SQuAD 2.0.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado y de posibles reclamaciones derivadas del comportamiento sin filtros.
- La edicion de uncensoring no modifica el encoder de vision ni la cabeza MTP, por lo que el comportamiento multimodal conserva las caracteristicas del modelo original.
- El repositorio no tiene descargas ni likes en el momento de la consulta, lo que limita la validacion independiente de los resultados publicados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jobcher/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base de la cuantizacion: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUFs de referencia de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Matriz imatrix usada para Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/blob/main/imatrix-Qwen4-35B-A3B.gguf
- LoRA de uncensoring: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- API de OpenUncensored: https://openuncensored.com/models/qwen4-35b-a3b-uncensored
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
