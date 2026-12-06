# lmstudio-community/Qwen4-35B-A3B-MLX-8bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mixtura de expertos (MoE) desarrollado por Qwen (Alibaba). La variante aqui documentada es una cuantizacion a 8 bits realizada por el equipo de LM Studio mediante MLX, la libreria de computacion tensorial de Apple, especificamente optimizada para ejecutarse en Apple Silicon. El modelo base combina procesamiento de texto e imagen (pipeline image-text-to-text), lo que lo situa en la categoria de modelos multimodales con arquitectura MoE.

El nombre del modelo indica 35B de parametros, aunque el recuento real de pesos en safetensors asciende a 55.964.637.075 parametros totales; la diferencia entre el nombre comercial y el recuento real es habitual en modelos MoE, donde el numero del nombre suele referirse a los parametros activos por token. El repositorio ocupa 59,9 GB en formato safetensors de 8 bits, lo que refleja una cuantizacion que reduce a la mitad el peso respecto a los pesos originales en bf16.

Esta ficha describe la version cuantizada distribuida por lmstudio-community, no el modelo original de Qwen. La informacion publica sobre el modelo base es limitada en la model card de esta variante, por lo que varios datos tecnicos (contexto, composicion del entrenamiento, benchmarks) se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixtura de expertos (MoE), multimodal (texto e imagen) |
| Parametros totales | 55.964.637.075 |
| Parametros activos | no disponible (el nombre sugiere 35B, sin confirmacion en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

La model card de esta variante no detalla la arquitectura interna del modelo base. Por el identificador de arquitectura (qwen4_moe) y el pipeline image-text-to-text, se trata de un transformer con capas de mixtura de expertos que procesa entradas de texto e imagen. El recuento real de parametros (55,96 mil millones) es coherente con un diseno MoE en el que solo una fraccion de los expertos se activa por token, de ahi la designacion comercial 35B-A3B.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO. La model card tampoco documenta innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). La unica informacion tecnica concreta es que la cuantizacion a 8 bits fue realizada por el equipo de LM Studio con la herramienta mlx_vlm sobre los pesos originales de Qwen.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Procesamiento de imagenes junto con texto (image-text-to-text), lo que permite describir imagenes, responder preguntas sobre ellas y tareas vision-lenguaje.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue como servicio.
- Ejecucion nativa en Apple Silicon mediante MLX.
- Capacidades de razonamiento, codigo, matematicas, tool calling o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia conversacional local en Mac: el modelo puede ejecutarse en equipos Apple Silicon con suficiente memoria unificada, lo que permite desplegar un asistente privado sin enviar datos a la nube.
- Analisis de imagenes en flujos de trabajo de escritorio: al ser image-text-to-text, sirve para extraer descripciones o responder preguntas sobre capturas, documentos escaneados o fotografias dentro de una aplicacion local.
- Prototipado rapido con LM Studio: al estar empaquetado por lmstudio-community, se puede cargar directamente en LM Studio para evaluar el modelo antes de integrarlo en un pipeline.
- Desarrollo de aplicaciones macOS con MLX: los desarrolladores pueden integrar los pesos mediante mlx_vlm o MLX directamente en apps nativas de Apple.
- Evaluacion comparativa de modelos MoE multimodales: util para investigadores que quieran medir el comportamiento de un MoE de ~56B parametros cuantizado a 8 bits frente a otras alternativas.
- Despliegue con endpoints compatibles: el tag endpoints_compatible sugiere su uso detras de una API compatible con el formato de endpoints habitual, util para entornos de prueba controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 59,9 GB, por lo que se necesita al menos esa cantidad de memoria unificada disponible para cargar los pesos en 8 bits. En la practica, conviene disponer de margen adicional para el contexto y los buffers de computo (del orden de 64-72 GB en total).
- GPU recomendadas: Apple Silicon con memoria unificada amplia (por ejemplo, configuraciones de 64 GB o 96 GB o superiores). No esta pensado para GPUs NVIDIA; el formato MLX es especifico de Apple.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con memoria unificada suficiente; no es compatible con GPUs de consumo NVIDIA en este formato.
- Opciones de despliegue: LM Studio, mlx_vlm y MLX. No aplica vLLM, llama.cpp o TGI para este formato concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/plataforma |
|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-8bit (esta ficha) | 55,96B totales | no disponible | Apache 2.0 | MLX 8 bits, Apple Silicon |
| Qwen4-35B-A3B (original) | no disponible | no disponible | Apache 2.0 | safetensors bf16, multiplataforma |
| Otras cuantizaciones GGUF del mismo modelo base | no disponible | no disponible | Apache 2.0 | GGUF, CPU/GPU |

La alternativa mas directa es el modelo original de Qwen en bf16, que ofrece mayor fidelidad numerica pero requiere aproximadamente el doble de memoria y no esta optimizado para Apple Silicon. Las cuantizaciones GGUF permitirian ejecucion en otras plataformas, pero no se dispone de datos verificados sobre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una perdida de precision respecto al modelo original; puede degradar ligeramente tareas sensibles a la precision numerica.
- El formato MLX limita la ejecucion a hardware Apple Silicon; no es portable a GPUs NVIDIA ni a CPU convencional sin conversion.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la model card de esta variante.
- No se documentan los idiomas soportados; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- La licencia Apache 2.0 permite uso comercial, pero LM Studio declina cualquier garantia sobre los modelos de su programa comunitario; la responsabilidad recae en el usuario.
- Al ser una variante creada por un tercero (lmstudio-community) y no por Qwen, conviene verificar la integridad de los pesos y contrastar con el modelo original antes de usarla en produccion.
- El numero de descargas (4) y likes (0) es muy bajo, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lmstudio-community/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organizacion Qwen en Hugging Face: https://huggingface.co/Qwen
- LM Studio: https://lmstudio.ai
- mlx_vlm: https://github.com/Blaizzy/mlx-vlm
- MLX (Apple Machine Learning Research): https://github.com/ml-explore/mlx
- Discord de LM Studio: https://discord.gg/aPQfnNkxGC
