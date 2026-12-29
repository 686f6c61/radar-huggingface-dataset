# inclusionAI/Agent-Venus-35BA3B

## Resumen

Agent-Venus-35BA3B es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por Venus Team (Ant Group) dentro de la familia Agent-Venus, publicada en inclusionAI. Se trata de un fine-tuning de Qwen4-35B-A3B orientado a tareas agenticas: uso de herramientas (tool use), operacion de ficheros y terminal, navegacion web y control de aplicaciones de escritorio mediante interfaz grafica (computer use).

Con 35.000 millones de parametros totales y 3.000 millones activos, el modelo prioriza eficiencia de inferencia, ya que solo recomputa una fraccion pequena de los parametros en cada paso. Es relevante ahora porque la evaluacion publicada reporta mejoras sobre su modelo base en 19 de 20 benchmarks de capacidad y un resultado competitivo frente a alternativas de mayor tamano en tareas de agentes.

La licencia Apache 2.0, la compatibilidad con `transformers` y el pipeline `image-text-to-text` lo hacen directo de integrar en entornos de produccion. El modelo se distribuye tambien en una variante mayor, Agent-Venus-125BA6B, con la misma filosofia de diseno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, tipo `qwen4_moe` |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE multimodal con capacidad de procesar entradas de texto e imagen (`image-text-to-text`). Sobre esa base, inclusionAI aplica un fine-tuning orientado a agentes: la model card indica que el entrenamiento busca que el modelo complete tareas de forma eficiente y respetando el alcance de la peticion del usuario, lo que apunta a senales de entrenamiento de seguridad y restriccion de alcance ademas de capacidad funcional.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO. La documentacion remite al informe tecnico (arXiv 2612.39625) para los detalles de arquitectura y metodo de entrenamiento. La familia incluye ademas una variante de 125B totales y 6B activos, lo que confirma que el diseno MoE es el eje central de la linea.

## Capacidades

- Generacion de texto y razonamiento multimodal, con soporte de entradas de imagen y texto.
- Uso de herramientas y function calling: la model card reporta resultados en MCP-Atlas (85,7), Toolathlon-Verified (75,3) y AutomationBench (59,8).
- Seguimiento de habilidades y skills: SkillsBench (69,9) y Skill-Use (76,3).
- Operacion de terminal y ficheros: Terminal-Bench 2.1 (86,7), Terminal-Bench 4.1 (12,1), TUA-Bench (67,8), ALE-CLI (33,7), SpreadsheetBench 2 (26,8) y Workspace-Bench-Lite (69,2).
- Navegacion web y busqueda: SaaS-Bench (76,9), WebArena-Verified (65,5), VisBrowse (72,8), BrowseComp-V3 (57,0) y MMSearch-Plus (58,1).
- Computer use y control de escritorio: OSWorld-Verified (83,1), OSWorld 2.1 (68,5) y WeaveBench (79,0).
- Capacidades multilingues limitadas a ingles y chino.
- Se publica un componente CUA Skill (Agent-Venus CUA) con verificaciones de herramientas de escritorio y demo de clic en macOS.
- Modo de razonamiento y etiquetas think mencionados en los tags del modelo.

## Casos de uso

- Automatizacion de escritorio y GUI: el modelo puede actuar como controlador de aplicaciones de escritorio, con una puntuacion de 83,1 en OSWorld-Verified y 68,5 en OSWorld 2.1, lo que lo hace adecuado para tareas de clic, navegacion de menus y rellenado de formularios en entornos gestionados.
- Agente de navegador y busqueda web: para automatizar flujos de trabajo sobre SaaS (SaaS-Bench 76,9) y busqueda con evidencia visual (VisBrowse 72,8, MMSearch-Plus 58,1), por ejemplo extraccion de datos de portales publicos o asistencia en tareas administrativas web.
- Operaciones de terminal y gestion de ficheros: con 86,7 en Terminal-Bench 2.1, el modelo es util como agente de shell o para tareas de mantenimiento de repositorios, siempre bajo supervision.
- Orquestacion de herramientas MCP: el score de 85,7 en MCP-Atlas lo situa como candidato para agentes que coordinan multiples servidores de herramientas en pipelines de agente.
- Automatizacion de hojas de calculo y documentos: SpreadsheetBench 2 y Workspace-Bench-Lite lo orientan a tareas de edicion y analisis de hojas de calculo y documentos ofimaticos.
- Asistentes con restricciones de alcance: el entrenamiento explicito en respetar el alcance de la peticion del usuario y el tag de safety lo hacen adecuado para escenarios donde el agente no debe excederse en permisos o acciones.
- Demos interactivos con voz: la model card enlaza una demo de control por voz combinandolo con LLaDA3.0-Live, lo que sugiere aplicaciones de asistente de escritorio multimodal.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes, mayor es mejor). Se incluyen los modelos comparados por el autor.

| Benchmark | DeepSeek-V4.1-Flash-1017 | GLM-5.3-Flash | Hy4-Flash | Qwen3.8-Flash-Next | Qwen4-35B-A3B | Agent-Venus-35BA3B | Agent-Venus-125BA6B |
|---|---:|---:|---:|---:|---:|---:|---:|
| MCP-Atlas | 83,9 | 81,0 | 78,0 | 78,5 | 83,0 | 85,7 | 89,8 |
| Toolathlon-Verified | 75,3 | 75,3 | 73,5 | 73,5 | 73,1 | 75,3 | 77,5 |
| AutomationBench | 55,7 | 46,5 | 52,5 | 48,3 | 53,0 | 59,8 | 63,7 |
| GAIA2 | 58,5 | 61,0 | 60,9 | 61,0 | 60,3 | 62,1 | 64,1 |
| SkillsBench | 64,9 | 54,0 | 66,9 | 63,4 | 58,9 | 69,9 | 73,2 |
| Skill-Use | 75,7 | 72,9 | 75,1 | 70,1 | 67,8 | 76,3 | 76,3 |
| Terminal-Bench 2.1 | 87,6 | 84,3 | 83,1 | 86,5 | 85,4 | 86,7 | 88,8 |
| Terminal-Bench 4.1 | 39,4 | 25,3 | 11,6 | 24,2 | 5,6 | 12,1 | 34,3 |
| TUA-Bench | 67,8 | 61,4 | 67,2 | 57,2 | 64,0 | 67,8 | 69,5 |
| ALE-CLI | 36,0 | 29,1 | 31,4 | 26,7 | 27,9 | 33,7 | 34,9 |
| SpreadsheetBench 2 | 27,4 | 30,8 | 29,9 | 27,4 | 24,9 | 26,8 | 31,2 |
| Workspace-Bench-Lite | 63,8 | 68,3 | 66,3 | 68,7 | 65,8 | 69,2 | 71,7 |
| SaaS-Bench | 78,3 | 71,6 | 62,3 | 75,8 | 61,6 | 76,9 | 81,5 |
| WebArena-Verified | 67,1 | 62,1 | 66,1 | 64,9 | 65,5 | 65,5 | 67,2 |
| VisBrowse | 70,4 | 68,1 | 71,0 | 69,2 | 64,5 | 72,8 | 74,6 |
| BrowseComp-V3 | 56,0 | 55,7 | 58,7 | 58,3 | 52,3 | 57,0 | 60,0 |
| MMSearch-Plus | 61,9 | 59,0 | 62,9 | 63,9 | 55,8 | 58,1 | 65,2 |
| OSWorld-Verified | 75,2 | 78,6 | 72,2 | 74,2 | 61,2 | 83,1 | 85,9 |
| OSWorld 2.1 | 69,6 | 64,0 | 68,1 | 58,8 | 60,1 | 68,5 | 70,4 |
| WeaveBench | 80,4 | 77,9 | 57,4 | 68,4 | 55,7 | 79,0 | 83,6 |
| Media | 64,7 | 61,3 | 60,8 | 61,0 | 57,3 | 64,3 | 68,2 |

Notas: la media de Agent-Venus-125BA6B es la mejor de la tabla (68,2). Agent-Venus-35BA3B supera a su modelo base Qwen4-35B-A3B en 19 de 20 benchmarks y empata en WebArena-Verified. DeepSeek-V4.1-Flash-1017 lidera en Terminal-Bench 4.1 y ALE-CLI. En SpreadsheetBench 2, Hy4-Flash supera a Agent-Venus-35BA3B (29,9 frente a 26,8). No se publican resultados de benchmarks de seguridad en la informacion disponible pese a existir una seccion dedicada en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. La model card no ofrece cifras de VRAM ni tablas de cuantizacion.
- GPU recomendadas: no disponibles. Por el perfil MoE de 35B totales y 3B activos, el despliegue tipico requiere GPU de datacenter o alta gama, pero no se publican recomendaciones concretas.
- Encaje en GPU de consumo: no determinado; la informacion no incluye pesos cuantizados ni tamanos de fichero por cuantizacion. El tamano del repositorio es de 113,7 GB.
- Opciones de despliegue: `transformers` (libreria declarada), pipeline `image-text-to-text`, endpoints compatibles (`endpoints_compatible`). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Media de benchmarks de agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Agent-Venus-35BA3B | 35B | 3B | no disponible | 64,3 | Apache 2.0 | Hugging Face |
| Agent-Venus-125BA6B | 125B | 6B | no disponible | 68,2 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | 57,3 | no disponible en la ficha | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | 64,7 | no disponible en la ficha | no disponible en la ficha |
| GLM-5.3-Flash | no disponible | no disponible | no disponible | 61,3 | no disponible en la ficha | no disponible en la ficha |
| Hy4-Flash | no disponible | no disponible | no disponible | 60,8 | no disponible en la ficha | no disponible en la ficha |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | 61,0 | no disponible en la ficha | no disponible en la ficha |

La comparativa de contexto, licencia y disponibilidad de los modelos rivales no figura en la informacion proporcionada; solo se dispone de sus puntuaciones en la bateria de 20 benchmarks.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos concretos en la informacion disponible. El modelo solo esta declarado en ingles y chino, lo que limita su uso en otros idiomas.
- Riesgo de alucinacion: no se cuantifica. En contextos de agentes con acceso a herramientas y escritorio, un error puede traducirse en acciones reales sobre sistemas, por lo que se requiere supervision y permisos acotados.
- Contexto: la longitud de contexto no se indica, lo que impide garantizar conversaciones multi-turno largas o tareas con ficheros extensos.
- Benchmark de seguridad: la model card anuncia una seccion de resultados de seguridad, pero los datos no estan disponibles en la informacion extraida; no se pueden validar afirmaciones de seguridad.
- Licencia: Apache 2.0 permite uso comercial y modificaciones; conviene revisar los terminos del modelo base Qwen4-35B-A3B por si impusieran condiciones adicionales.
- Produccion: los resultados en Terminal-Bench 4.1 (12,1) y ALE-CLI (33,7) son notablemente inferiores a los de DeepSeek-V4.1-Flash-1017 (39,4 y 36,0), por lo que el modelo no es la mejor opcion para tareas de terminal complejo o de linea de comandos avanzada.
- Cuantizacion: al no haber variantes GGUF o cuantizaciones publicadas, la integracion en GPU de consumo no esta garantizada.
- Repositorio de 113,7 GB: el despliegue exige infraestructura de almacenamiento y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Variante 125BA6B: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Pagina del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- Repositorio GitHub: https://github.com/inclusionAI/Agent-Venus/
- Informe tecnico: https://arxiv.org/pdf/2612.39625
- Resultados completos: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- CUA Skill: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Demo de clic en macOS: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/references/macos.md#click-demo
- Demo de control por voz: https://github.com/inclusionAI/Agent-Venus/blob/main/assets/llada-live-cua.mp4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en chino: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/README_CN.md
- Licencia: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
