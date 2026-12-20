# Dadog697/GLM-5.3

## Resumen

GLM-5.3 es un modelo de lenguaje de gran escala desarrollado por Z.ai (zai-org), publicado en el Hub bajo el identificador `Dadog697/GLM-5.3`. Se trata de un modelo MoE (Mixture of Experts) de aproximadamente 753.300 millones de parámetros totales, con arquitectura `glm_moe_dsa` y pesos en formato safetensors, que reutiliza la misma base de GLM-5.2 y concentra todas sus mejoras en la fase de post-entrenamiento. El foco declarado son las tareas de programación compleja y de horizonte largo (agentes autónomos, terminales, repositorios), además de una capacidad emergente en ciberseguridad ofensiva.

El modelo está orientado a generación de texto conversacional en inglés y chino, con soporte de tool calling, agentes multi-paso y un modo de razonamiento controlable mediante el parámetro `reasoning_effort` (niveles `low`, `high` y `max`). Su relevancia actual radica en que, según los datos publicados por el autor, alcanza estado del arte en pesos abiertos en benchmarks como Terminal Bench 3.0, Agents' Last Exam y CyberGym, compitiendo con modelos propietarios como Opus 4.8, Fable 5 y GPT-5.6 Sol.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card publicada; los datos no presentes en esa información se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `glm_moe_dsa` (Mixture of Experts, según el campo `model_type` de los metadatos) |
| Parametros totales | 753.329.940.480 (~753,3 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explícita; la evaluación de HLE con herramientas se realizó con contexto máximo de 300.000 tokens y NL2Repo bajo contexto de 1M |
| Tipos de cuantizacion | no disponible (los metadatos indican `fp8` entre las etiquetas del repo) |
| Idiomas soportados | en, zh (inglés y chino; la etiqueta `ar` figura en los tags del Hub, pero la model card solo declara en y zh) |
| Licencia | `glm-5.3` (identificador `other`, licencia personalizada del autor) |
| Formato de pesos | safetensors (librería `transformers`) |
| Tamano del repositorio | 755,7 GB |
| Pipeline | text-generation |
| Fecha de creación | 2026-12-20 |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `glm_moe_dsa`, un transformer con mezcla de expertos (MoE). La model card no detalla el número de expertos, la dimensión de la capa oculta ni la ratio de activación, por lo que esos datos se consideran no disponibles. El número total de parámetros (753,3 mil millones) procede de los metadatos de pesos del Hub.

El punto diferencial de GLM-5.3 es que no se entrenó una base nueva: según la model card, "usa el mismo modelo base que GLM-5.2 y todas las ganancias provienen del post-entrenamiento". El autor reporta que, al escalar el post-entrenamiento, la capacidad en ciberseguridad emergió más rápido de lo esperado, con mejoras especialmente grandes en la parte alta de la cadena de explotación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas como RLHF, DPO o RL con verificación. Tampoco se documentan innovaciones de inferencia como decodificación especulativa o atención lineal.

El modelo expone un presupuesto de razonamiento configurable mediante `reasoning_effort` con tres niveles (`low`, `high`, `max`; por defecto `max`), y en su plantilla de chat el parámetro `clear_thinking` vale `false` por defecto, recomendándose pasar `clear_thinking=true` en escenarios conversacionales. La model card menciona etiquetas think en el contexto de la plantilla de chat.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Programación compleja: el autor lo describe como el modelo de pesos abiertos más capaz en código, con una mejora del 50 % sobre GLM-5.2 en su benchmark interno Z.ai Code Bench.
- Tareas de horizonte largo y agentes: Terminal Bench 3.0, Agents' Last Exam (ALE-CLI), DeepSWE, SWE-Marathon y AutomationBench.
- Tool calling y uso de herramientas: evaluado en Toolathlon Verified y HLE w/ Tools.
- Razonamiento con presupuesto controlable mediante `reasoning_effort` (`low`, `high`, `max`).
- Capacidades de ciberseguridad: descubrimiento de vulnerabilidades (CyberGym) y explotación (ExploitGym, ExploitBench).
- Automatización de flujos y tareas de terminal/CLI.
- Capacidades multimodales (visión, audio): no disponible; el pipeline declarado es solo text-generation.
- Capacidades multilingües más allá de inglés y chino: no disponible.

## Casos de uso

- Agentes de programación autónomos sobre repositorios: el modelo está evaluado en DeepSWE, NL2Repo y SWE-Marathon, tareas que consisten en resolver issues reales en bases de código; su rendimiento en Terminal Bench 3.0 (28,3) lo hace adecuado para agentes que operan shells y herramientas de línea de comandos.
- Automatización de terminal y CLI: con 88,2 en Terminal Bench 2.1 y 28,3 en Terminal Bench 3.0, puede integrarse en pipelines que ejecutan comandos, interpretan salidas y corrigen errores de forma iterativa.
- Asistentes de desarrollo integrados en IDE o CI/CD: el soporte de tool calling (73,0 en Toolathlon Verified) permite conectarlo a herramientas de compilación, test runners y gestores de repositorio para tareas de revisión y parcheo.
- Análisis de vulnerabilidades y pentesting autorizado: con 84,5 en CyberGym y 54,4 en ExploitBench, es adecuado para auditorías de seguridad en entornos controlados y programas de bug bounty con autorización explícita.
- Automatización de flujos empresariales multi-paso: 48,2 en AutomationBench v1.0.6 lo sitúa como candidato para orquestar tareas encadenadas con herramientas externas.
- Razonamiento asistido con herramientas sobre contextos muy largos: la evaluación de HLE w/ Tools se realizó con contexto máximo de 300.000 tokens y estrategia de gestión de contexto, lo que lo hace apto para análisis de documentación extensa con recuperación y herramientas.
- Generación y migración de código a gran escala: NL2Repo (58,0) evalúa la generación de repositorios completos a partir de lenguaje natural, caso de uso directo para prototipado y migraciones.

## Benchmarks y rendimiento

Resultados publicados en la model card (los valores en negrita son los mejores de la fila según el autor):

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

Notas metodológicas de la model card: HLE w/ Tools se evaluó con `temperature=1.0`, `top_p=0.95`, longitud máxima de generación de 163.840 tokens, contexto máximo de 300.000 tokens y GPT-5.6-luna (medium) como juez. NL2Repo se evaluó con `temperature=1.0`, `top_p=1.0`, `max_new_tokens=64k` y contexto de 1M. DeepSWE se ejecutó con el agente mini-swe-agent (el texto de la model card está truncado en ese punto).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 753,3 mil millones de parámetros, en precisión fp8 (etiqueta presente en los metadatos) el peso bruto ronda los 750 GB, lo que exige despliegue multi-GPU; en cuantizaciones de menor precisión el requisito se reduce, pero el autor no publica cifras.
- GPU recomendadas: no disponible. Por el tamaño del modelo, el despliegue realista requiere nodos multi-GPU de centro de datos (por ejemplo, H100/A100 en configuración de 8 GPUs o superior); el autor no confirma configuraciones concretas.
- ¿Cabe en GPU de consumo? No disponible; con 753,3 mil millones de parámetros no es viable en una GPU de consumo individual en configuraciones estándar.
- Opciones de despliegue documentadas por el autor: SGLang, vLLM, TokenSpeed, Transformers, KTransformers, Unsloth y, en plataforma Ascend NPU, vLLM-Ascend, xLLM y SGLang.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3 | 753,3 B (MoE) | no disponible (≥300k en evaluación) | CyberGym 84,5; Terminal Bench 3.0 28,3; GDPval-AA v2 1769 | `glm-5.3` (other) | Pesos abiertos en Hugging Face |
| GLM-5.2 | no disponible | no disponible | Misma base; CyberGym 77,2; Terminal Bench 3.0 4,6 | no disponible | Referenciado en la model card |
| Kimi K3 | no disponible | no disponible | Toolathlon Verified 76,5; SWE-Marathon 48,1 | no disponible | Comparado en la model card |
| DeepSeek-V4 Pro-0813 | no disponible | no disponible | NL2Repo 61,1; CyberGym 83,3 | no disponible | Comparado en la model card |
| Qwen3.8-Max | no disponible | no disponible | GDPval-AA v2 1739 | no disponible | Comparado en la model card |

Los modelos propietarios incluidos en la tabla de benchmarks (Opus 4.8, Fable 5, GPT-5.6 Sol) se usan como referencia de rendimiento, pero no son alternativas de pesos abiertos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos ni evaluaciones de seguridad de sesgo.
- Riesgo de alucinación: no disponible; no se publican tasas de alucinación ni evaluaciones de fidelidad.
- Limitaciones de idioma: solo se declaran inglés y chino; el resto de idiomas no está evaluado. La etiqueta `ar` aparece en los tags del Hub pero no en la model card.
- Restricciones de licencia: la licencia es `glm-5.3` con identificador `other`; no se detallan en la información disponible los términos de uso comercial, por lo que debe revisarse el texto completo de la licencia antes de usarlo en producción.
- Capacidad emergente en ciberseguridad: el propio autor advierte de que la capacidad cibernética creció más rápido de lo esperado y que las ganancias son mayores en la parte alta de la cadena de explotación. Esto implica riesgo de uso dual y requiere controles de acceso y políticas de uso aceptable.
- Despliegue: el tamaño del repositorio (755,7 GB) y el número de parámetros hacen inviable el uso en hardware de consumo; requiere infraestructura multi-GPU.
- Reproducción de benchmarks: la model card indica que para reproducir resultados de benchmarks y leaderboards debe mantenerse `reasoning_effort=max` (valor por defecto).
- En chats, `clear_thinking` vale `false` por defecto; si no se pasa `clear_thinking=true`, el comportamiento puede no ser el esperado en conversaciones multi-turno.
- Datos incompletos: no se publican parámetros activos, número de expertos, tokens de entrenamiento ni composición del dataset, lo que limita la evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dadog697/GLM-5.3
- Repositorio GLM-5 de zai-org: https://github.com/zai-org/GLM-5
- SGLang: https://github.com/sgl-project/sglang
- Cookbook de SGLang para GLM-5.3: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.3
- vLLM: https://github.com/vllm-project/vllm
- Recipes de vLLM para GLM-5.3: https://recipes.vllm.ai/zai-org/GLM-5.3
- TokenSpeed: https://github.com/lightseekorg/tokenspeed
- Recipes de TokenSpeed para GLM-5.3: https://lightseek.org/tokenspeed/recipes/models#glm-5-3
- Transformers: https://github.com/huggingface/transformers
- Documentación de `glm_moe_dsa` en Transformers: https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_moe_dsa.md
- KTransformers: https://github.com/kvcache-ai/ktransformers
- Tutorial de KTransformers para GLM-5.2: https://github.com/kvcache-ai/ktransformers/blob/main/doc/en/kt-kernel/GLM-5.2-Tutorial.md
- Unsloth: https://github.com/unslothai/unsloth
- Guía de Unsloth para GLM-5.3: https://unsloth.ai/docs/models/GLM-5.3
- Guía de despliegue en Ascend NPU: https://github.com/zai-org/GLM-5/blob/main/example/ascend.md
- Paper referenciado en los tags: arXiv:2602.15763 (no se dispone de URL directa en la información proporcionada)
