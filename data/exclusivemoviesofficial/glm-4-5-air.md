# ExclusiveMoviesOfficial/GLM-4.5-Air

## Resumen

GLM-4.5-Air es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Zhipu AI (zai-org) como parte de la familia GLM-4.5, disenada especificamente para aplicaciones de agentes inteligentes. Cuenta con 106.000 millones de parametros totales y 12.000 millones de parametros activos por token, lo que le permite mantener una calidad competitiva con un coste computacional sensiblemente menor que el modelo hermano GLM-4.5 (355.000 millones totales, 32.000 millones activos).

El modelo es de razonamiento hibrido: ofrece un modo de pensamiento para razonamiento complejo y uso de herramientas, y un modo sin pensamiento para respuestas inmediatas. Unifica capacidades de razonamiento, generacion de codigo y comportamiento de agente en un unico modelo, lo que lo hace relevante para pipelines de agentes que requieren alternar entre razonamiento profundo y respuestas rapidas sin cambiar de modelo.

La ficha corresponde al repositorio `ExclusiveMoviesOfficial/GLM-4.5-Air`, una copia sin modificaciones de los pesos de `zai-org/GLM-4.5-Air` republicada por EXCLUSIVE MOVIES LTD. Los archivos de pesos son byte-identicos al origen. La licencia MIT permite uso comercial y desarrollo derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (glm4_moe) |
| Parametros totales | 106.000 millones (110.468.824.832 segun metadatos del Hub) |
| Parametros activos | 12.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona versiones FP8 del modelo hibrido) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

GLM-4.5-Air emplea una arquitectura Mixture-of-Experts de tipo transformer, implementada en la libreria `transformers` bajo el identificador `glm4_moe`. Con 106.000 millones de parametros totales y solo 12.000 millones activos por token, el modelo reduce el coste de inferencia frente a un modelo denso de tamano equivalente. La implementacion esta disponible en transformers, vLLM y SGLang, e incluye parsers de herramientas y de razonamiento.

El modelo es de razonamiento hibrido, con dos modos: un modo de pensamiento (etiquetas think) para razonamiento complejo y uso de herramientas, y un modo sin pensamiento para respuestas directas. Zhipu AI ha publicado tambien los modelos base, los modelos de razonamiento hibrido y versiones FP8 de estos ultimos. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento complejo en modo de pensamiento (etiquetas think) y respuestas inmediatas en modo sin pensamiento.
- Generacion de codigo.
- Uso de herramientas (tool calling / function calling), con parser de herramientas incluido en las implementaciones de transformers, vLLM y SGLang.
- Comportamiento de agente y razonamiento multi-paso, objetivo principal de diseno de la familia GLM-4.5.
- Parsers de razonamiento para separar el contenido de pensamiento de la respuesta final.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del modelo.

## Casos de uso

- Agentes autonomos multi-paso: el modelo esta disenado para orquestar llamadas a herramientas y encadenar razonamiento intermedio, con un parser de razonamiento que permite separar el modo de pensamiento de la respuesta final en pipelines de agentes.
- Generacion de codigo asistida: puede integrarse en entornos de desarrollo o pipelines de CI/CD mediante tool calling para sugerir parches, generar tests o invocar comandos, alternando modo de pensamiento para tareas complejas y modo directo para autocompletado.
- Atencion al cliente automatizada en ingles y chino: el modo sin pensamiento ofrece respuestas rapidas para consultas frecuentes, mientras que el modo de pensamiento se reserva para casos que requieren diagnostico o consulta a sistemas externos.
- Automatizacion de flujos con function calling: el modelo puede actuar como planificador que decide que funcion invocar y con que argumentos en sistemas de automatizacion empresarial, gracias a los parsers de herramientas incluidos en vLLM y SGLang.
- Razonamiento sobre documentacion tecnica: para tareas de analisis y sintesis de documentacion en ingles o chino, el modo de pensamiento permite descomponer preguntas complejas antes de responder.
- Despliegue en produccion con eficiencia de costes: al activar solo 12.000 millones de parametros por token, el modelo es adecuado para servir cargas concurrentes en infraestructura con GPU de memoria limitada en comparacion con modelos densos de 100.000 millones o mas.
- Evaluacion e investigacion de modelos MoE: al estar disponible bajo MIT y con implementacion en transformers, vLLM y SGLang, sirve como base para experimentos de ajuste fino y estudio de arquitecturas MoE.

## Benchmarks y rendimiento

La model card del autor original indica que, en una evaluacion agregada sobre 12 benchmarks estandar del sector, GLM-4.5 obtiene una puntuacion de 63,2 (tercer puesto entre modelos propietarios y abiertos) y GLM-4.5-Air obtiene 59,8. No se proporcionan en la informacion disponible los resultados desglosados por benchmark (MMLU, HumanEval, GSM8K, etc.) ni la tabla comparativa de la imagen referenciada.

| Modelo | Puntuacion agregada (12 benchmarks) |
|---|---|
| GLM-4.5 | 63,2 |
| GLM-4.5-Air | 59,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 106.000 millones de parametros totales, en precision FP8 los pesos ocupan aproximadamente 106 GB, por lo que se requiere al menos una GPU con 80 GB de VRAM en configuracion multi-GPU o cuantizacion adicional. Los calculos exactos dependen de la cuantizacion y del framework de despliegue.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, se necesitan configuraciones multi-GPU de clase H100/A100 de 80 GB o superiores para precision FP8/BF16.
- GPU de consumo: no disponible; con 106.000 millones de parametros totales, no cabe en GPU de consumo sin cuantizacion agresiva y offloading.
- Opciones de despliegue: transformers, vLLM y SGLang, con implementaciones especificas de `glm4_moe` y parsers de herramientas y razonamiento en los tres frameworks.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.5-Air | 106.000 millones | 12.000 millones | no disponible | MIT | Hugging Face (zai-org y copia) |
| GLM-4.5 | 355.000 millones | 32.000 millones | no disponible | MIT | Hugging Face (zai-org) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion disponible es frente a GLM-4.5, el modelo hermano de mayor tamano de la misma familia. No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Idiomas: los metadatos declaran soporte solo para ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto: no disponible en la informacion proporcionada, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Alucinacion: no se han publicado en la informacion disponible datos especificos sobre tasas de alucinacion; como modelo generativo, existe riesgo inherente.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Licencia: MIT, permite uso comercial y desarrollo derivado; el repositorio copiado incluye un archivo LICENSE con el texto MIT de Zhipu AI, aunque el repositorio original `zai-org/GLM-4.5-Air` no incluye archivo LICENSE propio y declara MIT solo en la model card.
- Repositorio copiado: `ExclusiveMoviesOfficial/GLM-4.5-Air` es una copia sin modificaciones de `zai-org/GLM-4.5-Air` en la revision `a24ceef6ce4f3536971efe9b778bdaa1bab18daa`; no ha sido entrenado, ajustado ni evaluado por el publicador de la copia. Para produccion se recomienda referenciar el repositorio original.
- Requisitos de hardware: con 106.000 millones de parametros totales, el despliegue exige infraestructura multi-GPU de gama alta o cuantizacion adicional; no es apto para GPU de consumo sin tecnicas de compresion.
- Modo de pensamiento: el uso del modo de pensamiento incrementa la latencia y el consumo de tokens; en produccion conviene seleccionar el modo segun la tarea.

## Enlaces

- Repositorio de la copia: https://huggingface.co/ExclusiveMoviesOfficial/GLM-4.5-Air
- Repositorio original: https://huggingface.co/zai-org/GLM-4.5-Air
- Blog tecnico: https://z.ai/blog/glm-4.5
- Informe tecnico (arXiv): https://arxiv.org/abs/2508.06471
- Documentacion tecnica de Zhipu AI: https://zhipu-ai.feishu.cn/wiki/Gv3swM0Yci7w7Zke9E0crhU7n7D
- Repositorio GitHub: https://github.com/zai-org/GLM-4.5
- Implementacion en transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/glm4_moe
- Implementacion en vLLM: https://github.com/vllm-project/vllm/blob/main/vllm/model_executor/models/glm4_moe_mtp.py
- Implementacion en SGLang: https://github.com/sgl-project/sglang/blob/main/python/sglang/srt/models/glm4_moe.py
- API global (Z.ai): https://docs.z.ai/guides/llm/glm-4.5
- API China (Zhipu AI): https://docs.bigmodel.cn/cn/guide/models/text/glm-4.5
- Demo: https://chat.z.ai
- Comunidad Discord: https://discord.gg/QR7SARHRxK
