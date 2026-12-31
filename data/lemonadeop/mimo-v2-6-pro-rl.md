# LemonadeOP/MiMo-V2.6-Pro-RL

## Resumen

MiMo-V2.6-Pro-RL es el checkpoint insignia de la serie MiMo-V2.6, desarrollada por Xiaomi (repositorio oficial XiaomiMiMo) y reedistribuido en este repositorio por el usuario LemonadeOP bajo licencia MIT. Se trata de un modelo multimodal nativo (texto, imagen, vídeo y audio) con arquitectura de mezcla de expertos (MoE) dispersa de 1,02 billones de parámetros totales y 42.000 millones activos, diseñado para escalar el aprendizaje por refuerzo hacia la auto-mejora.

El modelo destaca por su ventana de contexto de 1 millón de tokens, orientada a repositorios largos, trazas de herramientas y ejecuciones de agentes multi-sesión. Su entrenamiento combina RL mixto en una sola pasada sobre código, agentes generales, visión y ciberseguridad, junto con destilación on-policy multi-profesor (MOPD2) y un decodificador especulativo de predicción multi-token (MTP) de 5 capas.

Es relevante ahora porque propone un ciclo de auto-mejora basado en evaluadores agénticos que comparan rollouts dentro de cada grupo (GRS y GAR), en lugar de una señal binaria de éxito o fallo, y porque los resultados publicados compiten de cerca con modelos propietarios de referencia en benchmarks de agentes de código y automatización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa (Mixture of Experts) con backbone híbrido SWA, codificadores multimodales y MTP |
| Parametros totales | 1,02 billones (1.02T) |
| Parametros activos | 42.000 millones (42B) |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | 8-bit y FP8 (según etiquetas del repositorio); no se detallan otras variantes |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors, con código personalizado (custom_code) sobre transformers |
| Codificador de visión | MiMo ViT de 681M de parámetros (28 capas: 24 SWA + 4 Full) |
| Codificador de audio | AudioTokenizer de 308M + codificador de parches de audio de 127M |
| Predicción multi-token (MTP) | Decodificador especulativo de 5 capas |
| Modalidades | Texto, imagen, vídeo y audio |
| Tamano del repositorio | 573,5 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es una MoE dispersa de 1,02T de parámetros totales con 42B activos por token, sobre un backbone con atención de ventana deslizante (SWA) híbrida. Añade codificadores nativos para tres modalidades no textuales: un ViT de 681M de parámetros para visión (28 capas, 24 con SWA y 4 de atención completa), un AudioTokenizer de 308M junto a un codificador de parches de audio de 127M, y un decodificador especulativo MTP de 5 capas para acelerar la generación.

El entrenamiento se articula en varias fases. Primero, un RL mixto único ("You Only RL Once") que combina en el mismo lote tareas de programación, agentes generales, visión y ciberseguridad con múltiples harnesses, usando GRPO totalmente asíncrono con 1.568 prompts por paso y 16 rollouts por prompt, lo que supone miles de millones de tokens por actualización. La señal de recompensa se amplía mediante evaluación agéntica por grupos: Groupwise Reward Synthesis (GRS) construye rúbricas específicas por tarea a partir de rollouts contrastados y fusiona calidad de rúbrica con resultados de test; Groupwise Advantage Redistribution (GAR) ordena en línea las trayectorias que superan las pruebas y redistribuye la ventaja hacia soluciones de mayor calidad. Después del RL mixto se aplica MOPD2 (Multi-Prefix Multi-Teacher On-Policy Distillation), que combina rollouts autónomos del estudiante con rollouts de un solo turno condicionados por prefijo (Teacher-Prefix y SFT-Prefix) para entrenar puntos de decisión sin regenerar turnos previos. El alineamiento se inicia con arranque en frío de autocorrección, y durante el RL se aplican endurecimiento del entorno, cribado adversario y verificaciones cruzadas de verificadores para evitar el reward hacking.

## Capacidades

- Generación de texto y razonamiento de largo horizonte con hasta 1M de tokens de contexto.
- Comprensión de imagen, vídeo y audio de forma nativa en el mismo modelo (omnimodal).
- Agentes de código: los benchmarks publicados incluyen DeepSWE, ProgramBench y MiMo Code Bench.
- Agentes generales con uso de herramientas y ejecución multi-paso: Toolathlon-Verified, Terminal Bench, OSWorld-Verified, JobBench, AutomationBench y GDPval-AA.
- Capacidades de ciberseguridad evaluadas en CyberGym.
- Soporte de tool calling y function calling y de múltiples harnesses de agente en el mismo lote de entrenamiento.
- Multilingüismo limitado a inglés y chino.
- Decodificación especulativa mediante MTP de 5 capas.
- Auto-corrección y reescritura de turnos propios mal alineados como parte del entrenamiento de alineamiento.

## Casos de uso

- Atención al cliente automatizada: la ventana de 1M de tokens permite mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncar el contexto; el soporte de tool calling permite consultar sistemas internos de pedidos o incidencias.
- Agentes de programación autónomos: el modelo puede recibir un repositorio completo, ejecutar herramientas de edición y test, y planificar varios pasos; los resultados en DeepSWE v1.1 (71,9) y MiMo Code Bench (63,2) lo sitúan cerca de los modelos propietarios de referencia en tareas de agente de código.
- Automatización de tareas de escritorio y sistemas: OSWorld-Verified (82,0) y AutomationBench (53,1) lo hacen adecuado para agentes que operan interfaces gráficas o flujos administrativos multi-paso.
- Análisis de vídeo y audio para moderación o indexación: al integrar codificador de visión y AudioTokenizer, puede describir, etiquetar o resumir clips sin pipeline externo de transcripción.
- Analítica de ciberseguridad defensiva: los benchmarks CyberGym indican capacidad para razonar sobre trazas y configuraciones de seguridad, útil en triaje asistido de alertas.
- Agentes de terminal y DevOps: Terminal Bench 2.1 (89,9) respalda el uso en tareas de línea de comandos y diagnóstico de entornos, con ejecución multi-paso y verificación de resultados.
- Investigación de agentes auto-mejorables: GRS y GAR, junto con la documentación del informe técnico, sirven como referencia para diseñar bucles de recompensa por rúbrica en entornos con verificadores débiles.

## Benchmarks y rendimiento

Datos publicados en la model card (puntuaciones tal cual aparecen; los modelos comparativos son los indicados por el autor):

| Benchmark | MiMo-V2.6 Pro | MiMo-V2.6 Flash | MiMo-V2.5 Pro | Claude Opus 5 | GPT-5.6 Sol | Claude Fable 5 |
|---|---|---|---|---|---|---|
| DeepSWE v1.1 | 71,9 | 67,9 | 19,0 | 74,0 | 73,0 | 70,0 |
| ProgramBench | 26,5 | 26,0 | 12,5 | 37,0 | 25,0 | 33,0 |
| MiMo Code Bench | 63,2 | 61,2 | 40,4 | 68,6 | 59,3 | - |
| AutomationBench v1.0.6 | 53,1 | 52,3 | 16,0 | 50,3 | 45,8 | 46,2 |
| Toolathlon-Verified | 76,9 | 73,6 | 49,1 | 80,6 | 74,9 | 77,9 |
| GDPval-AA 2.1 | 1673 | - | 1107 | 1708 | 1588 | 1595 |
| Agents’ Last Exam | 31,6 | 27,6 | 13,2 | 31,6 | 30,8 | 25,7 |
| Terminal Bench 4.0 | 34,9 | 28,8 | 1,5 | 49,0 | 39,9 | 42,4 |
| Terminal Bench 2.1 | 89,9 | 87,6 | 65,2 | 89,1 | 88,8 | 84,3 |
| OSWorld-Verified | 82,0 | 80,8 | - | 83,4 | 83,0 | 86,0 |
| JobBench | 62,0 | 61,2 | 25,0 | 65,7 | 45,4 | 57,4 |

La entrada correspondiente a CyberGym aparece truncada en la documentación disponible, por lo que no se dispone de su valor numérico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada; con 1,02T de parámetros totales y pesos en safetensors (repositorio de 573,5 GB, lo que sugiere FP8 u 8-bit), la inferencia en precisión de entrenamiento requiere un clúster multi-GPU. El dato de descargas y el recuento de parámetros figuran como no verificados.
- GPU recomendadas: no disponible en la documentación. Por tamaño, la ejecución práctica exige nodos con múltiples aceleradores de memoria muy alta (clase H100/H200 o superior) para el checkpoint completo.
- GPU de consumo: no cabe en tarjetas de consumo (RTX 4090 u similares) en el checkpoint publicado; no se ofrecen variantes GGUF ni cuantizaciones de baja precisión en la información disponible.
- Opciones de despliegue: integración vía transformers con custom_code; no se documentan recetas para vLLM, TGI, llama.cpp ni Ollama en la información proporcionada. El autor ofrece acceso gestionado mediante Xiaomi MiMo API Platform, Xiaomi MiMo Studio y Xiaomi MiMo Desktop.
- Latencia y throughput: no disponibles. El decodificador MTP de 5 capas está orientado a reducir latencia mediante decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Resultados clave (DeepSWE / Terminal Bench 2.1 / OSWorld) |
|---|---|---|---|---|
| MiMo-V2.6-Pro-RL | 1,02T totales / 42B activos | 1M | MIT | 71,9 / 89,9 / 82,0 |
| MiMo-V2.6-Flash-RL | no disponible | no disponible | no disponible | 67,9 / 87,6 / 80,8 |
| MiMo-V2.5-Pro | no disponible | no disponible | no disponible | 19,0 / 65,2 / no disponible |
| Claude Opus 5 | no disponible (propietario) | no disponible | propietaria | 74,0 / 89,1 / 83,4 |
| GPT-5.6 Sol | no disponible (propietario) | no disponible | propietaria | 73,0 / 88,8 / 83,0 |
| Claude Fable 5 | no disponible (propietario) | no disponible | propietaria | 70,0 / 84,3 / 86,0 |

La ventaja diferencial de MiMo-V2.6-Pro-RL frente a los modelos propietarios comparados es la disponibilidad de pesos abiertos bajo MIT y la ventana de 1M de tokens; en cambio, ProgramBench (26,5 frente a 37,0 de Claude Opus 5) y Terminal Bench 4.0 (34,9 frente a 49,0) muestran una brecha apreciable. No se dispone de datos de parámetros ni de contexto de los modelos propietarios.

## Limitaciones y advertencias

- Repositorio no oficial: la model card enlaza al repositorio original de XiaomiMiMo, pero el alojamiento corresponde a LemonadeOP, con 0 descargas y 0 likes en el momento del registro; conviene verificar la integridad de los pesos frente al origen.
- El recuento de parámetros figura como no verificado según la propia plataforma, por lo que el tamaño real de los pesos y la VRAM necesaria deben comprobarse antes de planificar despliegues.
- Idiomas limitados a inglés y chino: el rendimiento en castellano no está documentado y no hay benchmarks multilingües publicados.
- Riesgo de alucinación no cuantificado para esta versión; los benchmarks se centran en agentes, no en fiabilidad factual abierta.
- Entrenamiento de RL intensivo con verificadores y cribado adversario: aunque el autor declara verificaciones cruzadas, el reward hacking residuo es un riesgo conocido en modelos entrenados con RL a gran escala.
- Licencia MIT: permite uso comercial, pero no se aportan garantías ni cláusulas de responsabilidad sobre sesgos o daños; el uso en ciberseguridad requiere controles adicionales por el dominio evaluado (CyberGym).
- Benchmarks autoinformados por el autor y con nombres de modelos comparativos no verificables de forma independiente; faltan datos de CyberGym y de contexto de los modelos de referencia.
- Despliegue costoso: 573,5 GB de repositorio y 1,02T de parámetros implican infraestructura de clúster; no hay cuantizaciones ligeras documentadas para entornos de consumo.

## Enlaces

- Repositorio en Hugging Face (redistribución): https://huggingface.co/LemonadeOP/MiMo-V2.6-Pro-RL
- Repositorio oficial en Hugging Face: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Modelo alternativo oficial: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- Blog del modelo: https://mimo.xiaomi.com/mimo-v2-6
- Plataforma de API: https://platform.xiaomimimo.com
- Xiaomi MiMo Studio: https://aistudio.xiaomimimo.com
- Xiaomi MiMo Desktop: https://mimo.xiaomimimo.com/desktop/
- Informe técnico (PDF): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL/blob/main/MiMo_V2_6_technical_report.pdf
- Repositorio GitHub de MiMo: https://github.com/XiaomiMiMo/MiMo
- ModelScope: https://www.modelscope.cn/models/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Discord: https://discord.gg/kKC2kNnQEX
- Telegram: https://t.me/+3T-I0pekOVIyNDBl
- Reddit: https://www.reddit.com/r/XiaomiMiMo_Official/
- WeChat (imagen QR): https://huggingface.co/XiaomiMiMo/MiMo-V2.5-Pro/blob/main/assets/wechat.jpg
