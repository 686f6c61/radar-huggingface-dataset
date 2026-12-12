# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-oQ8e-mtp es una cuantización en formato MLX del modelo Qwen4-35B-A3B, una variante MoE (mixture of experts) de la familia Qwen4 con 35.038B parámetros lógicos en el modelo de lenguaje y 20.480B adicionales en una tabla de embeddings N-gram. El checkpoint completo suma 56.823B parámetros reales según los safetensors publicados. La autoría de la cuantización corresponde a chimpanzeetaxidriver, que la ha generado con la herramienta oQ (oMLX v0.8.6rc1) mediante cuantización de precisión mixta.

El resultado es un checkpoint de 62.1 GB de tamaño de repositorio, con un promedio efectivo de 8.588 bits por peso excluyendo la tabla de embeddings N-gram, o 8.736 bits por peso para el checkpoint completo. Incluye además una cabeza MTP (multi-token prediction) de 0.859B parámetros y un módulo de visión de 0.447B parámetros, lo que sugiere capacidades multimodales y de decodificación especulativa.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización de 8 bits pensada para ejecución en Apple Silicon mediante MLX; por otro, el modelo base Qwen4-35B-A3B no está documentado en la información disponible, por lo que muchas especificaciones (contexto, licencia, idiomas, datos de entrenamiento) quedan marcadas como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con cabeza MTP y modulo de vision |
| Parametros totales | 56.823.261.843 (35.038B LM + 20.480B N-gram embedding + 0.447B vision + 0.859B MTP head) |
| Parametros activos | no disponible (el nombre sugiere 3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixed-precision: affine 8-bit group 128, affine 8-bit group 64, N-gram affine 8-bit group 32, BF16 e I64 en capas residuales |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 62.1 GB de repositorio |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen4-35B-A3B, cuya arquitectura se etiqueta como `qwen4_moe`: un transformer con mezcla de expertos. El desglose de almacenamiento revela cuatro componentes: el modelo de lenguaje (35.038B parametros logicos, 37.208 GB), una tabla de embeddings N-gram de 20.480B parametros (23.041 GB), un modulo de vision de 0.447B (0.893 GB) y una cabeza MTP de 0.859B (0.912 GB). La presencia de la cabeza MTP apunta a multi-token prediction, tecnica habitual para decodificacion especulativa y aceleracion de inferencia.

La cuantizacion aplicada por oQ distribuye la precision de forma no uniforme. El 60.779% de los pesos (34.537B) usa affine 8-bit con grupo 64 (8.50 bits/peso efectivos); el 36.042% (20.480B, correspondiente a la tabla N-gram) usa affine 8-bit con grupo 32 (9.00 bits/peso); el 2.351% (1.336B) usa affine 8-bit con grupo 128 (8.25 bits/peso); y el 0.827% (0.470B) se mantiene en BF16 a 16 bits/peso. No hay informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el modelo de lenguaje de 35.038B parametros logicos en arquitectura MoE esta disenado para tareas generativas y de razonamiento, aunque no se detallan capacidades concretas en la informacion disponible.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0.447B parametros, lo que indica soporte multimodal de entrada de imagenes.
- Prediccion multi-token: la cabeza MTP de 0.859B parametros habilita decodificacion especulativa o generacion de varios tokens por paso.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada; la model card no menciona etiquetas think.

## Casos de uso

- Inferencia local en Apple Silicon: al estar en formato MLX con cuantizacion de 8 bits, el checkpoint esta pensado para ejecutarse en Macs con memoria unificada amplia (64 GB o mas), aprovechando el backend MLX de Apple.
- Prototipado de asistentes multimodales: el modulo de vision permite construir demos que combinen entrada de imagen y texto sin salir del ecosistema MLX.
- Investigacion sobre cuantizacion de precision mixta: el desglose por grupos (128, 64, 32) y la mezcla con BF16 lo convierten en un caso de estudio para medir el impacto de cada configuracion en calidad y memoria.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite experimentar con generacion multi-token y medir aceleraciones frente a decodificacion autoregresiva clasica.
- Despliegue de un MoE grande en hardware de consumo: con 57.792 GiB de almacenamiento, encaja en estaciones de trabajo con memoria unificada de 64 GB o superior, algo inviable para el modelo en BF16.
- Reproduccion de pipelines oQ: sirve como referencia para validar la herramienta oMLX v0.8.6rc1 y comparar sus salidas con otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 57.792 GiB en disco; para inferencia en MLX se necesita memoria unificada suficiente para pesos mas cache KV y activaciones, en torno a 60-64 GB como minimo.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (series M1/M2/M3/M4 Pro, Max y Ultra). No es un formato pensado para CUDA.
- Cabe en GPU de consumo: en el ecosistema Apple, si en equipos con 64 GB o mas de memoria unificada (por ejemplo, Mac Studio o MacBook Pro con M3/M4 Max de 64-128 GB). En GPUs NVIDIA de consumo (RTX 4090 con 24 GB) no cabe sin una cuantizacion mucho mas agresiva y conversion de formato.
- Opciones de despliegue: MLX y mlx-lm son las vias naturales; para otros backends seria necesaria conversion a GGUF (llama.cpp, Ollama) o a safetensors estandar (vLLM, TGI), no incluidas en este repositorio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-mtp (este) | 56.823B totales (35.038B LM) | no disponible | MLX safetensors 8-bit mixto | no disponible | Cuantizacion comunitaria con vision y MTP |
| Modelo base Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Referencia de origen; sin datos publicados en la informacion |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | no disponible | no disponible | GGUF / safetensors | no disponible | No se dispone de enlaces ni resultados en la informacion |

No hay datos suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantizacion de 8 bits puede introducir degradacion de calidad respecto al modelo base en tareas sensibles (matematicas, codigo, razonamiento largo); no se aportan metricas de perdida.
- La tabla N-gram de 20.480B parametros representa el 36% de los pesos y esta cuantizada a 9 bits/peso efectivos; su impacto en calidad no esta documentado.
- Riesgo de alucinacion: inherente a los modelos generativos; sin benchmarks no es posible acotarlo.
- Idiomas soportados y sesgos conocidos: no disponibles.
- Licencia no declarada: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en el mismo minuto: no hay evidencia de validacion por la comunidad.
- Formato MLX: no es portable directamente a CUDA; requiere conversion para vLLM, TGI o llama.cpp.
- El nombre sugiere 3B parametros activos, pero este dato no se confirma en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ8e-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
