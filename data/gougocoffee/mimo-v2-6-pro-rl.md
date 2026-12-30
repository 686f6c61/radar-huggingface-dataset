# gougocoffee/MiMo-V2.6-Pro-RL

## Resumen

MiMo-V2.6-Pro-RL es el checkpoint insignia de la serie MiMo-V2.6, desarrollada por Xiaomi (repositorio oficial XiaomiMiMo), en su variante afinada con refuerzo (RL). Se trata de un modelo multimodal nativo (texto, imagen, vídeo y audio) construido sobre una arquitectura de mezcla de expertos (MoE) dispersa con 1,02 billones de parámetros totales y 42 000 millones activados por token, con una ventana de contexto de 1 millón de tokens. El objetivo declarado de la serie es escalar el aprendizaje por refuerzo hacia la auto-mejora, combinando cómputo de RL, diversidad de entornos y evaluadores en una única pasada mixta de RL.

El modelo se publica bajo licencia MIT en Hugging Face (el identificador `gougocoffee/MiMo-V2.6-Pro-RL` es un espejo de terceros; el original es `XiaomiMiMo/MiMo-V2.6-Pro-RL`). Es relevante ahora porque combina razonamiento agéntico de horizonte largo (trazas de herramientas, repositorios completos, sesiones múltiples) con capacidades omnimodales, y porque su entrenamiento introduce innovaciones metodológicas concretas: RL mixto en un solo pase, calificación agéntica por grupos (GRS/GAR) y destilación on-policy multi-profesor (MOPD2).

Nota de rigor: la model card disponible no especifica el número exacto de tokens de preentrenamiento ni detalla composición del dataset; los datos de benchmarks están parcialmente truncados en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE disperso (Mixture of Experts), backbone híbrido con SWA (sliding window attention); codificador de visión MiMo ViT de 681 M de parámetros (28 capas: 24 SWA + 4 Full); codificador de audio de 308 M (AudioTokenizer) + 127 M (patch encoder); decodificador especulativo Multi-Token Prediction (MTP) de 5 capas |
| Parámetros totales | 1,02 T (1,02 billones) |
| Parámetros activos | 42 000 millones (42 B) |
| Longitud de contexto | 1 000 000 tokens (1 M) |
| Tipos de cuantización | 8-bit, FP8 (según tags del repo) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, con custom_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de mezcla de expertos con backbone atencional de ventana deslizante (SWA) alternada con capas de atención completa, complementada por codificadores específicos para visión y audio y un decodificador especulativo de predicción multi-token (MTP) de 5 capas que acelera la generación. El codificador de visión es un MiMo ViT de 681 M de parámetros; el de audio combina un AudioTokenizer de 308 M con un patch encoder de 127 M. La ventana de contexto alcanza 1 M de tokens, pensada para repositorios extensos, trazas de herramientas y ejecuciones agénticas de múltiples sesiones.

El entrenamiento se centra en escalado del aprendizaje por refuerzo hacia la auto-mejora. Destacan cinco elementos: (1) un único pase de RL mixto que cubre código, agentes generales, tareas visuales y ciberseguridad, mezclando tareas y arneses en el mismo lote; (2) optimización GRPO completamente asíncrona sobre lotes muy grandes (1 568 prompts × 16 rollouts por paso, miles de millones de tokens por actualización); (3) calificación agéntica por grupos con dos mecanismos, Groupwise Reward Synthesis (GRS), que construye rúbricas específicas de tarea a partir de rollouts contrastados y fusiona calidad de rúbrica con resultados de test, y Groupwise Advantage Redistribution (GAR), que ordena en línea las trayectorias que aprueban y desplaza el advantage hacia las de mayor calidad; (4) RL alineado con arranque en frío desde auto-corrección, endurecimiento de entornos y verificaciones cruzadas para mitigar el reward hacking; y (5) destilación on-policy multi-profesor y multi-prefijo (MOPD2), que combina rollouts autónomos del estudiante con rollouts de un solo turno condicionados por prefijo (Teacher-Prefix y SFT-Prefix).

## Capacidades

- Generación de texto y razonamiento de horizonte largo con contexto de hasta 1 000 000 de tokens.
- Comprensión de imágenes mediante codificador de visión dedicado (MiMo ViT de 681 M).
- Comprensión de vídeo y audio de forma nativa en el mismo modelo.
- Ejecución de agentes y razonamiento multi-paso sobre trazas de herramientas.
- Uso de herramientas y function calling (tool calling) orientado a agentes de código y automatización.
- Capacidades de ciberseguridad evaluadas en el entrenamiento (CyberGym, parcialmente reportado).
- Multilingüe limitado a inglés y chino.
- Decodificación especulativa integrada vía predicción multi-token (MTP) para reducir latencia.
- Conversación multi-turno y modo agente con arneses heterogéneos.

## Casos de uso

- **Agentes de código sobre repositorios extensos**: con 1 M de tokens de contexto puede cargar repositorios completos y trazas de herramientas, razonar sobre cambios y generar parches dentro de un bucle agéntico.
- **Automatización de tareas de oficina y flujos empresariales**: los resultados de AutomationBench (53,1 en Pro) y JobBench (62,0) indican aptitud para tareas de agente general con uso de herramientas; útil para orquestar acciones sobre APIs y aplicaciones.
- **Análisis de vídeo y audio para vigilancia o accesibilidad**: al integrar codificadores de visión y audio nativos, permite transcribir, describir y responder preguntas sobre material audiovisual sin modelos auxiliares.
- **Revisión y asistencia en ciberseguridad**: el entrenamiento incluye dominio de ciberseguridad, lo que lo hace aplicable a análisis de seguridad y automatización de tareas de auditoría (siempre con supervisión humana).
- **Simulación de tareas de terminal y operaciones**: Terminal Bench 2.1 (89,9) sugiere capacidad para ejecutar comandos y resolver tareas de operación de sistemas en entornos controlados.
- **Atención al cliente multimodal**: gestiona conversaciones multi-turno con imagen y audio de entrada, adecuado para soporte técnico con capturas de pantalla o grabaciones.
- **Generación asistida de código en CI/CD**: soporta tool calling, por lo que puede integrarse en pipelines para revisión automática, generación de tests o corrección de fallos.

## Benchmarks y rendimiento

Los siguientes resultados provienen de la model card (sección Evaluation Results); la tabla aparece parcialmente truncada en la información disponible. Columnas: MiMo-V2.6 Pro, MiMo-V2.6 Flash, MiMo-V2.5 Pro, Claude Opus 5, GPT-5.6 Sol, Claude Fable 5.

| Benchmark | MiMo-V2.6 Pro | MiMo-V2.6 Flash | MiMo-V2.5 Pro | Claude Opus 5 | GPT-5.6 Sol | Claude Fable 5 |
|---|---|---|---|---|---|---|
| DeepSWE v1.1 | 71,9 | 67,9 | 19,0 | 74,0 | 73,0 | 70,0 |
| ProgramBench | 26,5 | 26,0 | 12,5 | 37,0 | 25,0 | 33,0 |
| MiMo Code Bench | 63,2 | 61,2 | 40,4 | 68,6 | 59,3 | - |
| AutomationBench v1.0.6 | 53,1 | 52,3 | 16,0 | 50,3 | 45,8 | 46,2 |
| Toolathlon-Verified | 76,9 | 73,6 | 49,1 | 80,6 | 74,9 | 77,9 |
| GDPval-AA 2.1 | 1673 | - | 1107 | 1708 | 1588 | 1595 |
| Agents' Last Exam | 31,6 | 27,6 | 13,2 | 31,6 | 30,8 | 25,7 |
| Terminal Bench 4.0 | 34,9 | 28,8 | 1,5 | 49,0 | 39,9 | 42,4 |
| Terminal Bench 2.1 | 89,9 | 87,6 | 65,2 | 89,1 | 88,8 | 84,3 |
| OSWorld-Verified | 82,0 | 80,8 | - | 83,4 | 83,0 | 86,0 |
| JobBench | 62,0 | 61,2 | 25,0 | 65,7 | 45,4 | 57,4 |

La sección de ciberseguridad (CyberGym) aparece truncada en la información disponible y no se muestran resultados.

## Requisitos de hardware

- **Tamaño del repo**: 573,5 GB, coherente con un modelo de 1,02 T de parámetros en formato safetensors. El recuento de parámetros no está verificado por la plataforma; no se debe inferir VRAM exacta a partir de él.
- **VRAM para inferencia**: no disponible como dato oficial. Con 42 B de parámetros activos y cuantización FP8/8-bit, el pico de memoria en inferencia depende del backbone MoE completo cargado en memoria; se recomienda planificación previa con pruebas reales.
- **GPU recomendadas**: no disponible. Por tamaño, el despliegue a gran escala requeriría nodos multi-GPU de clase H100/H200 o A100; en GPUs de consumo (RTX 4090, 24 GB) no es viable el modelo completo.
- **Opciones de despliegue**: transformadores (vLLM, TGI) compatibles con el formato safetensors y `custom_code`. No se confirma soporte de GGUF ni de llama.cpp/Ollama en la información disponible.
- **Latencia y throughput**: no disponible.
- **Decodificación especulativa**: incorpora MTP de 5 capas, pensado para reducir latencia, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Pro-RL | 1,02 T totales / 42 B activos | 1 M | Texto, imagen, vídeo, audio | MIT | Hugging Face, ModelScope |
| MiMo-V2.6-Flash-RL | no disponible | no disponible | no disponible | no disponible | Hugging Face, ModelScope |
| MiMo-V2.5-Pro | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Claude Opus 5 | no disponible | no disponible | no disponible | propietaria | API comercial |

Referencia de rendimiento: en DeepSWE v1.1 (71,9) MiMo-V2.6 Pro queda por debajo de Claude Opus 5 (74,0) y GPT-5.6 Sol (73,0); en AutomationBench (53,1) supera a ambos (50,3 y 45,8). Los datos de contexto y licencia de los competidores propietarios no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés y chino; no hay soporte declarado de español, lo que limita su uso directo en entornos hispanohablantes sin adaptación.
- Riesgo de alucinación propio de modelos generativos de gran escala; los resultados de benchmarks agénticos no garantizan fiabilidad en dominios no evaluados.
- La model card advierte de la existencia de reward hacking y de que se aplicaron verificaciones cruzadas y endurecimiento de entornos; aun así, conviene supervisar salidas en producción.
- Licencia MIT: permite uso comercial, pero conviene revisar los términos del modelo original de Xiaomi (el identificador `gougocoffee` es un espejo de terceros, no el repositorio oficial).
- El espejo de terceros tiene 0 descargas y 0 likes; el repositorio oficial debe verificarse antes de su uso en producción.
- El tamaño del repo (573,5 GB) y los 1,02 T de parámetros implican infraestructura muy superior a la de un modelo de consumo; no apto para GPUs individuales de consumidor.
- Datos de benchmarks truncados en ciberseguridad; no se han publicado cifras completas de todas las categorías.
- No se dispone de información sobre tokens de preentrenamiento ni composición del dataset.
- No se confirma soporte de formatos GGUF ni de despliegue en llama.cpp/Ollama.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/gougocoffee/MiMo-V2.6-Pro-RL
- Hugging Face (oficial XiaomiMiMo): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- ModelScope: https://www.modelscope.cn/models/XiaomiMiMo/MiMo-V2.6-Pro-RL
- ModelScope (Flash): https://www.modelscope.cn/models/XiaomiMiMo/MiMo-V2.6-Flash-RL
- Blog de la serie: https://mimo.xiaomi.com/mimo-v2-6
- Plataforma API Xiaomi MiMo: https://platform.xiaomimimo.com
- Xiaomi MiMo Studio: https://aistudio.xiaomimimo.com
- Xiaomi MiMo Desktop: https://mimo.xiaomimimo.com/desktop/
- Informe técnico (PDF): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL/blob/main/MiMo_V2_6_technical_report.pdf
- Repositorio GitHub MiMo: https://github.com/XiaomiMiMo/MiMo
- Discord: https://discord.gg/kKC2kNnQEX
- Telegram: https://t.me/+3T-I0pekOVIyNDBl
- Reddit: https://www.reddit.com/r/XiaomiMiMo_Official/
