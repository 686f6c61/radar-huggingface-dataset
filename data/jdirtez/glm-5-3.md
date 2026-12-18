# JDirtez/GLM-5.3

## Resumen

GLM-5.3 es un modelo de lenguaje de gran escala de tipo MoE (Mixture of Experts) desarrollado por Z.ai (zai-org) y publicado en el Hub bajo el identificador JDirtez/GLM-5.3. Reutiliza la misma arquitectura base que GLM-5.2 (familia GLM-5, implementación `glm_moe_dsa` en Transformers) y todas las mejoras provienen de la fase de post-entrenamiento, orientada a tareas de programación compleja y trabajo de larga duración (long-horizon).

El modelo cuenta con 753.329.940.480 parámetros totales según los metadatos del Hub y un repositorio de 755,7 GB en formato safetensors con pesos en FP8. Está diseñado para cargas de trabajo agénticas: uso intensivo de herramientas, ejecución de comandos en terminal, resolución de repositorios y tareas de ciberseguridad ofensiva/defensiva. Su relevancia actual radica en que declara estado del arte open-weights en benchmarks como Terminal Bench 3.0, Agents' Last Exam y CyberGym, además de soportar control del presupuesto de razonamiento mediante el parámetro `reasoning_effort`.

La licencia es propia (`glm-5.3`, etiquetada como `other` en el Hub), con soporte de idiomas inglés y chino y despliegue en SGLang, vLLM, TokenSpeed, Transformers, KTransformers, Unsloth y plataformas Ascend NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (glm_moe_dsa), transformer con atención dispersa (DSA) |
| Parametros totales | 753.329.940.480 (753,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (se mencionan evaluaciones con 300.000 y 1M tokens de contexto) |
| Tipos de cuantizacion | FP8 (pesos publicados); cuantizaciones adicionales vía Unsloth no detalladas |
| Idiomas soportados | en, zh |
| Licencia | glm-5.3 (etiqueta `other` en el Hub) |
| Formato de pesos | safetensors (repo de 755,7 GB) |

## Arquitectura y entrenamiento

GLM-5.3 es un transformer de tipo Mixture of Experts con atención dispersa (DSA, DeepSeek Sparse Attention según la implementación `glm_moe_dsa` de Transformers). Comparte arquitectura y pesos base con GLM-5.2; la model card indica explícitamente que "every gain comes from post-training", es decir, las mejoras no provienen de cambios arquitectónicos ni de un nuevo preentrenamiento, sino de la fase posterior de ajuste.

El post-entrenamiento se centró en dos ejes: programación compleja y tareas de horizonte largo, con un incremento del 50 % sobre GLM-5.2 en el benchmark interno Z.ai Code Bench. La model card destaca una "capacidad cibernética emergente": al escalar el post-entrenamiento, las capacidades de ciberseguridad crecieron más rápido de lo esperado, con mejoras que más que duplican a GLM-5.2 en benchmarks de explotación. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF, DPO u otras técnicas concretas.

Una innovación operativa destacable es el control del presupuesto de razonamiento mediante el parámetro `reasoning_effort` con tres niveles (`low`, `high`, `max`, por defecto `max`), y el parámetro `clear_thinking` en la plantilla de chat (por defecto `false`, recomendado `true` en escenarios conversacionales).

## Capacidades

- Generación de texto y razonamiento complejo con modo de pensamiento controlable (`reasoning_effort`: low, high, max).
- Programación avanzada: resolución de repositorios, tareas de terminal, generación de código a partir de lenguaje natural (NL2Repo) y depuración en pipelines agénticos.
- Uso de herramientas (tool calling / function calling) verificado en Toolathlon Verified (73,0) y AutomationBench (48,2).
- Razonamiento agéntico multi-paso y de horizonte largo: Agents' Last Exam (ALE-CLI) 28,5; SWE-Marathon 42,5; FrontierSWE 78,1.
- Capacidades de ciberseguridad: descubrimiento de vulnerabilidades (CyberGym 84,5) y explotación (ExploitGym 105/130 en ventanas de 2h/6h; ExploitBench 54,4).
- Razonamiento con herramientas externas: HLE w/ Tools 62,5.
- Multilingüe limitado a inglés y chino.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Agentes de programación autónomos: el modelo puede operar sobre repositorios completos, ejecutar comandos en terminal y cerrar tareas de varios pasos (Terminal Bench 3.0 = 28,3; DeepSWE = 66,9), lo que lo hace adecuado para agentes tipo SWE que resuelven issues reales en CI/CD.
- Automatización de operaciones de terminal y DevOps: con 88,2 en Terminal Bench 2.1 y 48,2 en AutomationBench, puede encadenar comandos, interpretar salidas y corregir errores en scripts de despliegue.
- Auditoría de seguridad y bug bounty: su rendimiento en CyberGym (84,5) y ExploitGym permite usarlo como asistente en análisis de vulnerabilidades y generación de pruebas de concepto en entornos controlados.
- Generación de código a partir de especificaciones (NL2Repo = 58,0): útil para prototipado rápido de proyectos completos desde descripciones en lenguaje natural.
- Asistentes de razonamiento con presupuesto ajustable: el parámetro `reasoning_effort` permite degradar a `low` o `high` en producción para controlar coste y latencia según la tarea.
- Atención al cliente técnica multi-turno en inglés o chino: soporta conversaciones largas con gestión de contexto (evaluado con hasta 300.000 tokens) y uso de herramientas para consultar sistemas internos.
- Investigación en agentes y evaluación de capacidades emergentes: su perfil de rendimiento en ALE-CLI, HLE con herramientas y PostTrainBench lo convierte en una referencia para estudiar el efecto del post-entrenamiento sobre capacidades agénticas.

## Benchmarks y rendimiento

Datos publicados en la model card (valores tal cual se reportan):

| Benchmark | GLM-5.3 | GLM-5.2 | Kimi K3 | DeepSeek-V4 Pro-0813 | Qwen3.8-Max | Opus 4.8 | Fable 5 (w/ fallback) | GPT-5.6 Sol |
|---|---|---|---|---|---|---|---|---|
| Terminal Bench 2.1 | 88,2 | 81,0 | 88,3 | 87,9 | 86,6 | 85,0 | 88,0 | **88,8** |
| Terminal Bench 3.0 | 28,3 | 4,6 | 17,4 | – | – | 21,1 | 33,7 | **34,6** |
| DeepSWE (v1.1) | 66,9 | 46,2 | 67,5 | 62,7 | 56,6 | 58,0 | 69,7 | **72,7** |
| NL2Repo | 58,0 | 48,9 | 58,0 | 61,1 | 55,9 | **69,7** | – | – |
| ProgramBench (Almost Solved) | 19,0 | 9,5 | 17,5 | – | 10,5 | 15,5 | **33,0** | 23,0 |
| FrontierSWE | 78,1 | 67,5 | – | – | – | 66,5 | **88,2** | – |
| SWE-Marathon (v1.1) | 42,5 | 19,4 | 48,1 | – | – | **48,8** | 33,1 | 42,5 |
| PostTrainBench | 39,8 | 31,7 | 32,0 | – | – | 32,9 | **41,8** | 36,2 |
| CyberGym | **84,5** | 77,2 | 80,0 | 83,3 | 78,5 | 78,1 | 83,8 | 83,6 |
| ExploitGym (2h / 6h) | 105 / 130 | 29 / 39 | 36 / 70 | – | 14 / 26 | 80 / 120 | 181 / 247 | **216 / 293** |
| ExploitBench | 54,4 | 24,4 | 32,2 | – | 28,8 | 40,0 | **78,0** | 76,5 |
| Toolathlon Verified | 73,0 | 59,9 | **76,5** | 74,1 | 72,5 | 76,2 | 74,7 | 74,9 |
| AutomationBench (v1.0.6) | **48,2** | 26,2 | 46,7 | 43,2 | 39,8 | 41,0 | 46,2 | 45,8 |
| Agents' Last Exam (ALE-CLI) | 28,5 | 23,8 | 27,6 | 25,7 | 27,0 | 25,7 | 23,8 | **28,6** |
| HLE w/ Tools | 62,5 | 54,7 | 59,8 | 60,0 | 56,2 | 57,9 | 63,9 | **64,5** |
| GDPval-AA v2 | **1769** | 1508 | 1682 | 1590 | 1739 | 1588 | 1743 | 1730 |

Notas de evaluación reportadas: HLE w/ Tools se evaluó con `temperature=1.0`, `top_p=0.95`, longitud máxima de generación de 163.840 tokens y contexto máximo de 300.000 tokens con estrategia de gestión de contexto, usando GPT-5.6-luna (medium) como juez. NL2Repo se evaluó con `temperature=1.0`, `top_p=1.0` y `max_new_tokens=64k` bajo contexto de 1M. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 753,3 B de parámetros en FP8, los pesos ocupan aproximadamente 755 GB, por lo que la inferencia requiere múltiples GPUs de alta capacidad o estrategias de offloading (KTransformers).
- GPU recomendadas: no especificadas en la model card; por tamaño, clústeres de H100/H200 o B200 con decenas de GPUs, y plataformas Ascend NPU (vLLM-Ascend, xLLM, SGLang).
- No cabe en GPU de consumo individual; Unsloth ofrece guías para cuantización y ejecución con requisitos reducidos, aunque no se detallan cifras.
- Opciones de despliegue confirmadas: SGLang, vLLM, TokenSpeed, Transformers, KTransformers, Unsloth y frameworks para Ascend NPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3 | 753,3 B (MoE) | no disponible (evaluado hasta 1M) | CyberGym 84,5; Terminal Bench 3.0 28,3; ALE-CLI 28,5 | glm-5.3 (other) | Hugging Face (JDirtez/GLM-5.3) |
| GLM-5.2 | no disponible (misma base) | no disponible | CyberGym 77,2; Terminal Bench 3.0 4,6; ALE-CLI 23,8 | glm-5.x (other) | Hugging Face (zai-org) |
| Kimi K3 | no disponible | no disponible | Terminal Bench 2.1 88,3; Toolathlon 76,5; CyberGym 80,0 | no disponible | no disponible |
| DeepSeek-V4 Pro-0813 | no disponible | no disponible | CyberGym 83,3; Toolathlon 74,1; NL2Repo 61,1 | no disponible | no disponible |
| Qwen3.8-Max | no disponible | no disponible | GDPval-AA v2 1739; Terminal Bench 2.1 86,6 | no disponible | no disponible |

La comparativa se limita a los valores de la tabla de benchmarks de la model card; no se dispone de datos de parámetros, contexto ni licencia de los modelos alternativos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el modelo solo cubre inglés y chino, lo que limita su uso en otros idiomas.
- Riesgo de alucinación: no se reportan tasas; en tareas agénticas de terminal y ciberseguridad, los errores pueden tener consecuencias operativas graves y requieren supervisión humana.
- Capacidad cibernética emergente: la propia model card advierte de que las capacidades de explotación crecieron más rápido de lo esperado; debe restringirse el acceso a entornos controlados y revisar el uso dual.
- Restricciones de licencia: la licencia `glm-5.3` (etiqueta `other`) no detalla en la información disponible los términos de uso comercial; es necesario consultar el texto completo antes de desplegar en producción.
- Contexto: la longitud máxima de contexto no está declarada en la model card; las evaluaciones usan 300.000 y 1M tokens con gestión de contexto, por lo que el comportamiento fuera de esas configuraciones no está garantizado.
- Configuración de razonamiento: `reasoning_effort` por defecto es `max`, lo que incrementa coste y latencia; para producción conviene ajustarlo explícitamente. `clear_thinking` por defecto es `false` y se recomienda `true` en chat.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: el artefacto procede de un usuario (JDirtez) y no directamente de zai-org, por lo que conviene verificar integridad y procedencia antes de usarlo.
- Requisitos de hardware muy elevados (755,7 GB de pesos): el despliegue en producción exige infraestructura de clúster o cuantización agresiva.

## Enlaces

- Hugging Face: https://huggingface.co/JDirtez/GLM-5.3
- Paper (arXiv): https://arxiv.org/abs/2602.15763
- Repositorio zai-org/GLM-5: https://github.com/zai-org/GLM-5
- Cookbook SGLang: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.3
- Recipes vLLM: https://recipes.vllm.ai/zai-org/GLM-5.3
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#glm-5-3
- Documentación Transformers (glm_moe_dsa): https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_moe_dsa.md
- Tutorial KTransformers: https://github.com/kvcache-ai/ktransformers/blob/main/doc/en/kt-kernel/GLM-5.2-Tutorial.md
- Guía Unsloth: https://unsloth.ai/docs/models/GLM-5.3
- Despliegue en Ascend NPU: https://github.com/zai-org/GLM-5/blob/main/example/ascend.md
