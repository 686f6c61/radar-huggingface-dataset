# huawei-csl/Qwen4-35B-A3B-MACaQ-R-GGUF

## Resumen

Qwen4-35B-A3B-MACaQ-R-GGUF es una cuantizacion oficial del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el laboratorio Huawei-CSL mediante su tecnica MACaQ-R (Model Agnostic Calibrated Quantization, variante refinada). El modelo base es un transformer de tipo mixture-of-experts (MoE) con arquitectura Qwen4, orientado a generacion de texto conversacional y multilingue. Esta version distribuye los pesos en formato GGUF para su uso directo con llama.cpp estandar, sin necesidad de runtime adicional.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo MoE de gran tamano en hardware de consumo gracias a la cuantizacion agresiva (hasta 2,75 bits de precision media en los pesos del decoder); por otro, documenta una tecnica de cuantizacion calibrada que, segun sus autores, mantiene la calidad del modelo original mejor que los metodos de cuantizacion post-entrenamiento convencionales.

El repositorio ocupa 84,0 GB e incluye tres packs (Q4_K_M, 3 bits y 2,75 bits) que incorporan embeddings n-gram y pesos MTP (multi-token prediction). El modelo base declara 56.376.690.560 parametros totales segun safetensors, aunque la nomenclatura comercial lo etiqueta como "35B-A3B" (35 mil millones en el nombre, con aproximadamente 3 mil millones activos por token, dato no confirmado en la informacion disponible).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), familia Qwen4 |
| Parametros totales | 56.376.690.560 (dato real en safetensors del modelo base) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea -c 8192, no implica limite maximo) |
| Tipos de cuantizacion | Q4_K_M (35,18 GB), 3 bits (24,98 GB), 2,75 bits (23,85 GB) |
| Idiomas soportados | multilingue (sin lista detallada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 84,0 GB |
| Tecnica de cuantizacion | MACaQ-R (calibrada, model-agnostic, pesos y activaciones) |
| Compatibilidad | llama.cpp estandar con soporte Qwen4 |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con capas de mezcla de expertos (MoE), en la linea de las generaciones Qwen2-MoE y Qwen3 de Alibaba. La informacion disponible no detalla el numero de expertos, el mecanismo de routing, la composicion del dataset de entrenamiento ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica el numero de tokens de entrenamiento.

La innovacion tecnica de esta publicacion reside en la cuantizacion MACaQ-R, descrita en el paper arXiv:2611.10649. Se trata de un metodo de cuantizacion calibrada, agnostico al modelo, que cuantiza tanto pesos como activaciones a baja precision. Los packs incluyen embeddings n-gram y pesos MTP (multi-token prediction), lo que sugiere que el modelo base incorpora decodificacion especulativa mediante prediccion de multiples tokens. Las etiquetas "3 bits" y "2,75 bits" describen la precision media de los pesos del decoder, no un esquema uniforme por capa.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones (modelo tipo chat/instruct, segun el tag "conversational").
- Capacidades multilingues declaradas por el autor.
- Soporte de pesos MTP para decodificacion especulativa (aceleracion de inferencia).
- Compatibilidad con llama.cpp estandar, incluido llama-server para exponer una API HTTP.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido.

## Casos de uso

- Despliegue local en estaciones de trabajo: con el pack de 2,75 bits (23,85 GB) el modelo cabe en GPUs de consumo con 24 GB de VRAM, permitiendo inferencia privada sin conexion a servicios en la nube.
- Servicio de chat autohospedado: mediante llama-server se puede exponer una API HTTP compatible con clientes OpenAI-style para prototipos de asistentes conversacionales.
- Procesamiento por lotes de textos multilingues: la naturaleza MoE reduce el coste computacional por token al activar solo una fraccion de los parametros, lo que abarata el throughput en tareas de generacion masiva.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio ofrece tres niveles de precision del mismo modelo, util para medir la degradacion de calidad frente al original en tareas concretas.
- Investigacion en eficiencia de inferencia: los pesos MTP permiten experimentar con decodificacion especulativa dentro de llama.cpp.
- Entornos con restricciones de memoria: el pack de 3 bits (24,98 GB) y el de 2,75 bits permiten ejecutar un modelo de ~56B parametros totales en hardware que no admitiria los pesos en FP16 (mas de 100 GB).
- Integracion en pipelines de generacion aumentada (RAG): la ventana configurable en llama.cpp (-c) permite ajustar el contexto al tamano del corpus recuperado segun la VRAM disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas de perplejidad entre los packs de cuantizacion y el modelo original.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB para el pack de 2,75 bits, 25 GB para el de 3 bits y 35 GB para Q4_K_M, mas overhead de contexto KV cache.
- GPU de consumo: el pack de 2,75 bits encaja en RTX 4090 (24 GB) y RTX 3090 (24 GB) con contexto moderado; el pack Q4_K_M requiere GPU de 48 GB o reparto entre varias GPU.
- GPU profesionales: A100 40/80 GB, H100 80 GB y L40S 48 GB admiten cualquiera de los packs con contexto amplio.
- Despliegue: llama.cpp (llama-cli, llama-server) con soporte Qwen4; no se requiere runtime MACaQ. No se documenta soporte para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. La arquitectura MoE y los pesos MTP deberian mejorar el throughput frente a un modelo denso del mismo tamano total, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MACaQ-R (este) | 56,4B | no disponible | Q4_K_M, 3 bits, 2,75 bits | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (original) | 56,4B | no disponible | BF16/FP16 | Apache 2.0 | safetensors |
| Alternativas MoE de ~50-60B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo original y a esta version cuantizada.

## Limitaciones y advertencias

- No hay datos publicados sobre sesgos del modelo base ni sobre como la cuantizacion a 2,75 bits afecta a la calidad en tareas sensibles.
- Riesgo de alucinacion inherente a los modelos generativos; la cuantizacion agresiva puede incrementarlo en tareas de razonamiento largo.
- La perdida de precision a 3 y 2,75 bits puede degradar el rendimiento en matematicas, codigo y contextos largos; se recomienda validar con evaluaciones propias antes de produccion.
- El limite de contexto real no esta documentado; el valor -c 8192 del ejemplo es una configuracion, no el maximo del modelo.
- La lista de idiomas soportados no se detalla; solo se declara "multilingue".
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y las obligaciones de atribucion.
- El repositorio tiene 0 descargas y fue creado recientemente (2026-12-04), por lo que no hay validacion comunitaria de los pesos.
- Requiere una version de llama.cpp con soporte Qwen4; versiones antiguas no cargaran el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/huawei-csl/Qwen4-35B-A3B-MACaQ-R-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio MACaQ: https://github.com/huawei-csl/MACaQ
- Paper: https://arxiv.org/abs/2611.10649
- Coleccion MACaQ: https://huggingface.co/collections/huawei-csl/macaq
- Web del autor: https://huawei-csl.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
