# EnlistedGhost/Mistral-Small-4-119B-2603-GGUF

## Resumen

Mistral-Small-4-119B-2603-GGUF es una quantizacion en formato GGUF del modelo multimodal Mistral-Small-4-119B-2603, desarrollado originalmente por Mistral AI y convertido por el usuario EnlistedGhost. Se trata de un modelo MoE (Mixture of Experts) de 119 000 millones de parametros totales con una arquitectura `mistral4` que activa 4 de sus 128 expertos enrutados (mas un experto compartido), disenado para cargas de trabajo agenticas y multimodales (texto y vision) en 23 idiomas.

Lo relevante de esta publicacion es el proceso de conversion: la model card documenta una dequantizacion correcta de los pesos originales en FP8 E4M3 aplicando los factores estaticos `_scale_inv` antes de pasar a F16, evitando la perdida de fidelidad que ocurre cuando se castea FP8 a FP16 sin reescalar. El resultado es un conjunto de quants GGUF en varios niveles (Q2_K_L hasta Q6_K_L, ~48 GiB a ~118 GiB) mas un fichero `mmproj` F16 de 857 MiB para la torre de vision, pensados para su uso con llama.cpp y Ollama.

Con licencia Apache 2.0, 23 idiomas soportados y capacidades de razonamiento configurable via etiquetas think, es una opcion interesante para despliegue local de un modelo MoE de gran formato y capacidades multimodales en entornos con VRAM muy elevada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `mistral4`, transformer MoE con MLA (multi-head latent attention), vision tower multimodal y expertos compartidos (`expert_weights_norm = true`, `yarn_log_multiplier = 0.1`) |
| Parametros totales | 118 972 826 624 (~119B) |
| Parametros activos | 128 expertos enrutados, 4 activos, mas 1 experto compartido (no se indica el numero exacto de parametros activos; segun la model card el modelo se denomina A6B, lo que sugiere ~6B activos, dato no disponible explicitamente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: GH5TS-Q6_K_L (~7.99 BPW), GH5TS-Q5_K_XL (~6.27 BPW), GH4TS-Q4_K_XL (~5.22 BPW), GH3TS-Q3_K_XL (~4.21 BPW), GH2TS-Q2_K_L (~3.40 BPW); mas `mmproj` de vision en F16 |
| Idiomas soportados | 23: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversion desde safetensors mediante `llama.cpp` build b12981) |

## Arquitectura y entrenamiento

El modelo base es `mistralai/Mistral-Small-4-119B-2603`, con arquitectura `mistral4` de tipo MoE: 36 capas (`blk.0` a `blk.35`), 128 expertos enrutados con 4 activos por token, un experto compartido y normalizacion de pesos de expertos (`expert_weights_norm = true`). Cada capa incluye bloques de atencion con cuello de botella MLA de 256 dimensiones (multi-head latent attention), una torre de vision (`model.vision_tower`), proyector multimodal (`model.multi_modal_projector`) y cabezal de salida (`lm_head`). El router MoE usa tensores `ffn_gate_inp` de forma `{4096, 128}` en F32.

Los datos de entrenamiento del modelo original no se detallan en la model card del quant; no hay informacion sobre numero de tokens, composicion del corpus ni si se uso RLHF/DPO. La novedad tecnica relevante de esta publicacion es el pipeline de dequantizacion en dos etapas: primero multiplica cada tensor FP8 E4M3 por su `_scale_inv` estatico en `float32` antes de convertirlo a F16 (dejando intactos los tensores nativos BF16 como la torre de vision, el proyector multimodal y `lm_head`), y despues elimina los metadatos de cuantizacion y las claves `*_scale`/`*_scale_inv` antes de ejecutar `convert_hf_to_gguf.py`. El resultado son 35 shards intermedios (~238 GB) que originan los quants finales. En los quants GH3TS y superiores, los tensores `blk.*.attn_k_b.weight` (64 columnas, no divisibles por `QK_K = 256`) se promueven automaticamente a `q8_0`.

## Capacidades

- Generacion de texto en 23 idiomas (europeos, asiaticos y de Oriente Medio incluidos: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn).
- Capacidades multimodales de vision mediante la torre de vision y el proyector multimodal incluidos en el fichero `mmproj` F16 (857 MiB).
- Modo de razonamiento configurable: la model card indica introducir `"reasoning_effort": "high"` al inicio del prompt de sistema para activar razonamiento; valores de temperatura recomendados son 0.7 con `reasoning_effort = "high"` o entre 0.0 y 0.7 con `reasoning_effort = "none"`.
- Orientado a cargas agenticas segun los tags del repositorio ("Agentic", "conversational").
- Soporte conversacional y de contexto multi-turno via plantilla JINJA embebida (`chat_template.jinja`).
- No se detalla en la informacion disponible si soporta tool calling o function calling explicitamente; el tag "Agentic" sugiere capacidad orientada a agentes, pero no hay confirmacion formal.

## Casos de uso

- Atencion al cliente multilingue: el modelo cubre 23 idiomas, por lo que puede gestionar conversaciones multi-turno de clientes en espanol, frances, aleman, arabe, hindi o bengali sin modelos separados por idioma, siempre que el prompt incluya la plantilla de chat adecuada.
- Analisis de documentos con imagenes: la torre de vision F16 incluida en `mmproj` permite procesar capturas de pantalla, PDFs escaneados o fotografias y combinarlas con texto en el mismo hilo, util para extraccion de informacion estructurada o resumen multimodal.
- Asistentes de razonamiento agentico en local: activando `"reasoning_effort": "high"` al inicio del system prompt se habilita un modo con mas esfuerzo de razonamiento, adecuado para tareas de planificacion en varios pasos con un modelo alojado en hardware propio.
- Generacion de texto a largo plazo con contexto extendido: el uso de `yarn_log_multiplier = 0.1` en la arquitectura sugiere extension de contexto via YaRN; util para resumen de conversaciones largas o analisis de documentos extensos (aunque la longitud exacta de contexto no esta confirmada en la informacion disponible).
- Despliegue en infraestructura con poca memoria mediante quants agresivos: las versiones Q2_K_L (~48 GiB) y Q3_K_XL (~62 GiB) permiten ejecutar un MoE de 119B en estaciones de trabajo con 48-64 GB de VRAM o memoria unificada, con la contrapartida de menor fidelidad.
- Investigacion y evaluacion comparativa de MoE multimodales: el pipeline documentado (`Rescale_Dequantize_MistralAI.py`) y el desglose por capas y tensores permiten reproducir exactamente la conversion y auditar la fidelidad de cada quant, util para trabajos academicos sobre cuantizacion.
- Chat conversacional en Ollama: los tags indican compatibilidad con Ollama y llama.cpp, lo que permite levantar un servidor local expuesto a aplicaciones conversacionales sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, segun quant y tamano de ficheros:
  - Q2_K_L: ~48 GiB (3.40 BPW)
  - Q3_K_XL: ~62 GiB (4.21 BPW)
  - Q4_K_XL: ~77 GiB (5.22 BPW)
  - Q5_K_XL: ~93 GiB (6.27 BPW)
  - Q6_K_L: ~118 GiB (7.99 BPW)
  - Sumar ~857 MiB del `mmproj` F16 si se usa vision, mas KV cache.
- GPU recomendadas: para Q6_K_L, sistemas con al menos 128 GB de VRAM (multiples H100 80GB, A100 80GB en paralelo o Apple Silicon con memoria unificada muy alta); Q4_K_XL alrededor de 80-96 GB (H100 80GB unico o A100 80GB con margen justo, o configuraciones dual-GPU); Q2_K_L y Q3_K_XL para estaciones con 48-64 GB (RTX 6000 Ada, RTX 5090 en escenarios duales, o Mac Studio con 64-128 GB de memoria unificada).
- No cabe en GPU de consumo individual de 24 GB ni en RTX 4090; requeriria descargas parciales con llama.cpp y caida significativa de velocidad.
- Opciones de despliegue: `llama.cpp` (build b12981 usado para la conversion), Ollama (tag explicito), y en general backends compatibles con GGUF. El repositorio indica "endpoints_compatible".
- Recomendaciones de runtime de la model card: mantener KV cache sin cuantizar (`-ctk f16 -ctv f16`) para proteger el cuello de botella MLA de 256 dimensiones; temperatura 0.7 con `reasoning_effort = "high"` o 0.0-0.7 con `reasoning_effort = "none"`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia de contexto: este modelo se situa en la categoria de MoE grandes (~100B+ parametros totales) con multimodalidad, pero no hay datos de parametros activos, contexto ni benchmarks que permitan una comparativa rigurosa con alternativas como DeepSeek, Qwen o Llama dentro de la informacion proporcionada.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Small-4-119B-2603 (GGUF, EnlistedGhost) | 118 972 826 624 | no disponible (4 de 128 enrutados + 1 compartido) | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La dequantizacion es critica: la propia model card advierte de que pipelines anteriores que convierten FP8 E4M3 directamente a FP16 sin aplicar `_scale_inv` degradan la calidad. Si usas otra version GGUF no verificada, los resultados pueden ser malos.
- La cuantizacion agresiva (Q2_K_L) reduce notablemente la fidelidad; la model card la recomienda solo para sistemas con VRAM muy baja.
- Se recomienda mantener KV cache F16 para no degradar el cuello de botella MLA de 256 dimensiones; cuantizar el KV cache puede perjudicar la calidad de forma apreciable.
- Licencia Apache 2.0 en el modelo base y en este quant, pero conviene verificar la licencia y terminos de uso del modelo original `mistralai/Mistral-Small-4-119B-2603` antes de produccion.
- El modelo no tiene datos publicados de benchmarks, parametros activos exactos ni longitud de contexto en la informacion disponible, lo que dificulta evaluar su idoneidad para tareas concretas sin pruebas propias.
- Riesgo de alucinacion no documentado; como cualquier LLM de su tamano, requiere validacion en produccion.
- La activacion de razonamiento se hace mediante una clave literal en el prompt de sistema (`"reasoning_effort": "high"`), no es un parametro estandar del modelo; debe integrarse en la plantilla y en el flujo de inferencia correctamente o el comportamiento sera el de un modelo sin modo razonamiento.
- El repositorio ocupa 283.1 GB; descargar todos los quants implica una cantidad de disco importante.
- No hay informacion sobre sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad en la informacion disponible.
- El modelo se distribuye como GGUF; no se puede ejecutar con frameworks que requieran safetensors o formatos propietarios sin reconversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EnlistedGhost/Mistral-Small-4-119B-2603-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- Script de dequantizacion incluido en el repo: `Rescale_Dequantize_MistralAI.py`
- Plantilla de chat: `chat_template.jinja`
- Herramienta de conversion: `llama.cpp` (build b12981)
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
