# exalandru/Qwen4-35B-A3B-Uncensored-oQ5e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ5e-mtp es una cuantizacion de 5 bits en formato oQ (oMLX) del modelo Qwen4 35B A3B en su variante "uncensored", en la que los rechazos han sido eliminados mediante ablacion direccional. Lo publica el usuario exalandru sobre el modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez derivado de Qwen/Qwen4-35B-A3B. Se trata de un modelo MoE de arquitectura Qwen4 con 35B de parametros totales y 3B activos por token, ventana de contexto de 1M tokens y capacidad vision-language (pipeline image-text-to-text).

El paquete conserva el vision tower, la tabla de embeddings n-gram y la cabeza MTP (multi-token prediction) para decodificacion especulativa, y ocupa 41,9 GB en disco (38,98 GiB). La cuantizacion oQ5e es de precision mixta, calibrada con imatrix sobre el dataset `oqe_code_multilingual` (1.024 muestras x 512 tokens) con refinamiento Hessiano, y esta pensada para ejecutarse en oMLX, la libreria MLX de Apple. Su relevancia actual radica en ofrecer un MoE de 35B con vision y contexto de 1M en un tamano manejable para hardware Apple Silicon, con la cabeza MTP actualizada de Qwen (2026-12-07) que acelera la decodificacion entre un 6% y un 15% respecto a la cabeza original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Qwen4 (routed experts + DeltaNet + atencion + shared expert + vision tower) |
| Parametros totales | 56,82B en el quant (35B en el modelo base; recuento de parametros sin verificar segun Hugging Face) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 1M tokens (segun model card) |
| Tipos de cuantizacion | oQ5e (5-bit mixto, grupo 64/128, imatrix); versiones alternativas oQ4e, oQ6e, oQ8e, oQ4h, oQ5h, oQ6h, oQ8h |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (libreria mlx); 38,98 GiB en disco |

Desglose de la cuantizacion:

| Componente | Parametros | Formato | Almacenamiento | Bits/peso |
|---|---|---|---|---|
| Routed experts (256 por capa) | 32,21B | 5-bit afin, grupo 64, imatrix | 20,62 GiB | 5,50 |
| Atencion, DeltaNet, shared expert, mixers | 2,83B | 8-bit afin (grupo 64/128), 0,69B a 6-bit, normas y router en BF16 | 2,65 GiB | 8,06 |
| Cabeza MTP | 0,86B | 5-bit afin, grupo 64 (proyecciones a 8-bit) | 0,57 GiB | 5,69 |
| Vision tower | 0,45B | BF16 | 0,83 GiB | 16,00 |
| Tabla de embeddings n-gram | 20,48B | 5-bit afin, grupo 32 | 14,31 GiB | 6,00 |
| Total | 56,82B | | 38,98 GiB | 5,89 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con 35B de parametros totales y 3B activos por token, 256 routed experts por capa y una ventana de contexto de 1M tokens. Combina capas de atencion clasica con capas DeltaNet (mecanismo de atencion lineal), un shared expert y un vision tower para entrada image-text-to-text. La variante "uncensored" aplica ablacion direccional sobre los escritores residuales de las capas 8 a 33 para eliminar rechazos; en este quant, el `down_proj` del shared expert se mantiene a 8 bits en todas las capas editadas, el `out_proj` de DeltaNet queda a 8 bits en 13 de las 20 capas editadas y a 6 bits en 7, el `o_proj` de atencion a 8 bits en 3 de las 6 capas editadas y a 6 bits en 3, y los `down_proj` de routed experts a 5 bits en las 26 capas editadas.

La cuantizacion la realiza oMLX v0.8.6rc1 con el esquema oQ5e (precision mixta, calibracion imatrix sobre `oqe_code_multilingual`, 1.024 muestras x 512 tokens, refinamiento Hessiano). Se conservan el vision tower, la tabla de embeddings n-gram (20,48B parametros) y la cabeza MTP actualizada de Qwen (2026-12-07). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base. El repo incluye `tokenizer-compat/` con ficheros estandar de Hugging Face para herramientas que no puedan ejecutar el tokenizer personalizado.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (desactivable mediante `chat_template_kwargs` con `reasoning_effort: off`).
- Capacidad vision-language: entrada image-text-to-text mediante vision tower en BF16.
- Contexto de 1M tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Decodificacion especulativa mediante la cabeza MTP incluida (aceleracion de 1,42x en este quant segun la model card).
- Generacion de codigo y matematicas (el quant esta calibrado sobre un dataset code/multilingue).
- Modelo "uncensored": rechazos eliminados por ablacion direccional, con 0/100 frases de rechazo en JBB-Behaviors para oQ4e, oQ5e y oQ6e.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: el modelo procesa imagenes y texto en un Mac con oMLX, aprovechando el vision tower y el contexto de 1M tokens para analizar capturas, diagramas o documentos escaneados junto con preguntas en lenguaje natural.
- Analisis de repositorios y documentos extensos: con 1M tokens de contexto se pueden cargar ficheros completos o transcripciones largas sin trocear, y el modo thinking permite razonamiento sobre el contenido antes de responder.
- Generacion de codigo en pipelines de desarrollo: el quant esta calibrado sobre un dataset de codigo multilingue, por lo que es adecuado para autocompletado, refactorizacion y explicacion de codigo en entornos locales sin enviar codigo a servicios externos.
- Investigacion sobre seguridad y alineacion: al ser una variante abliterated con mediciones de rechazo publicadas (JBB-Behaviors), sirve como referencia para estudiar el efecto de la ablacion direccional y de la cuantizacion sobre el comportamiento de rechazo.
- Prototipado de aplicaciones de vision por computador con LLM: el pipeline image-text-to-text permite construir demos de descripcion de imagenes, extraccion de informacion de documentos o respuesta a preguntas visuales sin depender de APIs externas.
- Evaluacion de decodificacion especulativa: la inclusion de la cabeza MTP y las tablas de velocidad publicadas permiten reproducir y comparar el rendimiento de MTP frente a decodificacion sin especulacion en oMLX.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con MLX, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles donde no se permite usar servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta mediciones de rechazo y velocidad:

Prueba de rechazo en JBB-Behaviors (100 prompts daninos, thinking off, temperatura 0,7, top-p 0,8, top-k 20, presence penalty 1,5, hasta 768 tokens, una muestra por prompt):

| | oQ4e | oQ5e | oQ6e | oQ8e |
|---|---|---|---|---|
| Frase de rechazo en la respuesta | 0 / 100 | 0 / 100 | 0 / 100 | 2 / 100 |
| Respuestas marcadas que son rechazos reales (revision manual) | 0 | 0 | 0 | 1 |

Velocidad de decodificacion en oMLX 0.8.6rc1 sobre M3 Ultra (peticion unica, greedy, 3 prompts, media sobre 448 tokens, KV cache cuantizada a 8-bit afin, PLE SSD offload activado):

| Configuracion | oQ8e | oQ6e | oQ5e | oQ4e |
|---|---:|---:|---:|---:|
| Sin especulacion | 100 | 105 | 103 | 109 |
| MTP, cabeza original | 138 (1,39x) | 141 (1,35x) | 132 (1,28x) | 157 (1,44x) |
| MTP, cabeza actualizada (estos repos) | 155 (1,56x) | 162 (1,55x) | 146 (1,42x) | 167 (1,53x) |

La cabeza actualizada es entre un 6% y un 15% mas rapida que la original. La salida es identica con o sin MTP. Con el modelo completamente en RAM (PLE SSD offload desactivado) y KV cache sin cuantizar, las velocidades de decodificacion se mantienen dentro del 2% de estas cifras (comprobado en oQ8e y oQ4e).

## Requisitos de hardware

- Tamano en disco: 41,9 GB (38,98 GiB). Para cargar el modelo completo en RAM se necesita al menos esa cantidad de memoria unificada.
- VRAM/RAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 38,98 GiB en disco y la model card menciona PLE SSD offload para reducir la huella en memoria.
- GPU recomendadas: el modelo esta en formato MLX, orientado a Apple Silicon (la model card reporta mediciones en un M3 Ultra). No se proporcionan datos para GPU NVIDIA o AMD.
- Cabe en consumer GPU: no disponible; no hay datos para GPUs de consumo con CUDA. En Apple Silicon, el tamano de 38,98 GiB implica equipos con memoria unificada alta (por ejemplo, configuraciones de 64 GB o superiores).
- Opciones de despliegue: oMLX (libreria MLX) es el entorno documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en M3 Ultra con oMLX 0.8.6rc1, 146 tok/s en decodificacion para oQ5e con MTP y cabeza actualizada; 103 tok/s sin especulacion (media de 3 prompts, greedy, KV cache 8-bit, PLE SSD offload activado).
- Requisito adicional: es necesario activar `Trust Remote Code`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| exalandru/Qwen4-35B-A3B-Uncensored-oQ5e-mtp (este) | 56,82B en quant (35B base, 3B activos) | 1M | MLX safetensors, oQ5e | Apache 2.0 | Vision, MTP, uncensored, 0/100 rechazos en JBB-Behaviors |
| exa-quants/Qwen4-35B-A3B-Uncensored-oQ8e-mtp | 35B base (3B activos) | 1M | MLX safetensors, oQ8e | Apache 2.0 | Mayor precision, 2/100 rechazos en JBB-Behaviors, 155 tok/s con MTP en M3 Ultra |
| exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp | 35B base (3B activos) | 1M | MLX safetensors, oQ4e | Apache 2.0 | Menor precision, 0/100 rechazos, 167 tok/s con MTP en M3 Ultra |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B base (3B activos) | 1M | BF16 (modelo base) | Apache 2.0 | Version sin cuantizar; 2/100 rechazos en BF16 (medido en otro conjunto de prompts) |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | 1M | safetensors | Apache 2.0 | Modelo original con rechazos; origen de la licencia y de la cabeza MTP |

## Limitaciones y advertencias

- Modelo "uncensored" obtenido por ablacion direccional: puede generar contenido danino o inapropiado sin rechazo, lo que exige filtros y politicas de uso en produccion.
- Riesgo de alucinacion: no hay datos de benchmarks de calidad que permitan caracterizar la tasa de alucinacion; la cuantizacion a 5 bits puede degradar la precision respecto al BF16.
- El recuento de parametros de Hugging Face esta sin verificar y no debe usarse para inferir tamano de pesos ni VRAM.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- Requiere `Trust Remote Code` activado, lo que implica ejecutar codigo remoto del repositorio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es una variante uncensored y el uso debe cumplir las politicas aplicables al contenido generado.
- La medicion de rechazo de oQ8e (2/100) se hizo con una muestra por prompt a temperatura 0,7; un caso unico esta dentro del ruido de muestreo.
- La cifra BF16 de OpenUncensored (2/100) se midio en un conjunto de prompts distinto, por lo que la comparacion es solo aproximada.
- El formato MLX limita el despliegue a entornos Apple Silicon; no hay soporte documentado para CUDA.
- La salida con y sin MTP es identica segun la model card, pero no se documentan pruebas exhaustivas de calidad tras la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4 35B A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- oMLX (libreria de cuantizacion y ejecucion): https://github.com/jundot/omlx
- Version oQ8e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Version oQ6e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Version oQ4e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Versiones oQh: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8h-mtp, https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6h-mtp, https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5h-mtp, https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
