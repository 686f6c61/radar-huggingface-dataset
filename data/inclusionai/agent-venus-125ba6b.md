# inclusionAI/Agent-Venus-125BA6B

## Resumen

Agent-Venus-125BA6B es un modelo multimodal de tipo mezcla de expertos (MoE) desarrollado por Venus Team de Ant Group y publicado en Hugging Face bajo el perfil `inclusionAI`. Está entrenado como un agente capaz de operar herramientas, ficheros, navegadores y aplicaciones de escritorio, con especial énfasis en completar tareas de forma eficiente respetando el alcance de la petición del usuario. Se construye como un ajuste fino (finetune) sobre el modelo base Qwen/Qwen3.8-Flash-Next y forma parte de la familia Agent-Venus, junto a la variante menor Agent-Venus-35BA3B.

El modelo resuelve el problema de la frontera entre capacidad y seguridad en inteligencia agéntica: no solo ejecuta tareas complejas de uso de herramientas y computer use, sino que se entrena explícitamente para no exceder el ámbito autorizado por el usuario. Su relevancia actual radica en que lidera de forma clara 17 de los 20 benchmarks de capacidad reportados por el autor frente a modelos comparables como DeepSeek-V4.1-Flash-1017, GLM-5.3-Flash, Qwen3.8-Flash-Next y Qwen4-35B-A3B.

Con 125 000 millones de parámetros totales y solo 6 000 millones activos por token, el modelo está diseñado para ofrecer un rendimiento de nivel frontier con un coste de inferencia cercano al de un modelo de 6B activos, lo que lo hace especialmente atractivo para despliegues agénticos en producción. Soporta entradas de imagen y texto (`image-text-to-text`) y está disponible en inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal; detalles internos (número de capas, expertos, atención) no disponibles |
| Parámetros totales | 125B (125 000 millones) |
| Parámetros activos | 6B (6 000 millones) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`, identificada como `other` en Hugging Face) |
| Formato de pesos | safetensors (tamaño del repo: 360,0 GB) |

Datos adicionales de la ficha de Hugging Face: `pipeline_tag: image-text-to-text`, librería `transformers`, modelo base `Qwen/Qwen3.8-Flash-Next` con relación de finetune, y etiquetas que incluyen `agent`, `agent-venus`, `multimodal`, `reasoning`, `tool-use`, `function-calling`, `computer-use`, `gui`, `safety` y `moe`. El modelo fue creado el 22 de diciembre de 2026 y actualizado el 29 de diciembre de 2026; cuenta con 3 975 descargas y 225 likes.

## Arquitectura y entrenamiento

Agent-Venus-125BA6B es un modelo de mezcla de expertos (MoE) multimodal que procesa entradas de texto e imagen y genera texto, orientado a tareas agénticas. La model card confirma la naturaleza MoE (125B totales, 6B activos) y el ajuste fino sobre Qwen/Qwen3.8-Flash-Next, pero no detalla el número de capas, el número de expertos, el mecanismo de enrutamiento ni el tipo exacto de decodificación. Del mismo modo, no se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

El entrenamiento se centra en cuatro dominios operativos: uso de herramientas y seguimiento de habilidades (tool use & skill following), operaciones de terminal y ficheros (terminal & file operations), uso de navegador y búsqueda web (browser use & web search) y uso de ordenador (computer use). El autor destaca un objetivo explícito de "frontera capacidad-seguridad", es decir, entrenar al modelo para completar tareas eficientemente respetando el alcance de la petición del usuario. Como innovaciones destacables se menciona la disponibilidad de una "CUA Skill" con comprobaciones de herramientas de escritorio y una demo de clic en macOS, así como una demo de control por voz con LLaDA3.0-Live y Agent-Venus-35BA3B. No se detallan innovaciones de decodificación especulativa, atención lineal u otras técnicas concretas en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de imagen y texto.
- Uso de herramientas y function calling (etiquetas `tool-use` y `function-calling`).
- Ejecución de agentes multi-paso en cuatro dominios: uso de herramientas y habilidades, terminal y ficheros, navegador y búsqueda web, y computer use.
- Control de ordenador y aplicaciones de escritorio (GUI), con soporte de comprobaciones de herramientas mediante la Agent-Venus CUA Skill.
- Operaciones de terminal y manipulación de ficheros, con benchmarks como Terminal-Bench, TUA-Bench y SpreadsheetBench.
- Navegación web y búsqueda en internet (SaaS-Bench, WebArena-Verified, BrowseComp-V³, MMSearch-Plus, VisBrowse).
- Capacidad de seguridad orientada a respetar el alcance de la petición del usuario (etiqueta `safety`).
- Multilingüe limitado a inglés y chino.

## Casos de uso

- **Automatización de tareas de escritorio y computer use**: el modelo puede interactuar con interfaces gráficas y ejecutar secuencias de clics y entradas de teclado en aplicaciones de escritorio, como demuestra el benchmark OSWorld-Verified (85,9) y la Agent-Venus CUA Skill con demo de clic en macOS. Es adecuado para RPA moderno donde los selectores fijos fallan.
- **Agentes de navegador y extracción web**: puede cumplir tareas de navegación multi-paso, comparación y búsqueda en sitios con autenticación, con resultados de 81,5 en SaaS-Bench y 67,2 en WebArena-Verified, lo que lo hace apto para automatización de flujos SaaS y validación de sitios.
- **Operación de terminal y gestión de ficheros**: con 88,8 en Terminal-Bench 2.1 y 69,5 en TUA-Bench, puede integrarse en pipelines de CI/CD para diagnóstico de builds, edición de ficheros de configuración o resolución de incidencias sobre entornos de línea de comandos.
- **Orquestación de herramientas mediante MCP y function calling**: con 89,8 en MCP-Atlas y 77,5 en Toolathlon-Verified, puede actuar como agente central que invoca APIs y herramientas MCP, encadenando llamadas multi-paso con estado.
- **Automatización de hojas de cálculo y tareas de oficina**: con 31,2 en SpreadsheetBench 2 y 71,7 en Workspace-Bench-Lite, resulta adecuado para tareas de análisis y modificación de hojas de cálculo y ficheros ofimáticos dentro de flujos restringidos.
- **Asistentes de agente con controles de seguridad**: al estar entrenado en la frontera capacidad-seguridad y evaluado en Automatización (AutomationBench 63,7) y SkillsBench (73,2), es adecuado como agente para escenarios donde se debe limitar la acción al ámbito autorizado, como operaciones sobre producción o gestión de permisos.
- **Agentes de búsqueda y síntesis con razonamiento multimodal**: con 60,0 en BrowseComp-V³ y 65,2 en MMSearch-Plus, puede atender consultas que combinan navegación, búsqueda y razonamiento sobre imágenes o capturas.
- **Automatización de tareas sobre entornos interactivos (GUI + terminal)**: gracias a la combinación de uso de ordenador, terminal y navegador, puede desplegarse en tareas end-to-end como instalación de software, reproducción de bugs o ejecución de pruebas guiadas.

## Benchmarks y rendimiento

Todos los resultados proceden de la tabla de la model card del autor (porcentajes, mayor es mejor). La comparativa incluye modelos del mismo segmento. Las negritas marcan la mejor puntuación y las cursivas la segunda mejor, según el autor.

| Benchmark | DeepSeek-V4.1-Flash-1017 | GLM-5.3-Flash | Hy4-Flash | Qwen3.8-Flash-Next | Qwen4-35B-A3B | Agent-Venus-35BA3B | Agent-Venus-125BA6B |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Uso de herramientas y habilidades** | | | | | | | |
| MCP-Atlas | 83,9 | 81,0 | 78,0 | 78,5 | 83,0 | 85,7 | **89,8** |
| Toolathlon-Verified | 75,3 | 75,3 | 73,5 | 73,5 | 73,1 | 75,3 | **77,5** |
| AutomationBench | 55,7 | 46,5 | 52,5 | 48,3 | 53,0 | 59,8 | **63,7** |
| GAIA2 | 58,5 | 61,0 | 60,9 | 61,0 | 60,3 | 62,1 | **64,1** |
| SkillsBench | 64,9 | 54,0 | 66,9 | 63,4 | 58,9 | 69,9 | **73,2** |
| Skill-Use | 75,7 | 72,9 | 75,1 | 70,1 | 67,8 | **76,3** | **76,3** |
| **Terminal y ficheros** | | | | | | | |
| Terminal-Bench 2.1 | 87,6 | 84,3 | 83,1 | 86,5 | 85,4 | 86,7 | **88,8** |
| Terminal-Bench 4.1 | **39,4** | 25,3 | 11,6 | 24,2 | 5,6 | 12,1 | 34,3 |
| TUA-Bench | 67,8 | 61,4 | 67,2 | 57,2 | 64,0 | 67,8 | **69,5** |
| ALE-CLI | **36,0** | 29,1 | 31,4 | 26,7 | 27,9 | 33,7 | 34,9 |
| SpreadsheetBench 2 | 27,4 | 30,8 | 29,9 | 27,4 | 24,9 | 26,8 | **31,2** |
| Workspace-Bench-Lite | 63,8 | 68,3 | 66,3 | 68,7 | 65,8 | 69,2 | **71,7** |
| **Navegador y búsqueda web** | | | | | | | |
| SaaS-Bench | 78,3 | 71,6 | 62,3 | 75,8 | 61,6 | 76,9 | **81,5** |
| WebArena-Verified | 67,1 | 62,1 | 66,1 | 64,9 | 65,5 | 65,5 | **67,2** |
| VisBrowse | 70,4 | 68,1 | 71,0 | 69,2 | 64,5 | 72,8 | **74,6** |
| BrowseComp-V³ | 56,0 | 55,7 | 58,7 | 58,3 | 52,3 | 57,0 | **60,0** |
| MMSearch-Plus | 61,9 | 59,0 | 62,9 | 63,9 | 55,8 | 58,1 | **65,2** |
| **Uso de ordenador** | | | | | | | |
| OSWorld-Verified | 75,2 | 78,6 | 72,2 | 74,2 | 61,2 | 83,1 | **85,9** |
| OSWorld 2.1 | 69,6 | 64,0 | 68,1 | 58,8 | 60,1 | 68,5 | **70,4** |
| WeaveBench | 80,4 | 77,9 | 57,4 | 68,4 | 55,7 | 79,0 | **83,6** |

Según el autor, Agent-Venus-125BA6B queda primero de forma clara en 17 de los 20 benchmarks de capacidad y empata en primera posición con Agent-Venus-35BA3B en Skill-Use (76,3 %). DeepSeek-V4.1-Flash-1017 lidera en Terminal-Bench 4.1 y ALE-CLI. La model card indica además que se han evaluado resultados completos de seguridad y eficiencia en el repositorio y el informe técnico, pero esos datos no están incluidos en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma específica. Con 125B parámetros totales y pesos safetensors de 360 GB en el repositorio, la inferencia en precisión completa supera con holgura las GPUs de consumo; la cuantización necesaria para reducir huella no está documentada por el autor, por lo que no se puede dar una cifra exacta.
- **GPU recomendadas**: no disponible en la información proporcionada. Por tamaño de pesos (360 GB en el repo) el despliegue requiere nodos multi-GPU de clase A100/H100/H200 o similar; no se confirma modelo ni configuración recomendada por el autor.
- **Cabe en GPU de consumo**: no disponible; no hay confirmación de qué cuantizaciones o variantes caben en GPUs como RTX 4090.
- **Opciones de despliegue**: el modelo se publica para `transformers` (etiqueta `endpoints_compatible` en Hugging Face). No se documentan guías para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

Comparativa con los modelos incluidos en la tabla de evaluación del autor (mismo segmento agéntico multimodal). Los datos de parámetros de los comparadores no están en la información disponible salvo donde se indica.

| Modelo | Parámetros | Contexto | Media de capacidad (20 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B | 125B (6B activos) | No disponible | 67,0 (el autor indica primero en 17/20) | Qwen Community License 1.0 | Hugging Face (inclusionAI) |
| Agent-Venus-35BA3B | 35B (3B activos) | No disponible | 64,3 | Qwen Community License 1.0 | Hugging Face (inclusionAI) |
| DeepSeek-V4.1-Flash-1017 | No disponible | No disponible | 64,7 | No disponible | No disponible en la información |
| GLM-5.3-Flash | No disponible | No disponible | 61,3 | No disponible | No disponible en la información |
| Hy4-Flash | No disponible | No disponible | 60,8 | No disponible | No disponible en la información |
| Qwen3.8-Flash-Next | No disponible | No disponible | 61,0 | No disponible | No disponible en la información |
| Qwen4-35B-A3B | 35B (3B activos, según nomenclatura) | No disponible | 57,3 | No disponible | No disponible en la información |

Notas de comparación: Agent-Venus-125BA6B supera a DeepSeek-V4.1-Flash-1017 en 18 de los 20 benchmarks, y cede en Terminal-Bench 4.1 (34,3 frente a 39,4) y ALE-CLI (34,9 frente a 36,0). La media de 20 benchmarks del modelo principal es superior a la de todos los comparadores listados por el autor. No se dispone de datos de los modelos comparadores en otros ejes (contexto, licencia, formatos).

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos en la información disponible; al estar entrenado en gran medida para tareas agénticas en inglés y chino, es previsible un rendimiento inferior en otros idiomas.
- **Riesgo de alucinación**: no se ofrecen tasas de alucinación ni evaluaciones de fidelidad factual. En tareas agénticas con ejecución real de acciones (computer use, terminal, navegador), los errores pueden tener consecuencias materiales sobre el sistema.
- **Limitaciones de idioma y contexto**: solo se declaran inglés y chino. La longitud de contexto no está publicada; no se dispone de información para validar tareas de contexto largo.
- **Restricciones de licencia**: la licencia es Qwen Community License 1.0 (`license: other`, `license_name: qwen-community-1.0`). No se detallan en la información proporcionada los términos de uso comercial, umbral de usuarios/ingresos ni restricciones de redistribución; es imprescindible consultar el fichero LICENSE antes de uso en producción.
- **Caveats para producción**: el tamaño del repositorio (360 GB) y los 125B parámetros totales implican requisitos de infraestructura elevados. No hay datos de cuantizaciones oficiales ni de servidores de inferencia soportados (vLLM, TGI, etc.). Las puntuaciones de benchmarks son las reportadas por el autor, no verificaciones independientes. Además, los resultados de seguridad y eficiencia no figuran en la ficha de Hugging Face y solo se enlazan en el repositorio del proyecto.
- **Tareas no verificado por terceros**: los benchmarks Terminal-Bench 4.1 y ALE-CLI muestran un rendimiento claramente inferior al de DeepSeek-V4.1-Flash-1017, por lo que conviene validar el comportamiento en escenarios de terminal complejos.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Model card en chino: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/main/README_CN.md
- Licencia: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/main/LICENSE
- Página del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- Repositorio GitHub: https://github.com/inclusionAI/Agent-Venus/
- Informe técnico (PDF): https://arxiv.org/pdf/2612.39625
- Resultados completos: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Agent-Venus CUA Skill: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Demo de clic en macOS: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/references/macos.md#click-demo
- Demo de control por voz: https://github.com/inclusionAI/Agent-Venus/blob/main/assets/llada-live-cua.mp4
- Variante 35BA3B: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo base: Qwen/Qwen3.8-Flash-Next (referencia en la model card; no se proporciona la URL directa)
