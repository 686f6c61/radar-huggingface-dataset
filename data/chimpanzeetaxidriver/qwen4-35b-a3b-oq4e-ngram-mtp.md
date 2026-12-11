# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ4e-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-ngram-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.038B parametros en el modelo de lenguaje y 20.480B adicionales en una tabla de embeddings N-gram. El checkpoint completo suma 56.823B parametros logicos y ha sido producido por el usuario chimpanzeetaxidriver mediante la herramienta oQ (oMLX v0.8.6rc1), especializada en cuantizacion de precision mixta para el framework MLX de Apple.

El interes de esta ficha radica en su estrategia de cuantizacion: combina capas en 4, 6 y 8 bits con capas mantenidas en BF16, logrando un promedio efectivo de 4.934 bits por peso si se excluye la tabla N-gram, o 8.922 bits por peso contando el checkpoint completo. Esta distribucion permite conservar en alta precision los componentes mas sensibles (tabla N-gram, cabeza MTP y vision) mientras se comprime agresivamente el cuerpo del modelo de lenguaje.

El modelo incorpora ademas una cabeza MTP (multi-token prediction) de 0.859B parametros, pensada para decodificacion especulativa, y un modulo de vision de 0.447B, lo que lo situa como un modelo multimodal con capacidad de aceleracion de inferencia. Esta pensado para ejecutarse en hardware Apple Silicon mediante MLX, no en GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con tabla de embeddings N-gram y cabeza MTP |
| Parametros totales | 56.823.261.843 (35.038B LM + 20.480B N-gram + 0.447B vision + 0.859B MTP) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64, 6-bit grupo 64, 8-bit grupo 64 y 128, BF16, I64 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |
| Bits efectivos por peso | 4.934 (sin N-gram) / 8.922 (checkpoint completo) |
| Tamano del repositorio | 63.4 GB (59.023 GiB) |
| Libreria de inferencia | MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.038B parametros en el cuerpo del lenguaje, segun la descomposicion de almacenamiento de la model card. A esto se anade una tabla de embeddings N-gram de 20.480B parametros logicos, un componente inusual que sugiere un mecanismo de recuperacion o prediccion basada en secuencias N-gram, probablemente orientado a mejorar la coherencia local o la velocidad de decodificacion. Tambien incluye un modulo de vision de 0.447B parametros y una cabeza MTP de 0.859B para prediccion multi-token.

La cuantizacion aplicada por oQ distribuye la precision de forma no uniforme: el 58.1% de los pesos logicos (33.018B) se almacena en affine 4-bit con grupo 64, mientras que el 36.9% (20.950B) se mantiene en BF16. Este ultimo bloque corresponde casi integramente a la tabla N-gram, que ocupa 38.148 GiB de los 59.023 GiB totales. El cuerpo del lenguaje ocupa solo 19.569 GiB, lo que lo hace manejable en memoria unificada de equipos Apple de gama alta. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el cuerpo LM de 35B parametros con arquitectura MoE esta disenado para tareas de lenguaje general.
- Procesamiento de vision: incorpora un modulo de vision de 0.447B parametros, lo que habilita entrada de imagenes.
- Prediccion multi-token (MTP): la cabeza de 0.859B permite decodificacion especulativa, acelerando la generacion al predecir varios tokens por paso.
- Recuperacion N-gram: la tabla de 20.480B parametros sugiere capacidades de modelado de secuencias locales o memorizacion de patrones frecuentes.
- Cuantizacion mixta: mantiene en BF16 los componentes sensibles y comprime el cuerpo del LM, preservando calidad en las partes criticas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta empaquetado en MLX y ocupa 59 GiB, por lo que puede ejecutarse en equipos con memoria unificada de 64 GB o superior (Mac Studio M2/M3 Ultra, MacBook Pro M4 Max con 128 GB), sin necesidad de GPU dedicada.
- Aceleracion de generacion con MTP: la cabeza de prediccion multi-token permite implementar decodificacion especulativa en pipelines de MLX, reduciendo la latencia por token en tareas de generacion larga.
- Prototipado de asistentes multimodales: el modulo de vision de 0.447B permite experimentar con entrada de imagenes en entornos de desarrollo locales antes de desplegar en infraestructura mayor.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como referencia para estudiar el impacto de distribuir precision entre 4, 6, 8 bits y BF16 en modelos MoE con componentes auxiliares grandes.
- Evaluacion de tablas N-gram en LLMs: la tabla de 20.480B parametros permite investigar el papel de la recuperacion N-gram en la calidad y velocidad de generacion.
- Desarrollo y pruebas offline: al ser un modelo local sin dependencia de API, es adecuado para entornos con requisitos de privacidad o sin conectividad.
- Benchmarking de MLX frente a otras librerias: permite comparar el rendimiento de MLX con vLLM o llama.cpp en el mismo modelo base, si se dispone de conversiones equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 59 GiB para el checkpoint completo en MLX; el cuerpo del LM solo ocupa 19.569 GiB, pero la tabla N-gram de 38.148 GiB debe residir en memoria para el funcionamiento completo.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o mas (M2 Ultra, M3 Ultra, M4 Max con 128 GB). No es compatible de forma nativa con GPUs NVIDIA al estar en formato MLX.
- Cabe en consumer GPU: no en GPUs de consumo convencionales (RTX 4090 con 24 GB no es suficiente para el checkpoint completo). Solo el cuerpo LM cabria en 24 GB, pero requeriria gestion separada de la tabla N-gram.
- Opciones de despliegue: MLX (libreria nativa del checkpoint), mlx-lm para generacion, oMLX para gestion de cuantizaciones. No hay soporte directo para vLLM, llama.cpp, Ollama o TGI sin conversion previa.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-ngram-mtp | 56.823B (35.038B LM + 20.480B N-gram) | no disponible | Mixta 4/6/8-bit + BF16 | no disponible | MLX, safetensors |
| Qwen4-35B-A3B (base) | 35B LM (aproximado) | no disponible | Original | no disponible | no disponible |
| Otros MoE de ~35B en MLX | no disponible | no disponible | Variable | Variable | MLX |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- Idiomas no documentados: se desconoce que lenguas soporta el modelo y con que calidad.
- Contexto no documentado: no se ha publicado la longitud maxima de contexto, lo que impide planificar casos de uso con documentos largos.
- Dependencia de MLX: el checkpoint solo es utilizable con la libreria MLX de Apple; no hay conversion a GGUF ni a formatos compatibles con vLLM o llama.cpp en el repositorio.
- Tamano elevado: 59 GiB de almacenamiento y memoria unificada limitan su ejecucion a equipos Apple de gama alta; no cabe en GPUs de consumo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos sobre tasas de error en este checkpoint.
- Cuantizacion agresiva: el 58% de los pesos en 4 bits puede degradar la calidad en tareas de razonamiento complejo o codigo, en comparacion con el modelo en BF16.
- Tabla N-gram en BF16: aunque preserva precision, su tamano (38 GiB) domina el consumo de memoria y puede limitar el despliegue en equipos con menos de 64 GB.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento de esta cuantizacion frente al modelo original.
- Repositorio sin descargas ni likes: no hay senales de validacion por parte de la comunidad; el checkpoint debe tratarse como experimental.
- Sesgos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ4e-ngram-mtp
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
