# ExclusiveMoviesOfficial/GLM-4.5-Air

## Resumen

GLM-4.5-Air es un modelo de lenguaje de código abierto desarrollado por Zhipu AI (zai-org), diseñado específicamente como modelo fundacional para agentes inteligentes. Se trata de la variante compacta de la familia GLM-4.5: los pesos totales son de 110.468.824.832 parámetros según los metadatos del Hub (106 mil millones declarados por los autores), con unos 12 mil millones activos gracias a una arquitectura de mezcla de expertos (MoE). El contexto de la serie GLM-4.5 se declara como 128K tokens en el informe técnico.

El modelo unifica razonamiento, generación de código y capacidades de agente en una arquitectura híbrida con dos modos: un modo de razonamiento ("thinking mode") para tareas complejas y uso de herramientas, y un modo directo sin razonamiento para respuestas inmediatas. Se publicó bajo licencia MIT, lo que permite uso comercial y desarrollo secundario.

El repositorio analizado, `ExclusiveMoviesOfficial/GLM-4.5-Air`, es una réplica no modificada de `zai-org/GLM-4.5-Air` (revisión `a24ceef6...`) publicada por EXCLUSIVE MOVIES LTD: los ficheros de pesos son idénticos byte a byte al original. La licencia real del modelo es la del autor original (MIT); el campo `license: other` del Hub refleja la etiqueta de metadatos del republicador (`proprietary-exclusive-movies-ltd`), no un cambio efectivo de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (familias `glm4_moe`, transformers) |
| Parametros totales | 106 mil millones (110.468.824.832 segun metadatos Hub) |
| Parametros activos | 12 mil millones |
| Longitud de contexto | 128K (segun la serie GLM-4.5; no detallado en la card) |
| Tipos de cuantizacion | FP8 (version publicada por los autores); no disponible otros formatos |
| Idiomas soportados | Ingles y chino |
| Licencia | MIT del autor original (Zhipu AI); el Hub etiqueta `other` / `proprietary-exclusive-movies-ltd` por el republicador |
| Formato de pesos | safetensors (repo de 221,0 GB) |

## Arquitectura y entrenamiento

GLM-4.5-Air es un transformer de tipo mezcla de expertos (MoE) con 106 mil millones de parámetros totales y 12 mil millones activos por token, ubicado en la implementación `glm4_moe` de transformers. La familia GLM-4.5 completa (355B totales, 32B activos) y Air comparten el diseño híbrido de razonamiento: dos modos operativos (thinking y non-thinking) que el usuario puede alternar, una construcción pensada para orquestar agentes y tool calling en un único modelo en lugar de combinar un modelo razonador y otro de chat.

Los autores publican el informe técnico (arXiv:2508.06471) y un blog técnico donde detallan entrenamiento, composición de datos y evaluaciones. En la información disponible no se especifican el número de tokens de entrenamiento ni si se empleó RLHF o DPO. La implementación incluye parsers de herramientas y razonamiento en transformers, vLLM y SGLang, e integración de decodificación especulativa MTP en vLLM.

## Capacidades

- Generación de texto y razonamiento en modo thinking para tareas complejas.
- Respuestas inmediatas en modo non-thinking para diálogo y consultas directas.
- Generación de código, corrección y asistencia de programación.
- Razonamiento matemático.
- Soporte de tool calling / function calling con parsers propios en transformers, vLLM y SGLang.
- Capacidades de agente y razonamiento multi-paso.
- Multilingüe limitado: inglés y chino.
- Capacidades de "thinking mode" con etiquetas think, gestionables mediante parser.

## Casos de uso

- Orquestación de agentes autónomos: el modelo puede planificar, invocar herramientas y encadenar pasos usando el modo thinking y sus parsers de tool calling integrados en vLLM/SGLang.
- Atención al cliente automatizada: conversaciones multi-turno con contexto de hasta 128K tokens para mantener historial largo.
- Generación y revisión de código en producción: integración en pipelines de CI/CD que aprovechan el soporte de function calling para invocar linters y tests.
- Asistente de programación en IDE: respuesta inmediata en modo non-thinking para autocompletado y explicaciones, y modo thinking para depuración.
- Análisis de documentos extensos en inglés o chino: resúmenes y extracción sobre documentos de gran extensión gracias a la ventana de contexto.
- Automatización de tareas de razonamiento matemático y finanzas: cálculo estructurado combinado con uso de herramientas externas.
- Sistemas antirrage con llamada a funciones: el modelo invoca APIs de recuperación y bases de datos como herramientas.

## Benchmarks y rendimiento

Los autores informan de una evaluación agregada sobre 12 benchmarks: GLM-4.5 obtiene 63,2 y figura en tercera posición entre modelos propietarios y abiertos; GLM-4.5-Air obtiene 59,8. No se desglosan resultados por benchmark (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Modelo | Puntuacion agregada (12 benchmarks) |
|---|---|
| GLM-4.5 (355B) | 63,2 |
| GLM-4.5-Air (106B) | 59,8 |

"No se han publicado resultados de benchmarks detallados en la informacion disponible."

## Requisitos de hardware

- VRAM estimada: con pesos FP8 y 106B totales, por encima de 106 GB solo para pesos, sin contar caché KV; requiere despliegue multi-GPU. El repo ocupa 221,0 GB en pesos safetensors en precisión completa.
- GPU recomendadas: para servir en FP8, configuraciones multi-GPU (H100, A100 80GB, L40S) con tensor parallelism en vLLM o SGLang.
- Consumer GPU: no cabe en ninguna GPU de consumo por peso total; las opciones de cuantización pública están limitadas a FP8 y no se han publicado GGUF en este repo.
- Opciones de despliegue: vLLM (con soporte MTP), SGLang y transformers; llama.cpp/Ollama no están documentados para este artefacto.
- Latencia y throughput estimados: no disponibles; los autores destacan superior eficiencia frente al GLM-4.5 completo por tener 12B activos.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| GLM-4.5-Air | 106B / 12B | 128K (serie) | 59,8 agregado | MIT |
| GLM-4.5 | 355B / 32B | 128K (serie) | 63,2 agregado | MIT |
| Otras alternativas MoE abiertas | no disponible en la informacion | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinación propio de los LLM de razonamiento: no se han publicado tasas de error.
- Sesgos conocidos no documentados en la información disponible.
- Soporte lingüístico limitado a inglés y chino; el castellano no está declarado.
- El repo es un espejo no verificado por el republicador; no consta prueba de descarga y carga que confirme que el artefacto funcione tal cual.
- El Hub etiqueta la licencia como `other` con nombre `proprietary-exclusive-movies-ltd`; la licencia real es MIT de Zhipu AI, según el propio card. Hay que revisar legalmente antes de uso comercial por la discrepancia de metadatos.
- El README original contiene instrucciones internas del autor y un aviso; en producción, tratarlo como referencia no como documentación de garantía.
- No hay formato GGUF ni cuantizaciones ligeras publicadas por los autores, lo que limita el despliegue en hardware modesto.
- Contexto de 128K declarado para la serie, no verificado específicamente para esta revisión.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/ExclusiveMoviesOfficial/GLM-4.5-Air
- Modelo original: https://huggingface.co/zai-org/GLM-4.5-Air
- Informe técnico: https://arxiv.org/abs/2508.06471
- Blog técnico: https://z.ai/blog/glm-4.5
- Repositorio GitHub: https://github.com/zai-org/GLM-4.5
- Implementación transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/glm4_moe
- Implementación vLLM: https://github.com/vllm-project/vllm/blob/main/vllm/model_executor/models/glm4_moe_mtp.py
- Implementación SGLang: https://github.com/sgl-project/sglang/blob/main/python/sglang/srt/models/glm4_moe.py
- Documentación Zhipu AI: https://zhipu-ai.feishu.cn/wiki/Gv3swM0Yci7w7Zke9E0crhU7n7D
- Demo/chat: https://chat.z.ai
- Discord de la comunidad: https://discord.gg/QR7SARHRxK
