# ExclusiveMoviesOfficial/Kimi-K2-Instruct

## Resumen

Kimi-K2-Instruct es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Moonshot AI, con 1 billón de parámetros totales y 32.000 millones de parámetros activos por token. Esta ficha corresponde a la réplica publicada por el usuario ExclusiveMoviesOfficial en Hugging Face, que apunta como versión recomendada a `moonshotai/Kimi-K2-Instruct-0905`. El modelo está entrenado sobre 15,5 billones de tokens y utiliza el optimizador Muon, con un diseño orientado de forma explícita a capacidades agénticas: uso de herramientas, razonamiento y resolución autónoma de problemas.

La arquitectura es un transformer MoE con 61 capas (una densa), atención MLA, 384 expertos con 8 seleccionados por token más un experto compartido, dimensión de atención de 7168, vocabulario de 160.000 tokens y una ventana de contexto de 128.000 tokens. La versión Instruct es un modelo post-entrenado de "reflex-grade", sin modo de razonamiento largo, pensado para uso directo en chat y flujos agénticos.

Su relevancia radica en que compite con modelos frontera propietarios (Claude Sonnet 4, GPT-4.1, Gemini 2.5 Flash) y con otros MoE abiertos como DeepSeek-V3-0324 y Qwen3-235B-A22B en tareas de código y agentes, con pesos publicados bajo una licencia Modified MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con atención MLA |
| Parametros totales | 1T (1.026.408.235.864 según metadatos del Hub) |
| Parametros activos | 32B |
| Longitud de contexto | 128K |
| Tipos de cuantizacion | FP8 (etiqueta `fp8` en el Hub); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | kimi-k2-modified-mit-license (Modified MIT) |
| Formato de pesos | safetensors (librería transformers, `custom_code`) |

Otras especificaciones de arquitectura: 61 capas (1 densa), dimensión oculta de atención 7168, dimensión oculta MoE por experto 2048, 64 cabezas de atención, 384 expertos, 8 expertos seleccionados por token, 1 experto compartido, vocabulario de 160K, función de activación SwiGLU.

## Arquitectura y entrenamiento

Kimi-K2-Instruct es un transformer MoE de 1T de parámetros totales con 32B activos, entrenado sobre 15,5 billones de tokens sin inestabilidades de entrenamiento. Emplea atención MLA (Multi-head Latent Attention), 384 expertos con enrutamiento top-8 más un experto compartido, y una única capa densa entre 61 capas totales. La dimensión de atención es 7168 y la dimensión oculta de cada experto es 2048, con 64 cabezas de atención y vocabulario de 160K tokens.

El entrenamiento utiliza el optimizador Muon a una escala sin precedentes; el equipo desarrolló técnicas de optimización (MuonClip) para resolver inestabilidades al escalar. La versión Instruct es un modelo post-entrenado orientado a chat y experiencias agénticas, descrito como "reflex-grade" y sin razonamiento largo. La model card menciona actualizaciones del tokenizer (codificación de tokens especiales como EOS a sus ids), correcciones en la plantilla de chat para tool calls multi-turno y soporte del campo `name` en mensajes.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 128K tokens.
- Razonamiento y resolución de problemas, sin modo de pensamiento extendido (versión Instruct reflex-grade).
- Generación de código en múltiples lenguajes (evaluado en LiveCodeBench v6, OJBench, MultiPL-E).
- Uso de herramientas y function calling, con soporte de tool calls multi-turno corregido en la plantilla de chat.
- Capacidades agénticas: razonamiento multi-paso y resolución autónoma de problemas.
- Soporte del campo `name` en mensajes para identificar participantes en conversaciones.
- Capacidades multilingües: no disponible (los idiomas no están declarados en los metadatos).

## Casos de uso

- Agentes de código autónomos: el modelo puede resolver tareas de programación de extremo a extremo (edición de repositorios, generación de parches) apoyándose en su rendimiento en SWE-bench y en tool calling multi-turno.
- Asistentes de desarrollo integrados en IDE: con 128K de contexto puede ingerir varios ficheros y mantener conversaciones largas sobre un proyecto, generando código y explicaciones.
- Automatización de flujos con herramientas: su diseño agéntico y el soporte de function calling permiten orquestar llamadas a APIs externas, consultas a bases de datos y ejecución de comandos en pipelines.
- Atención al cliente automatizada: la ventana de 128K y el entrenamiento conversacional permiten gestionar hilos multi-turno con historial extenso y contexto de producto.
- Generación y revisión de código en CI/CD: integrado como servicio de inferencia (endpoints compatibles según las etiquetas del Hub) para revisar pull requests, sugerir correcciones y generar tests.
- Análisis de documentos largos: con 128K tokens de contexto puede resumir, extraer información y responder preguntas sobre contratos, informes o documentación técnica extensa.
- Investigación y fine-tuning: la variante Base (Kimi-K2-Base) y los pesos publicados permiten ajuste fino para dominios específicos; la variante Instruct sirve como punto de partida para aplicaciones de chat.

## Benchmarks y rendimiento

Resultados de evaluación del modelo Instruct (según la model card):

| Benchmark | Metrica | Kimi K2 Instruct | DeepSeek-V3-0324 | Qwen3-235B-A22B (non-thinking) | Claude Sonnet 4 (sin thinking extendido) | Claude Opus 4 (sin thinking extendido) | GPT-4.1 | Gemini 2.5 Flash Preview (05-20) |
|---|---|---|---|---|---|---|---|---|
| LiveCodeBench v6 (Aug 24 - May 25) | Pass@1 | 53.7 | 46.9 | 37.0 | 48.5 | 47.4 | 44.7 | 44.7 |
| OJBench | Pass@1 | 27.1 | 24.0 | 11.3 | 15.3 | 19.6 | 19.5 | 19.5 |
| MultiPL-E | Pass@1 | 85.7 | 83.1 | 78.2 | 88.6 | 89.6 | 86.7 | 85.6 |

La model card incluye además una fila de SWE-bench que aparece truncada en la información disponible, por lo que no se recogen sus valores. No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 1T de parámetros totales y pesos en FP8, el despliegue requiere infraestructura multi-GPU de gran escala; no es viable en una GPU de consumo.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo (1T parámetros, repo de 1029,2 GB) se requiere un clúster con GPUs de centro de datos (A100/H100 o superiores), aunque la model card no especifica configuraciones concretas.
- Cabe en GPU de consumo: no. El tamaño de pesos (1029,2 GB en el repositorio) excede con creces la VRAM de cualquier GPU de consumo.
- Opciones de despliegue: la librería declarada es `transformers` con `custom_code`; el Hub incluye la etiqueta `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi-K2-Instruct | 1T / 32B | 128K | Modified MIT | Pesos en Hugging Face |
| DeepSeek-V3-0324 | no disponible en la información | no disponible | no disponible | no disponible |
| Qwen3-235B-A22B | no disponible en la información | no disponible | no disponible | no disponible |

En rendimiento de código, Kimi-K2-Instruct supera a DeepSeek-V3-0324, Qwen3-235B-A22B, Claude Sonnet 4, Claude Opus 4, GPT-4.1 y Gemini 2.5 Flash Preview en LiveCodeBench v6 (53,7 frente a 46,9 y 37,0) y en OJBench (27,1 frente a 24,0 y 11,3). En MultiPL-E queda por detrás de Claude Opus 4 (89,6) y Claude Sonnet 4 (88,6), y ligeramente por debajo de GPT-4.1 (86,7), con 85,7. Los datos de parámetros, contexto y licencia de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La versión Instruct es "reflex-grade" y no incluye razonamiento largo (thinking extendido); para tareas que requieran cadenas de razonamiento profundas puede ser insuficiente frente a variantes con modo thinking.
- Riesgo de alucinación: no se han publicado tasas de alucinación en la información disponible.
- Sesgos conocidos: no se han documentado en la información disponible.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe más allá de lo que indique la evaluación.
- Licencia Modified MIT: es necesario revisar los términos exactos del fichero LICENSE del repositorio antes de uso comercial, ya que es una licencia modificada y no MIT estándar.
- El repositorio corresponde a una réplica de terceros (ExclusiveMoviesOfficial) y no al repositorio oficial de Moonshot AI; la propia model card redirige a `moonshotai/Kimi-K2-Instruct-0905` como nueva versión. Para producción conviene usar el repositorio oficial.
- El tamaño del repositorio (1029,2 GB) y los 1T de parámetros implican requisitos de infraestructura muy elevados; no es desplegable en hardware de consumo.
- La model card menciona correcciones recientes en la plantilla de chat y el tokenizer; versiones antiguas de la plantilla podían romper tool calls multi-turno.
- No se han publicado datos de benchmarks completos (SWE-bench aparece truncado) ni requisitos de hardware detallados en la información disponible.

## Enlaces

- Hugging Face (réplica): https://huggingface.co/ExclusiveMoviesOfficial/Kimi-K2-Instruct
- Repositorio oficial recomendado: https://huggingface.co/moonshotai/Kimi-K2-Instruct-0905
- Organización Moonshot AI en Hugging Face: https://huggingface.co/moonshotai
- GitHub del proyecto: https://github.com/moonshotai/Kimi-K2
- Tech blog: https://moonshotai.github.io/Kimi-K2/
- Paper (tech report): https://github.com/MoonshotAI/Kimi-K2/blob/main/tech_report.pdf
- Licencia: https://github.com/moonshotai/Kimi-K2/blob/main/LICENSE
- Chat: https://www.kimi.com
- Homepage: https://www.moonshot.ai
- Twitter: https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
