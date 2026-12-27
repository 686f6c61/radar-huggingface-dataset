# ExclusiveMoviesOfficial/Kimi-K2-Instruct

## Resumen

Kimi-K2-Instruct es un modelo de lenguaje de tipo mixture-of-experts (MoE) publicado originalmente por Moonshot AI, con 1 billón (1T) de parámetros totales y 32B de parámetros activos por token. Este repositorio concreto es una réplica subida por el usuario ExclusiveMoviesOfficial (identificador `ExclusiveMoviesOfficial/Kimi-K2-Instruct`), con licencia declarada `proprietary-exclusive-movies-ltd` y un `new_version` que remite a `moonshotai/Kimi-K2-Instruct-0905`.

El modelo está orientado a uso agéntico: tool calling, razonamiento multiturno y resolución autónoma de problemas, con una ventana de contexto de 128K tokens, 61 capas, atención MLA y 384 expertos (8 seleccionados por token más 1 compartido). Su relevancia radica en que combina escala de 1T parámetros con un coste de inferencia equivalente a un modelo de 32B activos, lo que lo hace viable en despliegues de servidor con cuantización.

El repositorio pesa 1029,2 GB e incluye pesos en safetensors con formato fp8 y código personalizado (`custom_code`), lo que obliga a confiar en el código remoto para cargarlo. Al tratarse de una copia no oficial con licencia propietaria, conviene verificar su procedencia antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención MLA |
| Parametros totales | 1T (1.026.408.235.864 según metadatos del Hub) |
| Parametros activos | 32B |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | fp8 (formato nativo del repositorio); no se detallan otras cuantizaciones en la información disponible |
| Idiomas soportados | no disponible |
| Licencia | proprietary-exclusive-movies-ltd (declarada como "other" en el campo `license`) |
| Formato de pesos | safetensors (precisión fp8), repo de 1029,2 GB |

Parámetros internos adicionales recogidos en la model card: 61 capas (1 densa), dimensión oculta de atención 7168, dimensión oculta MoE de 2048 por experto, 64 cabezas de atención, 384 expertos, 8 expertos seleccionados por token, 1 experto compartido, vocabulario de 160K y función de activación SwiGLU.

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo mixture-of-experts con atención Multi-head Latent Attention (MLA), 61 capas (de las cuales solo una es densa) y 384 expertos de los que se activan 8 por token, más un experto compartido. La dimensión oculta de atención es 7168, la de cada experto MoE es 2048 y el vocabulario tiene 160K entradas. Según la model card original, el modelo se preentrenó sobre 15,5 billones de tokens sin inestabilidad de entrenamiento declarada.

La innovación técnica destacada es el optimizador MuonClip, una adaptación del optimizador Muon a gran escala con técnicas novedosas para resolver inestabilidades numéricas. La variante Instruct es un modelo postentrenado de "reflex-grade", sin modo de razonamiento largo, pensado para chat de uso general y flujos agénticos. No se detallan en la información disponible la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de uso general.
- Razonamiento y resolución de problemas autónoma (uso agéntico).
- Generación de código y resolución de problemas de programación, con resultados publicados en LiveCodeBench v6, OJBench, MultiPL-E y SWE.
- Tool calling / function calling, incluido el soporte del campo `name` en mensajes y la corrección de un bug que rompía las llamadas a herramientas multiturno.
- Razonamiento de varios pasos y flujos agénticos.
- Plantilla de chat robusta y tokenizador actualizado para codificar tokens especiales como `[EOS]` a su id.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento explícito: no; la model card describe Kimi-K2-Instruct como un modelo "sin pensamiento largo".

## Casos de uso

- Agentes de programación autónomos: el modelo puede recibir un repositorio y una tarea, planificar cambios, editar ficheros y ejecutar pruebas mediante tool calling; su ventana de 128K permite cargar contexto de varios ficheros a la vez.
- Asistentes de código integrados en entornos de desarrollo: como modelo Instruct sin razonamiento largo, responde con latencia acotada y encaja en sustituciones directas de otros modelos de chat en extensiones tipo Copilot.
- Pipelines de atención al cliente multiturno: la ventana de 128K y el soporte de mensajes con nombre permiten mantener historiales largos y distinguir usuarios o canales en una misma conversación.
- Automatización de tareas administrativas mediante function calling: el modelo puede invocar APIs internas (gestión de pedidos, base de datos, CRM) con esquemas de herramientas y encadenar varias llamadas en un mismo flujo.
- Evaluación y mejora de código en CI/CD: dado un diff o un fallo de test, el modelo propone parches; su buen resultado en SWE-bench-like tareas (según la tabla de evaluación truncada en la model card) lo hace adecuado para revisión sugerida de pull requests.
- Investigación sobre optimizadores a gran escala y arquitecturas MoE: el modelo base y el Instruct son punto de referencia para estudiar el comportamiento de MuonClip a 1T parámetros.
- Resolución de problemas matemáticos o de programación competitiva en modo batch: los resultados de OJBench y LiveCodeBench indican utilidad para generar soluciones candidatas que luego se validan con tests.

## Benchmarks y rendimiento

Resultados de la variante Instruct recogidos en la model card (la tabla está truncada en las primeras filas):

| Benchmark | Métrica | Kimi K2 Instruct | DeepSeek-V3-0324 | Qwen3-235B-A22B (non-thinking) | Claude Sonnet 4 (sin extended thinking) | Claude Opus 4 (sin extended thinking) | GPT-4.1 | Gemini 2.5 Flash Preview (05-20) |
|---|---|---|---|---|---|---|---|---|
| LiveCodeBench v6 | Pass@1 | 53,7 | 46,9 | 37,0 | 48,5 | 47,4 | 44,7 | 44,7 |
| OJBench | Pass@1 | 27,1 | 24,0 | 11,3 | 15,3 | 19,6 | 19,5 | 19,5 |
| MultiPL-E | Pass@1 | 85,7 | 83,1 | 78,2 | 88,6 | 89,6 | 86,7 | 85,6 |

La model card menciona un benchmark SWE adicional, pero su contenido no aparece completo en la información disponible. No se han publicado en la información proporcionada resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 1T parámetros totales y 1029,2 GB en fp8, la inferencia exige un nodo con memoria distribuida, no una sola GPU.
- GPU recomendadas: no disponible; por la escala (1T parámetros, fp8) cabe esperar nodos multi-GPU de clase H100 o superior, pero no se detalla en la información disponible.
- Compatibilidad con consumer GPU: no; el tamaño del repositorio (1029,2 GB) y los parámetros activos de 32B con 384 expertos hacen inviable una GPU de consumo.
- Opciones de despliegue: el repo usa la librería `transformers` con `custom_code` y tiene tag `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | LiveCodeBench v6 (Pass@1) | OJBench (Pass@1) | MultiPL-E (Pass@1) |
|---|---|---|---|---|---|---|---|
| Kimi K2 Instruct (esta copia) | 1T | 32B | 128K | proprietary-exclusive-movies-ltd (copia no oficial) | 53,7 | 27,1 | 85,7 |
| DeepSeek-V3-0324 | no disponible en la información | no disponible | no disponible | no disponible en la información | 46,9 | 24,0 | 83,1 |
| Qwen3-235B-A22B (non-thinking) | 235B | 22B | no disponible | no disponible en la información | 37,0 | 11,3 | 78,2 |
| Claude Sonnet 4 (sin extended thinking) | no disponible | no disponible | no disponible | propietaria | 48,5 | 15,3 | 88,6 |

Los datos de contexto, licencia y parámetros de los modelos comparados no se recogen en la información proporcionada; solo se dispone de los números de benchmarks de la tabla de evaluación de la model card.

## Limitaciones y advertencias

- Licencia: la copia está etiquetada como `proprietary-exclusive-movies-ltd`, lo que restringe el uso comercial sin autorización explícita del propietario; el repositorio original, `moonshotai/Kimi-K2-Instruct`, usa una licencia Modified MIT según la model card.
- Procedencia: es un repositorio subido por un usuario no oficial (`ExclusiveMoviesOfficial`), no por Moonshot AI. No hay garantía de que los pesos coincidan bit a bit con los originales.
- Código personalizado: el tag `custom_code` implica que `trust_remote_code=True` ejecutaría código arbitrario del publicador; hay que auditar ese código antes de cargarlo.
- Modelo sin razonamiento largo: la model card lo describe como "reflex-grade", sin pensamiento extendido; para tareas que requieran cadenas de razonamiento largas puede ser superado por variantes con modo thinking.
- Idiomas: la información disponible no detalla los idiomas soportados, por lo que no se puede garantizar calidad fuera del inglés.
- Sesgos y alucinaciones: no hay datos publicados en la información disponible; como cualquier LLM de gran escala, existe riesgo de alucinación y sesgos de los datos de entrenamiento.
- Infraestructura: el repositorio de 1029,2 GB exige almacenamiento y ancho de banda considerables; la inferencia requiere despliegue multi-GPU.
- Contexto de 128K: aunque la ventana está declarada, no se aportan resultados de benchmarks de contexto largo que validen el rendimiento efectivo a esa longitud.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Kimi-K2-Instruct
- Repositorio original (según `new_version`): https://huggingface.co/moonshotai/Kimi-K2-Instruct-0905
- Organización Moonshot AI en Hugging Face: https://huggingface.co/moonshotai
- GitHub del proyecto: https://github.com/moonshotai/Kimi-K2
- Paper técnico: https://github.com/MoonshotAI/Kimi-K2/blob/main/tech_report.pdf
- Blog técnico: https://moonshotai.github.io/Kimi-K2/
- Web de Moonshot AI: https://www.moonshot.ai
- Chat: https://www.kimi.com
- Licencia en GitHub: https://github.com/moonshotai/Kimi-K2/blob/main/LICENSE
- Twitter: https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
