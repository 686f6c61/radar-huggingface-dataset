# ExclusiveMoviesOfficial/GLM-4.5-Air

## Resumen

GLM-4.5-Air es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Zhipu AI (zai-org) como parte de la familia GLM-4.5, disenada especificamente para aplicaciones de agentes inteligentes. Con 106 mil millones de parametros totales y 12 mil millones de parametros activos por token, el modelo unifica capacidades de razonamiento, generacion de codigo y uso de herramientas en un unico checkpoint, ofreciendo dos modos de operacion: un modo de razonamiento (thinking) para tareas complejas y un modo directo (non-thinking) para respuestas inmediatas.

La relevancia de este modelo radica en su eficiencia: al activar solo 12B de parametros por token, ofrece un rendimiento cercano a modelos mucho mas grandes (la evaluacion agregada de 12 benchmarks lo situa en 59,8 puntos frente a los 63,2 de su hermano mayor GLM-4.5 de 355B) con un coste de inferencia significativamente menor. Se publica bajo licencia MIT, lo que permite uso comercial y desarrollo secundario sin restricciones de atribucion mas alla de la propia licencia.

El repositorio analizado es una copia byte a byte de los pesos originales de `zai-org/GLM-4.5-Air` (revision `a24ceef6ce4f3536971efe9b778bdaa1bab18daa`), republicada por un tercero sin modificacion alguna. La model card original se conserva integra para mantener la atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (glm4_moe), hibrido razonamiento/no razonamiento |
| Parametros totales | 110.468.824.832 (~106B, ~110,5B segun safetensors) |
| Parametros activos | 12B por token |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 (version oficial publicada por el autor); otras no disponibles |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); repo de 221,0 GB |

## Arquitectura y entrenamiento

GLM-4.5-Air emplea una arquitectura transformer con mezcla de expertos (MoE), implementada en la libreria `transformers` bajo la clase `glm4_moe`. El modelo activa 12B de sus 106B parametros totales por token, lo que reduce el coste computacional de inferencia manteniendo una alta capacidad representacional. Es un modelo hibrido de razonamiento: puede operar en modo thinking (genera etiquetas think antes de la respuesta final, util para razonamiento complejo y uso de herramientas) o en modo non-thinking (respuesta directa). Los pesos se distribuyen en safetensors y el autor original publica tambien una version FP8 de los pesos hibridos.

No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF/DPO. El informe tecnico (arXiv:2508.06471) y el blog tecnico de Z.ai contienen esos detalles. El modelo incluye soporte nativo para tool calling y parsers de razonamiento y herramientas implementados en transformers, vLLM (con soporte de decodificacion especulativa MTP, `glm4_moe_mtp.py`) y SGLang.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento complejo en modo thinking (etiquetas think) y respuestas rapidas en modo non-thinking.
- Generacion de codigo y tareas de programacion.
- Razonamiento matematico.
- Tool calling / function calling con parser dedicado en transformers, vLLM y SGLang.
- Capacidades de agente: razonamiento multi-paso y uso de herramientas para tareas de agente inteligente.
- Soporte de decodificacion especulativa MTP en vLLM (mejora de throughput).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de vision y audio: no disponibles.

## Casos de uso

- Agentes autonomos de proposito general: el modelo puede planificar y ejecutar tareas multi-paso con tool calling, usando el modo thinking para descomponer problemas y el modo non-thinking para acciones rapidas, lo que encaja en pipelines de agentes donde la latencia importa.
- Asistencia de codigo en produccion: con 12B parametros activos y soporte en vLLM/SGLang, se puede desplegar para autocompletado, revision de PRs y generacion de tests integrado en CI/CD, manteniendo coste de inferencia contenido.
- Atencion al cliente automatizada en ingles y chino: conversaciones multi-turno con capacidad de invocar herramientas (consultas a bases de datos, APIs de pedidos) mediante function calling.
- Razonamiento matematico y analisis de datos: el modo thinking permite resolver problemas de varios pasos, util para asistentes de analisis financiero o cientifico.
- Automatizacion de flujos RPA con LLM: el modelo puede orquestar llamadas a APIs externas y decidir la siguiente accion en funcion de los resultados, reduciendo la necesidad de logica hardcodeada.
- Despliegue on-premise con licencia permisiva: al ser MIT, empresas pueden integrarlo en productos comerciales sin obligaciones de atribucion mas alla de la licencia, en entornos con requisitos de soberania de datos.
- Investigacion en agentes y evaluacion de razonamiento: checkpoint abierto con modos hibridos que permite estudiar el comportamiento thinking vs non-thinking en tareas de agente.

## Benchmarks y rendimiento

La model card original reporta una evaluacion agregada sobre 12 benchmarks estandar de la industria:

| Modelo | Puntuacion agregada (12 benchmarks) |
|---|---|
| GLM-4.5 (355B totales, 32B activos) | 63,2 |
| GLM-4.5-Air (106B totales, 12B activos) | 59,8 |

Segun el autor, GLM-4.5 ocupa la 3.ª posicion entre todos los modelos propietarios y de codigo abierto en esa evaluacion agregada. No se dispone en la informacion proporcionada de resultados desglosados por benchmark (MMLU, HumanEval, GSM8K, etc.); estos estan en la imagen de benchmarks y en el informe tecnico arXiv:2508.06471.

## Requisitos de hardware

- VRAM estimada: los pesos en safetensors suman 221,0 GB en el repositorio; en FP8 la huella ronda los 110 GB, y en cuantizaciones de 4 bits podria situarse en torno a 55-60 GB (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: para FP8, multiples A100 80GB o H100 80GB (2-4 GPUs segun configuracion); para BF16 completo, 4-8 GPUs de 80GB.
- Consumer GPU: no cabe en una unica RTX 4090 (24 GB) en precision completa ni FP8; requeriria cuantizacion agresiva (4 bits o inferior) y aun asi probablemente no cabria en una sola GPU consumer. No confirmado.
- Despliegue: transformers, vLLM (con soporte MTP para decodificacion especulativa), SGLang. Soporte de llama.cpp/Ollama no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles; el uso de 12B parametros activos y decodificacion especulativa MTP en vLLM sugiere buen throughput relativo a modelos densos de tamano comparable, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-4.5-Air | 106B / 12B | no disponible | MIT | HF (zai-org y copias) |
| GLM-4.5 | 355B / 32B | no disponible | MIT | HF (zai-org) |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de contexto ni de benchmarks desglosados de modelos competidores (p. ej. Qwen3-MoE, DeepSeek-V3) para una comparativa cuantitativa fiable. La comparacion mas directa es con GLM-4.5, que supera a Air en puntuacion agregada (63,2 vs 59,8) a costa de triplicar los parametros totales y casi triplicar los activos.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion: como todo LLM, puede generar contenido facticamente incorrecto, especialmente en modo non-thinking donde no hay razonamiento explicito.
- Sesgos: no se documentan en la informacion proporcionada evaluaciones de sesgo o seguridad; se desconoce la composicion del dataset de entrenamiento.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, lo que impide planificar casos de uso con documentos largos.
- Licencia: MIT permite uso comercial, pero el repositorio analizado es una copia de terceros; para produccion conviene referenciar el repositorio oficial `zai-org/GLM-4.5-Air` y verificar la integridad de los pesos.
- Repositorio de terceros: la copia la publica EXCLUSIVE MOVIES LTD., no el autor original; aunque se declara byte a byte identica (53 ficheros verificados por sha256), no hay garantia de mantenimiento ni de actualizaciones.
- Produccion: requiere hardware multi-GPU para precision FP8 o superior; el despliegue en consumer GPU no es viable sin cuantizacion extrema.

## Enlaces

- Repositorio analizado: https://huggingface.co/ExclusiveMoviesOfficial/GLM-4.5-Air
- Repositorio oficial: https://huggingface.co/zai-org/GLM-4.5-Air
- Blog tecnico: https://z.ai/blog/glm-4.5
- Informe tecnico: https://arxiv.org/abs/2508.06471
- Paper en HF: https://huggingface.co/papers/2508.06471
- Documentacion tecnica Zhipu AI: https://zhipu-ai.feishu.cn/wiki/Gv3swM0Yci7w7Zke9E0crhU7n7D
- Repositorio GitHub: https://github.com/zai-org/GLM-4.5
- API Z.ai (global): https://docs.z.ai/guides/llm/glm-4.5
- API Zhipu AI (China): https://docs.bigmodel.cn/cn/guide/models/text/glm-4.5
- Chat demo: https://chat.z.ai
- Implementacion transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/glm4_moe
- Implementacion vLLM (MTP): https://github.com/vllm-project/vllm/blob/main/vllm/model_executor/models/glm4_moe_mtp.py
- Implementacion SGLang: https://github.com/sgl-project/sglang/blob/main/python/sglang/srt/models/glm4_moe.py
- Discord: https://discord.gg/QR7SARHRxK
