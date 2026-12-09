# AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, un transformer de arquitectura mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta versión, publicada por AmbreAi, elimina la capa de rechazo del modelo base y lo empaqueta en cuantización IQ2_XS con el objetivo de que quepa en aproximadamente 23 GB de almacenamiento y pueda ejecutarse en CPU con un consumo de memoria contenido.

El interés de esta ficha radica en su perfil de despliegue: al tratarse de un MoE con unos 3.000 millones de parámetros activos por token, el coste computacional de inferencia es muy inferior al que sugiere su tamaño total de 35.000 millones, lo que permite ejecutarlo en hardware de consumo o en servidores sin GPU dedicada. El autor reporta un pico de RSS de 13,9 GB a 4096 tokens en CPU.

La versión está orientada a uso conversacional y de generación de código en inglés y francés, sin telemetría ni dependencia de API externa, y se distribuye bajo licencia Apache 2.0. El repositorio incluye un Modelfile para Ollama y se publica como derivado cuantizado del modelo base de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS con imatrix (unica publicada en el repo); se menciona IQ2_XXS como referencia comparativa |
| Idiomas soportados | Ingles, frances |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos en la que, por cada token, solo se activa un subconjunto de los parámetros totales, resultando en unos 3.000 millones de parámetros activos sobre un total de 35.000 millones. Esta configuración reduce el coste de cómputo por token y permite que la inferencia sea viable en CPU con requisitos de memoria moderados, tal como reporta el autor con un pico de RSS de 13,9 GB a 4096 tokens.

La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron fases de RLHF o DPO en el modelo base. La modificación introducida por AmbreAi consiste en la eliminación de la capa de rechazo del modelo original y su posterior cuantización a IQ2_XS mediante imatrix, una técnica que preserva mejor la calidad en cuantizaciones de baja precisión al calibrar los pesos con información de la matriz de importancia. El autor reporta una puntuación del 79,8 % en la evaluación incluida, frente al 76,8 % de IQ2_XXS.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y francés.
- Generación y reescritura de código, según se indica en la model card.
- Respuesta a preguntas generales y explicaciones técnicas (el ejemplo de la model card es la diferencia entre TCP y UDP).
- Funcionamiento sin conexión, sin telemetría, sin cuenta ni clave de API.
- Ejecución en CPU mediante llama.cpp y en Ollama mediante el Modelfile incluido.
- Comportamiento sin capa de rechazo (uncensored), lo que implica que no aplica filtros de contenido del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional local en inglés y francés: el modelo puede gestionar diálogos multi-turno en un equipo de sobremesa sin GPU, gracias a sus aproximadamente 3.000 millones de parámetros activos y a un consumo de memoria de unos 13,9 GB a 4096 tokens en CPU.
- Generación y reescritura de código en entornos sin conectividad: al ejecutarse íntegramente en local con llama.cpp u Ollama, encaja en estaciones de trabajo aisladas o con requisitos de confidencialidad estrictos.
- Prototipado rápido de aplicaciones de chat: el Modelfile incluido permite crear una instancia en Ollama con un solo comando, lo que facilita pruebas de concepto sin infraestructura de servidor.
- Procesamiento de texto por lotes en CPU: la relación entre parámetros totales y activos hace que el coste por token sea bajo, adecuado para tareas de resumen o transformación de textos en servidores sin acelerador.
- Despliegue en entornos con recursos limitados: la cuantización IQ2_XS permite cargar el modelo en máquinas con alrededor de 16 GB de RAM, sin necesidad de GPU dedicada.
- Investigación sobre alineación y filtros de contenido: al tratarse de una variante sin capa de rechazo, sirve para estudiar el comportamiento del modelo base frente a su versión modificada en tareas de evaluación de seguridad.
- Uso educativo y experimentación con arquitecturas MoE: permite observar en local el comportamiento de un modelo de mezcla de expertos de 35B totales con solo 3B activos.

## Benchmarks y rendimiento

| Evaluacion | IQ2_XS (este modelo) | IQ2_XXS (referencia) |
|---|---|---|
| Eval incluida por el autor | 79,8 % | 76,8 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento es la evaluación interna incluida en el repositorio, cuya metodología no se detalla.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma directa, ya que el modelo está pensado para CPU; el autor reporta un pico de RSS de 13,9 GB a 4096 tokens.
- Almacenamiento: el repositorio ocupa 24,2 GB y el archivo GGUF IQ2_XS se sitúa en torno a 23 GB.
- RAM recomendada: al menos 16 GB para cargar el modelo con margen; 24 GB o más para contextos largos o ejecución concurrente.
- GPU recomendadas: no disponibles en la información proporcionada; el autor no documenta despliegue en GPU.
- ¿Cabe en GPU de consumo? No hay datos que lo confirmen; por tamaño de archivo (unos 23 GB) no cabría en GPUs con 8, 12 o 16 GB de VRAM sin offloading parcial.
- Opciones de despliegue: llama.cpp (`llama-cli`) y Ollama (mediante el Modelfile incluido). No se documentan vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles; solo se indica que, al activar unos 3.000 millones de parámetros por token, la ejecución en CPU es más rápida de lo que sugiere el tamaño total del modelo.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Idiomas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B / 3B aprox. | no disponible | IQ2_XS, IQ2_XXS | Apache 2.0 | en, fr |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B aprox. | no disponible | pesos originales | Apache 2.0 (segun este repo) | no disponible |
| Otras variantes uncensored de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada. La comparación se limita a la relación con el modelo base y a la diferencia de cuantización reportada por el autor (79,8 % frente a 76,8 %).

## Limitaciones y advertencias

- Al tratarse de una variante sin capa de rechazo, el modelo no aplica los filtros de contenido del modelo base; esto puede dar lugar a respuestas inapropiadas, ofensivas o potencialmente dañinas sin advertencia.
- La cuantización IQ2_XS es de muy baja precisión (2 bits efectivos por peso), lo que degrada la calidad respecto a los pesos originales; el propio autor reporta una puntuación de evaluación interna del 79,8 %, sin metodología detallada.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de tasa de alucinación; en cuantizaciones agresivas este riesgo suele aumentar.
- Idiomas limitados a inglés y francés; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Longitud de contexto no documentada; no se puede garantizar el comportamiento en conversaciones o documentos largos.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento explícito; no deben asumirse en producción.
- La licencia Apache 2.0 permite uso comercial, pero el usuario es responsable del contenido generado y del cumplimiento normativo en su jurisdicción.
- El modelo se distribuye sin garantías del autor y sin telemetría; no hay soporte oficial ni canal de incidencias documentado.
- La fecha de creación del repositorio (diciembre de 2026) y el nombre del modelo base deben verificarse contra las fuentes oficiales de Qwen antes de su uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentación de llama.cpp: https://github.com/ggerganov/llama.cpp
- Documentación de Ollama: https://ollama.com
- Paper, blog o demo del modelo base: no disponible en la información proporcionada.
