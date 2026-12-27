# bit-limit/Qwen4-35B-A3B-BitLimit-2.9bpw

## Resumen

Qwen4-35B-A3B-BitLimit-2.9bpw es una cuantizacion de segunda generacion del modelo Qwen4-35B-A3B, desarrollado originalmente por Qwen, publicada por el proyecto bit-limit. Se trata de una version comprimida a una precision efectiva de 2,9 bits por peso (bpw) que mantiene el comportamiento multimodal y agentico del modelo original, con una perdida muy contenida respecto a las versiones FP8 y NVFP4 del mismo modelo.

El original es un transformer MoE (mixture of experts) de 35.000 millones de parametros totales y 3.000 millones activos, con 40 capas, 256 expertos por capa y una ventana de contexto de 262.144 tokens. El modelo resuelve el problema del despliegue en GPU de modelos MoE grandes y multimodales: al comprimir el cuerpo del transformer a 11,70 GiB, el modelo completo en VRAM baja a 15,18 GiB, lo que permite ejecutarlo en GPU consumer de gama alta con 24 GB.

Es relevante porque el repositorio separa la tabla de embeddings PLE de n-gramas de 38,15 GiB, que permanece en CPU o NVMe sin consumir VRAM, y porque la inferencia se hace mediante un plugin out-of-tree de vLLM (`bitlimit-inference`) sin fork, con soporte de parsers de razonamiento y tool calling. El modelo conserva vision, reasoning y llamadas a herramientas, orientado a flujos agenticos y de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos por capa) con viT multimodal y tabla PLE de embeddings n-gramas separable |
| Parametros totales | 35B (metadatos del Hub: 5.029.804.755 parametros en pesos completos del repo cuantizado) |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BitLimit a ~2,9 bpw (pesos cuantizados); embeddings, lm_head, norms, gates, HyperConn y ViT en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors, libreria vllm |

## Arquitectura y entrenamiento

La arquitectura base es un transformer MoE con 40 capas y 256 expertos por capa, con 35B de parametros totales y 3B activos. Segun la model card, incorpora una tabla PLE de embeddings n-gramas de 38,15 GiB que el autor del modelo original mantiene como componente de host (CPU RAM o NVMe) y que en este repositorio no se duplica: el plugin `bitlimit-inference` la monta en tiempo de carga desde el repositorio base `Qwen/Qwen4-35B-A3B` o desde una ruta local (`BITLIMIT_PLE_DIR`), con 0 GiB de VRAM.

La cuantizacion se reparte en dos bloques: los expertos enrutados de las 40 capas (256 expertos por capa) ocupan 10,80 GiB a ~2,9 bpw y las proyecciones densas (249 capas) ocupan 0,90 GiB, sumando 11,70 GiB de nucleo transformer cuantizado. El resto en BF16 suma 2,65 GiB (embeddings, lm_head, norms, gates, HyperConn) y 0,83 GiB del encoder de vision, para un total de 15,18 GiB en GPU. La model card no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO ni uso de decodificacion especulativa), por lo que esos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto, razonamiento y modo de razonamiento configurable (`reasoning_effort=high` en los ajustes de evaluacion, con etiquetas think).
- Capacidades multimodales de imagen y texto a texto (pipeline `image-text-to-text`) mediante el encoder de vision.
- Tool calling y function calling con parser `qwen4` y seleccion automatica de herramienta (`--enable-auto-tool-choice`).
- Flujos agenticos y razonamiento multi-paso, evaluados en benchmarks de agentes de escritorio y tareas de desarrollo.
- Generacion de codigo y tareas SWE, segun los benchmarks DeepSWE y WorkBuddy incluidos por el autor.
- Ventana de 262.144 tokens para conversaciones y documentos largos.
- Capacidades multilingues no detalladas en la model card (idiomas no disponibles).

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto el modelo mantiene historiales multi-turno largos y puede invocar funciones de consulta de pedidos mediante el parser de tool calling de Qwen4.
- Generacion de codigo en produccion: soporta tool calling y se integra en pipelines de CI/CD como servidor vLLM, con 15,18 GiB de VRAM, lo que permite desplegarlo en una GPU 24 GB por replica.
- Agentes de escritorio y automatizacion OS: el modelo obtiene 34,89% en OSWorld-V2.1, por encima de la version FP8 (30,28%), lo que justifica su uso en tareas de control de interfaz.
- Asistentes sobre documentos extensos: su ventana de 256K tokens permite pasar contratos, informes o bases de codigo completas sin trocear en RAG.
- Analisis de imagenes con razonamiento: el pipeline image-text-to-text y el ViT en BF16 permiten describir capturas, diagramas o interfaces y razonar sobre ellas.
- Despliegue en hardware limitado: al necesitar 15,18 GiB de VRAM mas la tabla PLE en CPU/NVMe, es viable en una unica RTX 4090 o RTX 5090 con `disk_offload` para equipos con poca RAM.
- Evaluacion offline de agentes en entornos controlados: los parsers `qwen4` y `reasoning_parser` permiten forzar seleccion automatica de herramientas y comparar trazas de razonamiento.

## Benchmarks y rendimiento

Resultados medidos por el autor bajo ajustes unificados (`vllm serve`, KV cache bfloat16, contexto 256K, `reasoning_effort=high`, temperature=1,0, top_p=0,95, top_k=20):

| Modelo | Precision efectiva | MMMU-Pro (1.730) | GDPval-AA (220) | WorkBuddy (260) | DeepSWE v1.1 (113) | OSWorld-V2.1 (78) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B-FP8 | 8,42 bpw | 74,97% | 72,73% | 60,06% | 47,79% | 30,28% |
| nvidia/Qwen4-35B-A3B-NVFP4 | 5,10 bpw | 75,14% | — | 61,97% | 46,90% | — |
| bit-limit/Qwen4-35B-A3B-BitLimit-2.9bpw | 2,9 bpw | 74,22% | 71,82% | 59,51% | 46,90% | 34,89% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks similares fuera de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: 15,18 GiB de pesos en GPU (11,70 GiB del transformer cuantizado + 2,65 GiB de BF16 + 0,83 GiB de ViT); a eso hay que anadir el KV cache a bfloat16, que crece con la longitud de contexto y obliga a reducir `--max-model-len` o usar cuantizacion de KV en GPUs de 24 GB.
- La tabla PLE de n-gramas de 38,15 GiB del modelo base ocupa 0 GiB de VRAM pero necesita 38,15 GiB de RAM del host (`{"cpu_offload": true}`) o almacenamiento NVMe (`{"disk_offload": true}` o `--ple-mode disk_nvme`).
- GPU recomendadas: RTX 4090 o RTX 5090 (24 GB) en el limite, con contexto reducido; A100 40/80 GB, H100 80 GB o L40S para el contexto completo de 262.144 tokens.
- Cabe en GPU consumer de 24 GB (4090, 5090) si se limita la longitud de contexto y se deja la PLE en RAM o NVMe; no cabe en GPUs de 16 GB sin reducir el contexto de forma agresiva.
- Opciones de despliegue: vLLM con el plugin `bitlimit-inference` (lanzador `bitlimit-serve` o `vllm serve` con `--trust-remote-code`), y configuracion explicita de parsers `qwen4` para razonamiento y tool calling.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card no publica cifras de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision efectiva | Rendimiento MMMU-Pro / OSWorld-V2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| bit-limit/Qwen4-35B-A3B-BitLimit-2.9bpw | 35B totales / 3B activos | 262.144 | 2,9 bpw | 74,22% / 34,89% | Apache 2.0 | Hugging Face, requiere plugin externo |
| Qwen/Qwen4-35B-A3B-FP8 | 35B / 3B activos | 262.144 | 8,42 bpw | 74,97% / 30,28% | Apache 2.0 | Hugging Face, vLLM nativo |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B / 3B activos | 262.144 | 5,10 bpw | 75,14% / no disponible | Apache 2.0 | Hugging Face, requiere GPU Blackwell para NVFP4 |

La cuantizacion a 2,9 bpw reduce el peso en GPU a 15,18 GiB frente al FP8 y NVFP4, con una caida inferior a un punto en MMMU-Pro, GDPval-AA y WorkBuddy respecto al FP8, igualdad en DeepSWE y una mejora de 4,61 puntos en OSWorld-V2.1. Modelos comparables fuera del ecosistema Qwen4: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion del modelo base, hereda los sesgos de Qwen4-35B-A3B sin que el autor documente analisis adicional.
- Riesgo de alucinacion: no cuantificado por el autor; el modo de razonamiento y el contexto largo pueden aumentar la verbosidad pero no eliminan alucinaciones.
- Las evaluaciones del autor muestran una caida de 0,75 puntos en MMMU-Pro, 0,91 en GDPval-AA y 0,55 en WorkBuddy frente al FP8; en entornos con requisitos criticos de precision conviene validar la tarea concreta.
- La carga requiere descargar y montar la tabla PLE del repositorio base (38,15 GiB) o disponer de una copia local via `BITLIMIT_PLE_DIR`; sin ella el modelo no arranca.
- Requiere `--trust-remote-code` y un plugin de vLLM fuera del arbol oficial (`bitlimit-inference`), lo que anade una dependencia no auditada por el proyecto vLLM.
- El KV cache en bfloat16 a 262.144 tokens puede superar la VRAM disponible en GPU de 24 GB; hay que reducir el contexto o cuantizar el KV cache.
- No se documentan los idiomas soportados, lo que impide garantizar el rendimiento en castellano u otras lenguas distintas del ingles.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y las obligaciones de atribucion.
- El numero de descargas registrado en el Hub es 0 en el momento de la consulta y el modelo se creo y actualizo el 27 de diciembre de 2026: es un artefacto muy reciente con poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bit-limit/Qwen4-35B-A3B-BitLimit-2.9bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plugin de inferencia (repositorio GitHub): https://github.com/bit-limit/bitlimit-inference
- Version FP8 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8 (referenciada en los benchmarks del autor)
- Version NVFP4 de referencia: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4 (referenciada en los benchmarks del autor)
