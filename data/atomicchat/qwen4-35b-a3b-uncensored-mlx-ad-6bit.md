# AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-AD-6bit es una cuantizacion en formato MLX del modelo Qwen4-35B-A3B, publicada por AtomicChat. Se trata de una variante "uncensored" obtenida mediante una edicion de rechazo (abliteration) sobre el modelo base de Alibaba Qwen, con el objetivo de eliminar las negativas del modelo a responder determinadas peticiones. El modelo conserva la arquitectura MoE (mixture of experts) del original, con un total de 55.964.637.075 parametros en pesos safetensors y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B).

La publicacion esta orientada exclusivamente al ecosistema Apple Silicon mediante la libreria MLX y el paquete mlx-vlm, lo que la hace util para inferencia local en Macs con memoria unificada. El pipeline declarado es image-text-to-text, por lo que mantiene la torre de vision del modelo base y es capaz de procesar entradas multimodales.

La relevancia de esta ficha es doble: por un lado documenta una cuantizacion mixta 6/8 bits con la torre de vision en BF16; por otro, advierte de que se trata de un modelo modificado para eliminar rechazos, con las implicaciones eticas y de cumplimiento que ello conlleva. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision, formato MLX |
| Parametros totales | 55.964.637.075 |
| Parametros activos | Aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine en grupos de 64 (expertos enrutados y tablas n-gram), 8-bit en otros modulos de lenguaje, BF16 en la torre de vision |
| Idiomas soportados | no disponible (la model card menciona edicion de rechazo en EN/RU) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos en la que solo una fraccion de los parametros totales se activa por token, lo que reduce el coste computacional en inferencia manteniendo una capacidad de representacion elevada. La cuantizacion de AtomicChat aplica pesos afines de 6 bits en grupos de 64 a los expertos enrutados y a las tablas n-gram, mientras que el resto de modulos elegibles del lenguaje se mantienen en 8 bits y la torre de vision permanece en BF16. Esta combinacion busca preservar la calidad del modelo original reduciendo el tamano del repositorio a 46,7 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La modificacion "uncensored" consiste, segun la model card, en una edicion de rechazo validada con escala 1.8 aplicada sobre el modelo base, compartida con la release GGUF del mismo autor. La publicacion exige una carga estricta, comprobaciones aritmeticas y una prueba de humo con imagen en color antes de su liberacion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision en BF16.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4.
- Capacidades multilingues del modelo base (no detalladas en la informacion disponible).
- Ejecucion local en Apple Silicon mediante MLX y mlx-vlm.
- Comportamiento sin rechazos en determinadas categorias de peticiones (EN/RU) por la edicion de abliteration.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac: el formato MLX permite ejecutar el modelo en equipos Apple Silicon con memoria unificada suficiente, sin necesidad de GPU dedicada, usando mlx_vlm.generate.
- Prototipado de asistentes multimodales: al aceptar imagen y texto, sirve para experimentar con pipelines de vision-lenguaje en local antes de desplegar en infraestructura mayor.
- Investigacion sobre alineacion y rechazo: la variante uncensored permite estudiar el comportamiento del modelo ante peticiones que el original rechazaria, comparando respuestas entre ambas versiones.
- Generacion de contenido creativo sin filtros: util para escritura de ficcion o guiones donde el modelo base podria negarse a desarrollar ciertos temas.
- Evaluacion de cuantizacion mixta: el esquema 6/8 bits con vision en BF16 sirve como referencia para medir la degradacion de calidad frente al modelo original en tareas de texto e imagen.
- Despliegue en entornos de investigacion controlados: permite reproducir experimentos con un modelo de gran capacidad en hardware de sobremesa Apple, sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: el repositorio ocupa 46,7 GB, por lo que se recomienda un Mac con al menos 64 GB de memoria unificada para cargar el modelo con holgura.
- GPU: exclusivamente Apple Silicon (series M1, M2, M3, M4 y superiores con memoria suficiente); no es compatible con CUDA ni con GPUs NVIDIA.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) porque el formato MLX esta disenado para Metal.
- Despliegue: MLX 0.32.5, transformers 5.17.0 y mlx-vlm desde el commit indicado en la model card; no se contemplan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-6bit | 55,96 B totales, ~3 B activos | no disponible | MLX safetensors 6/8-bit | Apache 2.0 | Variante uncensored para Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 55,96 B totales, ~3 B activos | no disponible | safetensors | Apache 2.0 | Modelo original con alineacion estandar |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 55,96 B totales, ~3 B activos | no disponible | GGUF | Apache 2.0 | Misma edicion de rechazo, para llama.cpp y compatibles |

## Limitaciones y advertencias

- La edicion de abliteration elimina rechazos de seguridad, lo que puede producir contenido danino, ofensivo o ilegal; no es apta para produccion orientada al publico sin moderacion adicional.
- Riesgo elevado de alucinacion, comun en modelos de lenguaje y no mitigado por la cuantizacion.
- La cuantizacion a 6/8 bits puede degradar la calidad respecto al modelo base, especialmente en tareas de razonamiento complejo.
- Compatibilidad limitada al ecosistema MLX y Apple Silicon; no se puede desplegar en infraestructura CUDA estandar.
- La model card no detalla los idiomas soportados ni la longitud de contexto, lo que dificulta planificar su uso en produccion.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante uncensored puede incumplir normativas locales de contenido y responsabilidad.
- No se documentan evaluaciones de seguridad ni benchmarks que permitan comparar su rendimiento real frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release GGUF del mismo autor: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
