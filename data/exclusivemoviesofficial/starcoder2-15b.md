# ExclusiveMoviesOfficial/starcoder2-15b

## Resumen
`ExclusiveMoviesOfficial/starcoder2-15b` es una republicación de los pesos de `bigcode/starcoder2-15b` (revisión `46d44742909c03ac8cee08eb03fdebce02e193ec`) realizada por EXCLUSIVE MOVIES LTD. Según la propia model card, los 22 archivos compartidos con el repositorio original son idénticos byte a byte (verificado por sha256 y hashes de LFS), y la organización no ha entrenado, ajustado ni evaluado el modelo. Por tanto, técnicamente estamos ante StarCoder2-15B de BigCode: un modelo de 15,96 mil millones de parámetros especializado en generación de código.

El modelo original se entrenó sobre más de 4 billones de tokens de The Stack v2 (más de 600 lenguajes de programación, con las solicitudes de exclusión respetadas), usando atención de consultas agrupadas (GQA), una ventana de contexto de 16.384 tokens con atención de ventana deslizante de 4.096 tokens y el objetivo Fill-in-the-Middle. Es relevante porque es uno de los modelos abiertos de referencia para autocompletado y relleno de código en repositorios reales, y porque su licencia original (BigCode OpenRAIL-M) permite uso comercial con restricciones.

La ficha debe leerse con cautela: el repositorio que nos ocupa declara una licencia `proprietary-exclusive-movies-ltd` en los metadatos del Hub, en contradicción con la licencia `bigcode-openrail-m` que la propia model card atribuye al modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Grouped Query Attention (GQA) |
| Parametros totales | 15.957.889.024 (15,96 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (atención de ventana deslizante de 4.096 tokens) |
| Tipos de cuantizacion | 8 bits y 4 bits vía `bitsandbytes` (documentado en la model card); no se documentan GGUF ni AWQ en la información disponible |
| Idiomas soportados | Más de 600 lenguajes de programación; idiomas naturales no disponibles |
| Licencia | Metadatos del repo: `proprietary-exclusive-movies-ltd`; model card: `bigcode-openrail-m` (contradicción) |
| Formato de pesos | safetensors (repo de 63,8 GB, 22 archivos) |

## Arquitectura y entrenamiento
StarCoder2-15B es un transformer decoder-only de 15,96 B de parámetros con Grouped Query Attention, ventana de contexto de 16.384 tokens y atención de ventana deslizante de 4.096 tokens. Se entrenó con el objetivo Fill-in-the-Middle (FIM), lo que lo hace apto tanto para completado autoregresivo como para relleno de huecos en medio de un archivo, una capacidad clave en asistentes de IDE.

El entrenamiento del modelo fuente usó más de 4 billones de tokens de The Stack v2 (código de GitHub con exclusión de solicitudes opt-out, más Arxiv y Wikipedia como fuentes adicionales), ejecutado con el framework NVIDIA NeMo sobre el supercomputador Eos (DGX H100). No se documenta en la información disponible el uso de RLHF ni DPO; la model card indica explícitamente que no es un modelo de instrucciones. Esta publicación concreta no añadió entrenamiento ni ajuste alguno: es una copia byte a byte de los pesos originales.

## Capacidades
- Generación y completado de código en más de 600 lenguajes de programación.
- Relleno de código en medio de contexto (Fill-in-the-Middle), útil para autocompletado contextual en editores.
- Razonamiento sobre código a nivel de repositorio dentro de la ventana de 16.384 tokens (por ejemplo, RepoBench-v1.1 con 74,08 de similitud de edición).
- Resolución de ejercicios de código y ciencia de datos (HumanEval, HumanEval+, DS-1000).
- Razonamiento aritmético con programas (GSM8K en modo PAL, 65,1 % de precisión declarada).
- Comprensión de entrada/salida de funciones (CruxEval-I).
- Compatible con `text-generation-inference` y `endpoints_compatible` según los tags del Hub.
- No es un modelo de instrucciones: las órdenes en lenguaje natural no funcionan bien sin ajuste o plantilla adecuada.
- No se documentan capacidades de tool calling, uso de agentes, visión ni audio.

## Casos de uso
- Autocompletado en IDE: el modelo completa funciones a partir de un prefijo de código; su objetivo FIM y su ventana de 4.096 tokens deslizantes lo hacen adecuado para sugerencias dentro de un archivo.
- Relleno de huecos en refactorizaciones: dado un bloque de código con una sección marcada, el modelo genera la implementación intermedia gracias al entrenamiento FIM.
- Generación de tests unitarios a partir de firmas de función: se le pasa la cabecera y el cuerpo de la función y se le pide el test; útil en pipelines de CI para aumentar cobertura.
- Asistencia en notebooks de ciencia de datos: los resultados declarados en DS-1000 (33,8 pass@1) indican que puede resolver consultas sobre pandas, NumPy y similares, útil como asistente de análisis exploratorio.
- Traducción entre lenguajes de programación: con contexto suficiente puede reescribir fragmentos de un lenguaje a otro; requiere revisión humana por el riesgo de errores semánticos.
- Generación de documentación y docstrings: a partir de código fuente, el modelo produce descripciones y ejemplos; adecuado para documentación interna de repositorios.
- Base para ajuste fino específico de dominio: al ser un checkpoint base con licencia OpenRAIL-M, sirve como punto de partida para fine-tuning en lenguajes o frameworks concretos (la model card enlaza un script de fine-tuning en el repositorio de GitHub).

## Benchmarks y rendimiento
Resultados declarados por el autor del modelo (no verificados, `verified: false` en el model-index):

| Benchmark | Metrica | Valor |
|---|---|---|
| CruxEval-I | pass@1 | 48,1 |
| DS-1000 | pass@1 | 33,8 |
| GSM8K (PAL) | accuracy | 65,1 |
| HumanEval+ | pass@1 | 37,8 |
| HumanEval | pass@1 | 46,3 |
| RepoBench-v1.1 | edit-similarity | 74,08 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware
- VRAM estimada en precisión completa (bf16/fp16): aproximadamente 32,25 GB según el `get_memory_footprint()` que reporta la model card (32.251,33 MB).
- Cuantización de 8 bits (bitsandbytes): aproximadamente 16 GB de pesos, más overhead de activaciones y contexto.
- Cuantización de 4 bits (bitsandbytes): aproximadamente 8-10 GB de pesos, apta para GPUs de consumo de 16-24 GB.
- GPUs recomendadas: A100 40/80 GB o H100 para inferencia en bf16 con contexto completo; RTX 4090 (24 GB) viable con cuantización de 8 bits o 4 bits.
- Cabe en GPU de consumo con cuantización de 4 bits; en bf16 completo no cabe en GPUs de menos de 32 GB.
- Opciones de despliegue documentadas o compatibles: `transformers` (con `accelerate` para multi-GPU), `bitsandbytes` para cuantización y `text-generation-inference` (tag del Hub).
- Latencia y throughput: no disponibles en la información proporcionada.
- El repositorio ocupa 63,8 GB en disco, por lo que conviene descargar solo los shards necesarios si se usa cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StarCoder2-15B (original, `bigcode/starcoder2-15b`) | 15,96 B | 16.384 | HumanEval 46,3 pass@1; HumanEval+ 37,8; DS-1000 33,8 | bigcode-openrail-m | Hugging Face, repo oficial |
| Esta republicación (`ExclusiveMoviesOfficial/starcoder2-15b`) | 15,96 B | 16.384 | Idénticos (mismos pesos) | Metadatos: proprietary-exclusive-movies-ltd; card: bigcode-openrail-m | Hugging Face, 904 descargas |
| Otras alternativas de código abierto del mismo orden (p. ej. CodeLlama-13B, StarCoder2-7B) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

La única diferencia relevante entre esta republicación y el repositorio oficial es la licencia declarada en los metadatos y la atribución de la publicación; los pesos son idénticos según la verificación por sha256 descrita en la model card.

## Limitaciones y advertencias
- Contradicción de licencia: los metadatos del Hub declaran `proprietary-exclusive-movies-ltd` mientras que la model card afirma `bigcode-openrail-m`. Antes de cualquier uso comercial conviene consultar al repositorio original y a la licencia OpenRAIL-M, que impone restricciones de uso (no uso malicioso, no vigilancia masiva, etc.).
- No es un modelo de instrucciones: responderá mal a órdenes en lenguaje natural sin ajuste o formato adecuado.
- Riesgo de alucinación en código: puede generar APIs inexistentes, imports incorrectos o funciones con comportamiento erróneo; requiere validación con tests.
- Sesgos heredados del código de GitHub: puede reproducir patrones de código de baja calidad, comentarios inapropiados o sesgos presentes en el corpus.
- Ventana efectiva limitada: aunque el contexto es de 16.384 tokens, la atención deslizante de 4.096 tokens reduce la capacidad de razonamiento sobre dependencias muy lejanas en repositorios grandes.
- Idiomas naturales no documentados: la model card solo declara más de 600 lenguajes de programación; no hay garantías sobre idiomas humanos.
- Esta publicación no ha sido entrenada, evaluada ni verificada por la organización que la aloja; los benchmarks son los declarados por los autores originales y aparecen como no verificados (`verified: false`).
- Tamaño del repo (63,8 GB) y necesidad de `transformers` desde el código fuente (según la model card) para algunas funciones, lo que añade fricción operativa.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/starcoder2-15b
- Modelo base oficial: https://huggingface.co/bigcode/starcoder2-15b
- Revisión de pesos referenciada: https://huggingface.co/bigcode/starcoder2-15b/tree/46d44742909c03ac8cee08eb03fdebce02e193ec
- Dataset de entrenamiento: https://huggingface.co/datasets/bigcode/the-stack-v2-train
- Proyecto BigCode: https://bigcode-project.org
- Paper de StarCoder2: https://huggingface.co/papers/2402.19173
- Repositorio de código y scripts de fine-tuning: https://github.com/bigcode-project/starcoder2
- Paper GQA: https://arxiv.org/abs/2305.13245
- Paper de atención de ventana deslizante: https://arxiv.org/abs/2004.05150
- Paper de Fill-in-the-Middle: https://arxiv.org/abs/2207.14255
- Framework NVIDIA NeMo: https://www.nvidia.com/en-us/ai-data-science/generative-ai/nemo-framework/
- Contacto del proyecto: mailto:contact@bigcode-project.org
