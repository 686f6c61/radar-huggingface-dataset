# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ8h-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ8h-fp16-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, publicada por el usuario chimpanzeetaxidriver en Hugging Face. El checkpoint original pertenece a la familia Qwen4 de Alibaba (arquitectura MoE con 35B parametros totales y 3B activos, segun la nomenclatura A3B), aunque esta publicacion concreta no incluye la model card original ni datos de entrenamiento. El artefacto se ha generado con oQ (oMLX v0.8.5), una herramienta de cuantizacion de precision mixta orientada al ecosistema MLX de Apple.

El resultado es un checkpoint de 33.168 millones de parametros logicos almacenado en 61,9 GB, con un promedio efectivo de 14,940 bits por peso (24,529 bits/peso excluyendo la tabla de embeddings N-gram). La particularidad del artefacto es la combinacion de capas cuantizadas a 8 bits (grupos de 128 y 64), capas en FP16 y FP32 sin cuantizar, y una tabla de embeddings N-gram de 20.480 millones de parametros en 8 bits con grupo 32. Tambien incorpora una cabeza MTP (multi-token prediction) de 859 millones de parametros y un modulo de vision de 447 millones.

Es relevante porque demuestra una estrategia de cuantizacion selectiva: en lugar de aplicar una precision uniforme, preserva en FP16/FP32 las partes sensibles (vision, cabeza MTP y ciertos tensores del transformer) y comprime agresivamente los embeddings N-gram. El checkpoint esta pensado para ejecutarse con MLX en hardware Apple Silicon, no en GPUs CUDA convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con modulo de vision y cabeza MTP |
| Parametros totales | 33.167.571.603 (33,168B) |
| Parametros activos | 3B (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 8-bit grupo 128, affine 8-bit grupo 64, FP16, FP32, U32, N-gram affine 8-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |

Desglose de almacenamiento:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 11,382B | 33,715 GiB |
| Embedding N-gram | 20,480B | 21,458 GiB |
| Vision | 0,447B | 1,664 GiB |
| Cabeza MTP | 0,859B | 0,849 GiB |
| Total | 33,168B | 57,686 GiB |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base: no hay informacion sobre numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion disponible es la relativa al proceso de cuantizacion. La arquitectura es un transformer MoE (etiqueta qwen4_moe) con una cabeza de prediccion multi-token (MTP), un mecanismo de decodificacion especulativa que permite predecir varios tokens por paso y acelera la generacion. Tambien incorpora un modulo de vision de 447 millones de parametros, lo que indica capacidades multimodales de entrada de imagen.

La innovacion tecnica del checkpoint es la distribucion de precision: el 61,748% de los pesos logicos corresponde a la tabla de embeddings N-gram, cuantizada a 8 bits con grupo 32 (9,00 bits/peso efectivos). Los tensores del transformer se reparten entre 8 bits (grupos 128 y 64), FP16 (0,527B) y FP32 (0,447B, coincidiendo con el tamano del modulo de vision). Hay 8,053B de pesos almacenados como U32 (30 GiB), lo que sugiere tensores de indices o metadatos de gran tamano asociados a la tabla N-gram. El promedio de 24,529 bits/peso sin contar los embeddings refleja que el nucleo del modelo conserva una precision relativamente alta.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un LLM de la familia Qwen4; las capacidades concretas no estan documentadas en esta publicacion.
- Procesamiento de imagenes: el modulo de vision de 0,447B parametros confirma entrada multimodal.
- Decodificacion especulativa: la cabeza MTP de 0,859B parametros permite multi-token prediction para acelerar la inferencia.
- Memoria externa mediante N-gram embeddings: la tabla de 20,480B parametros sugiere un mecanismo de recuperacion o lookup de n-gramas integrado en el modelo.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint esta empaquetado para MLX y ocupa 61,9 GB, por lo que encaja en equipos con 64 GB o 96 GB de memoria unificada (Mac Studio M2/M3 Ultra, MacBook Pro M4 Max con 128 GB). Es el escenario natural de este artefacto.
- Prototipado de aplicaciones multimodales en local: el modulo de vision permite experimentar con tareas imagen-texto sin depender de APIs externas, utiles para demos y pruebas de concepto en entornos con requisitos de privacidad.
- Aceleracion de generacion con MTP: la cabeza de prediccion multi-token puede reducir la latencia en cargas de generacion larga; util en asistentes conversacionales interactivos donde el tiempo hasta el primer token y la velocidad de decodificacion son criticos.
- Investigacion sobre cuantizacion mixta: el checkpoint es un caso de estudio de como distribuir precision entre embeddings N-gram, transformer y modulos auxiliares, util para quienes disenan pipelines de compresion con oQ u herramientas similares.
- Despliegue de un MoE de 35B en hardware de consumo: al mantener solo 3B parametros activos por token (segun la nomenclatura), el coste computacional por token es bajo comparado con un modelo denso de 35B, lo que permite ejecutarlo en estaciones de trabajo Apple sin GPU dedicada.
- Evaluacion comparativa de artefactos cuantizados: sirve para medir la perdida de calidad frente al checkpoint original en tareas de razonamiento, codigo o vision, antes de decidir una estrategia de despliegue en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye datos de almacenamiento y distribucion de bits, no metricas de calidad (MMLU, HumanEval, GSM8K u otras) ni comparaciones con el modelo sin cuantizar.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 61,9 GB de pesos en disco; en inferencia se necesita al menos esa cantidad mas overhead de activaciones y cache KV. Se recomienda un minimo de 72-80 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con MLX. El checkpoint no esta pensado para CUDA; no hay versiones GGUF ni de otros formatos en esta publicacion.
- Equipos viables: Mac Studio con M2 Ultra (64/128/192 GB), MacBook Pro con M4 Max (128 GB), o cualquier Mac con 96 GB o mas de memoria unificada.
- Cabe en GPU de consumo: no de forma directa. Una RTX 4090 (24 GB) o una RTX 5090 (32 GB) no pueden alojar los 61,9 GB sin offloading agresivo, y ademas el formato MLX no es compatible con CUDA sin conversion.
- Opciones de despliegue: MLX (libreria nativa del checkpoint) y oMLX. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en esta publicacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni referencias a modelos comparables, y la nomenclatura Qwen4-35B-A3B no permite confirmar equivalencias con checkpoints publicos sin la model card original. Como referencia estructural, un MoE de 35B totales y 3B activos se situaria en la categoria de modelos tipo Qwen3-30B-A3B o Mixtral 8x7B, pero no hay datos para comparar parametros, contexto, rendimiento ni licencia de forma fiable.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido. Es un riesgo critico antes de cualquier despliegue en produccion.
- Idiomas no documentados: se desconoce el soporte multilingue real del checkpoint.
- Contexto no documentado: no se conoce la longitud maxima de secuencia, lo que impide planificar cargas con contexto largo.
- Artefacto de cuantizacion, no modelo original: la precision mixta puede degradar la calidad respecto al checkpoint base; no hay evaluaciones que cuantifiquen esa perdida.
- Compatibilidad restringida: formato MLX y safetensors, sin versiones GGUF ni CUDA. El uso queda limitado a Apple Silicon.
- Riesgo de alucinacion: no cuantificado en esta publicacion; aplican los riesgos habituales de los LLM.
- Sesgos: no documentados.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- Autor no verificado: la publicacion la firma un usuario individual, no el equipo oficial de Qwen; conviene contrastar con el checkpoint original antes de confiar en el artefacto.
- Tamano elevado: 61,9 GB de pesos obligan a hardware con memoria unificada grande; no es desplegable en portatiles convencionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ8h-fp16-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Model card original de Qwen4-35B-A3B: no disponible en la informacion proporcionada
- Paper o blog oficial del modelo base: no disponible en la informacion proporcionada
