# IN5640-spark/spark-1b-chat

## Resumen

spark-1b-chat es un modelo de lenguaje de 1.070 millones de parametros desarrollado por el equipo *spark* en el curso IN5640 de la Universidad de Oslo. Se trata de un ajuste fino supervisado (SFT) sobre el modelo base spark-1b-base-10k, orientado a actuar como entrenador de escritura y de solicitudes de empleo en noruego bokmal, con capacidad secundaria en ingles. Su proposito no es la generacion libre de texto, sino la correccion gramatical, la explicacion de errores y la revision de candidaturas laborales en el contexto noruego.

El modelo emplea una arquitectura transformer decoder-only de 20 capas, con 2048 dimensiones ocultas, FFN de 6144 con activacion SwiGLU, atencion con 16 cabezas de consulta y 4 de clave/valor (GQA), normalizacion QK-norm, RoPE con base 500.000 y una longitud de contexto de 10.240 tokens. Los pesos se distribuyen en bfloat16 y tambien en formato GGUF cuantizado para su ejecucion en telefonos moviles mediante llama.cpp o aplicaciones como PocketPal.

Su relevancia actual radica en dos factores: por un lado, demuestra que un modelo de apenas mil millones de parametros puede especializarse con exito en una tarea concreta y acotada mediante SFT de alta calidad; por otro, su enfoque deliberado de "entrenador, no escritor fantasma" lo convierte en un caso interesante de diseno de comportamiento alineado con un uso etico concreto, rechazando explicitamente la redaccion integra de solicitudes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo Qwen3), 20 capas, hidden 2048, FFN 6144 SwiGLU, GQA 16Q/4KV, QK-norm, RoPE base 500.000, RMSNorm sin biases, embeddings de entrada y salida atados |
| Parametros totales | 1.069.642.752 (1,07B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 10.240 tokens (ejemplos de SFT de hasta 8.192) |
| Tipos de cuantizacion | bfloat16 (original), GGUF Q4_K_M (4 bits) y GGUF bf16 |
| Idiomas soportados | Noruego bokmal (nb), noruego (no), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) y GGUF |

## Arquitectura y entrenamiento

La arquitectura es identica a la del modelo base spark-1b-base. Se trata de un transformer decoder-only con atencion de grupo (GQA) de 16 cabezas de consulta y 4 de clave/valor, dimension de cabeza 128, normalizacion QK-norm, RoPE con base 500.000 y normalizacion RMSNorm sin terminos de sesgo. El tokenizador es el de NorMistral-11B (norallm/normistral-11b-warm, Apache 2.0) al que se anadieron tres tokens de chat, resultando en un vocabulario de 51.203 tokens. La generacion usa un formato ChatML con el token de inicio de texto y los tokens especiales `<|im_start|>`, `<|im_end|>` y `<|pad|>`.

El entrenamiento sigue una cadena de tres etapas: primero un preentrenamiento de 45.000 millones de tokens detenido antes del cooldown de la tasa de aprendizaje; despues una fase de mid-training de 10.000 millones de tokens sobre la mezcla "M4" (texto largo en bokmal, replay de web, ingles y codigo) con contexto de 10.240 tokens; y finalmente el SFT que produce este modelo. Los datos de SFT combinan ejemplos de correccion gramatical sobre textos de aprendices con errores plantados (0 a 6), revisiones de solicitudes de empleo con y sin anuncio, resumenes de ofertas de NAV, conversaciones sobre busqueda de empleo y peticiones de "escribelo por mi" que el modelo aprende a rechazar. Las respuestas de entrenamiento fueron generadas por DeepSeek-V4-Flash autoalojado con vLLM y filtradas por un juez del mismo modelo; solo las correcciones de NoCoLA no son generadas. No se empleo salida de modelos propietarios como Claude.

## Capacidades

- Correccion gramatical y de estilo en noruego bokmal, con explicacion de los errores detectados.
- Deteccion de textos sin errores (el modelo puede indicar que un texto es correcto).
- Revision de solicitudes de empleo en dos partes: analisis linguistico y adecuacion al anuncio.
- Revision de candidaturas con o sin el anuncio de empleo adjunto.
- Resumen y explicacion de ofertas de trabajo del portal NAV.
- Conversacion general sobre el proceso de busqueda de empleo en Noruega.
- Chat ordinario en bokmal y, en menor medida, en ingles.
- Rechazo deliberado de peticiones de redaccion integra de solicitudes (comportamiento de "entrenador, no escritor fantasma").
- No dispone de soporte documentado de tool calling, function calling, modo thinking, vision ni audio.

## Casos de uso

- Correccion de frases sueltas para aprendices de noruego: el modelo esta optimizado para oraciones individuales, por lo que un usuario puede enviar una frase, recibir la version corregida y una explicacion del error gramatical concreto. Es su punto fuerte declarado.
- Revision de solicitudes de empleo sin anuncio: el usuario pega su carta de presentacion y el modelo devuelve comentarios sobre lenguaje y estructura en dos bloques diferenciados.
- Revision de candidaturas con anuncio adjunto: el modelo compara el contenido de la solicitud con los requisitos del anuncio y senala desajustes, aprovechando su entrenamiento con anuncios de NAV parafraseados.
- Preparacion de entrevistas y busqueda de empleo en Noruega: conversaciones multi-turno sobre como funciona el mercado laboral noruego, que documentos se necesitan y como responder a preguntas tipicas.
- Resumen de ofertas de trabajo: el usuario pega un anuncio de NAV y el modelo extrae y explica los requisitos y condiciones en lenguaje claro.
- Despliegue en movil para practica offline: gracias a la cuantizacion Q4_K_M y su tamano de 1B, puede ejecutarse en un telefono mediante PocketPal o llama.cpp, permitiendo a estudiantes practicar noruego sin conexion.
- Asistente de aula de noruego como segunda lengua: integrable en plataformas educativas para dar retroalimentacion inmediata sobre ejercicios de escritura de una sola frase.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,2 GB solo para pesos, mas overhead de activaciones y cache KV (con contexto de 10.240 tokens y GQA, el cache es moderado).
- VRAM estimada en GGUF Q4_K_M: aproximadamente 0,7-0,9 GB, apto para telefonos y dispositivos de gama media.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente en bf16; en Q4 cabe en GPUs integradas y moviles.
- Cabe en GPU consumer: si, holgadamente, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers (con `dtype="bfloat16"`), llama.cpp (`llama-cli`, `llama-server`), PocketPal y cualquier runtime compatible con GGUF. El modelo es compatible con text-generation-inference y endpoints compatibles segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por su tamano, se espera baja latencia en hardware consumer, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| spark-1b-chat | 1,07B | 10.240 | nb, no, en | Apache 2.0 | Especializado en correccion y solicitudes de empleo en bokmal |
| NorMistral-11B | 11B (aprox.) | no disponible | noruego, ingles | Apache 2.0 | Mucho mayor; comparte tokenizador; proposito general |
| Qwen3 (familia) | variable | variable | multilingue | variable | Arquitectura de referencia; el modelo hereda su diseno |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El modelo es fiable en frases sueltas; su retroalimentacion sobre textos completos es declarada como poco fiable por el propio autor.
- No dispone de mensaje de sistema: fue entrenado sin el, por lo que debe iniciarse la conversacion con un turno de usuario.
- El alcance linguistico se limita a bokmal, noruego e ingles; no cubre nynorsk ni otras lenguas.
- Riesgo de alucinacion en conversaciones sobre ofertas de empleo o el mercado laboral noruego, aunque el entrenamiento incluye ejemplos para evitar inventar datos sobre el usuario.
- El uso de GGUF requiere emplear la plantilla de chat incrustada (`--jinja`); usar la plantilla `chatml` nativa de llama.cpp produce resultados incorrectos.
- La normalizacion NFKC del tokenizador no se reproduce en llama.cpp, lo que afecta a caracteres inusuales (formas de ancho completo, ligaduras).
- En llama.cpp las respuestas pueden empezar con un espacio y cada linea tras un salto de linea tambien, debido a la normalizacion del tokenizador.
- Licencia Apache 2.0: permite uso comercial, pero el modelo esta disenado como entrenador y no como generador de contenido; su uso para redactar solicitudes integras contradice su comportamiento entrenado.
- Modelo de investigacion desarrollado en un curso universitario; no se documentan evaluaciones formales ni garantias de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IN5640-spark/spark-1b-chat
- Modelo base: https://huggingface.co/IN5640-spark/spark-1b-base
- Modelo base tras mid-training: https://huggingface.co/IN5640-spark/spark-1b-base-10k
- Tokenizador NorMistral-11B: https://huggingface.co/norallm/normistral-11b-warm
- DeepSeek-V4-Flash (generador de datos de entrenamiento): https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Dataset NoCoLA: https://huggingface.co/datasets/ltg/nocola
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset normistral-11b-thinking-training: https://huggingface.co/datasets/norallm/normistral-11b-thinking-training
