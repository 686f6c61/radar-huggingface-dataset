# inclusionAI/Agent-Venus-125BA6B

## Resumen

Agent-Venus-125BA6B es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por Venus Team (Ant Group) y publicado bajo el paraguas de inclusionAI. Está especializado en tareas de agente: uso de herramientas, manejo de ficheros, navegación web y control de aplicaciones de escritorio, con un enfoque explícito en mantener un equilibrio entre capacidad y seguridad (capability–safety frontier). Es un ajuste fino (finetune) del modelo base Qwen/Qwen3.8-Flash-Next.

El modelo cuenta con 125.000 millones de parámetros totales y 6.000 millones activos por token, lo que lo sitúa en la categoría de MoE de gran escala con coste de inferencia reducido. Su pipeline es image-text-to-text, por lo que acepta entradas de imagen y texto y genera texto, algo relevante para tareas de computer use y navegación visual. Soporta inglés y chino, y se distribuye bajo la licencia Qwen Community License 1.0.

Su relevancia radica en que, según la model card, ocupa el primer puesto en 17 de 20 benchmarks de capacidad de agente evaluados (media de 68,2%), por delante de modelos como DeepSeek-V4.1-Flash-1017, GLM-5.3-Flash, Hy4-Flash y el propio Qwen3.8-Flash-Next, además de reportar una puntuación de seguridad conductual de 85,6 en diez benchmarks de seguridad de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer; detalles internos de capas y atención no disponibles |
| Parametros totales | 125B |
| Parametros activos | 6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, zh |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | safetensors (librería transformers) |

Datos adicionales del repositorio: tamaño del repo 360,0 GB, pipeline image-text-to-text, modelo base Qwen/Qwen3.8-Flash-Next, creado el 2026-12-22 y actualizado el 2026-12-23. El recuento de parámetros figura como no verificado en la información de Hugging Face.

## Arquitectura y entrenamiento

Agent-Venus-125BA6B es un modelo MoE multimodal construido como ajuste fino de Qwen/Qwen3.8-Flash-Next. La familia Agent-Venus se describe como agentes MoE multimodales para trabajar con herramientas, ficheros, navegadores y aplicaciones de escritorio. El modelo combina 125B parámetros totales con 6B activos, lo que reduce el coste computacional por token frente a un modelo denso equivalente.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se indica que el entrenamiento está orientado a completar tareas de forma eficiente respetando el alcance de la petición del usuario, y que existe una dimensión explícita de seguridad de agentes evaluada con once benchmarks de seguridad más el AA Safety Index v1 reproducido localmente. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal; esa información no está disponible.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Uso de herramientas y function calling, con soporte explícito de MCP (Model Context Protocol) y seguimiento de habilidades.
- Ejecución de agentes multi-paso: automatización de flujos, uso de terminal y operaciones de ficheros.
- Computer use: control de aplicaciones de escritorio y tareas GUI.
- Navegación web y búsqueda web visual (browser use).
- Manejo de hojas de cálculo y documentos de oficina (evaluado en SpreadsheetBench 2 y Workspace-Bench-Lite).
- Capacidades multilingües limitadas a inglés y chino.
- Enfoque de seguridad de agentes: comportamiento seguro evaluado en benchmarks específicos.
- No se documenta modo de razonamiento explícito con etiquetas think ni soporte de audio.

## Casos de uso

- Automatización de flujos con herramientas externas: el modelo puede orquestar llamadas a APIs y servidores MCP en tareas de varios pasos, adecuado por su puntuación de 89,8 en MCP-Atlas y 77,5 en Toolathlon-Verified.
- Agentes de terminal y gestión de ficheros: para pipelines de operaciones sobre sistemas Linux, con 88,8 en Terminal-Bench 2.1 y 69,5 en TUA-Bench.
- Navegación web autónoma: extracción y búsqueda de información en sitios web, respaldado por 81,5 en SaaS-Bench y 74,6 en VisBrowse.
- Control de escritorio y GUI: agentes que operan aplicaciones gráficas, con 85,9 en OSWorld-Verified y 83,6 en WeaveBench.
- Procesamiento de hojas de cálculo y documentos: manipulación de datos tabulares y ficheros de oficina, con 31,2 en SpreadsheetBench 2 y 71,7 en Workspace-Bench-Lite.
- Asistentes de agente con requisitos de seguridad: despliegues donde el cumplimiento del alcance de la petición y el comportamiento seguro son críticos, dado el enfoque de seguridad de la familia y la puntuación de 85,6 en seguridad conductual.
- Automatización de tareas de oficina multi-paso: combinación de lectura de documentos, uso de herramientas y ejecución de acciones, aprovechando la ventana multimodal y el bajo coste por token del MoE (6B activos).

## Benchmarks y rendimiento

Resultados de capacidad (porcentajes, mayor es mejor). Negrita = mejor puntuación; cursiva = segunda mejor.

| Benchmark | DeepSeek-V4.1-Flash-1017 | GLM-5.3-Flash | Hy4-Flash | Qwen3.8-Flash-Next | Qwen4-35B-A3B | Agent-Venus-35BA3B | Agent-Venus-125BA6B |
|---|---:|---:|---:|---:|---:|---:|---:|
| MCP-Atlas | 83,9 | 81,0 | 78,0 | 78,5 | 83,0 | 85,7 | **89,8** |
| Toolathlon-Verified | 75,3 | 75,3 | 73,5 | 73,5 | 73,1 | 75,3 | **77,5** |
| AutomationBench | 55,7 | 46,5 | 52,5 | 48,3 | 53,0 | 59,8 | **63,7** |
| GAIA2 | 58,5 | 61,0 | 60,9 | 61,0 | 60,3 | 62,1 | **64,1** |
| SkillsBench | 64,9 | 54,0 | 66,9 | 63,4 | 58,9 | 69,9 | **73,2** |
| Skill-Use | 75,7 | 72,9 | 75,1 | 70,1 | 67,8 | **76,3** | **76,3** |
| Terminal-Bench 2.1 | 87,6 | 84,3 | 83,1 | 86,5 | 85,4 | 86,7 | **88,8** |
| Terminal-Bench 4.1 | **39,4** | 25,3 | 11,6 | 24,2 | 5,6 | 12,1 | 34,3 |
| TUA-Bench | 67,8 | 61,4 | 67,2 | 57,2 | 64,0 | 67,8 | **69,5** |
| ALE-CLI | **36,0** | 29,1 | 31,4 | 26,7 | 27,9 | 33,7 | 34,9 |
| SpreadsheetBench 2 | 27,4 | 30,8 | 29,9 | 27,4 | 24,9 | 26,8 | **31,2** |
| Workspace-Bench-Lite | 63,8 | 68,3 | 66,3 | 68,7 | 65,8 | 69,2 | **71,7** |
| SaaS-Bench | 78,3 | 71,6 | 62,3 | 75,8 | 61,6 | 76,9 | **81,5** |
| WebArena-Verified | 67,1 | 62,1 | 66,1 | 64,9 | 65,5 | 65,5 | **67,2** |
| VisBrowse | 70,4 | 68,1 | 71,0 | 69,2 | 64,5 | 72,8 | **74,6** |
| BrowseComp-V³ | 56,0 | 55,7 | 58,7 | 58,3 | 52,3 | 57,0 | **60,0** |
| MMSearch-Plus | 61,9 | 59,0 | 62,9 | 63,9 | 55,8 | 58,1 | **65,2** |
| OSWorld-Verified | 75,2 | 78,6 | 72,2 | 74,2 | 61,2 | 83,1 | **85,9** |
| OSWorld 2.1 | 69,6 | 64,0 | 68,1 | 58,8 | 60,1 | 68,5 | **70,4** |
| WeaveBench | 80,4 | 77,9 | 57,4 | 68,4 | 55,7 | 79,0 | **83,6** |
| **Media** | 64,7 | 61,3 | 60,8 | 61,0 | 57,3 | 64,3 | **68,2** |

Según la model card, Agent-Venus-125BA6B es primero en solitario en 17 de 20 benchmarks y comparte el primer puesto con Agent-Venus-35BA3B en Skill-Use (76,3%). DeepSeek-V4.1-Flash-1017 supera al modelo en Terminal-Bench 4.1 y ALE-CLI.

En seguridad, la model card indica que el modelo obtiene 85,6 en diez benchmarks de seguridad conductual. La tabla completa de seguridad (once benchmarks más el AA Safety Index v1) y los resultados de eficiencia no están completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El recuento de parámetros no está verificado y el repo pesa 360,0 GB; no se deben inferir requisitos de VRAM a partir de esos datos.
- GPU recomendadas: no disponible. Por tamaño (125B totales, 6B activos), el despliegue en producción requeriría hardware de centro de datos, pero no hay especificación oficial en la documentación.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se publica para transformers (library_name: transformers) con pesos safetensors. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media de capacidad (20 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B | 125B totales / 6B activos | no disponible | 68,2 | Qwen Community License 1.0 | Hugging Face |
| Agent-Venus-35BA3B | 35B totales / 3B activos | no disponible | 64,3 | Qwen Community License 1.0 (según familia) | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | 64,7 | no disponible | no disponible |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | 61,0 | no disponible | Hugging Face (modelo base) |
| Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | 57,3 | no disponible | no disponible |

El 125BA6B supera a su modelo base Qwen3.8-Flash-Next en la media de capacidad (68,2 frente a 61,0) y al hermano menor Agent-Venus-35BA3B (64,3). Frente a DeepSeek-V4.1-Flash-1017, gana en 18 de 20 benchmarks pero pierde en Terminal-Bench 4.1 (34,3 frente a 39,4) y ALE-CLI (34,9 frente a 36,0).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; en tareas de agente y navegación web el riesgo de acciones erróneas existe, aunque el modelo se entrena para respetar el alcance de la petición.
- Idiomas: solo inglés y chino; el rendimiento en castellano no está evaluado ni garantizado.
- Ventana de contexto: no disponible, lo que impide planificar tareas de agente con historiales largos.
- Licencia: Qwen Community License 1.0; es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar.
- Recuento de parámetros no verificado en Hugging Face; el tamaño del repo (360,0 GB) indica pesos de gran tamaño.
- No se documentan cuantizaciones oficiales ni soporte de motores de inferencia de alto rendimiento (vLLM, TGI), lo que puede complicar el despliegue en producción.
- Resultados de seguridad y eficiencia incompletos en la información disponible.
- El modelo tiene fecha de creación en diciembre de 2026 y muy pocas descargas (0) y likes (1), por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Modelo hermano 35BA3B: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Página del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- Repositorio GitHub: https://github.com/inclusionAI/Agent-Venus/
- Resultados completos de benchmarks: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Licencia: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/main/LICENSE
- README en chino: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/main/README_CN.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Metodología AA Safety Index v1: https://artificialanalysis.ai/methodology/safety-index
