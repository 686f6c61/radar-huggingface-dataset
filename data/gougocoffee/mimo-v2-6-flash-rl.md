# gougocoffee/MiMo-V2.6-Flash-RL

## Resumen

MiMo-V2.6-Flash-RL es el checkpoint de eficiencia de la serie MiMo-V2.6, desarrollada por Xiaomi (MiMo). Es un modelo multimodal nativo —texto, imagen, vídeo y audio en un único modelo— con una ventana de contexto de 1 millón de tokens, pensado para agentes de largo alcance, análisis de repositorios extensos y trazas de herramientas multi-sesión.

La arquitectura es un MoE disperso de 309.000 millones de parámetros totales con 15.000 millones activados por token, acompañado de un codificador de visión MiMo ViT de 681 millones de parámetros, un codificador de audio (AudioTokenizer de 308 millones más un patch encoder de 127 millones) y un decodificador especulativo MTP de 5 capas. El entrenamiento se centra en escalar el aprendizaje por refuerzo hacia la auto-mejora, con un único bucle mixto de RL (GRPO asíncrono) sobre tareas de código, agentes generales, visión y ciberseguridad, seguido de destilación on-policy multimaestro (MOPD2).

La ficha original corresponde a la publicación XiaomiMiMo/MiMo-V2.6-Flash-RL; el repositorio analizado aquí es un espejo subido por el usuario gougocoffee con licencia MIT declarada y sin descargas registradas en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso, backbone híbrido SWA/full attention |
| Parametros totales | 309.000 millones (309B) |
| Parametros activos | 15.000 millones (15B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | 8-bit, FP8 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina un backbone MoE disperso con atención híbrida: bloques de sliding-window attention (SWA) y bloques de atención completa, lo que reduce el coste cuadrático y permite sostener 1M tokens de contexto. El codificador de visión es un MiMo ViT de 681M de parámetros con 28 capas (24 SWA + 4 Full) y el de audio consta de un AudioTokenizer de 308M y un patch encoder de 127M. Incluye además un decodificador especulativo de predicción multi-token (MTP) de 5 capas.

El entrenamiento se organiza en torno a tres piezas clave: un bucle único de RL mixto ("You Only RL Once") con GRPO completamente asíncrono sobre lotes de 1.568 prompts × 16 rollouts por paso y miles de millones de tokens por actualización; una evaluadora agéntica que compara rollouts dentro de cada grupo, con Groupwise Reward Synthesis (GRS) para construir rúbricas específicas por tarea y Groupwise Advantage Redistribution (GAR) para redistribuir ventajas hacia soluciones de mayor calidad; y un arranque en frío auto-correctivo junto con hardening de entorno, filtrado adversarial y verificación cruzada para evitar reward hacking. Tras el RL mixto se aplica MOPD2 (Multi-Prefix Multi-Teacher On-Policy Distillation), que combina rollouts autónomos con rollouts de prefijo condicionado por profesor y por SFT.

## Capacidades

- Generación de texto y razonamiento de largo alcance con ventana de 1M tokens.
- Comprensión de imagen y vídeo mediante el codificador MiMo ViT.
- Comprensión de audio con el AudioTokenizer y el patch encoder dedicados.
- Comprensión y edición de código dentro de agentes de código (code agents) y ejecución de tareas de SWE.
- Uso de herramientas (tool calling) y control de terminal/entorno en tareas agénticas.
- Automatización de flujos de trabajo y uso de ordenador/escritorio (evaluado en OSWorld, JobBench, Toolathlon).
- Capacidades de ciberseguridad dentro del bucle de RL.
- Multilingüismo: inglés y chino.
- Aprendizaje por refuerzo orientado a auto-mejora y trayectorias más cortas con menos tokens por tarea.

## Casos de uso

- **Agentes de código en repositorios grandes:** con 1M tokens de contexto, el modelo puede cargar un repositorio extenso, trazas de herramientas y sesiones previas dentro de una misma ventana, adecuado para tareas de corrección de bugs o implementación de funcionalidades que requieren leer múltiples ficheros y mantener estado.
- **Automatización de tareas de escritorio:** evaluado en OSWorld-Verified y JobBench, sirve para controlar escritorios virtuales y completar secuencias de acciones (ofimática, formularios, flujos web) que antes exigían agentes multi-modelo.
- **Agentes de terminal y CI/CD:** con soporte agéntico y de llamada a herramientas, puede integrarse en pipelines para diagnosticar fallos de build, ejecutar comandos y proponer parches, guiándose por los resultados del terminal.
- **Análisis de vídeo y audio en una sola pasada:** útil para sistemas de vigilancia, transcripción y resumen conjunto de grabaciones con imagen y sonido, o para moderar contenido audiovisual.
- **Atención al cliente con contexto de sesiones múltiples:** la ventana de 1M tokens permite conservar historial de múltiples conversaciones y trazas de herramientas para atención técnica especializada.
- **Tareas de ciberseguridad asistida:** entrenado explícitamente con RL sobre tareas de seguridad, puede emplearse en triaje de alertas, análisis de indicadores y asistencia a analistas dentro de un flujo supervisado.
- **Documentación y extracción estructurada de material multimodal:** combinar imagen, vídeo, audio y texto para generar resúmenes o fichas a partir de material mixto sin cambiar de modelo.
- **Agentes generales de automatización empresarial:** con resultados en AutomationBench v1.0.6 y Toolathlon-Verified, encaja en orquestaciones de herramientas donde un único modelo cubre razonamiento, llamadas a API y control de estado.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6 Pro | MiMo-V2.6 Flash | MiMo-V2.5 Pro | Claude Opus 5 | GPT-5.6 Sol | Claude Fable 5 |
|---|---|---|---|---|---|---|
| DeepSWE v1.1 | 71.9 | 67.9 | 19.0 | 74.0 | 73.0 | 70.0 |
| ProgramBench | 26.5 | 26.0 | 12.5 | 37.0 | 25.0 | 33.0 |
| MiMo Code Bench | 63.2 | 61.2 | 40.4 | 68.6 | 59.3 | no disponible |
| AutomationBench v1.0.6 | 53.1 | 52.3 | 16.0 | 50.3 | 45.8 | 46.2 |
| Toolathlon-Verified | 76.9 | 73.6 | 49.1 | 80.6 | 74.9 | 77.9 |
| GDPval-AA 2.1 | 1673 | no disponible | 1107 | 1708 | 1588 | 1595 |
| Agents' Last Exam | 31.6 | 27.6 | 13.2 | 31.6 | 30.8 | 25.7 |
| Terminal Bench 4.0 | 34.9 | 28.8 | 1.5 | 49.0 | 39.9 | 42.4 |
| Terminal Bench 2.1 | 89.9 | 87.6 | 65.2 | 89.1 | 88.8 | 84.3 |
| OSWorld-Verified | 82.0 | 80.8 | no disponible | 83.4 | 83.0 | 86.0 |
| JobBench | 62.0 | 61.2 | 25.0 | 65.7 | 45.4 | 57.4 |

No se han publicado en la información disponible resultados de benchmarks para ciberseguridad ni para categorías adicionales más allá de las listadas arriba. Tampoco se proporcionan resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- **VRAM estimada:** el modelo declara 309B parámetros totales y 15B activos; el tamaño del repositorio es de 177,8 GB. Con cuantización de 8 bits o FP8 el despliegue completo exige aproximadamente 150-180 GB de memoria, por lo que no cabe en GPUs de consumo. Para calcular opciones de cuantización más agresivas (4-bit/GGUF) hay que consultar la disponibilidad de dichos formatos, que la model card no detalla.
- **GPU recomendadas:** para servir el modelo completo se requieren configuraciones multi-GPU de clase centro de datos (A100, H100 o superiores en nodos multi-GPU); el checkpoint de 309B no cabe en una sola RTX 4090.
- **GPU de consumo:** no viable para el modelo completo sin cuantizaciones muy agresivas y reparto de pesos en múltiples tarjetas; el tamaño de pesos declarado (177,8 GB) impide sostenerlo en una sola GPU consumer.
- **Opciones de despliegue:** la librería indicada es transformers con requisito de código propio (`custom_code`); no se confirma compatibilidad de vLLM, llama.cpp, Ollama ni TGI en la documentación disponible.
- **Latencia y throughput:** no se han publicado cifras específicas de latencia o tokens por segundo en la información disponible. Sólo se menciona el MTP de 5 capas como mecanismo de decodificación especulativa y la tendencia del RL a reducir tokens por tarea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Resultados clave (puntos en benchmark) |
|---|---|---|---|---|
| MiMo-V2.6 Flash | 309B totales / 15B activos | 1M tokens | MIT | DeepSWE v1.1 67,9; Toolathlon-Verified 73,6; Terminal Bench 2.1 87,6 |
| MiMo-V2.6 Pro | no disponible | 1M tokens (misma serie) | MIT | DeepSWE v1.1 71,9; Toolathlon-Verified 76,9; GDPval-AA 2.1 1673 |
| MiMo-V2.5 Pro | no disponible | no disponible | MIT (serie) | DeepSWE v1.1 19,0; Toolathlon-Verified 49,1 |
| Claude Opus 5 | no disponible | 1M tokens (según model card) | propietaria | DeepSWE v1.1 74,0; Toolathlon-Verified 80,6; GDPval-AA 2.1 1708 |
| GPT-5.6 Sol | no disponible | 1M tokens (según model card) | propietaria | DeepSWE v1.1 73,0; Toolathlon-Verified 74,9; GDPval-AA 2.1 1588 |

## Limitaciones y advertencias

- **Idiomas:** sólo se declaran inglés y chino; el rendimiento en español no está cuantificado y debe validarse antes de usos en producción.
- **Alucinación:** como modelo de RL con recompensas basadas en evaluadores, existe riesgo de soluciones que pasan pruebas pero son incorrectas si los jueces no cubren el criterio; el propio informe menciona hardening de entorno y verificadores cruzados como mitigación.
- **Licencia:** la licencia declarada es MIT en el espejo analizado, pero el autor original es Xiaomi MiMo; conviene revisar la licencia del repositorio canónico XiaomiMiMo/MiMo-V2.6-Flash-RL antes de usar comercialmente los pesos.
- **Repositorio espejo sin actividad:** el repositorio gougocoffee/MiMo-V2.6-Flash-RL tiene 0 descargas y 0 likes; no hay garantía de correspondencia bit a bit con el checkpoint oficial de Xiaomi.
- **Contexto y coste:** aunque el contexto es de 1M tokens, el modelo declara 309B parámetros totales, por lo que el despliegue requiere recursos muy superiores a modelos de 15B activos en GPUs consumer.
- **Código propio:** la carga exige `custom_code` en transformers; no se documenta compatibilidad con otros motores de inferencia ni formatos cuantizados de bajo bit.
- **Ciberseguridad:** aunque el entrenamiento cubre tareas de seguridad, no se han publicado métricas específicas en la información disponible; cualquier uso debe ser supervisado.
- **Datos de benchmarks incompletos:** faltan métricas de MMLU, HumanEval, GSM8K y categorías de ciberseguridad en la información disponible.

## Enlaces

- Repositorio analizado: https://huggingface.co/gougocoffee/MiMo-V2.6-Flash-RL
- Modelo oficial XiaomiMiMo (Flash-RL): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- Modelo oficial XiaomiMiMo (Pro-RL): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- ModelScope MiMo-V2.6-Flash-RL: https://www.modelscope.cn/models/XiaomiMiMo/MiMo-V2.6-Flash-RL
- Blog Xiaomi MiMo: https://mimo.xiaomi.com/mimo-v2-6
- Plataforma API Xiaomi MiMo: https://platform.xiaomimimo.com
- Xiaomi MiMo Studio: https://aistudio.xiaomimimo.com
- Xiaomi MiMo Desktop: https://mimo.xiaomimimo.com/desktop/
- Technical Report (PDF): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL/blob/main/MiMo_V2_6_technical_report.pdf
- Discord comunitario: https://discord.gg/kKC2kNnQEX
- Telegram comunitario: https://t.me/+3T-I0pekOVIyNDBl
- Reddit oficial: https://www.reddit.com/r/XiaomiMiMo_Official/
- Grupo WeChat: https://huggingface.co/XiaomiMiMo/MiMo-V2.5-Pro/blob/main/assets/wechat.jpg
