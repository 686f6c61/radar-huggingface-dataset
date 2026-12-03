# j0eyhu/ThinkingCap-gemma-4-26B-A4B-it-oQ4e-fp16

## Resumen

ThinkingCap-gemma-4-26B-A4B-it es un modelo multimodal de tipo imagen-texto-a-texto construido sobre la familia Gemma 4, con una arquitectura de mezcla de expertos (MoE) de aproximadamente 25.800 millones de parametros totales y unos 4.000 millones de parametros activos por token (de ahi el sufijo A4B). El modelo base original lo desarrolla bottlecapai, mientras que esta version concreta la publica el usuario j0eyhu como una cuantizacion mixta en formato MLX para ejecucion en hardware Apple Silicon.

El checkpoint que nos ocupa es una cuantizacion de precision mixta realizada con la herramienta oMLX (formato oQ4e), que combina capas en 4, 5 y 8 bits con grupos de 64, ademas de ciertos tensores en F16 y F32. La media efectiva resultante es de 5,406 bits por peso, lo que reduce el almacenamiento a unos 17,4 GB frente a los ~51 GB que ocuparia el modelo en BF16. Esto lo hace viable en equipos con memoria unificada de 32 GB o superior.

Su relevancia practica es doble: por un lado ofrece capacidades multimodales (procesamiento de imagen y texto) con un coste de inferencia contenido gracias a la activacion dispersa de la MoE; por otro, el formato MLX permite desplegarlo de forma nativa en Macs con chip M-series, un nicho donde las alternativas en GGUF o safetensors no aprovechan igual la GPU unificada. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y torre de vision; modelo base Gemma 4 |
| Parametros totales | 25.805.936.206 (~25,8B) |
| Parametros activos | ~4B (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (precision mixta: affine 4-bit grupo 64, 8-bit grupo 64, 5-bit grupo 64, F32 y F16); media efectiva 5,406 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repositorio | 17,4 GB (16,211 GiB) |
| Desglose de almacenamiento | Modelo de lenguaje: 25,187B pesos / 14,086 GiB; vision: 0,573B pesos / 2,125 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con un modulo de vision acoplado, disenado para tareas de imagen-texto-a-texto. La nomenclatura A4B indica que, aunque el checkpoint contiene unos 25,8B de parametros, solo una fraccion (del orden de 4B) se activa por token, lo que reduce el coste computacional de la inferencia respecto a un modelo denso del mismo tamano. La torre de vision representa solo 0,573B de parametros (2,125 GiB en este checkpoint), mientras que el cuerpo del lenguaje concentra 25,187B.

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas de alineacion) no se proporciona informacion en los datos disponibles. Esta version concreta no reentrena el modelo: es una cuantizacion post-entrenamiento realizada con oMLX, que asigna distintos niveles de precision a los tensores segun su sensibilidad. La distribucion resultante es 88,657% de los pesos en 4 bits (11,964 GiB), 6,4% en 8 bits (1,631 GiB), 2,687% en 5 bits (0,473 GiB), 2,211% en F32 (2,122 GiB) y un residual de 0,045% en F16. Esta estrategia de precision mixta busca preservar la calidad de las capas mas criticas (normalizaciones, embeddings, ciertas proyecciones) manteniendo el grueso en 4 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), lo que permite describir imagenes, responder preguntas sobre ellas y tareas de razonamiento visual.
- Razonamiento y respuesta a preguntas sobre contenido textual.
- Capacidades multilingues: no especificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo puede recibir una imagen y generar descripciones o responder preguntas sobre ella, ejecutandose en un Mac con Apple Silicon sin necesidad de GPU dedicada, gracias al formato MLX.
- Asistentes conversacionales privados: al caber en memoria unificada de 32 GB, permite desplegar un chatbot multimodal en el propio equipo del usuario, sin enviar datos a servicios en la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado rapido en investigacion: la combinacion de licencia Apache 2.0 y formato MLX facilita experimentar con un modelo multimodal de 25,8B (4B activos) en estaciones de trabajo Mac sin infraestructura de servidor.
- Extraccion de informacion de documentos escaneados o capturas: el modelo puede procesar la imagen de un documento y responder preguntas sobre su contenido, util para tareas de digitalizacion semiautomatica.
- Generacion de texto asistida en aplicaciones de escritorio: al integrarse via la libreria `mlx`, puede incorporarse a apps nativas de macOS para redaccion, resumen o reescritura, aprovechando la GPU unificada.
- Evaluacion comparativa de cuantizaciones: este checkpoint sirve como referencia para medir la perdida de calidad de una cuantizacion mixta de 5,406 bits frente al modelo base en BF16, util en estudios de compresion de modelos.
- Educacion y demostraciones: permite mostrar en un portatil capacidades multimodales de un modelo MoE sin depender de hardware de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 17,4 GB en disco; para inferencia en MLX se necesita memoria unificada suficiente para pesos mas cache KV y activaciones. Con contexto corto, un equipo de 24 GB podria ser ajustado; 32 GB o mas es lo recomendable.
- GPU recomendadas: Apple Silicon (M1 Pro/Max/Ultra, M2 Pro/Max/Ultra, M3 Pro/Max, M4 Pro/Max) con memoria unificada de 32 GB o superior. No esta pensado para GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 32 GB o mas. No es compatible con GPUs de consumo tipo RTX 4090 mediante este formato.
- Opciones de despliegue: libreria `mlx` (y herramientas del ecosistema oMLX); no es compatible directamente con vLLM, llama.cpp, Ollama o TGI, que requieren otros formatos (GGUF, safetensors estandar, etc.).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThinkingCap-gemma-4-26B-A4B-it-oQ4e-fp16 (este) | 25,8B totales / ~4B activos | no disponible | MLX safetensors, 5,406 bits/peso | Apache 2.0 | Cuantizacion mixta para Apple Silicon |
| bottlecapai/ThinkingCap-gemma-4-26B-A4B-it (base) | 25,8B totales / ~4B activos | no disponible | safetensors (BF16 presumiblemente) | Apache 2.0 | Modelo original sin cuantizar; mayor huella de memoria |
| Gemma 3 27B (referencia de familia) | 27B densos | no disponible | safetensors, GGUF | Gemma license | Denso, sin MoE; comparacion orientativa, no confirmada en la informacion |
| Qwen2.5-VL 32B (referencia multimodal) | 32B densos | no disponible | safetensors, GGUF | Apache 2.0 | Alternativa multimodal densa; comparacion orientativa |

Nota: las filas de Gemma 3 27B y Qwen2.5-VL 32B son referencias de categoria y no proceden de la informacion proporcionada; los datos de contexto y rendimiento no estan confirmados para este checkpoint.

## Limitaciones y advertencias

- La cuantizacion mixta a 5,406 bits/peso introduce una perdida de precision respecto al modelo base en BF16; la magnitud de esa degradacion no esta documentada en la informacion disponible.
- No se especifican los idiomas soportados; el rendimiento en castellano u otras lenguas distintas del ingles no esta garantizado.
- No hay datos publicados de benchmarks, por lo que no es posible verificar la calidad del modelo cuantizado frente al original ni frente a alternativas.
- Riesgo de alucinacion inherente a los modelos generativos; en tareas de analisis de imagenes o documentos puede inventar contenido no presente.
- Sesgos conocidos: no documentados en la informacion disponible, pero el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base (bottlecapai/ThinkingCap-gemma-4-26B-A4B-it) mantenga la misma licencia y no imponga condiciones adicionales.
- Compatibilidad limitada: el formato MLX solo funciona en el ecosistema Apple; no se puede usar en servidores Linux con GPU NVIDIA sin conversion previa.
- El repositorio tiene muy pocas descargas (36) y cero likes, lo que sugiere poca validacion por parte de la comunidad; no se recomienda para produccion critica sin evaluacion propia.
- No hay informacion sobre el contexto maximo soportado, lo que dificulta planificar cargas con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j0eyhu/ThinkingCap-gemma-4-26B-A4B-it-oQ4e-fp16
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-gemma-4-26B-A4B-it
- Libreria MLX: https://github.com/ml-explore/mlx
- Documentacion de MLX: https://ml-explore.github.io/mlx/
