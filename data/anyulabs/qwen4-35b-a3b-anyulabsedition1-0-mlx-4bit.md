# AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit

## Resumen

Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen. La version que nos ocupa ha sido post-entrenada por AnyuLabs para soporte bilingue ingles-chino y cuantizada mediante una tecnica propia denominada MLX-KLC con asignacion de bits por niveles de sensibilidad. El resultado es un paquete de 32,83 GiB en disco (5,07 bits por peso efectivos) que cabe en equipos Apple con memoria unificada a partir de 48 GB.

El modelo resuelve el problema de ejecutar localmente un MoE de gran tamano en hardware de consumo Apple, manteniendo un rendimiento cercano al de las versiones de mayor precision. Segun la model card, la suite determinista de 30 items arroja 27/30 aciertos, igualando la version Q8_0 y superando a los pesos BF16 oficiales (25/30). Con 55.518.000.128 parametros totales y una arquitectura `qwen4_moe`, esta pensado para generacion de texto, codigo, matematicas, uso de herramientas y conversacion multi-turno en ingles y chino.

Es relevante ahora porque demuestra que las tecnicas de cuantizacion selectiva permiten desplegar modelos MoE de decenas de miles de millones de parametros en portatiles y estaciones de trabajo Mac, sin GPU dedicada, con velocidades de decodificacion de 58,28 tok/s y prefill de 460,87 tok/s en el hardware de referencia del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`), con atencion, capas de control y routing preservados en 8 bits |
| Parametros totales | 55.518.000.128 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | contexto evaluado a 18K tokens; longitud maxima no especificada |
| Tipos de cuantizacion | MLX 4-bit (5,07 bpw efectivos, KLC por niveles); familia completa: BF16, GGUF, NVFP4, MLX-4bit, MLX-3bit, MLX-2bit-24GB |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con atencion transformer convencional y capas de routing que seleccionan expertos por token. La nomenclatura "A3B" indica aproximadamente 3 mil millones de parametros activos por token sobre un total de 55,5 mil millones, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La model card menciona ademas capas PLE (probablemente capas de embedding posicional o de expansion) que, junto con los expertos enrutados, son las que se cuantizan a 4 bits, mientras que las capas de control, atencion, routing y frontera se mantienen en 8 bits para preservar la calidad.

El post-entrenamiento corre a cargo de AnyuLabs, con enfoque bilingue ingles-chino y ajuste para conversacion, codigo y uso de herramientas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion MLX-KLC aplica una asignacion de bits por niveles de sensibilidad, una innovacion tecnica que explica que un modelo de 55,5 mil millones de parametros quepa en 32,83 GiB conservando calidad cercana a Q8_0. La model card recomienda plantillas de muestreo distintas para modo thinking y no-thinking, y menciona etiquetas think para el modo de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento con modo thinking activable mediante argumentos de plantilla de chat.
- Generacion de codigo: la suite de evaluacion reporta 9/10 en tareas de codigo.
- Razonamiento matematico: 7/8 en la suite determinista del autor.
- Recuperacion en contexto largo: 6/6 en pruebas de retrieval a 18K tokens.
- Generacion de JSON estructurado: 5/6 en la suite del autor.
- Soporte de tool calling y function calling (segun tags del modelo).
- Capacidades de agente y razonamiento multi-paso (segun tags del modelo).
- Servidor compatible con la API de OpenAI mediante `mlx_lm.server`.
- Nota: esta version MLX-4bit es solo de texto; la entrada multimodal de vision requiere los pesos BF16 o GGUF con `mmproj`.

## Casos de uso

- Desarrollo asistido en portatiles Mac: un desarrollador puede ejecutar el modelo localmente con `mlx_lm.server` y conectarlo a su editor o IDE mediante la API compatible con OpenAI, aprovechando los 58,28 tok/s de decodificacion para autocompletado y generacion de funciones sin enviar codigo a la nube.
- Atencion al cliente bilingue: el modelo gestiona conversaciones multi-turno en ingles y chino con contexto de hasta 18K tokens verificados, adecuado para historiales de soporte largos y clientes de ambas comunidades linguisticas.
- Procesamiento de documentos largos: la capacidad de retrieval a 18K tokens permite resumir, extraer y responder preguntas sobre contratos, informes o documentacion tecnica sin fragmentar en exceso.
- Generacion de JSON estructurado para integracion: con 5/6 en la suite de JSON, sirve para pipelines que necesitan salidas parseables, como extraccion de entidades o rellenado de formularios en backends ligeros.
- Agentes locales con tool calling: al soportar function calling y razonamiento multi-paso, puede orquestar herramientas (busqueda, calculo, APIs) en un flujo agentico ejecutado integramente en el Mac del usuario, con privacidad de datos.
- Prototipado e investigacion en Apple Silicon: investigadores que necesitan un MoE de 55B para experimentos de evaluacion o fine-tuning ligero pueden usar esta version sin acceso a clusters de GPU, con la familia completa de cuantizaciones (2, 3 y 4 bits) para ajustar el equilibrio memoria/calidad.
- Educacion y demostraciones offline: al caber en 48 GB de memoria unificada, permite desplegar un asistente de codigo y matematicas en aulas o entornos sin conectividad.

## Benchmarks y rendimiento

La model card reporta una suite determinista de 30 items del propio autor, no benchmarks estandar de la comunidad:

| Prueba | Resultado | Notas |
|---|---|---|
| Suite determinista total | 27/30 (90,0%) | Iguala Q8_0 (27/30), supera BF16 oficial (25/30) |
| Codigo | 9/10 | |
| Matematicas | 7/8 | |
| Retrieval a 18K | 6/6 | |
| JSON | 5/6 | |
| Decodificacion | 58,28 tok/s | Hardware de referencia del autor |
| Prefill | 460,87 tok/s | Hardware de referencia del autor |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o mas (Apple GPU Family 9/10, Metal/MLX).
- Huella en disco: 32,83 GiB (5,07 bpw).
- Memoria pico: 35,17 GiB a 18,3K de contexto; 35,43 GiB a 256 tokens.
- GPU: exclusivamente Apple Silicon con soporte Metal/MLX; no compatible con CUDA ni ROCm en este formato.
- Cabe en Mac con 48 GB o mas de memoria unificada (Mac Studio, MacBook Pro de gama alta); las variantes MLX-2bit-24GB estan pensadas para equipos de 24 GB.
- Despliegue: `mlx-lm` (CLI `mlx_lm.generate` y servidor `mlx_lm.server` compatible con OpenAI). Requiere una version de `mlx-lm` con soporte para la arquitectura `qwen4_moe`.
- Throughput medido por el autor: 58,28 tok/s de decodificacion y 460,87 tok/s de prefill en su hardware de referencia (modelo de Mac no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit | 55,5B totales (MoE) | 18K evaluados | MLX 4-bit (5,07 bpw) | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Qwen4-35B-A3B-AnyuLabsEdition1.0 (BF16) | 55,5B totales (MoE) | no disponible | BF16 | Apache 2.0 | Hugging Face, GPU/CPU |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF | 55,5B totales (MoE) | no disponible | GGUF (multiples) | Apache 2.0 | Hugging Face, llama.cpp |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4 | 55,5B totales (MoE) | no disponible | NVFP4 | Apache 2.0 | Hugging Face, GPU NVIDIA |

No se dispone de datos de benchmarks estandar ni de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: esta version MLX-4bit no acepta entrada de vision; para multimodal hay que usar BF16 o GGUF con `mmproj`.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Exclusiva de Apple Silicon: no se puede ejecutar en GPU NVIDIA o AMD en este formato.
- Requiere `mlx-lm` con soporte `qwen4_moe`; versiones antiguas de la libreria fallaran.
- La suite de benchmarks es propia del autor (30 items deterministas), no una evaluacion estandar de la comunidad; los resultados no son directamente comparables con MMLU, HumanEval o GSM8K.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan tasas de error.
- No se detallan sesgos conocidos ni la composicion del dataset de post-entrenamiento, lo que dificulta evaluar sesgos sistematicos.
- El autor no especifica el hardware exacto de las mediciones de rendimiento, por lo que las cifras de tok/s pueden no reproducirse en otros equipos.
- Aunque la licencia es Apache 2.0 sin restricciones adicionales, conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit
- Modelo base BF16 (master): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Version GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Version NVFP4: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4
- Version MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit
- Version MLX-2bit-24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-2bit-24GB
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
