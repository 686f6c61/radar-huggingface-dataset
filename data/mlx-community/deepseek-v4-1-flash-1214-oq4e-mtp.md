# mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-oQ4e-mtp es un checkpoint cuantizado en formato MLX del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por la comunidad mlx-community para su ejecución en Apple Silicon. El modelo base, desarrollado por DeepSeek, es una mezcla de expertos (MoE) multimodal con 552.000 millones de parámetros de backbone, arquitectura Causal Encoder-Decoder, atención dispersa comprimida CSA2, memoria condicional Engram y decodificación especulativa DSpark. Esta versión concreta aplica cuantización de precisión mixta oQ4e (mejora de oQ de oMLX) que preserva las proyecciones originales en FP4 y FP8 y cuantiza únicamente las tablas Engram a 4 bits afines por grupos de 32.

El checkpoint completo ocupa 432 GB en disco (402,363 GiB) e incluye el modelo de lenguaje, las tablas Engram, el codificador de visión, el alineador multimodal y los pesos MTP de DSpark. La precisión efectiva media es de 4,365 bits por peso sin contar las tablas Engram, o 4,529 bits por peso para el conjunto completo. Es relevante ahora porque permite ejecutar localmente en hardware Apple un modelo de escala frontera con capacidades de agente de código, horizonte largo, matemáticas de investigación y llamada a herramientas en paralelo, manteniendo la licencia MIT del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal Causal Encoder-Decoder con CSA2, memoria condicional Engram y decodificacion especulativa DSpark |
| Parametros totales | 763,205B logicos en el checkpoint (552B de backbone segun la model card; 129.060.546.354 parametros de pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 grupo 32 (73,004%), MXFP8 grupo 32 (0,781%), BF16 (0,448%), FP32 (0,006%), Engram affine 4-bit grupo 32 (25,762%); media efectiva 4,529 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (repo de 432,0 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con un backbone de 552B parámetros y disposición Causal Encoder-Decoder. Incorpora Compressed Sparse Attention 2 (CSA2) como mecanismo de atención eficiente, memoria condicional Engram (tablas de memoria que en este checkpoint suman 196,614B parámetros lógicos y se cuantizan a 4 bits afines por grupos de 32) y decodificación especulativa DSpark mediante una cabeza MTP de 14,225B parámetros. El conjunto incluye además un codificador de visión de 0,485B parámetros y un alineador multimodal, lo que habilita la entrada de imagen junto con texto (pipeline image-text-to-text).

La cuantización oQ4e, aplicada con la herramienta oQ de oMLX (commit d1fe085, con la mejora Improved oQe Quantization del PR jundot/omlx#4385), mantiene las proyecciones originales en FP4 y FP8 —que ya caben en el presupuesto— y cuantiza solo las tablas Engram. El desglose de almacenamiento es: modelo de lenguaje 551,881B (279,520 GiB), tablas Engram 196,614B (114,444 GiB), visión 0,485B (0,904 GiB) y cabeza MTP 14,225B (7,495 GiB). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto según el pipeline image-text-to-text).
- Agente de código mejorado respecto a DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017, según la model card.
- Razonamiento de horizonte largo (long-horizon) y matemáticas de investigación con resultados reforzados frente a las versiones anteriores.
- Llamada a herramientas en paralelo (parallel tool calling), que reduce el tiempo de extremo a extremo de las tareas.
- Decodificación especulativa DSpark mediante la cabeza MTP incluida en el checkpoint.
- Memoria condicional Engram para recuperación de conocimiento condicionada por el contexto.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de código autónomo: el modelo puede planificar y ejecutar tareas de programación de varios pasos apoyándose en el modo agente reforzado y en la llamada a herramientas en paralelo, que reduce la latencia total de la tarea al despachar varias herramientas a la vez.
- Asistente de investigación matemática: los resultados reforzados en matemáticas de investigación permiten usarlo para explorar demostraciones, verificar pasos intermedios y generar borradores de argumentos formales en un flujo de trabajo iterativo.
- Automatización de pipelines con múltiples herramientas: la llamada a herramientas en paralelo encaja en orquestadores que consultan APIs, bases de datos y servicios de búsqueda de forma concurrente, acortando el tiempo de extremo a extremo.
- Análisis de documentos con imágenes: al incluir codificador de visión y alineador multimodal, puede extraer información de capturas, diagramas o documentos escaneados y combinarla con texto para tareas de extracción estructurada.
- Ejecución local en Apple Silicon: el formato MLX y la cuantización oQ4e permiten desplegar el modelo en equipos Mac con memoria unificada amplia, útil para desarrollo y evaluación sin depender de la nube.
- Evaluación comparativa de modelos frontera: sirve como referencia cuantizada para medir el impacto de la cuantización mixta (MXFP4/MXFP8 más Engram 4-bit) frente al modelo base en tareas de código, matemáticas y agentes.
- Prototipado de asistentes con memoria condicional: las tablas Engram permiten experimentar con recuperación de conocimiento condicionada por el contexto en dominios técnicos especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint completo ocupa 402,363 GiB (432,033 GB) en disco, por lo que la inferencia requiere al menos esa cantidad de memoria más el espacio de trabajo de contexto y KV cache.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de gran capacidad (Mac Studio o Mac Pro con 512 GB o más), dado que el formato es MLX y el tamaño del checkpoint supera ampliamente la memoria de cualquier GPU consumer o de centro de datos individual.
- Cabe en GPU consumer: no; el checkpoint de 402 GiB excede la VRAM de cualquier GPU consumer (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: MLX (librería nativa del checkpoint) y oMLX para la cuantización oQ; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 552B backbone | no disponible | MIT | safetensors originales | Modelo sin cuantizar; el checkpoint oQ4e lo cuantiza a 4,529 bits/peso |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | no disponible | Versión anterior del mismo linaje, con resultados menores en código, horizonte largo y matemáticas según la model card |
| DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | no disponible | Primera versión del linaje V4.1-Flash |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint requiere 402 GiB de memoria, lo que restringe su ejecución a equipos Apple Silicon de gama muy alta; no es viable en GPU consumer ni en la mayoría de servidores de centro de datos con GPU individuales.
- La cuantización oQ4e introduce pérdida de precisión en las tablas Engram (4 bits afines por grupos de 32); no se han publicado evaluaciones del impacto de esta cuantización frente al modelo base.
- El modelo base es un sistema multimodal con visión; los sesgos conocidos del modelo original no se detallan en la información disponible.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de fiabilidad en la información disponible.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento en castellano ni en otros idiomas.
- Licencia MIT: permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio y las condiciones del modelo base.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria amplia.
- La model card no documenta la longitud de contexto ni los parámetros activos, datos relevantes para planificar el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión anterior: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Versión original del linaje: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- Commit de oMLX usado: https://github.com/jundot/omlx/commit/d1fe085c
- PR de Improved oQe Quantization: https://github.com/jundot/omlx/pull/4385
