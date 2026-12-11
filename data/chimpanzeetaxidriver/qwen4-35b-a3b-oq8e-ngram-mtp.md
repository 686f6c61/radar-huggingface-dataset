# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ8e-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ8e-ngram-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, publicada por el usuario chimpanzeetaxidriver en Hugging Face. Se trata de un checkpoint en formato MLX (Apple Silicon) que combina pesos en 8 bits afín (grupos de 64 y 128), BF16 sin cuantizar y una tabla de embeddings N-gram de gran tamano, ademas de una cabeza MTP (multi-token prediction). El resultado es un checkpoint de 56.823 millones de parametros totales con un tamano en disco de unos 74,5 GiB.

El modelo base es un MoE de la familia Qwen4 con 35.038B de parametros logicos en el modelo de lenguaje (la designacion A3B sugiere del orden de 3B activos por token, aunque el dato exacto de parametros activos no esta disponible en la informacion proporcionada). Sobre esa base se anaden 20.480B de parametros en una tabla de embeddings N-gram, 0.447B de vision y 0.859B de cabeza MTP. La cuantizacion se realizo con oQ (oMLX v0.8.6rc1), una herramienta de cuantizacion de precision mixta.

Es relevante ahora porque demuestra una estrategia de cuantizacion selectiva: mantiene en BF16 el 36,87% de los pesos (los mas sensibles, como la tabla N-gram y partes del modelo) mientras comprime el resto a 8 bits, logrando un promedio efectivo de 8,588 bits/peso sin contar la tabla N-gram. Es un artefacto orientado a inferencia local en Mac con MLX, no un modelo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con vision y cabeza MTP; pesos en formato MLX |
| Parametros totales | 56.823.261.843 (56,823B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta: afín 8-bit grupo 64 (60,78% de pesos), afín 8-bit grupo 128 (2,35%), BF16 (36,87%); promedio efectivo 8,588 bits/peso sin N-gram, 11,259 bits/peso total |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), libreria mlx |

Desglose de almacenamiento por componente:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 35.038B | 34,652 GiB |
| Embedding N-gram | 20.480B | 38,148 GiB |
| Vision | 0.447B | 0,832 GiB |
| Cabeza MTP | 0.859B | 0,849 GiB |
| Total | 56.823B | 74,481 GiB |

## Arquitectura y entrenamiento

El checkpoint deriva de un modelo base con arquitectura MoE (tag qwen4_moe). La parte de lenguaje concentra 35.038B de parametros logicos, a los que se anaden tres componentes diferenciados: una tabla de embeddings N-gram de 20.480B de parametros (38,1 GiB, almacenada integramente en BF16), un encoder de vision de 0.447B y una cabeza de prediccion multi-token (MTP) de 0.859B. La presencia de MTP sugiere soporte de decodificacion especulativa o prediccion de varios tokens por paso, aunque los detalles de implementacion no estan disponibles.

No hay informacion sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, fases de RLHF/DPO o innovaciones de atencion no estan documentadas en la informacion proporcionada. Lo unico documentado es el proceso de cuantizacion: oQ (oMLX v0.8.6rc1) aplico precision mixta asignando 8 bits afín con grupo 64 a la mayor parte de los pesos (34.537B), 8 bits con grupo 128 a una fraccion pequena (1.336B) y dejando en BF16 los 20.950B restantes. La tabla N-gram se mantiene en BF16, lo que explica que el promedio total suba a 11,259 bits/peso.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B (no verificables en este checkpoint).
- Procesamiento de vision: incluye un encoder de vision de 0.447B de parametros, por lo que el modelo es multimodal imagen-texto.
- Prediccion multi-token (MTP): cabeza dedicada de 0.859B que habilita decodificacion especulativa o generacion de varios tokens por paso.
- Embeddings N-gram: tabla de 20.480B de parametros que probablemente actua como memoria asociativa o componente de recuperacion lexical, aunque su funcion exacta no esta documentada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion mixta permiten ejecutar un MoE de gran tamano en Macs con memoria unificada amplia (64-128 GB), usando la libreria mlx y el runtime oMLX.
- Investigacion sobre cuantizacion selectiva: sirve como caso de estudio de como asignar BF16 a componentes sensibles (tabla N-gram, vision) y 8 bits al resto afecta a la calidad frente a una cuantizacion uniforme.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite medir la ganancia de throughput de la prediccion multi-token en entornos MLX frente a decodificacion autoregresiva clasica.
- Prototipado multimodal en local: el encoder de vision integrado permite experimentar con tareas imagen-texto sin depender de APIs externas, siempre que el hardware lo permita.
- Benchmarking de embeddings N-gram: la tabla de 20.480B de parametros permite estudiar el impacto de memorias asociativas lexicales en tareas de recuperacion o generacion aumentada.
- Reproducibilidad de pipelines de cuantizacion: util para validar el comportamiento de oQ/oMLX v0.8.6rc1 y comparar distribuciones de bits entre checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 74,481 GiB en disco; para inferencia en MLX se necesita memoria unificada suficiente para cargar los pesos mas el KV cache, por lo que se recomienda un minimo de 96 GB y idealmente 128 GB.
- GPU recomendadas: Apple Silicon con memoria unificada grande (M2 Ultra 128 GB, M3 Ultra 96-192 GB, M4 Max 128 GB). No es compatible de forma nativa con CUDA sin conversion previa.
- Consumer GPU: no cabe en GPUs de consumo de 24 GB (RTX 4090) ni en 48 GB; el tamano del checkpoint lo impide.
- Opciones de despliegue: libreria mlx y runtime oMLX (oQ). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-ngram-mtp | 56,823B totales (35,038B LM) | no disponible | Mixta 8-bit/BF16 (8,588-11,259 bits/peso) | no disponible | safetensors MLX |
| Modelo base Qwen4-35B-A3B | ~35B LM (A3B activos) | no disponible | Original (BF16) | no disponible | no disponible |
| Cuantizaciones GGUF 8-bit de MoE similares | variable | no disponible | Q8_0 uniforme | depende del base | GGUF |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; solo se puede contrastar con el modelo base del que deriva y con esquemas de cuantizacion uniforme.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base Qwen4-35B-A3B.
- Rendimiento no verificado: no hay benchmarks publicados; la cuantizacion mixta puede degradar tareas sensibles pese a mantener BF16 en componentes clave.
- Dependencia de hardware Apple: el formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin conversion.
- Tamano elevado: 74,5 GiB en disco y requisitos de memoria unificada de 96-128 GB excluyen la mayoria de equipos de consumo.
- Tabla N-gram en BF16: representa el 51,2% del almacenamiento (38,1 GiB) y condiciona el coste de memoria; su utilidad real no esta documentada.
- Riesgo de alucinacion y sesgos: no evaluados en este checkpoint; se heredan los del modelo base, que no esta documentado.
- Sin informacion sobre contexto, idiomas ni tool calling: no se puede garantizar su comportamiento en produccion.
- Repositorio sin descargas ni likes: artefacto de investigacion sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ8e-ngram-mtp
- oQ (herramienta de cuantizacion, oMLX): https://github.com/jundot/omlx
