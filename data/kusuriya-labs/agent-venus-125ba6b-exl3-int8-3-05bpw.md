# kusuriya-labs/Agent-Venus-125BA6B-EXL3-INT8-3.05bpw

## Resumen

Agent-Venus-125BA6B-EXL3-INT8-3.05bpw es una cuantización EXL3 en INT8 (3,05 bits por peso) del modelo Agent-Venus-125BA6B, desarrollado por Venus Team (Ant Group) y redistribuido por el usuario kusuriya-labs en Hugging Face. Se trata de un modelo multimodal de mezcla de expertos (MoE) orientado a tareas agénticas: uso de herramientas, manejo de ficheros y terminal, navegación web y control de aplicaciones de escritorio, con especial énfasis en el equilibrio entre capacidad y seguridad.

El modelo base, Agent-Venus-125BA6B, parte de Qwen/Qwen3.8-Flash-Next mediante ajuste fino y cuenta con 125 000 millones de parámetros totales y 6 000 millones activos, lo que permite inferencia con coste computacional propio de un modelo de 6B pese a la capacidad de un 125B. La variante aquí descrita reduce el peso del repositorio a 78,7 GB mediante cuantización EXL3 en INT8 a 3,05 bpw, pensada para despliegues con restricciones de memoria.

Su relevancia actual radica en que cubre de forma simultánea tool calling, computer use y razonamiento multimodal con ventanas de contexto amplias, un perfil que hasta hace poco requería combinar varios modelos especializados. La ficha se centra en la variante cuantizada de kusuriya-labs, cuyos datos de especificaciones no están completos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, tipo transformer (familia Qwen) |
| Parametros totales | 125B |
| Parametros activos | 6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 INT8 a 3,05 bits por peso (variante publicada); el modelo base se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (librería transformers) |
| Tamaño del repositorio | 78,7 GB |
| Modelo base | Qwen/Qwen3.8-Flash-Next (finetune) |
| Pipeline | image-text-to-text (multimodal) |

## Arquitectura y entrenamiento

Agent-Venus-125BA6B es un modelo de mezcla de expertos con 125B parámetros totales y 6B activos por token, construido mediante ajuste fino sobre Qwen/Qwen3.8-Flash-Next. La arquitectura multimodal procesa texto e imagen (pipeline image-text-to-text) y está optimizada para flujos agénticos: el modelo alterna razonamiento, llamadas a herramientas y observación de resultados en un bucle de varios pasos.

El entrenamiento se orienta explícitamente a la frontera capacidad-seguridad ("Advancing the Capability–Safety Frontier in Efficient Agentic Intelligence"), con evaluación en 20 benchmarks de capacidad repartidos en cuatro dominios (uso de herramientas, terminal y ficheros, navegación web y computer use) y 11 benchmarks de seguridad agéntica más el AA Safety Index v1. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni de si se aplicaron RLHF o DPO. La variante EXL3-INT8-3.05bpw es una cuantización posterior del modelo base, no un reentrenamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso en inglés y chino.
- Uso de herramientas y function calling (tool use), con soporte explícito de MCP (MCP-Atlas) y seguimiento de habilidades (Skill-Use, SkillsBench).
- Operaciones de terminal y ficheros: ejecución de comandos, edición de ficheros, hojas de cálculo (SpreadsheetBench 2) y tareas de workspace.
- Navegación web y búsqueda: WebArena-Verified, BrowseComp-V³, MMSearch-Plus y VisBrowse.
- Computer use y control de interfaz gráfica: OSWorld-Verified, OSWorld 2.1 y WeaveBench.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Capacidades de seguridad agéntica evaluadas en 11 benchmarks y en el AA Safety Index v1.
- No se menciona modo de razonamiento con etiquetas think, soporte de audio ni decodificación especulativa en la información disponible.

## Casos de uso

- Automatización de atención al cliente con herramientas: el modelo puede encadenar consultas a APIs y bases de conocimiento mediante function calling, con una media de 89,8 en MCP-Atlas, lo que lo hace adecuado para agentes que resuelven incidencias multi-paso.
- Agentes de terminal y DevOps: con 88,8 en Terminal-Bench 2.1 y 34,3 en Terminal-Bench 4.1, puede ejecutar comandos, interpretar salidas y corregir errores en pipelines de CI/CD o tareas de administración de sistemas.
- Automatización de hojas de cálculo y documentos: su puntuación de 31,2 en SpreadsheetBench 2 y 71,7 en Workspace-Bench-Lite permite generar y modificar hojas de cálculo y ficheros de oficina dentro de flujos de back office.
- Navegación web autónoma: con 81,5 en SaaS-Bench y 67,2 en WebArena-Verified, es apto para rellenar formularios, extraer datos de portales y ejecutar tareas repetitivas en navegador.
- Control de escritorio y GUI: 85,9 en OSWorld-Verified y 83,6 en WeaveBench lo habilitan para operar aplicaciones de escritorio en entornos de pruebas o soporte remoto.
- Investigación y búsqueda multimodal: 65,2 en MMSearch-Plus y 60,0 en BrowseComp-V³ permiten construir asistentes que combinan búsqueda web con interpretación de imágenes.
- Despliegue con memoria restringida: la cuantización EXL3 INT8 a 3,05 bpw reduce el peso a 78,7 GB, lo que facilita servir el modelo en nodos con VRAM limitada frente a los pesos completos en safetensors.

## Benchmarks y rendimiento

Resultados del modelo base Agent-Venus-125BA6B (porcentajes, mayor es mejor). La variante cuantizada EXL3-INT8-3.05bpw no publica resultados propios en la información disponible.

| Benchmark | Agent-Venus-125BA6B | Agent-Venus-35BA3B | Qwen3.8-Flash-Next | DeepSeek-V4.1-Flash-1017 |
|---|---:|---:|---:|---:|
| MCP-Atlas | 89,8 | 85,7 | 78,5 | 83,9 |
| Toolathlon-Verified | 77,5 | 75,3 | 73,5 | 75,3 |
| AutomationBench | 63,7 | 59,8 | 48,3 | 55,7 |
| GAIA2 | 64,1 | 62,1 | 61,0 | 58,5 |
| SkillsBench | 73,2 | 69,9 | 63,4 | 64,9 |
| Skill-Use | 76,3 | 76,3 | 70,1 | 75,7 |
| Terminal-Bench 2.1 | 88,8 | 86,7 | 86,5 | 87,6 |
| Terminal-Bench 4.1 | 34,3 | 12,1 | 24,2 | 39,4 |
| TUA-Bench | 69,5 | 67,8 | 57,2 | 67,8 |
| ALE-CLI | 34,9 | 33,7 | 26,7 | 36,0 |
| SpreadsheetBench 2 | 31,2 | 26,8 | 27,4 | 27,4 |
| Workspace-Bench-Lite | 71,7 | 69,2 | 68,7 | 63,8 |
| SaaS-Bench | 81,5 | 76,9 | 75,8 | 78,3 |
| WebArena-Verified | 67,2 | 65,5 | 64,9 | 67,1 |
| VisBrowse | 74,6 | 72,8 | 69,2 | 70,4 |
| BrowseComp-V³ | 60,0 | 57,0 | 58,3 | 56,0 |
| MMSearch-Plus | 65,2 | 58,1 | 63,9 | 61,9 |
| OSWorld-Verified | 85,9 | 83,1 | 74,2 | 75,2 |
| OSWorld 2.1 | 70,4 | 68,5 | 58,8 | 69,6 |
| WeaveBench | 83,6 | 79,0 | 68,4 | 80,4 |
| Media de 20 benchmarks | 68,2 | 64,3 | 61,0 | 64,7 |

En seguridad agéntica, el modelo base obtiene 85,6 en la media de 10 benchmarks de comportamiento seguro, según la model card.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el tamaño del repositorio es de 78,7 GB, dato que no debe usarse para inferir VRAM según la advertencia de Hugging Face.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es transformers; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Media de 20 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B (base de esta variante) | 125B / 6B | no disponible | 68,2 | qwen-community-1.0 | Hugging Face (inclusionAI) |
| Agent-Venus-35BA3B | 35B / 3B | no disponible | 64,3 | qwen-community-1.0 | Hugging Face (inclusionAI) |
| Qwen3.8-Flash-Next | no disponible | no disponible | 61,0 | no disponible | Hugging Face (Qwen) |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | 64,7 | no disponible | no disponible |
| GLM-5.3-Flash | no disponible | no disponible | 61,3 | no disponible | no disponible |

## Limitaciones y advertencias

- La variante EXL3 INT8 a 3,05 bpw introduce pérdida de precisión por cuantización; no hay benchmarks publicados para esta versión, por lo que el rendimiento real puede diferir del modelo base.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado.
- Longitud de contexto no disponible, lo que impide planificar tareas con documentos largos sin pruebas previas.
- Licencia qwen-community-1.0 con restricciones para uso comercial que deben revisarse en el fichero LICENSE antes de producción.
- Riesgo de alucinación en tareas agénticas: aunque la media de seguridad es 85,6, los benchmarks de seguridad no eliminan el riesgo de acciones erróneas en terminal, navegador o escritorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 29 de diciembre de 2026; es una redistribución de terceros, no la publicación oficial de Ant Group.
- No se dispone de información sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Hugging Face (variante cuantizada): https://huggingface.co/kusuriya-labs/Agent-Venus-125BA6B-EXL3-INT8-3.05bpw
- Hugging Face (modelo base 125BA6B): https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Hugging Face (modelo 35BA3B): https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Página del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- Repositorio GitHub: https://github.com/inclusionAI/Agent-Venus/
- Resultados completos de benchmarks: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Licencia: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/main/LICENSE
- README en chino: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/main/README_CN.md
- Metodología AA Safety Index v1: https://artificialanalysis.ai/methodology/safety-index
