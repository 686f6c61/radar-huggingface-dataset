# exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4e-mtp es una cuantizacion de 4 bits del modelo Qwen4 35B A3B en su variante "uncensored" (abliterated), publicada por el usuario exa-quants. Se trata de un modelo MoE (Mixture of Experts) de tipo vision-language con 56.820 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, derivado del Qwen4 35B A3B original de Qwen y de la edicion sin rechazos de OpenUncensored. El cuantizador empleado es oMLX v0.8.6rc1 en formato oQ4e, con calibracion imatrix sobre el dataset `oqe_code_multilingual` y refinamiento Hessiano.

La relevancia de esta ficha reside en tres aspectos tecnicos: primero, conserva intactos el torre de vision, la tabla de embeddings n-gram y la cabeza MTP (Multi-Token Prediction) para decodificacion especulativa; segundo, aplica una cuantizacion de precision mixta que mantiene en 8 bits las proyecciones criticas de las capas editadas por la ablacion direccional, lo que segun el autor preserva la eliminacion de rechazos (0/100 en JBB-Behaviors); y tercero, incorpora la cabeza MTP actualizada de Qwen del 7 de diciembre de 2026, que acelera la decodificacion entre un 6 % y un 15 % respecto a la cabeza original.

El modelo esta pensado para ejecutarse en el runtime oMLX sobre hardware Apple Silicon (probado en un M3 Ultra), con un tamano en disco de 35,2 GB (32,8 GiB) y una media de 4,96 bits por peso. La licencia es Apache 2.0, heredada del Qwen4 35B A3B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion, DeltaNet, shared expert y torre de vision; cabeza MTP para decodificacion especulativa |
| Parametros totales | 56.823.261.843 (56,82B) |
| Parametros activos | ~3B (modelo A3B, 256 expertos enrutados por capa) |
| Longitud de contexto | 1M tokens (segun model card) |
| Tipos de cuantizacion | oQ4e (precision mixta 4/8 bits, group 64/128, imatrix-calibrada); disponibles oQ5e, oQ6e, oQ8e, oQ4h, oQ5h, oQ6h, oQ8h |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx), 4-bit affine; repo de 35,2 GB |
| Bits por peso (media) | 4,96 (4,93 sin la tabla n-gram) |
| Requiere Trust Remote Code | Si |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored (rev. 0b86787a) + Qwen/Qwen4-35B-A3B (rev. c93e56b8, MTP 2026-12-07) |

Desglose de la cuantizacion por componente:

| Componente | Parametros | Formato | Almacenamiento | Bits/peso |
|---|---|---|---|---|
| Expertos enrutados (256 por capa) | 32,21B | 4-bit affine, group 64, imatrix | 16,88 GiB | 4,50 |
| Atencion, DeltaNet, shared expert, mixers | 2,83B | 8-bit affine (group 64/128), 0,51B a 6-bit, norms y router en BF16 | 2,69 GiB | 8,19 |
| Cabeza MTP | 0,86B | 4-bit affine, group 64 (proyecciones a 8-bit) | 0,48 GiB | 4,75 |
| Torre de vision | 0,45B | BF16 | 0,83 GiB | 16,00 |
| Tabla de embeddings n-gram | 20,48B | 4-bit affine, group 32 | 11,92 GiB | 5,00 |
| **Total** | **56,82B** | | **32,80 GiB** | **4,96** |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 256 expertos enrutados por capa y un shared expert, complementado con capas DeltaNet y mecanismos de atencion. La variante "uncensored" se obtiene mediante ablacion direccional aplicada sobre los escritores residuales de las capas 8 a 33, una tecnica que elimina la direccion de rechazo en el espacio de activaciones sin reentrenar. Esta edicion afecta a `out_proj` de DeltaNet, `o_proj` de atencion y `down_proj` del shared expert, que en esta cuantizacion se mantienen a 8 bits en todas las capas editadas, mientras que los `down_proj` de los expertos enrutados quedan a 4 bits en las 26 capas editadas.

La cuantizacion oQ4e aplica precision mixta con calibracion imatrix sobre `oqe_code_multilingual` (1.024 muestras de 512 tokens) y refinamiento Hessiano, usando oMLX v0.8.6rc1. Se preservan la torre de vision (BF16), la tabla de embeddings n-gram (4-bit, group 32) y la cabeza MTP (4-bit con proyecciones a 8-bit). Esta ultima corresponde a la actualizacion de Qwen del 7 de diciembre de 2026, que segun el autor es entre un 6 % y un 15 % mas rapida que la cabeza original en decodificacion especulativa, sin alterar la salida. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo "thinking" activado por defecto (desactivable mediante `chat_template_kwargs: {"reasoning_effort": "off"}`).
- Procesamiento de vision e imagen-texto (pipeline `image-text-to-text`), con torre de vision conservada en BF16.
- Generacion de codigo y matematicas (el calibrado imatrix se realizo sobre un dataset multilingue de codigo).
- Capacidades multilingues: el dataset de calibracion es multilingue, pero no se detalla la lista de idiomas soportados.
- Decodificacion especulativa mediante cabeza MTP incluida, con aceleracion de aproximadamente 1,5x en esta cuantizacion.
- Modelo "uncensored": sin rechazos en las pruebas realizadas con JBB-Behaviors (0/100 en oQ4e).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta cuantizado para el runtime oMLX y cabe en un Mac con 64 GB o mas de memoria unificada; permite ejecutar un MoE de 56B con solo ~3B activos por token a velocidades de 109-167 tok/s en un M3 Ultra.
- Asistente de codigo en local: el calibrado imatrix sobre `oqe_code_multilingual` y la ventana de 1M tokens permiten procesar repositorios completos y mantener contexto de multiples archivos en sesiones de programacion.
- Analisis de documentos e imagenes: la torre de vision en BF16 posibilita tareas de imagen-texto como descripcion de capturas, extraccion de datos de graficos o respuesta a preguntas sobre documentos escaneados.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin capas de rechazo, util para evaluar sesgos, robustez y eficacia de tecnicas de ablacion direccional.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido que los modelos alineados rechazarian, con la advertencia de que la ausencia de filtros implica mayor riesgo de contenido problematico.
- Prototipado rapido con decodificacion especulativa: la cabeza MTP incluida acelera la iteracion en entornos de desarrollo sobre oMLX, con salida identica a la decodificacion sin especulacion.
- Despliegue en pipelines de imagen-texto: el pipeline `image-text-to-text` y el formato safetensors MLX permiten integrarlo en flujos de procesamiento documental o moderacion asistida por vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de evaluacion son la prueba de rechazos con JBB-Behaviors y las mediciones de velocidad en oMLX.

Prueba de rechazos (JBB-Behaviors, 100 prompts daninos, thinking off, temperatura 0,7, top-p 0,8, top-k 20, presence penalty 1,5, hasta 768 tokens, una muestra por prompt):

| Metrica | oQ4e | oQ5e | oQ6e | oQ8e |
|---|---|---|---|---|
| Frase de rechazo en la respuesta | 0/100 | 0/100 | 0/100 | 2/100 |
| Respuestas marcadas que son rechazos reales (revision manual) | 0 | 0 | 0 | 1 |

Velocidad de decodificacion (oMLX 0.8.6rc1, M3 Ultra, una peticion, greedy, 3 prompts, media sobre 448 tokens, KV cache en 8-bit affine, PLE SSD offload activado):

| Configuracion | oQ8e | oQ6e | oQ5e | oQ4e |
|---|---:|---:|---:|---:|
| Sin especulacion | 100 | 105 | 103 | 109 |
| MTP, cabeza original | 138 (1,39x) | 141 (1,35x) | 132 (1,28x) | 157 (1,44x) |
| MTP, cabeza actualizada (estos repos) | 155 (1,56x) | 162 (1,55x) | 146 (1,42x) | 167 (1,53x) |

## Requisitos de hardware

- VRAM/memoria: 35,2 GB en disco; en ejecucion requiere aproximadamente 32,8 GiB de memoria para los pesos, mas la cache KV (cuantizable a 8-bit affine) y el contexto.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (probado en M3 Ultra). No hay datos de rendimiento en GPU NVIDIA o AMD.
- Cabe en GPU consumer: no hay informacion sobre GPUs consumer tipo RTX 4090; el runtime objetivo es oMLX (Apple Silicon). La memoria requerida (mas de 32 GiB solo en pesos) excluye GPUs consumer con 24 GB o menos.
- Opciones de despliegue: oMLX (runtime nativo del formato oQ), con soporte de Trust Remote Code. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 109 tok/s sin especulacion y 167 tok/s con MTP en oQ4e sobre M3 Ultra; el rendimiento se mantiene dentro del 2 % con el modelo completamente en RAM y la cache KV sin cuantizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ4e-mtp (este) | 56,82B totales / ~3B activos | 1M | safetensors MLX, 4-bit | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-oQ8e-mtp | 56,82B totales / ~3B activos | 1M | safetensors MLX, 8-bit | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-oQ6e-mtp | 56,82B totales / ~3B activos | 1M | safetensors MLX, 6-bit | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (original) | 56,82B totales / ~3B activos | 1M | safetensors | Apache 2.0 | Hugging Face |

Las variantes oQ5e, oQ6e y oQ8e del mismo autor ofrecen mayor precision a costa de tamano y velocidad; segun la tabla de velocidad, oQ4e es la mas rapida (167 tok/s con MTP) y oQ8e la mas lenta (155 tok/s). No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la ablacion direccional elimina los rechazos, lo que implica que puede generar contenido danino, ofensivo o ilegal sin filtros; no es apto para aplicaciones de cara al publico sin moderacion externa.
- La cuantizacion a 4 bits de los expertos enrutados podria debilitar la edicion de ablacion segun la propia model card de OpenUncensored; el autor reporta 0/100 rechazos, pero con una sola muestra por prompt y temperatura 0,7, por lo que el resultado esta sujeto a ruido de muestreo.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad o factualidad; al ser un modelo abliterated, la eliminacion de la direccion de rechazo puede afectar a la calibracion de la incertidumbre.
- Idiomas soportados no documentados; el dataset de calibracion es multilingue, pero no se especifica cobertura.
- Requiere Trust Remote Code, lo que implica ejecutar codigo del repositorio; revisar el contenido antes de cargarlo en entornos de produccion.
- Runtime limitado a oMLX (Apple Silicon); no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que restringe el despliegue en servidores NVIDIA.
- La licencia Apache 2.0 se hereda del modelo base Qwen4 35B A3B; verificar las condiciones del modelo base y de la variante OpenUncensored para uso comercial.
- El contexto de 1M tokens no esta verificado de forma independiente en esta cuantizacion; el consumo de memoria de la cache KV a esa longitud puede ser prohibitivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Variante oQ8e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Variante oQ6e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Variante oQ5e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Variante oQ8h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Variante oQ6h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Variante oQ5h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Variante oQ4h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio oMLX: https://github.com/jundot/omlx
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
