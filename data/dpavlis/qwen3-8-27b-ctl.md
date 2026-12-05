# dpavlis/Qwen3.8-27B-CTL

## Resumen

Qwen3.8-27B-CTL es un ajuste fino del modelo Qwen/Qwen3.8-27B desarrollado por el usuario dpavlis, especializado en CTL2, el lenguaje de transformación propietario de CloverDX (CloverDX Transformation Language). CloverDX es una plataforma comercial de integración de datos cuyo motor de transformaciones se implementa en CTL2; este modelo cubre la generación de código CTL2 a partir de descripciones de tareas y metadatos de registros, la explicación del lenguaje y sus funciones integradas, la revisión de código y la corrección guiada por mensajes de error del compilador.

El checkpoint es un ajuste completo en bf16 (sin adaptadores en tiempo de servicio) con 26.895.998.464 parámetros, construido sobre una arquitectura híbrida tipo Qwen3.5 que conserva la torre de visión del modelo base aunque se entrenó y evaluó solo con texto. La licencia es Apache 2.0 y el idioma declarado es exclusivamente inglés.

Su relevancia es de nicho pero clara: no existe una oferta amplia de modelos abiertos competentes en lenguajes DSL propietarios de ETL, y este modelo reporta un 0.93 de acierto en primera pasada en tareas de generación de código de dominio nuevo, con un 0.94 tras el bucle de compilación y reintento, medido ejecutando el código en un servidor CloverDX real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (arquitectura Qwen3.5, con capas Mamba; incluye torre de visión heredada del base) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 16.384 tokens en la configuración de servicio recomendada (`--max-model-len 16384`) |
| Tipos de cuantizacion | bf16 (checkpoint principal); FP8 (variante separada dpavlis/Qwen3.8-27B-CTL-FP8) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer híbrido de la familia Qwen3.5 que combina atención con capas de estado (Mamba), lo que se deduce del aviso del autor sobre los bloques de caché Mamba de esta arquitectura híbrida. El checkpoint conserva los pesos de la torre de visión del modelo base para que cargue con su misma arquitectura, pero el entrenamiento y la evaluación fueron exclusivamente de texto. El resultado es un checkpoint bf16 completo con todo fusionado en los pesos: no requiere adaptador en inferencia.

El entrenamiento se organizó en tres etapas. Primero, un SFT con LoRA sobre el dataset dpavlis/ctl_lora_sft_data, mezclando ejemplos de solo respuesta con trazas de razonamiento. Segundo, un DPO con LoRA sobre los pares de preferencia del mismo dataset, dirigido a corregir funciones inventadas, hábitos de Java y Python, contratos de componentes erróneos y creencias falsas sobre el lenguaje. Tercero, una destilación de contexto on-policy en la que el modelo aprende, sobre sus propias muestras, a comportarse como lo hace cuando las reglas de CTL2 y las guías de revisión están en el prompt; la última ronda entrenó la revisión de código con una mezcla de código defectuoso y limpio, lo que redujo las falsas alarmas. Los hechos sobre CTL2 presentes en los datos y en el system prompt se verificaron contra el compilador CTL y un servidor CloverDX en vivo.

## Capacidades

- Generación de código CTL2 para componentes de transformación de CloverDX (Reformat, Rollup, Denormalizer, Normalizer, joiners, DataGenerator, Partition y otros) a partir de una descripción de tarea y metadatos de registros.
- Explicación del lenguaje CTL2, de sus funciones integradas y de los contratos de los componentes.
- Revisión de código CTL2 con hallazgos reportados como líneas `[ERROR]` y `[WARNING]`.
- Corrección de código a partir de mensajes de error de compilación o de ejecución.
- Modo de razonamiento activable mediante `chat_template_kwargs` con `enable_thinking: true` y `reasoning_effort: medium`; el autor indica que sin razonamiento el modelo es notablemente más débil en generación y genera muchas más falsas alarmas en revisión.
- Uso de un system prompt extenso y verbatim como parte de la configuración desplegada: reglas de palabras reservadas, sintaxis de expresiones regulares y escapes de cadena, manejo de excepciones, acumuladores de Rollup, transform DataIntersection, análisis estricto de fechas y aritmética de días sobre fechas UTC.
- Integración en bucle de compilación y reintento: el mensaje de error se devuelve como siguiente turno de usuario, con hasta dos reintentos.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- Tool calling, function calling y razonamiento multi-paso genérico: no disponibles como capacidades declaradas por el autor.

## Casos de uso

- Generación de transformaciones Reformat en proyectos de integración de datos: el modelo recibe la descripción de la tarea y los metadatos de los campos de entrada y produce el código CTL2 del componente, que después se valida en el compilador antes de desplegarse en el grafo de CloverDX.
- Análisis y conversión de tipos en pipelines ETL: por ejemplo, interpretar cadenas con formato contable como `$(1,250.00)` y convertirlas a campos decimales, una tarea que el propio autor usa como ejemplo de petición y que el modelo resuelve dentro de un Reformat.
- Revisión automática de código CTL2 en revisión de pull requests o en un paso de CI: el modelo reporta hallazgos como líneas `[ERROR]` y `[WARNING]`, con una tasa de aproximadamente 0.95 de defectos encontrados sobre código con defectos confirmados por el servidor y casi ninguna falsa alarma sobre código limpio.
- Corrección automática guiada por errores del compilador: integrar el modelo en un bucle que compile el código generado, capture el mensaje de error y lo devuelva como siguiente turno, con hasta dos reintentos, lo que eleva el acierto del 0.93 al 0.94 en las evaluaciones internas.
- Asistente de documentación y formación interna sobre CloverDX: el modelo explica la semántica de CTL2, sus funciones integradas y los contratos de los componentes, útil para equipos que incorporan desarrolladores nuevos a la plataforma.
- Migración o modernización de lógica de transformación: dado que el modelo conoce los acumuladores de Rollup, las reglas de análisis de fechas y la aritmética de días sobre UTC, puede ayudar a reescribir transformaciones heredadas con semántica de fechas y agregaciones delicada.
- Generación de código para componentes menos habituales siempre que se incluya su descripción en el prompt: el autor advierte que los componentes raros (por ejemplo, los de control de trabajos como GetJobInput, SetJobOutput o ExecuteScript) son débiles sin esa descripción.

## Benchmarks y rendimiento

Las mediciones son internas del autor. El código generado se ejecutó en un servidor CloverDX y se puntuó por si producía las filas de salida esperadas, no mediante un juez LLM.

| Prueba | Resultado |
|---|---|
| Generación de código en tareas de dominio nuevo (tareas reescritas, distintas de los prompts de entrenamiento), con razonamiento activado | 0.93 de acierto en el primer intento; 0.94 tras el bucle de compilación y reintento |
| Revisión de código limpio conocido, con razonamiento activado | casi ninguna falsa alarma `[ERROR]` |
| Revisión de código con defectos plantados y confirmados por el servidor, con razonamiento activado | aproximadamente 0.95 de los defectos encontrados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Los pesos en bf16 ocupan aproximadamente 51 GB, por lo que el modelo necesita una GPU de 80 GB o más, o paralelismo tensorial entre varias GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con paralelismo tensorial; no se especifican modelos concretos de consumo.
- En GPU de consumo: no disponible. Con 27.000 millones de parámetros y ~51 GB en bf16, no cabe en tarjetas de 24 GB sin cuantización, y el autor solo publica una variante FP8 (aproximadamente la mitad de tamaño), no una GGUF.
- Despliegue recomendado: vLLM con `--dtype bfloat16 --max-model-len 16384 --max-num-seqs 64 --enable-prefix-caching`. Es obligatorio fijar `--max-num-seqs` de forma explícita: el valor por defecto de vLLM (1024) excede los bloques de caché Mamba de esta arquitectura híbrida y el servidor se niega a arrancar; todas las evaluaciones se hicieron con 64.
- Configuración de petición: system prompt completo y verbatim, razonamiento activado con `reasoning_effort: medium`, temperatura 0.4, top_p 0.95, top_k 20 y máximo de 16.384 tokens.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dpavlis/Qwen3.8-27B-CTL | 26.900 M | 16.384 tokens (config. recomendada) | CTL2 de CloverDX (generación, revisión y corrección) | Apache 2.0 | Hugging Face, 116 descargas |
| dpavlis/Qwen3.8-27B-CTL-FP8 | no disponible (mitad de tamaño que el bf16) | no disponible | CTL2 de CloverDX, misma evaluación que la versión bf16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | 27.000 M (base) | no disponible | Propósito general, multimodal (incluye visión) | no disponible en la información proporcionada | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos especializados en lenguajes DSL de ETL en la información proporcionada.

## Limitaciones y advertencias

- Ámbito restringido a CTL2: conoce los grafos de CloverDX como contexto para CTL, pero no está entrenado para diseñar grafos completos ni para escribir XML de componentes.
- Componentes poco frecuentes y sus contratos (por ejemplo, componentes de control de trabajos como GetJobInput, SetJobOutput o ExecuteScript) son débiles si no se incluye una descripción del componente en el prompt.
- Como cualquier modelo de código, puede producir código que compila y se ejecuta pero no hace lo solicitado; el autor recomienda probar el código generado con datos reales antes de usarlo.
- El razonamiento debe estar activado: sin él, el modelo es notablemente peor en generación de código y marca código limpio como incorrecto con mucha más frecuencia.
- El system prompt no es decorativo: forma parte de la configuración desplegada y debe enviarse verbatim, tanto para generación como para revisión; omitirlo degrada el cumplimiento de las reglas de CTL2.
- Idioma: solo inglés declarado; no hay soporte multilingüe documentado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el DPO se dirigió específicamente a reducir funciones inventadas y creencias falsas sobre el lenguaje, pero no se documenta una tasa residual de alucinación.
- Licencia Apache 2.0, que permite uso comercial; conviene verificar igualmente las condiciones de la licencia del modelo base Qwen/Qwen3.8-27B, no detalladas en la información disponible.
- El checkpoint incluye pesos de la torre de visión aunque no se entrenó con imágenes; no debe asumirse capacidad visual utilizable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dpavlis/Qwen3.8-27B-CTL
- Variante FP8: https://huggingface.co/dpavlis/Qwen3.8-27B-CTL-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de SFT: https://huggingface.co/datasets/dpavlis/ctl_lora_sft_data
- System prompt del repositorio: https://huggingface.co/dpavlis/Qwen3.8-27B-CTL/blob/main/system_prompt.txt
