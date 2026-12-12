# ndi11/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo imagen-texto desarrollado por el equipo Qwen (Alibaba). La nomenclatura "A3B" indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 3.000 millones de parametros activos por token, sobre un total de 55.518.065.792 parametros segun los pesos en safetensors del checkpoint original. El repositorio aqui descrito, ndi11/Qwen4-35B-A3B-GGUF, no es un modelo nuevo ni un fine-tune: es una conversion a formato GGUF del checkpoint oficial Qwen/Qwen4-35B-A3B, publicada por el usuario ndi11.

La relevancia de esta publicacion es practica: pone el modelo original a disposicion de runtimes de inferencia locales y de bajo consumo, como llama.cpp u Ollama, mediante cuantizaciones mixtas Q3_K_M y Q4_K_M. Incluye ademas un proyector de vision opcional (mmproj-F16.gguf) que habilita la entrada de imagenes en runtimes compatibles. El modelo base esta licenciado bajo Apache-2.0.

Conviene subrayar que la model card es muy escueta en cuanto a capacidades, datos de entrenamiento y benchmarks. La mayor parte de la informacion tecnica disponible se refiere al proceso de conversion y cuantizacion, no al modelo original en si. Los datos que no constan se marcan explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto (base Qwen4-35B-A3B) |
| Parametros totales | 55.518.065.792 (safetensors del checkpoint base) |
| Parametros activos | Aproximadamente 3.000 millones por token (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M (29.042.668.640 bytes) y Q4_K_M (33.442.204.768 bytes); tabla de embeddings n-gram por capa en IQ4_NL; proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q3_K_M, Q4_K_M, mmproj-F16) |
| Tamano del repo | 63,4 GB |
| Revision del checkpoint base | c93e56b88723044caa5fb44d752795e41f7a0cc8 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con unos 55.500 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la convencion de nombres A3B. La pipeline declarada es image-text-to-text, lo que indica capacidad multimodal de entrada de imagen y salida de texto. El repositorio GGUF separa el modelo de lenguaje del codificador/proyector de vision: los ficheros Q3_K_M y Q4_K_M contienen solo el modelo de lenguaje y el fichero mmproj-F16.gguf aporta el componente visual opcional.

En cuanto al entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO), la informacion proporcionada no incluye detalles; debe consultarse la model card oficial de Qwen/Qwen4-35B-A3B. Sobre la conversion, la model card indica que ambas cuantizaciones son de precision mixta (no uniformes de 3 o 4 bits), incluyen la tabla de embeddings n-gram por capa en IQ4_NL y excluyen la cabeza de borrador MTP opcional. Se advierte de que el runtime puede necesitar mantener la tabla n-gram grande fuera de la memoria de la GPU, y de que Qwen4 requiere un runtime reciente con soporte `qwen4exp`.

## Capacidades

- Generacion de texto conversacional (pipeline conversational declarada).
- Entrada de imagenes y salida de texto (image-text-to-text) cuando se empareja con mmproj-F16.gguf en un runtime compatible.
- Razonamiento y generacion de codigo: no consta de forma explicita en la informacion disponible; debe verificarse en la model card oficial.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no constan).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue local de un modelo multimodal de gran tamano en hardware con memoria limitada: la cuantizacion Q3_K_M (unos 29 GB) permite ejecutar un modelo MoE de 55.500 millones de parametros totales en estaciones de trabajo con una o varias GPU de consumo, manteniendo solo los expertos activos en el calculo por token.
- Prototipado de asistentes que describen o razonan sobre imagenes: emparejando Q4_K_M con mmproj-F16.gguf en un runtime con soporte de vision, se puede construir un pipeline de image-to-text para tareas de accesibilidad, etiquetado o extraccion de informacion de capturas.
- Evaluacion e investigacion de modelos MoE multimodales: al ser una conversion fiel del checkpoint oficial, sirve para reproducir experimentos en entornos sin acceso a servidores de alta gama, comparando el comportamiento de Q3 frente a Q4.
- Integracion en aplicaciones de escritorio o edge con Ollama: la model card incluye Modelfiles para variantes de texto y vision, lo que facilita el despliegue en flujos de trabajo locales.
- Generacion de texto offline en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles.
- Canalizaciones de pruebas y validacion de cuantizaciones: los ficheros incluyen checksums SHA-256 y metadatos de conversion, utiles para equipos que auditan la integridad de artefactos antes de desplegarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona comprobaciones de integridad (estructura GGUF, SHA-256) y una breve prueba de generacion de texto en CPU con llama.cpp para el fichero Q3_K_M; no aporta metricas de calidad ni de rendimiento (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q3_K_M ocupa unos 29 GB y el Q4_K_M unos 33,4 GB; a esto hay que sumar el proyector de vision (unos 0,9 GB) si se usa entrada de imagen y la memoria de contexto. La model card advierte de que la tabla n-gram grande podria tener que residir fuera de la GPU.
- GPU recomendadas: no consta una recomendacion oficial. Por tamano, Q3_K_M requiere del orden de 30-35 GB de memoria, lo que apunta a una A100 40 GB, una H100 o configuraciones multi-GPU.
- GPU de consumo: un unico modelo de 24 GB (RTX 4090, RTX 3090) no cubre los 29-33 GB de los ficheros; seria necesario repartir capas entre GPU y CPU (offloading) o usar varias GPU.
- Opciones de despliegue: llama.cpp y Ollama (la model card incluye Modelfiles); se requiere un runtime reciente con soporte `qwen4exp`. Otros backends como vLLM o TGI no se mencionan para estos ficheros GGUF.
- Latencia y throughput: no disponible. Solo se confirma una prueba de humo de generacion de texto en CPU con llama.cpp para Q3_K_M; la inferencia de vision y la compatibilidad con Ollama no se han probado segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B (GGUF, este repo) | 55.518.065.792 / ~3.000 millones | no disponible | GGUF (Q3_K_M, Q4_K_M) | Apache-2.0 |
| Qwen/Qwen4-35B-A3B (original) | 55.518.065.792 / ~3.000 millones | no disponible | safetensors | Apache-2.0 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables con datos verificables (parametros, contexto, benchmarks), por lo que la comparativa se limita al contraste entre la conversion GGUF y el checkpoint original.

## Limitaciones y advertencias

- La model card es muy limitada: no detalla sesgos, datos de entrenamiento ni evaluaciones de calidad; cualquier decision de produccion deberia basarse en la model card oficial del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es un riesgo inherente a los modelos generativos y debe mitigarse con verificacion externa.
- Limitaciones de contexto e idioma: no constan; los idiomas soportados figuran como "no disponibles".
- La inferencia de vision no ha sido probada por el autor y la compatibilidad con Ollama tampoco; el componente visual solo paso comprobaciones de estructura y SHA-256.
- Requiere un runtime reciente con soporte `qwen4exp`; versiones antiguas de llama.cpp u Ollama pueden no cargar el modelo.
- La tabla de embeddings n-gram por capa en IQ4_NL es grande y puede necesitar residir fuera de la GPU, lo que afecta a la planificacion de memoria.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los terminos del modelo base y conservar los avisos de licencia.
- La cuantizacion Q3_K_M es de menor precision que Q4_K_M; puede degradar la calidad en tareas exigentes. El autor no aporta comparativas de calidad entre ambas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ndi11/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del checkpoint base: c93e56b88723044caa5fb44d752795e41f7a0cc8
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
