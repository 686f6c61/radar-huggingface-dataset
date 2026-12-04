# gergei/MiMo-V2.6-Pro-RL

## Resumen

MiMo-V2.6-Pro-RL es el checkpoint insignia de la serie MiMo-V2.6, desarrollado por Xiaomi (equipo XiaomiMiMo). El modelo se presenta como un sistema multimodal nativo (texto, imagen, vídeo y audio) con 1,02 billones de parametros totales en una arquitectura de mezcla de expertos dispersa (MoE) que activa 42.000 millones de parametros por token. Su propuesta central es escalar el aprendizaje por refuerzo (RL) hacia la auto-mejora, combinando computo de RL, diversidad de entornos y evaluadores en un unico ciclo de entrenamiento mixto que cubre codigo, agentes generales, vision y ciberseguridad.

El modelo esta disenado para tareas de horizonte largo: soporta una ventana de contexto de 1 millon de tokens, pensada para repositorios completos, trazas de herramientas y ejecuciones de agentes multi-sesion. Incorpora codificadores especificos para vision (ViT de 681 millones de parametros) y audio (tokenizador de 308 millones mas un codificador de parches de 127 millones), ademas de un decodificador especulativo de prediccion multi-token (MTP) de 5 capas que acelera la generacion.

La relevancia actual del modelo radica en su enfoque de entrenamiento: un unico pase de RL mixto ("You Only RL Once") con GRPO asincrono sobre lotes muy grandes (1.568 prompts x 16 rollouts por paso) y un sistema de evaluacion agentica por grupos (GRS y GAR) que genera senales de recompensa mas ricas que el simple aprobado/fallido. La ficha corresponde a un repositorio de terceros (gergei/MiMo-V2.6-Pro-RL) que replica los pesos del modelo original de Xiaomi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa (Mixture of Experts) con backbone hibrido SWA; codificadores omni (ViT + audio) y decodificador especulativo MTP |
| Parametros totales | 1.024.216.603.392 (~1,02 T) |
| Parametros activos | 42.000 millones (42B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | 8-bit, FP8 (segun tags del repositorio); no se detallan otras variantes |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

La arquitectura es una MoE dispersa con 1,02 billones de parametros totales y 42.000 millones activados por token, sobre un backbone hibrido que combina atencion de ventana deslizante (SWA) y atencion completa. El codificador de vision es un MiMo ViT de 681 millones de parametros con 28 capas (24 SWA y 4 full), y el de audio se compone de un AudioTokenizer de 308 millones y un codificador de parches de 127 millones. La generacion se acelera mediante un decodificador especulativo de prediccion multi-token (MTP) de 5 capas.

El entrenamiento se articula en torno a un unico pase de RL mixto que combina codigo, agentes generales, vision y ciberseguridad en el mismo lote, con GRPO totalmente asincrono sobre lotes de 1.568 prompts y 16 rollouts por paso (miles de millones de tokens por actualizacion). El sistema de recompensa se escala mediante evaluacion agentica por grupos: Groupwise Reward Synthesis (GRS) construye rubricas especificas por tarea a partir de rollouts contrastados y fusiona su calidad con los resultados de tests, mientras que Groupwise Advantage Redistribution (GAR) ordena las trayectorias exitosas en linea y redistribuye la ventaja hacia soluciones de mayor calidad. El proceso incluye un arranque en frio de autocorreccion, endurecimiento de entornos, cribado adversarial y verificacion cruzada para mitigar el reward hacking. Tras el RL mixto se aplica una destilacion on-policy multi-profesor y multi-prefijo (MOPD2) que reutiliza historiales de trayectorias de profesores y demostraciones SFT.

## Capacidades

- Generacion de texto y razonamiento general en conversaciones multi-turno.
- Comprension de imagenes y video (vision-language y video-understanding).
- Procesamiento de audio mediante codificador dedicado.
- Generacion y razonamiento de codigo, con enfasis en tareas de agente de codigo (DeepSWE, ProgramBench, MiMo Code Bench).
- Uso de herramientas y function calling (Toolathlon, AutomationBench).
- Ejecucion de agentes multi-paso y tareas de horizonte largo (Terminal Bench, OSWorld, JobBench, Agents' Last Exam).
- Capacidades de ciberseguridad evaluadas (CyberGym).
- Contexto largo de hasta 1M tokens para repositorios, trazas de herramientas y sesiones de agente.
- Modo de auto-mejora y autocorreccion derivado del entrenamiento RL.
- Multilingue limitado a ingles y chino.

## Casos de uso

- Agente de codigo autonomo: el modelo puede operar sobre repositorios completos gracias a su contexto de 1M tokens y a su entrenamiento especifico en tareas de agente de codigo (DeepSWE v1.1: 71,9), integrandose en pipelines de CI/CD para resolver issues y proponer parches.
- Automatizacion de tareas de escritorio y terminal: con resultados en OSWorld-Verified (82,0) y Terminal Bench 2.1 (89,9), es adecuado para agentes que ejecutan comandos, gestionan ficheros y navegan interfaces.
- Atencion al cliente multimodal: puede gestionar conversaciones multi-turno con imagenes o audio adjuntos, manteniendo contexto largo entre sesiones.
- Analisis de video y audio: el codificador de vision y el de audio permiten transcribir, resumir y razonar sobre contenido audiovisual en un mismo modelo.
- Orquestacion de herramientas empresariales: con Toolathlon-Verified (76,9) y AutomationBench (53,1), sirve para agentes que encadenan APIs y flujos de trabajo multi-paso.
- Auditoria de seguridad y ciberseguridad: el modelo incluye evaluacion en CyberGym, util para tareas de analisis de vulnerabilidades y respuesta a incidentes.
- Asistente de investigacion sobre documentacion extensa: la ventana de 1M tokens permite ingerir manuales, papers o bases de codigo completas en una sola pasada.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6 Pro | MiMo-V2.6 Flash | MiMo-V2.5 Pro | Claude Opus 5 | GPT-5.6 Sol | Claude Fable 5 |
|---|---|---|---|---|---|---|
| DeepSWE v1.1 | 71,9 | 67,9 | 19,0 | 74,0 | 73,0 | 70,0 |
| ProgramBench | 26,5 | 26,0 | 12,5 | 37,0 | 25,0 | 33,0 |
| MiMo Code Bench | 63,2 | 61,2 | 40,4 | 68,6 | 59,3 | no disponible |
| AutomationBench v1.0.6 | 53,1 | 52,3 | 16,0 | 50,3 | 45,8 | 46,2 |
| Toolathlon-Verified | 76,9 | 73,6 | 49,1 | 80,6 | 74,9 | 77,9 |
| GDPval-AA 2.1 | 1673 | no disponible | 1107 | 1708 | 1588 | 1595 |
| Agents' Last Exam | 31,6 | 27,6 | 13,2 | 31,6 | 30,8 | 25,7 |
| Terminal Bench 4.0 | 34,9 | 28,8 | 1,5 | 49,0 | 39,9 | 42,4 |
| Terminal Bench 2.1 | 89,9 | 87,6 | 65,2 | 89,1 | 88,8 | 84,3 |
| OSWorld-Verified | 82,0 | 80,8 | no disponible | 83,4 | 83,0 | 86,0 |
| JobBench | 62,0 | 61,2 | 25,0 | 65,7 | 45,4 | 57,4 |
| CyberGym | no disponible (tabla truncada en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,02 billones de parametros totales, en FP8 se requieren del orden de 1 TB de memoria; en 8-bit, un valor similar. No es viable en GPU de consumo.
- GPU recomendadas: despliegue multi-nodo con aceleradores de datacenter (H100, H200, B200 o A100 de 80 GB en configuraciones multiples). No se dispone de cifras oficiales de VRAM minima en la informacion proporcionada.
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090, 5090, etc.) por el tamano del modelo.
- Opciones de despliegue: transformers con custom_code (formato del repositorio). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El decodificador especulativo MTP de 5 capas esta disenado para acelerar la generacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | DeepSWE v1.1 | Toolathlon-Verified | OSWorld-Verified |
|---|---|---|---|---|---|---|
| MiMo-V2.6-Pro-RL | 1,02 T totales / 42B activos | 1M | MIT | 71,9 | 76,9 | 82,0 |
| Claude Opus 5 | no disponible | no disponible | propietaria | 74,0 | 80,6 | 83,4 |
| GPT-5.6 Sol | no disponible | no disponible | propietaria | 73,0 | 74,9 | 83,0 |
| Claude Fable 5 | no disponible | no disponible | propietaria | 70,0 | 77,9 | 86,0 |

MiMo-V2.6-Pro-RL compite con modelos frontera propietarios en tareas de agente, con resultados cercanos en DeepSWE y Toolathlon y cierta ventaja en AutomationBench y JobBench, aunque por detras en ProgramBench y Terminal Bench 4.0. Su principal diferenciador es la licencia MIT y la disponibilidad de pesos abiertos.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion: no se documentan tasas especificas; como modelo generativo de gran escala, persiste el riesgo en tareas de codigo y agentes.
- Sesgos: no se detallan evaluaciones de sesgo en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el repositorio es una replica de terceros (gergei) y no el oficial de Xiaomi; conviene verificar la integridad de los pesos antes de produccion.
- Requisitos de hardware extremos: 1,02 T de parametros hacen inviable el despliegue local en hardware de consumo.
- Tabla de benchmarks truncada: los resultados de CyberGym no aparecen completos en la model card proporcionada.
- Formato: requiere custom_code en transformers, lo que puede complicar la integracion con stacks estandar.
- Fecha de creacion del repositorio (2026-12-03) y cero descargas/likes: senal de que se trata de un espejo reciente sin validacion de la comunidad.

## Enlaces

- Hugging Face (repositorio de terceros): https://huggingface.co/gergei/MiMo-V2.6-Pro-RL
- Hugging Face (oficial): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- ModelScope: https://www.modelscope.cn/models/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Blog: https://mimo.xiaomi.com/mimo-v2-6
- Plataforma API: https://platform.xiaomimimo.com
- Xiaomi MiMo Studio: https://aistudio.xiaomimimo.com
- Xiaomi MiMo Desktop: https://mimo.xiaomimimo.com/desktop/
- Repositorio GitHub: https://github.com/XiaomiMiMo/MiMo
- Informe tecnico: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL/blob/main/MiMo_V2_6_technical_report.pdf
- Discord: https://discord.gg/kKC2kNnQEX
- Telegram: https://t.me/+T-I0pekOVIyNDBl
- Reddit: https://www.reddit.com/r/XiaomiMiMo_Official/
