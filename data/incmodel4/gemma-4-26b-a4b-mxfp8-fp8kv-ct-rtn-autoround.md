# INCModel4/gemma-4-26B-A4B-MXFP8-FP8KV-CT-RTN-AutoRound

## Resumen

Gemma-4-26B-A4B-MXFP8-FP8KV-CT-RTN-AutoRound es una version cuantizada del modelo multimodal google/gemma-4-26B-A4B, publicada por el usuario INCModel4 (con identificador de referencia intel-ai en los comandos de la model card). Se trata de una cuantizacion MXFP8 (W8A8, group size 32) generada con la herramienta intel/auto-round mediante el metodo RTN (round-to-nearest), y empaquetada en formato compressed-tensors para su uso con transformers y vLLM.

El modelo base es un transformer multimodal de tipo image-text-to-text con 25.805.936.320 parametros totales (aproximadamente 25,8 mil millones), una cifra que sugiere una arquitectura con mezcla de expertos dado el sufijo A4B (4 mil millones de parametros activos estimados, aunque este dato no se confirma en la informacion disponible). El repositorio ocupa 28,4 GB en safetensors, lo que refleja el ahorro de la cuantizacion frente a los pesos BF16 originales.

Su relevancia practica es doble: por un lado, reduce el peso en memoria del modelo para despliegue en produccion manteniendo una recuperacion media del 99,85% en los benchmarks de conocimiento y razonamiento reportados; por otro, aplica cuantizacion estatica FP8 a la cache KV, lo que permite servir contextos largos (evaluados a 128K) con menor huella de memoria. La licencia declarada es Apache 2.0, con enlace a la licencia especifica de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base gemma-4-26B-A4B); detalles internos de capas no disponibles |
| Parametros totales | 25.805.936.320 (25,8 mil millones) |
| Parametros activos | no disponible (el sufijo A4B sugiere MoE, sin confirmar en la informacion) |
| Longitud de contexto | no disponible de forma explicita; se reportan evaluaciones a 128K tokens |
| Tipos de cuantizacion | MXFP8 W8A8 (group size 32) en expertos enrutados y atencion; BF16 en MLP compartido, router, embeddings, vision tower y vision projection; FP8 estatico en cache KV |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors con compressed-tensors; compatible con transformers y vLLM |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Se sabe que google/gemma-4-26B-A4B es un modelo multimodal (pipeline image-text-to-text) y que la cuantizacion distingue componentes: los expertos enrutados y las capas de atencion se cuantizan a MXFP8, mientras que el MLP compartido, el router, los embeddings, la torre de vision y la proyeccion visual se mantienen en BF16. Esta separacion es coherente con una arquitectura de mezcla de expertos con componente de vision, aunque el numero de expertos, el numero de capas y la dimension oculta no estan disponibles.

El proceso de cuantizacion se realizo con intel/auto-round mediante RTN (round-to-nearest) y el esquema MXFP8 con group size 32, en modo model_free, con cache KV estatica en FP8 y omitiendo explicitamente las capas router, vision_tower, embed_vision, embed_tokens y mlp. El resultado se exporta en formato llm_compressor (compressed-tensors). No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a instrucciones, con soporte multimodal de entrada imagen-texto segun el pipeline declarado.
- Razonamiento y conocimiento general, evaluado en MMLU (74,41 en MXFP8).
- Razonamiento matematico de nivel escolar, evaluado en GSM8K (73,24 en MXFP8).
- Comprension de sentido comun y tareas de eleccion multiple, evaluadas en PIQA y HellaSwag.
- Manejo de contextos largos: se reportan resultados en niah_multiquery y ruler_qa_squad a 128K tokens.
- Capacidad de vision preservada en BF16 (torre de vision y proyeccion no cuantizadas).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo multimodal de 25,8B en infraestructura con memoria limitada: la cuantizacion MXFP8 reduce el peso de los pesos a 28,4 GB en repositorio, lo que permite servirlo en una sola GPU de 40-48 GB en lugar de requerir el doble para BF16.
- Analisis de documentos con imagenes: al conservar la torre de vision y la proyeccion visual en BF16, el modelo puede procesar capturas, diagramas o formularios junto con texto sin degradacion de la parte visual por cuantizacion.
- Procesamiento de contextos largos en produccion: la cache KV estatica en FP8 reduce la memoria necesaria para secuencias de hasta 128K tokens, escenario evaluado con RULER (73,75 de media en MXFP8), adecuado para resumen de expedientes o analisis de contratos extensos.
- Servicio de inferencia con vLLM: la model card proporciona un comando de despliegue con vLLM 0.29.0, backend FLASHINFER y kv-cache-dtype fp8, lo que facilita integrarlo en infraestructuras de serving existentes con API compatible con OpenAI.
- Evaluacion comparativa de tecnicas de cuantizacion: util como referencia para medir la recuperacion de calidad de MXFP8 frente a BF16 en tareas de conocimiento, matematicas y contexto largo, con cifras publicadas por benchmark.
- Prototipado de asistentes multimodales en entornos con presupuesto de GPU ajustado: al mantener router y embeddings en BF16, se preserva la estabilidad del enrutamiento y la calidad de representacion de tokens, lo que reduce el riesgo de degradacion en tareas de instruccion.
- Tareas de razonamiento y matematicas en entornos educativos o de soporte: GSM8K al 98,47% de recuperacion respecto a BF16 indica que la cuantizacion apenas afecta al razonamiento aritmetico basico.

## Benchmarks y rendimiento

Resultados reportados en la model card, comparando BF16 con MXFP8 y la tasa de recuperacion:

| Benchmark | BF16 | MXFP8 | Recuperacion |
|---|---:|---:|---:|
| PIQA | 82,32 | 82,86 | 100,66% |
| HellaSwag | 63,32 | 63,47 | 100,24% |
| MMLU | 74,40 | 74,41 | 100,02% |
| GSM8K | 74,37 | 73,24 | 98,47% |
| Media (4 benchmarks) | 73,60 | 73,50 | 99,85% |
| niah_multiquery (128K) | 97,75 | 96,00 | 98,21% |
| ruler_qa_squad (128K) | 51,83 | 51,50 | 99,36% |
| Media RULER | 74,79 | 73,75 | 98,61% |

La mayor perdida se observa en GSM8K (1,13 puntos) y en niah_multiquery a 128K (1,75 puntos); el resto de metricas se mantienen practicamente identicas o incluso mejoran ligeramente.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 28,4 GB en el repositorio; a ello hay que sumar la cache KV en FP8 y los buffers de activacion, por lo que se recomienda un minimo de 32-40 GB de VRAM para contextos cortos y 48 GB o mas para contextos de 128K.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 (24 GB) no es suficiente para los pesos completos en esta cuantizacion, y seria necesario recurrir a variantes GGUF de menor precision no incluidas en este repositorio.
- Cabe en GPU consumer: no con este formato MXFP8 de 28,4 GB; se requiere al menos una GPU profesional de 40 GB o superior.
- Opciones de despliegue: vLLM 0.29.0 con backend FLASHINFER, dtype bfloat16 y kv-cache-dtype fp8, segun el comando de la model card; el formato compressed-tensors es compatible con transformers. No se mencionan llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| INCModel4/gemma-4-26B-A4B-MXFP8-FP8KV-CT-RTN-AutoRound | 25,8B | 128K evaluados | MXFP8 W8A8 + KV FP8 | apache-2.0 | Hugging Face, 68 descargas |
| google/gemma-4-26B-A4B (base) | 25,8B | no disponible | BF16 | licencia Gemma 4 | Hugging Face |
| Otras cuantizaciones del mismo base (p. ej. INT4/GGUF) | 25,8B | no disponible | no disponible | segun autor | no disponible en la informacion |

No se dispone de datos de benchmarks de terceros ni de otras alternativas comparables en la informacion proporcionada; la comparativa se limita al modelo base y a variantes de cuantizacion del mismo.

## Limitaciones y advertencias

- El modelo puede producir salidas factualmente incorrectas; la model card advierte explicitamente de que no debe usarse como fuente de informacion veraz.
- Riesgo de sesgos y contenido ofensivo heredado del modelo preentrenado y de los datasets de ajuste; se recomienda realizar pruebas de seguridad antes de desplegar.
- La cuantizacion introduce perdidas medibles: GSM8K cae un 1,53% relativo y niah_multiquery a 128K un 1,79% relativo; en tareas de razonamiento aritmetico o recuperacion en contexto largo conviene validar con datos propios.
- El numero de descargas (68) y de likes (0) es bajo, lo que limita la evidencia de uso en produccion y la validacion comunitaria.
- La licencia declarada es apache-2.0, pero la model card remite a la licencia de Gemma 4 de Google y advierte de que la licencia no constituye asesoramiento legal; conviene revisar las condiciones de uso comercial del modelo base antes de desplegarlo.
- No hay informacion sobre idiomas soportados, por lo que no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- El despliegue esta documentado unicamente para vLLM 0.29.0 con backend FLASHINFER; otras combinaciones de versiones o backends pueden no soportar el formato compressed-tensors con cache KV FP8.
- El repositorio figura bajo el autor INCModel4, mientras que los comandos de la model card apuntan a intel-ai; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/INCModel4/gemma-4-26B-A4B-MXFP8-FP8KV-CT-RTN-AutoRound
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Repositorio AutoRound: https://github.com/intel/auto-round
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- Paper de AutoRound: https://arxiv.org/abs/2309.05516
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
