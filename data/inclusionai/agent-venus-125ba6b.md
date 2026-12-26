# inclusionAI/Agent-Venus-125BA6B

## Resumen

Agent-Venus-125BA6B es un agente multimodal de tipo mixture-of-experts (MoE) desarrollado por el Venus Team de Ant Group (publicado bajo la organizacion inclusionAI en Hugging Face). Se construye como un fine-tuning de Qwen/Qwen3.8-Flash-Next y esta disenado especificamente para tareas agenticas: uso de herramientas, manejo de ficheros, navegacion web y control de aplicaciones de escritorio.

El modelo combina 125.000 millones de parametros totales con solo 6.000 millones activos por token, lo que permite un coste de inferencia propio de un modelo de 6B manteniendo la capacidad de representacion de uno de 125B. Su propuesta diferencial no es solo el rendimiento en tareas agenticas, sino el equilibrio entre capacidad y seguridad: el equipo lo presenta como un avance en la frontera capacidad-seguridad para inteligencia agentica eficiente.

Es relevante ahora porque los modelos agenticos con vision y control de GUI se han convertido en el cuello de botella practico para automatizacion de escritorio y navegador, y Agent-Venus-125BA6B lidera 17 de 20 benchmarks de capacidad reportados por el propio autor frente a competidores como DeepSeek-V4.1-Flash-1017, GLM-5.3-Flash o Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, base Qwen3.8-Flash-Next |
| Parametros totales | 125B |
| Parametros activos | 6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 360,0 GB |
| Tipo de pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.8-Flash-Next (finetune) |

## Arquitectura y entrenamiento

Agent-Venus-125BA6B es un transformer multimodal con arquitectura MoE de 125B parametros totales y 6B activos por token. Hereda la arquitectura de Qwen3.8-Flash-Next y se especializa mediante fine-tuning para tareas agenticas. El modelo procesa entradas de imagen y texto (pipeline image-text-to-text), lo que le permite interpretar capturas de pantalla, interfaces graficas y documentos visuales ademas de texto plano.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documenta que el entrenamiento persigue simultaneamente objetivos de capacidad (ejecucion de tareas con herramientas, ficheros, navegador y escritorio) y de seguridad agentica, con una seccion especifica de evaluacion en 11 benchmarks de seguridad agentica y seguridad fundacional. El modelo se distribuye junto a una "CUA Skill" (Computer Use Agent Skill) con comprobaciones de herramientas de escritorio y una demo de clic en macOS, lo que indica que el entrenamiento incluye control de interfaz grafica.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen).
- Uso de herramientas y function calling (tool calling) orientado a agentes.
- Ejecucion de tareas multi-paso con planificacion y seguimiento de instrucciones.
- Computer use: control de aplicaciones de escritorio y GUI (incluye skill CUA con demo macOS).
- Navegacion web y busqueda web (browser use).
- Operaciones de terminal y ficheros.
- Manejo de hojas de calculo (evaluado en SpreadsheetBench 2).
- Capacidades multilingues limitadas a ingles y chino.
- Modo de razonamiento (tag reasoning) y etiquetas think segun los tags del modelo.
- Enfoque explicito en seguridad agentica y respeto del alcance de la peticion del usuario.

## Casos de uso

- Automatizacion de escritorio (RPA moderno): el modelo puede interpretar capturas de pantalla y ejecutar clics, escritura y navegacion en aplicaciones nativas. Su puntuacion de 85,9 en OSWorld-Verified y 83,6 en WeaveBench lo situa como candidato para sustituir scripts fragiles de RPA por un agente visual.
- Agentes de navegador para tareas SaaS: con 81,5 en SaaS-Bench y 67,2 en WebArena-Verified, puede operar flujos web multi-paso (formularios, paneles de administracion, compras) integrado en un orquestador con Playwright o similar.
- Asistentes de terminal y gestion de ficheros: con 88,8 en Terminal-Bench 2.1 y 69,5 en TUA-Bench, es adecuado para agentes de CI/CD que ejecutan comandos, editan ficheros y diagnosticas fallos en pipelines.
- Automatizacion de hojas de calculo: SpreadsheetBench 2 (31,2) lo hace util para agentes que rellenan, validan y transforman libros de Excel en tareas financieras o administrativas.
- Investigacion y busqueda web aumentada: con 65,2 en MMSearch-Plus y 60,0 en BrowseComp-V³, puede actuar como agente de research que navega, extrae y sintetiza informacion de multiples fuentes.
- Orquestacion de herramientas MCP: con 89,8 en MCP-Atlas y 77,5 en Toolathlon-Verified, encaja como cerebro de un sistema de agentes que invoca servidores MCP y APIs externas.
- Atencion al cliente con resolucion de tareas: puede gestionar conversaciones multi-turno y, cuando se le concede, ejecutar acciones en sistemas internos respetando el alcance de la peticion, gracias a su entrenamiento en seguridad agentica.
- Despliegue eficiente en produccion: al activar solo 6B parametros por token, es viable servir el modelo con coste cercano a un 6B aunque el checkpoint ocupe 360 GB, lo que permite ofrecer capacidad de 125B en infraestructura contenida.

## Benchmarks y rendimiento

Resultados de capacidad reportados por el autor (porcentajes, mayor es mejor; negrita = mejor, cursiva = segundo mejor):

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

El modelo obtiene la primera posicion en 17 de 20 benchmarks y comparte la primera en Skill-Use con Agent-Venus-35BA3B. DeepSeek-V4.1-Flash-1017 le supera en Terminal-Bench 4.1 y ALE-CLI. Los resultados de seguridad agentica (11 benchmarks) no se muestran completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, el repositorio pesa 360 GB en safetensors (probablemente en precision alta); con cuantizacion de 8 bits rondaria los 125 GB y con 4 bits los 60-70 GB, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamano de checkpoint, encaja en nodos con H100 80 GB, H200 o A100 80 GB (multiples GPU o cuantizacion para una sola). No cabe en GPU de consumo en precision nativa.
- Cabe en consumer GPU: no en su forma publicada; solo con cuantizacion agresiva y posiblemente en configuraciones de 2x RTX 4090 (48 GB) o superiores, no confirmado.
- Opciones de despliegue: transformers (libreria indicada); no se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento medio (20 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B | 125B / 6B | no disponible | 68,2 | qwen-community-1.0 | Hugging Face |
| Agent-Venus-35BA3B | 35B / 3B | no disponible | 64,3 | qwen-community-1.0 | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | 64,7 | no disponible | no disponible |
| Qwen4-35B-A3B | 35B / 3B | no disponible | 57,3 | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | 61,0 | no disponible | Hugging Face (base) |

Agent-Venus-125BA6B supera a su hermano 35BA3B en la media (68,2 frente a 64,3) y a todos los modelos comparados en la tabla de capacidad. La comparativa con modelos de otros proveedores se limita a los datos publicados por el propio autor.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; no hay soporte declarado de espanol ni de otros idiomas.
- Contexto: no se especifica la longitud de contexto; no debe asumirse una ventana larga sin verificacion.
- Alucinacion: como todo LLM, puede inventar acciones o resultados de herramientas; en entornos de computer use esto es especialmente peligroso (clics o comandos erroneos).
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: qwen-community-1.0 (etiquetada como "other"); hay que revisar el fichero LICENSE antes de uso comercial, ya que las condiciones de la Qwen Community License pueden imponer restricciones.
- Seguridad agentica: el autor enfatiza el respeto del alcance de la peticion, pero no se publican aqui los resultados completos de seguridad; conviene auditar antes de dar permisos de escritura o ejecucion en produccion.
- Tamano: 360 GB de checkpoint implican requisitos de almacenamiento y despliegue considerables; no es un modelo de portatil.
- Datos no disponibles: cuantizaciones publicadas, contexto, detalles de entrenamiento (tokens, dataset, RLHF/DPO) y soporte de motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Hugging Face (hermano 35BA3B): https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Project page: https://www.inclusion-ai.org/Agent-Venus/
- GitHub: https://github.com/inclusionAI/Agent-Venus/
- Informe tecnico (PDF): https://arxiv.org/pdf/2612.39625
- Resultados completos de benchmarks: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Licencia Qwen Community 1.0: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/main/LICENSE
- Skill CUA: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Demo macOS: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/references/macos.md#click-demo
- README en chino: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/main/README_CN.md
