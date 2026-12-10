# IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF

## Resumen

Qwen4-35B-A3B VAL-APEX MiniPlus V3 es una cuantizacion GGUF del modelo Qwen4-35B-A3B, publicada por el usuario independiente IsValorum bajo la serie VAL-APEX. No se trata de un modelo entrenado desde cero, sino de una conversion a formatos GGUF optimizados (con tecnicas de imatrix y cuantizacion selectiva por capas) del modelo base multimodal de Qwen, orientada a su ejecucion en llama.cpp y en el agente de escritorio V-Agent del mismo autor.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con atencion estandar, disenado para tareas de imagen-texto-a-texto (image-text-to-text), es decir, con capacidad de vision. El nombre "35B-A3B" sugiere aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, aunque los safetensors del repositorio reportan 55.518.065.792 parametros totales, cifra que incluye la gran tabla de embeddings por capa (`per_layer_token_embd.weight`, de 20.480 millones de parametros) que se distribuye de forma separada.

La relevancia de esta ficha radica en que es una de las pocas distribuciones cuantizadas de Qwen4-35B-A3B que incluye proyector de vision (`mmproj`) y modulo de prediccion multi-token (`mtp`) en formato GGUF, lo que permite ejecutar un modelo multimodal MoE en hardware de consumo. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal (vision + texto) |
| Parametros totales | 55.518.065.792 (safetensors del repo); el nombre comercial indica ~35B totales, con tabla de embeddings por capa separada de 20,48B |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion selectiva por capas (imatrix); incluye proyector de vision en Q8_0/F32/F16 y modulo MTP en Q4_0/Q6_K/BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), distribuido en dos shards; repo de 150 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con capacidad multimodal (image-text-to-text), segun la etiqueta de pipeline del repositorio. La cuantizacion VAL-APEX MiniPlus V3 se ha generado con tecnicas de imatrix (importance matrix) y cuantizacion selectiva por capas, buscando preservar la calidad en las capas mas sensibles mientras se reduce el tamano. El repositorio incluye un proyector de vision (`mmproj-Qwen4-35B-A3B-Q8_0.gguf`, arquitectura `clip`, 334 tensores, 585,74 MiB) y un modulo de prediccion multi-token (`mtp-Qwen4-35B-A3B-Q4_0.gguf`, arquitectura `qwen4exp`, 32 tensores, 1,12 GiB).

Una innovacion destacable de esta distribucion es la separacion de la tabla `per_layer_token_embd.weight` (128 x 160.003.584, 20,48B parametros) en un shard independiente, de modo que puede permanecer en disco o RAM sin consumir VRAM adicional y ser intercambiada de forma independiente (NGRAM swappable). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Capacidad multimodal: procesamiento de imagen y texto (pipeline image-text-to-text), con proyector de vision incluido.
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor velocidad de generacion.
- Compatible con tool calling y function calling a traves de llama.cpp y del agente V-Agent (siete servidores MCP integrados).
- Soporte de agentes y razonamiento multi-paso mediante el ecosistema V-Agent.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio local con herramientas: integrado en V-Agent, el modelo puede ejecutar comandos, buscar en la web (DuckDuckGo), leer paginas, descargar ficheros y gestionar documentos mediante servidores MCP, con aprobaciones por accion y espacios de trabajo aislados.
- Analisis de imagenes y documentos: gracias al proyector de vision incluido, se puede usar para describir imagenes, extraer texto de capturas o interpretar diagramas en un flujo local sin enviar datos a la nube.
- Automatizacion de navegacion web: con el servidor MCP de navegador autonomo, el modelo puede rellenar formularios, extraer informacion de paginas y encadenar acciones multi-paso.
- Generacion de codigo en local: al ejecutarse en llama.cpp con soporte de tool calling, puede integrarse en editores o pipelines de desarrollo para autocompletado y refactorizacion sin depender de APIs externas.
- Procesamiento por lotes de documentos con vision: al poder mantener la tabla de embeddings en disco/RAM (NGRAM swappable), es adecuado para servidores con VRAM limitada que procesan muchas imagenes o PDFs.
- Despliegue en estaciones de trabajo con GPU de consumo: las variantes MiniPlus (14,39 GiB sin NGRAM) permiten ejecutar un MoE multimodal en GPUs de 16-24 GB, habilitando prototipos de agentes locales.
- Investigacion sobre cuantizacion: el repositorio sirve como referencia para estudiar el impacto de imatrix y cuantizacion selectiva en modelos MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante MiniPlus V3 ocupa 14,39 GiB sin NGRAM y 25,12 GiB con el shard de embeddings; el proyector de vision anade 585,74 MiB y el modulo MTP 1,12 GiB.
- GPU recomendadas: RTX 4090 (24 GB) para la variante de 14,39 GiB con margen para contexto; A100 o H100 para la variante completa de 25,12 GiB o para despliegues concurrentes.
- Cabe en GPU de consumo: si, en GPUs de 16 GB o mas para la variante MiniPlus sin NGRAM (con cuantizaciones mas agresivas como NanoPlus o MicroPlus, de 11,58 y 9,94 GiB, cabria en 12-16 GB).
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (con motores Strata/PolyStrata y Strata Rust), y cualquier runtime compatible con GGUF; no se menciona soporte nativo de vLLM o TGI en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B VAL-APEX MiniPlus V3 (este) | ~35B (55,5B en safetensors) | no disponible | Apache 2.0 | GGUF | Cuantizacion comunitaria con vision y MTP |
| Qwen4-35B-A3B VAL-APEX NanoPlus V3 | mismo base | no disponible | Apache 2.0 | GGUF | 11,58 GiB sin NGRAM, menor huella |
| Qwen4-35B-A3B VAL-APEX MicroPlus V3 | mismo base | no disponible | Apache 2.0 | GGUF | 9,94 GiB sin NGRAM, maxima compresion |
| Qwen/Qwen4-35B-A3B (BF16) | ~35B (103,46 GiB) | no disponible | Apache 2.0 | safetensors | Referencia upstream sin cuantizar |

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda los sesgos y limitaciones del modelo base Qwen4-35B-A3B, sobre los que no se aporta informacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion puede amplificar degradaciones en tareas de razonamiento fino.
- La tabla de embeddings por capa (20,48B parametros) debe gestionarse aparte; un mal manejo del shard NGRAM puede provocar errores de carga o consumo excesivo de RAM.
- No se dispone de informacion sobre idiomas soportados ni sobre el contexto maximo, lo que dificulta planificar despliegues multilingues o de contexto largo.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base upstream antes de uso comercial.
- El repositorio depende de herramientas del propio autor (V-Agent, motores Strata); la compatibilidad con otros runtimes GGUF puede variar.
- No hay benchmarks publicados que permitan validar la calidad frente al modelo base sin cuantizar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Abliterated MiniPlus: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante MicroPlus: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Referencia BF16 Abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- Agente V-Agent: https://github.com/IsValorum/V-Agent
- Descarga de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Apoyo al autor: https://ko-fi.com/isvalorum
