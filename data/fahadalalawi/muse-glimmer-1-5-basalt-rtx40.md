# FahadAlAlawi/Muse-Glimmer-1.5-Basalt-RTX40

## Resumen

Muse Glimmer 1.5 Basalt-RTX40 es un paquete de inferencia del modelo denso Muse Glimmer 1.5 30B de Meta, preparado por FahadAlAlawi para el runtime Basalt-RTX40, una build de inferencia compatible con las GPU NVIDIA GeForce RTX 40-Series (arquitectura Ada). El paquete repacka la publicacion NVFP4 de Meta en un unico fichero autocontenido de 19,3 GB (17,98 GiB) que incluye pesos, tokenizador, formato de chat, torre de vision y el drafter DFlash 2 para decodificacion especulativa.

El modelo subyacente es un transformer denso de 30.000 millones de parametros con capacidades de texto, imagen, video y uso de herramientas. Su relevancia radica en que permite ejecutar un modelo de 30B en GPU de consumo de la generacion Ada mediante cuantizacion NVFP4, un formato de 4 bits nativo de las RTX 40, sin re-redondear los pesos originales de Meta.

El paquete se sirve a traves de APIs compatibles con OpenAI y Anthropic, lo que facilita su integracion en aplicaciones existentes. La licencia es Apache-2.0, con la politica de uso adicional de Meta (USAGE_POLICY.md).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con torre de vision y drafter DFlash 2 |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (texto y vision), MXFP8 (parte de la torre de vision), BF16 (adaptador y proyeccion de vision, convoluciones, embedding y head del drafter) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (con USAGE_POLICY.md de Meta) |
| Formato de pesos | `.basalt` (fichero unico autocontenido de 19,3 GB / 17,98 GiB) |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 30B es un transformer denso de 30B parametros. El paquete Basalt-RTX40 no reentrena ni modifica los pesos: repacka byte a byte la publicacion NVFP4 de Meta (`meta-models/Muse-Glimmer-1.5-30B-NVFP4`, revision `10be8b0abc62ea899ac715f7d9ad29517b203604`) y su drafter (`meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant`, revision `29586efd3008f8df8f0c6fd573ec283e3cd85e43`). El conversor verifica los 2.931 tensores contra los ficheros originales de Meta.

La cuantizacion es la de Meta: MLP de texto, proyecciones de atencion, output head y token embedding en NVFP4 con escalas de entrada estaticas de Meta; la torre de vision usa MXFP8 en atencion y segundo MLP, NVFP4 en el primer MLP, y BF16 en adaptador y proyeccion. El drafter DFlash 2 va en NVFP4, con convoluciones, embedding y head en BF16. La decodificacion especulativa mediante DFlash 2 es la innovacion tecnica destacable del paquete. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento mediante etiquetas think (segun la model card del modelo base).
- Procesamiento de imagen y video mediante torre de vision integrada.
- Uso de herramientas (tool calling / function calling).
- Capacidades multilingues (la evaluacion de calidad incluye una categoria Multilingual).
- Decodificacion especulativa con el drafter DFlash 2 incluido en el paquete.
- Servido mediante APIs compatibles con OpenAI y Anthropic a traves de Basalt-RTX40.
- Contexto largo (la evaluacion de calidad incluye una categoria Long context, aunque la longitud exacta no esta disponible).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con soporte de tool calling para consultar sistemas internos, servido con APIs compatibles con OpenAI que simplifican la integracion con el stack existente.
- Analisis de documentos con imagenes: la torre de vision permite extraer informacion de capturas, escaneos o diagramas y combinarla con texto en una misma conversacion.
- Generacion de codigo asistida: la categoria Code obtiene un 96,15% de acuerdo top-1 frente a BF16, lo que lo hace adecuado para autocompletado y revision en entornos de desarrollo locales.
- Agentes con razonamiento multi-paso: el modo de pensamiento (etiquetas think) y el tool calling permiten cadenas de razonamiento con llamadas a funciones; la categoria Tools alcanza un 97,62% de acuerdo top-1.
- Procesamiento de video para analisis de contenido: la torre de vision soporta video, util para resumen y etiquetado de clips en pipelines locales.
- Despliegue local en estaciones de trabajo con RTX 40: al requerir mas de 16 GB de VRAM, encaja en GPU como la RTX 4090 para prototipado e inferencia en local sin depender de la nube.
- Evaluacion de calidad y regresion: el paquete incluye metricas de KLD y acuerdo top-1 frente a BF16, util para validar despliegues cuantizados en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo proporciona metricas de calidad de la cuantizacion frente al modelo BF16 (`meta-models/Muse-Glimmer-1.5-30B`), sobre 417 conversaciones generadas por BF16 y 322.164 tokens de asistente puntuados, con KV cache INT8:

| Metrica | Resultado |
|---|---:|
| KLD | 0,0493 ± 0,0012 |
| Acuerdo top-1 | 93,09% |
| Ratio PPL | 1,0707 |

| Categoria | KLD | Acuerdo top-1 |
|---|---:|---:|
| Chat | 0,0587 | 91,74% |
| Code | 0,0267 | 96,15% |
| Long context | 0,0456 | 94,38% |
| Multilingual | 0,0607 | 91,98% |
| Reasoning | 0,0116 | 97,57% |
| Tools | 0,0106 | 97,62% |

La diferencia frente a BF16 refleja la cuantizacion NVFP4 original de Meta; el fichero conserva los pesos cuantizados sin cambios.

## Requisitos de hardware

- VRAM: mas de 16 GB para cargar el modelo (modelo denso de 30B en NVFP4, fichero de 19,3 GB / 17,98 GiB). El offloading a RAM del sistema ayuda con la gestion de memoria en tiempo de ejecucion, pero no elimina el requisito de memoria GPU para una carga completa en GPU.
- GPU recomendadas: NVIDIA GeForce RTX 40-Series (arquitectura Ada), que soporta NVFP4 de forma nativa. No se han publicado recomendaciones para A100, H100 u otras GPU.
- GPU de consumo: si cabe en RTX 40-Series con mas de 16 GB de VRAM (por ejemplo, RTX 4090); no cabe en modelos de 16 GB o menos.
- Despliegue: runtime Basalt-RTX40 (`basalt serve Muse-Glimmer-1.5-30B-NVFP4.basalt --vision dynamic`), con APIs compatibles con OpenAI y Anthropic. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Modelo denso de 30B: requiere mas de 16 GB de VRAM para una carga completa en GPU; no es un MoE y no se beneficia de parametros activos reducidos.
- La calidad frente a BF16 esta degradada por la cuantizacion NVFP4 de Meta: KLD de 0,0493 y acuerdo top-1 del 93,09% en la evaluacion publicada; las categorias Chat y Multilingual son las de mayor KLD (0,0587 y 0,0607).
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Longitud de contexto e idiomas soportados: no disponibles; la evaluacion incluye categoria Long context y Multilingual, pero sin especificar limites.
- Licencia Apache-2.0, pero el uso esta sujeto ademas a la politica de uso de Meta (USAGE_POLICY.md en el checkpoint de Meta); conviene revisarla antes de uso comercial.
- La disponibilidad de funciones individuales (vision, drafter) depende de la build de Basalt-RTX40 y de su configuracion de runtime.
- El paquete es un repack de terceros: cualquier cambio en los ficheros originales de Meta requeriria regenerar el `.basalt`; el SHA-256 publicado es `81e22de281e86879333edc91f5a0b1c9e0bbd98c58f9a6da013921260cab385e`.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/FahadAlAlawi/Muse-Glimmer-1.5-Basalt-RTX40
- Repositorio Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Publicacion NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter DFlash 2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Dataset de evaluacion de calidad: https://huggingface.co/datasets/jesdga/basalt-quality-v2
