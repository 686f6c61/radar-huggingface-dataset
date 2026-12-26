# inclusionAI/Agent-Venus-35BA3B

## Resumen

Agent-Venus-35BA3B es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por el Venus Team de Ant Group y publicado bajo el identificador `inclusionAI/Agent-Venus-35BA3B`. Se trata de un ajuste fino (finetune) del modelo base Qwen4-35B-A3B, orientado especificamente a tareas de agente: uso de herramientas, manejo de ficheros, navegacion web y control de aplicaciones de escritorio. El modelo forma parte de la familia Agent-Venus, que incluye tambien una variante mayor de 125B de parametros totales con 6B activos.

El modelo combina entrada de imagen y texto (`image-text-to-text`) con razonamiento, function calling y computer use, lo que lo posiciona como un agente generalista capaz de operar tanto en entornos de linea de comandos como en interfaces graficas. Con 35B de parametros totales y 3B activos por token, el modelo busca un equilibrio entre capacidad agentica y eficiencia computacional, permitiendo despliegues en hardware mas modesto que las alternativas densas de tamano equivalente.

Su relevancia actual radica en la combinacion de licencia Apache 2.0, soporte explicito de seguridad agentica (el trabajo se enmarca en la "Capability-Safety Frontier") y resultados competitivos frente a modelos como DeepSeek-V4.1-Flash, GLM-5.3-Flash y Qwen3.8-Flash-Next en benchmarks de uso de herramientas, terminal y computer use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) multimodal, tipo `qwen4_moe`, basada en transformer |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 113.7 GB) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

Agent-Venus-35BA3B es un finetune del modelo base Qwen4-35B-A3B, un MoE multimodal de 35B de parametros totales con 3B activos por token. La arquitectura `qwen4_moe` combina un backbone transformer con mezcla de expertos y capacidad de procesamiento de imagen y texto, lo que permite alimentar capturas de pantalla, documentos y texto en la misma ventana de contexto. El modelo esta disenado para razonamiento multi-paso y para emitir llamadas a herramientas en formato estructurado.

La model card indica que el entrenamiento se orienta a la "Capability-Safety Frontier" en inteligencia agentica eficiente, con enfasis en completar tareas respetando el alcance de la peticion del usuario. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas concretas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas como decodificacion especulativa o atencion lineal. El modelo se distribuye con un informe tecnico asociado (arXiv:2612.39625) y un "codebook" en el repositorio de GitHub del proyecto.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Uso de herramientas y function calling, con soporte para MCP (Model Context Protocol).
- Ejecucion de tareas de agente multi-paso: planificacion, uso de herramientas y verificacion.
- Computer use: control de aplicaciones de escritorio e interfaces graficas (GUI).
- Navegacion web y busqueda web integrada (browser use).
- Operaciones de terminal y manejo de ficheros.
- Capacidades multilingues limitadas a ingles y chino.
- Enfoque explicito en seguridad agentica: el modelo se evalua en benchmarks de seguridad para agentes.
- Soporte de "thinking mode" y razonamiento extendido (etiquetas think segun la model card).

## Casos de uso

- Automatizacion de escritorio y computer use: el modelo puede operar interfaces graficas para completar tareas repetitivas (rellenar formularios, gestionar correo, manipular hojas de calculo), gracias a su entrenamiento especifico en OSWorld y WeaveBench.
- Agentes de navegacion web: integrado en pipelines de busqueda y extraccion de informacion, el modelo puede navegar sitios, hacer clics y extraer datos, apoyandose en sus resultados en WebArena-Verified y VisBrowse.
- Asistentes de terminal y DevOps: puede ejecutar comandos, interpretar salidas y corregir errores en entornos CLI, adecuado para tareas de automatizacion de infraestructura y depuracion.
- Atencion al cliente con uso de herramientas: soporta function calling y MCP, lo que permite conectarlo a APIs internas (consultas de pedidos, gestion de tickets) en conversaciones multi-turno.
- Generacion y edicion de hojas de calculo: su rendimiento en SpreadsheetBench 2 lo hace util para tareas de analisis y manipulacion de datos tabulares.
- Agentes de investigacion y busqueda: combinando busqueda web y razonamiento multi-paso, puede sintetizar informacion de multiples fuentes para informes tecnicos.
- Automatizacion de flujos de trabajo con ficheros: manejo de documentos, renombrado, organizacion y procesamiento por lotes en entornos de escritorio.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan Agent-Venus-35BA3B con DeepSeek-V4.1-Flash-1017, GLM-5.3-Flash, Hy4-Flash, Qwen3.8-Flash-Next, Qwen4-35B-A3B y Agent-Venus-125BA6B. Todas las puntuaciones son porcentajes (mayor es mejor):

| Benchmark | DeepSeek-V4.1-Flash-1017 | GLM-5.3-Flash | Hy4-Flash | Qwen3.8-Flash-Next | Qwen4-35B-A3B | Agent-Venus-35BA3B | Agent-Venus-125BA6B |
|---|---:|---:|---:|---:|---:|---:|---:|
| MCP-Atlas | 83.9 | 81.0 | 78.0 | 78.5 | 83.0 | 85.7 | 89.8 |
| Toolathlon-Verified | 75.3 | 75.3 | 73.5 | 73.5 | 73.1 | 75.3 | 77.5 |
| AutomationBench | 55.7 | 46.5 | 52.5 | 48.3 | 53.0 | 59.8 | 63.7 |
| GAIA2 | 58.5 | 61.0 | 60.9 | 61.0 | 60.3 | 62.1 | 64.1 |
| SkillsBench | 64.9 | 54.0 | 66.9 | 63.4 | 58.9 | 69.9 | 73.2 |
| Skill-Use | 75.7 | 72.9 | 75.1 | 70.1 | 67.8 | 76.3 | 76.3 |
| Terminal-Bench 2.1 | 87.6 | 84.3 | 83.1 | 86.5 | 85.4 | 86.7 | 88.8 |
| Terminal-Bench 4.1 | 39.4 | 25.3 | 11.6 | 24.2 | 5.6 | 12.1 | 34.3 |
| TUA-Bench | 67.8 | 61.4 | 67.2 | 57.2 | 64.0 | 67.8 | 69.5 |
| ALE-CLI | 36.0 | 29.1 | 31.4 | 26.7 | 27.9 | 33.7 | 34.9 |
| SpreadsheetBench 2 | 27.4 | 30.8 | 29.9 | 27.4 | 24.9 | 26.8 | 31.2 |
| Workspace-Bench-Lite | 63.8 | 68.3 | 66.3 | 68.7 | 65.8 | 69.2 | 71.7 |
| SaaS-Bench | 78.3 | 71.6 | 62.3 | 75.8 | 61.6 | 76.9 | 81.5 |
| WebArena-Verified | 67.1 | 62.1 | 66.1 | 64.9 | 65.5 | 65.5 | 67.2 |
| VisBrowse | 70.4 | 68.1 | 71.0 | 69.2 | 64.5 | 72.8 | 74.6 |
| BrowseComp-V3 | 56.0 | 55.7 | 58.7 | 58.3 | 52.3 | 57.0 | 60.0 |
| MMSearch-Plus | 61.9 | 59.0 | 62.9 | 63.9 | 55.8 | 58.1 | 65.2 |
| OSWorld-Verified | 75.2 | 78.6 | 72.2 | 74.2 | 61.2 | 83.1 | 85.9 |
| OSWorld 2.1 | 69.6 | 64.0 | 68.1 | 58.8 | 60.1 | 68.5 | 70.4 |
| WeaveBench | 80.4 | 77.9 | 57.4 | 68.4 | 55.7 | 79.0 | 83.6 |
| **Media** | 64.7 | 61.3 | 60.8 | 61.0 | 57.3 | 64.3 | 68.2 |

Segun la model card, Agent-Venus-35BA3B supera a su modelo base Qwen4-35B-A3B en 19 de los 20 benchmarks y empata con el en WebArena-Verified. El modelo de 125B lidera en 17 de 20 benchmarks y comparte el primer puesto con el 35B en Skill-Use (76.3%). DeepSeek-V4.1-Flash-1017 lidera en Terminal-Bench 4.1 y ALE-CLI.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 35B de parametros totales y 3B activos, la huella en memoria depende de la cuantizacion; en BF16 los pesos rondarian los 70 GB, mientras que en cuantizaciones de 4 bits podria reducirse a unos 18-20 GB (estimacion orientativa, no confirmada por la model card).
- GPU recomendadas: no especificadas. Por tamano, un despliegue en BF16 requeriria GPUs de 80 GB (A100, H100) o multi-GPU; con cuantizacion agresiva podria caber en GPUs consumer de gama alta (RTX 4090 de 24 GB), aunque no hay confirmacion oficial.
- Cabe en GPU consumer: no confirmado; depende de la cuantizacion disponible.
- Opciones de despliegue: la model card indica compatibilidad con `transformers` y `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Agent-Venus-35BA3B | 35B / 3B | no disponible | Apache 2.0 | Hugging Face (`inclusionAI/Agent-Venus-35BA3B`) |
| Qwen4-35B-A3B (modelo base) | 35B / 3B | no disponible | no disponible | Hugging Face (`Qwen/Qwen4-35B-A3B`) |
| Agent-Venus-125BA6B | 125B / 6B | no disponible | Apache 2.0 | Hugging Face (`inclusionAI/Agent-Venus-125BA6B`) |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | no disponible |
| GLM-5.3-Flash | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

En la comparativa de benchmarks, Agent-Venus-35BA3B obtiene una media de 64.3 frente a 57.3 del modelo base Qwen4-35B-A3B, 61.3 de GLM-5.3-Flash, 60.8 de Hy4-Flash, 61.0 de Qwen3.8-Flash-Next y 64.7 de DeepSeek-V4.1-Flash-1017. El modelo de 125B alcanza 68.2. La principal ventaja del 35BA3B frente al 125BA6B es el menor coste computacional (3B activos frente a 6B) con una diferencia de 3.9 puntos en la media.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la model card; como modelo generativo y agentico, existe riesgo en tareas de uso de herramientas y navegacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE del repositorio y las condiciones del modelo base Qwen4-35B-A3B.
- Caveats para produccion: el modelo esta orientado a agentes que ejecutan acciones (computer use, terminal, ficheros), por lo que requiere sandboxing y supervision en entornos reales. La model card enfatiza la seguridad agentica, pero no detalla mecanismos de mitigacion concretos.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en conversaciones o documentos largos sin datos oficiales.
- Tamano del repo: 113.7 GB, lo que implica requisitos de almacenamiento y descarga considerables.
- El recuento de parametros figura como no verificado en los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 125BA6B: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Pagina del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- Repositorio GitHub: https://github.com/inclusionAI/Agent-Venus/
- Informe tecnico (PDF): https://arxiv.org/pdf/2612.39625
- Resultados completos de benchmarks: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Licencia: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
- Skill CUA: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Demo macOS click: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/references/macos.md#click-demo
- README en chino: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/README_CN.md
