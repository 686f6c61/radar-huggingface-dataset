# ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-32B-GGUF es una cuantización en formato GGUF (Q4_K_M, 4 bits por peso) de una copia re-alojada del modelo DeepSeek-R1-Distill-Qwen-32B, publicada por el usuario ExclusiveMoviesOfficial. No se trata de un modelo nuevo: los pesos son los mismos, re-codificados para reducir el espacio en disco de unos 65,5 GB (8 shards safetensors en BF16) a 19,85 GB, de modo que puedan ejecutarse en máquinas con menos memoria mediante llama.cpp.

El modelo subyacente, DeepSeek-R1-Distill-Qwen-32B, es un destilado de razonamiento de DeepSeek sobre la base Qwen2.5-32B, con 32.763.876.352 parámetros y licencia MIT. La ficha resulta relevante por dos motivos: por un lado, ofrece una vía práctica de ejecución local de un modelo de razonamiento de 32B en hardware de consumo; por otro, la propia model card documenta un defecto grave de integridad en el fichero de origen que invalida la cuantización como reproducción fiel del modelo canónico.

La model card advierte explícitamente de que este GGUF no debe usarse como si fuera una cuantización fiel de DeepSeek-R1-Distill-Qwen-32B hasta que se regenere desde una fuente verificada, y de que el fichero nunca ha sido ejecutado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-32B, destilada de DeepSeek-R1); detalles de capas no disponibles en la informacion proporcionada |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (4 bits por peso); el repo contiene un unico fichero GGUF |
| Idiomas soportados | en (segun metadatos del Hub y model card) |
| Licencia | MIT (licencia upstream heredada de deepseek-ai/DeepSeek-R1-Distill-Qwen-32B) |
| Formato de pesos | GGUF (un fichero de 19.851.335.680 B); origen en 8 shards safetensors BF16 de 65.535.737.075 B |
| Tamano del repo | 19,9 GB |
| Fichero GGUF | `deepseek-r1-distill-qwen-32b-q4_k_m.gguf`, sha256 `10cb4a4f91ed7631f248421426e0ec722a28d3b1179095832f0b795950c8db35` |
| Herramienta de conversion | llama.cpp, commit `307ffd87481d64aea413003ac9e798669f06d4ce` |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base; se limita a documentar la procedencia de la cuantización. Por los metadatos del Hub y la nomenclatura, el modelo subyacente es DeepSeek-R1-Distill-Qwen-32B, un destilado de razonamiento de DeepSeek-R1 sobre Qwen2.5-32B con 32.763.876.352 parámetros. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

Lo que sí está documentado es el proceso de conversión y cuantización: conversión a F16 con `convert_hf_to_gguf.py` (con la variable `CHUNK_TENSORS=1` para escribir el tensor de embeddings por bloques de filas, dado que el embedding de 1.557.135.360 B en BF16 no cabía en la máquina de 1.993 MB de RAM) y cuantización con `llama-quantize --max-buffer-size 256` a Q4_K_M, con un tiempo de pared de 1.963 s. El resultado F16 fue de 65.535.969.280 B con sha256 `1cfc07d08e80ebf69cfca35cb974078f360adac5a53d2615f3b02022256d1c23`.

El punto crítico es la integridad de la fuente: siete de los ocho shards de origen coinciden exactamente con su sha256 registrado, pero `model-00008-of-000008.safetensors` (4.073.821.536 B) no. Su hash es `edd785e4da57fb38ce1005f7490b779e665dff01cc3f0f8a46d5b1e5573b6e35`, mientras que el registrado (y el del fichero canónico upstream) es `1a6b6f41ddd7d1c07d4fdb9a626f66cb9a0fb3138c7d1116fc528255c6bb2b2b`. La comparación byte a byte localiza 28.879.938 bytes distintos dentro de un único tensor, `model.layers.61.mlp.up_proj.weight` (BF16, 27648 x 5120); los otros 29 tensores del shard son idénticos al canónico. El primer byte distinto está en el offset 48.000.000, que no está alineado con filas de 10.240 B, lo que apunta a un artefacto de almacenamiento (escritura parcial o empalme de reanudación), sin causa establecida.

## Capacidades

- Generación de texto en inglés y razonamiento multi-paso propio de la familia DeepSeek-R1 (modo de razonamiento con etiquetas think, según la naturaleza del modelo base; no detallado en la model card).
- Conversación multi-turno (tag `conversational` en el Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecución local mediante llama.cpp y herramientas compatibles con GGUF.
- Capacidades de código y matemáticas: no disponibles en la información proporcionada para esta ficha concreta.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Visión y audio: no disponibles (modelo de texto).

## Casos de uso

- Ejecución local de un modelo de razonamiento de 32B en equipos con 16-24 GB de VRAM o RAM: el GGUF Q4_K_M de 19,85 GB permite cargar el modelo con llama.cpp en GPUs de consumo o en servidores con memoria unificada, algo inviable con los 65,5 GB del BF16 original. No obstante, debe verificarse primero la integridad del fichero, dado el defecto documentado.
- Prototipado de asistentes conversacionales en inglés: el modelo base está orientado a razonamiento y conversación; el GGUF sirve para probar flujos de chat multi-turno en local antes de desplegar en infraestructura mayor.
- Evaluación comparativa de cuantizaciones: útil como caso de estudio de cuantización Q4_K_M de un modelo de 32B y de su impacto en calidad frente a F16, especialmente por la documentación detallada de memoria y hashes que incluye la model card.
- Despliegue en entornos sin GPU dedicada: con llama.cpp y CPU, un Q4_K_M de 32B puede ejecutarse en máquinas con 24-32 GB de RAM, aunque la latencia será alta; adecuado para tareas por lotes no interactivas.
- Integración en pipelines de inferencia con endpoints compatibles: el tag `endpoints_compatible` sugiere compatibilidad con servidores de inferencia tipo OpenAI; útil para pruebas internas de APIs.
- Docencia e investigación sobre verificación de artefactos: el repositorio documenta un fallo real de integridad en la cadena de suministro de modelos (hash no verificado en ingesta), lo que lo convierte en material didáctico sobre procedencia y verificación de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica además que el fichero cuantizado nunca ha sido ejecutado (19,85 GB no cabía en los ~1,6 GB disponibles en la máquina que lo produjo), por lo que no existen mediciones de salida ni de calidad para esta cuantización concreta.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero GGUF ocupa 19.851.335.680 B (~18,5 GiB); con overhead de contexto y KV cache, se recomienda al menos 22-24 GB de memoria total (VRAM o RAM) para Q4_K_M.
- GPU recomendadas: no hay datos medidos en la información proporcionada; por tamaño, encaja en RTX 3090/4090 (24 GB) con contexto moderado, o en A100/H100 para contexto largo y mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 3090, RTX 4090) con cuantización Q4_K_M y contexto contenido; en tarjetas de 16 GB no cabe el fichero completo en VRAM y requeriría offload parcial a CPU o cuantizaciones menores no presentes en este repo.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y otros runners compatibles con GGUF; el tag `endpoints_compatible` sugiere servidores de inferencia con API compatible.
- Latencia y throughput estimados: no disponibles; el autor no ejecutó el modelo.
- Nota de proceso: la cuantización se generó en una máquina de 1 vCPU, 1.993 MB de RAM y sin swap, con `--max-buffer-size 256`; en máquinas con 16 GB o más se puede omitir ese flag para acelerar la cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-32B-GGUF (este repo) | 32,76 B | no disponible | GGUF Q4_K_M (19,85 GB) | MIT | Cuantización con defecto documentado en un tensor; nunca ejecutada por el autor |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B | 32,76 B | no disponible | safetensors BF16 (65,5 GB) | MIT | Modelo canónico upstream; integridad verificada (hash `1a6b6f41...`) |
| ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B | 32,76 B | no disponible | safetensors BF16 | MIT | Copia re-alojada con el shard 8 corrupto (hash no coincide) |
| Otras cuantizaciones GGUF de DeepSeek-R1-Distill-Qwen-32B | 32,76 B | no disponible | GGUF (varias) | MIT | No disponibles en la información proporcionada; se recomienda usar cuantizaciones derivadas del repo canónico |

## Limitaciones y advertencias

- Defecto de integridad grave: el shard 8 de la fuente tiene un tensor con valores incorrectos (`model.layers.61.mlp.up_proj.weight`, 28.879.938 bytes distintos del canónico). Esta cuantización hereda ese defecto y no es una reproducción fiel del modelo canónico.
- El fichero nunca ha sido ejecutado por el autor; no hay evidencia empírica de que produzca salidas correctas. Debe probarse antes de confiar en él.
- La ingesta del fichero de origen aceptó un shard cuyo sha256 no coincidía con el registrado, lo que indica un fallo de verificación en el proceso; no hay garantía de que el resto de la cadena esté libre de problemas.
- Riesgo de alucinación: no evaluado para esta cuantización; los modelos de razonamiento de la familia R1 pueden generar cadenas de pensamiento largas con contenido incorrecto.
- Idiomas: los metadatos declaran únicamente inglés; el rendimiento en castellano no está documentado.
- Longitud de contexto: no disponible en la información proporcionada; debe consultarse la ficha del modelo base.
- Licencia MIT: permite uso comercial, pero al tratarse de una cuantización derivada conviene verificar los términos del modelo canónico upstream y no asumir que este mirror añade garantías.
- Recomendación operativa: para producción, usar una cuantización GGUF derivada directamente de `deepseek-ai/DeepSeek-R1-Distill-Qwen-32B` verificada por hash, no este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B-GGUF
- Modelo base re-alojado: https://huggingface.co/ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B
- Modelo canónico upstream: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- llama.cpp (herramienta de conversión y cuantización): https://github.com/ggml-org/llama.cpp
