# divinetribe/Hermes-4-14B-abliterated-4bit-mlx

## Resumen

Hermes-4-14B-abliterated-4bit-mlx es una cuantizacion de 4 bits en formato MLX del modelo Babsie/Hermes-4-14B-BF16-abliterated, publicada por el usuario divinetribe. El modelo original parte de la familia Hermes 4 de NousResearch, cuyo post-entrenamiento se aplica sobre una base Qwen3 de 14B parametros, e incorpora despues una capa de "abliteration" (proyeccion de la direccion de rechazo segun Arditi et al., 2024) que elimina la tendencia del modelo a rechazar peticiones.

La relevancia de esta version concreta es practica: reduce un modelo de aproximadamente 28 GB en BF16 a unos 8,3 GB en safetensors MLX de 4 bits (group size 64), lo que permite ejecutarlo en un MacBook con 16 GB de memoria unificada. Mantiene la ventana de contexto de 40.960 tokens heredada del modelo upstream y esta pensado para inferencia local en Apple Silicon mediante mlx-lm, sin dependencia de la nube ni de claves de API.

El modelo conserva las capacidades de instruccion y uso de herramientas propias del post-entrenamiento Hermes, pero pierde los filtros de rechazo, lo que lo hace adecuado solo para entornos donde el operador asume la moderacion del contenido. La licencia es Apache 2.0, heredada de la familia Qwen3/Hermes 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3, con post-entrenamiento Hermes 4 |
| Parametros totales | 14.768.307.200 (14,77 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | 4 bits afina (affine), group size 64, formato MLX |
| Idiomas soportados | Ingles (segun la model card y los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (dos shards: 5,35 GB + 2,95 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de Qwen3 con 14,77 mil millones de parametros, sobre el que NousResearch aplico su post-entrenamiento Hermes 4. Ese post-entrenamiento esta orientado a seguir instrucciones, generar salidas estructuradas y ejecutar tool calling, y es el responsable de las capacidades conversacionales y de agente del modelo. El tokenizador y la plantilla de chat son los de Qwen3.

Sobre los pesos BF16 resultantes, Babsie aplico abliteration: una proyeccion que elimina la direccion de rechazo en el espacio de activaciones, siguiendo el metodo descrito por Arditi et al. (2024). Esta intervencion no anade capacidades nuevas ni reentrena el modelo; solo suprime la respuesta de negativa ante peticiones que el modelo original rechazaria. Posteriormente, divinetribe convirtio los pesos a 4 bits afina con group size 64 usando mlx-lm 0.31.2, generando los dos shards safetensors que componen el repositorio. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO empleadas en el modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Seguimiento de instrucciones con plantilla de chat Qwen3.
- Tool calling y function calling, heredados del post-entrenamiento Hermes 4.
- Generacion de salidas estructuradas (JSON y formatos similares).
- Razonamiento multi-paso orientado a tareas de agente.
- Generacion de codigo y asistencia en tareas de programacion.
- Ausencia de rechazos ante peticiones benignas pero incomodas o sensibles (abliterated).
- Inferencia local en Apple Silicon mediante mlx-lm, con servidor compatible con la API de OpenAI.
- No dispone de vision, audio ni modo de razonamiento extendido explicito.

## Casos de uso

- Asistente de codigo en local: el modelo puede conectarse a clientes compatibles con la API de OpenAI o Anthropic mediante el servidor mlx-lm y el stack claude-code-local, permitiendo autocompletado, refactorizacion y explicacion de codigo sin enviar codigo a la nube.
- Automatizacion de agentes en Mac: con tool calling y 40.960 tokens de contexto, puede gestionar bucles de razonamiento multi-paso que invocan herramientas locales (shell, ficheros, APIs internas) en flujos de automatizacion.
- Procesamiento de documentos largos: la ventana de 40 K tokens permite resumir, extraer entidades o responder preguntas sobre contratos, informes o transcripciones de forma local.
- Prototipado rapido de aplicaciones LLM: el servidor mlx-lm expone un endpoint compatible con OpenAI, lo que permite desarrollar y probar integraciones sin coste de API ni latencia de red.
- Entornos con requisitos de privacidad: al ejecutarse integramente en el dispositivo, es apto para flujos con datos sensibles (legal, salud, NDA) donde no se permite salida de datos, segun el uso previsto por el autor en su linea AirGap AI.
- Generacion de contenido sin filtros: util para investigacion sobre moderacion, red teaming o generacion creativa que el modelo base rechazaria, asumiendo el operador la responsabilidad del contenido.
- Educacion e investigacion: permite estudiar el efecto de la abliteration y de la cuantizacion de 4 bits sobre un modelo de 14B en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 8,3 GB para los pesos en 4 bits, mas overhead de KV cache y runtime; en la practica, entre 9 y 10 GB para contexto moderado.
- Cabe en Mac con 16 GB de memoria unificada; funciona con holgura en equipos de 32 GB o mas, donde pueden cargarse varios modelos a la vez.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y posteriores). El formato MLX no esta pensado para GPU NVIDIA o AMD.
- En GPU NVIDIA no es directamente desplegable en este formato; requeriria reconvertir a GGUF o a pesos estandar.
- Opciones de despliegue: mlx-lm (Python), servidor mlx-lm con API compatible con OpenAI, y el stack claude-code-local para clientes de la API de Anthropic.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hermes-4-14B-abliterated-4bit-mlx (este) | 14,77 B | 40.960 | 4 bits MLX | Apache 2.0 | Hugging Face |
| Babsie/Hermes-4-14B-BF16-abliterated | 14,77 B | 40.960 | BF16 (~28 GB) | Apache 2.0 | Hugging Face |
| Llama-3.3-70B-Instruct-abliterated-8bit-mlx (mismo autor) | 71 B | no disponible | 8 bits MLX (~75 GB) | no disponible | Hugging Face |
| gemma-4-31b-it-abliterated-4bit-mlx (mismo autor) | 31 B | no disponible | 4 bits MLX (~16 GB) | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la propia model card; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, pero no garantiza la calidad ni la seguridad de las respuestas; el operador asume la moderacion del contenido generado.
- Riesgo de alucinacion propio de un modelo de 14B, especialmente en tareas de conocimiento factual y contextos largos.
- Soporte limitado al ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- La cuantizacion a 4 bits puede degradar ligeramente la precision respecto al BF16 original, sobre todo en tareas de razonamiento complejo y generacion de codigo.
- El formato MLX restringe el despliegue a Apple Silicon; no es portable directamente a GPU NVIDIA sin reconversion.
- Aunque la licencia es Apache 2.0, el uso comercial debe respetar tambien las condiciones de los modelos upstream (Qwen3 y Hermes 4).
- No dispone de vision, audio ni modo de razonamiento extendido, lo que limita su uso en tareas multimodales.
- El modelo esta pensado para inferencia local; no se han publicado datos de throughput ni de latencia para planificacion de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Hermes-4-14B-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/Babsie/Hermes-4-14B-BF16-abliterated
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Coleccion Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Paper de referencia sobre abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- mlx-lm: https://github.com/ml-explore/mlx-lm
- NousResearch en Hugging Face: https://huggingface.co/NousResearch
- Qwen en Hugging Face: https://huggingface.co/Qwen
- Babsie en Hugging Face: https://huggingface.co/Babsie
