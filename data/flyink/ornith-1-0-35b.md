# flyink/Ornith-1.0-35B

## Resumen

Ornith-1.0-35B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por flyink (con documentación y licencia asociadas a deepreinforce-ai) y publicado en Hugging Face bajo licencia MIT. Forma parte de la familia Ornith-1.0, una colección de modelos orientados a "agentic coding" (agentes de programación) disponible en variantes de 9B denso, 31B denso, 35B MoE y 397B MoE, según indica la model card. El modelo está construido sobre la arquitectura `qwen3_5_moe` (etiqueta de arquitectura en Hugging Face) y se presenta como un modelo multimodal de tipo image-text-to-text, es decir, con capacidad declarada de entrada de imagen y texto.

Su relevancia radica en dos aspectos: por un lado, la model card declara resultados de vanguardia en benchmarks de agentes de programación (Terminal-Bench 2.1, SWE-bench Verified, SWE-bench Pro) frente a modelos comparables de tamaño similar; por otro, introduce un marco de entrenamiento "self-improving" basado en aprendizaje por refuerzo que optimiza conjuntamente el andamiaje (scaffold) de la trayectoria de solución y la solución resultante. El repositorio ocupa 70,2 GB y el recuento de parámetros no está verificado; la model card no detalla el número de parámetros activos ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), etiqueta de arquitectura `qwen3_5_moe`; multimodal image-text-to-text |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado en Hugging Face) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) identificada en Hugging Face con la etiqueta `qwen3_5_moe`, lo que indica que el modelo se construye sobre la familia Qwen 3.5. La model card confirma que la familia Ornith-1.0 se post-entrena sobre Gemma 4 y Qwen 3.5, y que la variante de 35B es la "lightweight member" diseñada para despliegue eficiente en una sola GPU. Se declara también capacidad multimodal de tipo image-text-to-text, aunque no se detallan los componentes de visión ni cómo se integran en el transformer.

En cuanto al entrenamiento, la model card describe un marco "self-improving" basado en aprendizaje por refuerzo (RL) en el que el modelo aprende a generar no solo las trayectorias de solución (rollouts) sino también el andamiaje (scaffold) que las impulsa. Al optimizar conjuntamente el scaffold y la solución resultante, el modelo descubre mejores trayectorias de búsqueda y produce soluciones de mayor calidad. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional y razonamiento en el contexto de tareas de programación.
- Agentes de programación autónomos: la model card destaca rendimiento en Terminal-Bench 2.1 (entornos de terminal), SWE-bench (resolución de issues reales) y NL2Repo (generación de repositorios a partir de lenguaje natural).
- Capacidad multimodal declarada de image-text-to-text (entrada de imagen y texto), aunque no se detallan tareas concretas de visión.
- Generación y edición de código en el contexto de agentes multi-paso.
- Uso de andamiaje (scaffold) generado por el propio modelo como parte del proceso de resolución, según el marco de entrenamiento descrito.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas no están listados en Hugging Face).
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Resolución automática de issues en repositorios: el modelo puede recibir una descripción de bug o feature request y generar un parche que se evalúa contra la suite de tests del repositorio, aprovechando su rendimiento declarado en SWE-bench Verified (75,6) y SWE-bench Pro (50,4).
- Agentes de terminal y automatización de operaciones: con 64,2 en Terminal-Bench 2.1 (Terminus-2), el modelo es adecuado para tareas de línea de comandos multi-paso, como configuración de entornos, depuración de builds o gestión de ficheros.
- Generación de proyectos completos desde especificaciones en lenguaje natural: la model card cita NL2Repo como benchmark objetivo, por lo que el modelo puede emplearse para crear esqueletos de repositorio, ficheros de configuración y código inicial a partir de una descripción.
- Integración en pipelines de CI/CD como agente de revisión y corrección: el modelo puede analizar fallos de tests y proponer cambios, con la ventaja de su licencia MIT, que elimina restricciones regionales y facilita el despliegue en infraestructura propia.
- Despliegue en una sola GPU para equipos pequeños: al ser la variante ligera de la familia (35B MoE), está pensado para entornos con una única GPU, lo que permite uso en estaciones de trabajo o servidores modestos.
- Asistente de programación multimodal: gracias a su capacidad image-text-to-text declarada, podría emplearse para interpretar capturas de pantalla de errores o diagramas junto con texto, aunque la model card no detalla el rendimiento en tareas de visión.
- Investigación en entrenamiento con RL autorreferencial: el marco self-improving descrito (optimización conjunta de scaffold y solución) es un caso de uso relevante para investigadores que quieran reproducir o extender el método.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con los siguientes resultados (los valores de los modelos comparables se toman tal cual aparecen en la model card):

| Benchmark | Ornith-1.0-35B | Qwen3.5-35B | Qwen3.6-35B | Gemma4-31B | Qwen3.5-397B |
|---|---|---|---|---|---|
| Terminal-Bench 2.1 (Terminus-2) | 64,2 | 41,4 | 52,5 | 42,1 | 53,5 |
| Terminal-Bench 2.1 (Claude Code) | 62,8 | 38,9 | 49,2 | - | 48,6 |
| SWE-bench Verified | 75,6 | 70 | 73,4 | 52 | 76,4 |
| SWE-bench Pro | 50,4 | 44,6 | 49,5 | 35,7 | 51,6 |
| SWE-bench Multilingual | no disponible (tabla truncada) | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 70,2 GB en safetensors, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible. La model card indica que el modelo está diseñado para despliegue eficiente en una sola GPU, sin especificar modelos concretos.
- ¿Cabe en GPU de consumo? No disponible; no se proporcionan datos de cuantización ni de requisitos de memoria.
- Opciones de despliegue: la librería declarada es transformers y el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Terminal-Bench 2.1 (Terminus-2) | Licencia |
|---|---|---|---|---|---|
| Ornith-1.0-35B | 35B MoE (no verificado) | no disponible | 75,6 | 64,2 | MIT |
| Qwen3.5-35B | 35B (según nombre) | no disponible | 70 | 41,4 | no disponible en la información |
| Qwen3.6-35B | 35B (según nombre) | no disponible | 73,4 | 52,5 | no disponible en la información |
| Gemma4-31B | 31B (según nombre) | no disponible | 52 | 42,1 | no disponible en la información |
| Qwen3.5-397B | 397B (según nombre) | no disponible | 76,4 | 53,5 | no disponible en la información |

Ornith-1.0-35B supera a los modelos de tamaño comparable en los benchmarks de agentes de programación reportados y se acerca al modelo de 397B en SWE-bench Verified. Los datos de contexto y licencia de los comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; en tareas de generación de código, el modelo puede producir APIs o dependencias inexistentes, por lo que conviene validar con tests.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide evaluar su idoneidad para conversaciones largas o entornos multilingües.
- Restricciones de licencia: licencia MIT, sin restricciones regionales según la model card; el enlace de licencia apunta al repositorio `deepreinforce-ai/Ornith-1.0-35B`.
- Caveats para producción: el recuento de parámetros no está verificado en Hugging Face; no se publican datos de cuantización, VRAM ni latencia; el modelo tiene 44 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada; la tabla de benchmarks está truncada y faltan resultados de SWE-bench Multilingual y de benchmarks generales.
- La model card menciona etiquetas think en el contexto del formato de razonamiento, pero no se detalla su funcionamiento ni su compatibilidad con distintos servidores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/flyink/Ornith-1.0-35B
- Blog de Ornith: https://deep-reinforce.com/ornith.html
- Licencia (enlace referenciado en la model card): https://huggingface.co/deepreinforce-ai/Ornith-1.0-35B/blob/main/LICENSE
