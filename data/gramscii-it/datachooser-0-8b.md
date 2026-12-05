# Gramscii-IT/DataChooser-0.8B

## Resumen

DataChooser-0.8B es un adaptador LoRA de rango 16 sobre el modelo base Qwen3.5-0.8B, desarrollado por Gramscii-IT, que resuelve una tarea muy concreta dentro de los pipelines de datos abiertos: tomar las decisiones que una petición de datos deja abiertas. Concretamente, dado un listado numerado de conjuntos de datos devuelto por un buscador de catálogo (incluidas tablas de portales municipales), el modelo elige cuáles responden a la petición o indica `- none` si ninguno lo hace; además, para un paso concreto de una petición, selecciona los valores de una dimensión (clase de edad, territorio, indicador, unidad) entre los que ofrece el conjunto de datos. El modelo nunca escribe cifras: solo devuelve números de opción, uno por línea, ordenados de mejor a peor, y el motor que lo invoca se encarga de recuperar los datos.

La relevancia del modelo está en su planteamiento de destilación de decisiones: cada prompt de entrenamiento fue generado por el propio motor y respondido por dos modelos mayores de familias distintas, conservándose únicamente los casos en que ambos coincidieron. Esto produce un pequeño modelo de lenguaje (SLM) especializado, con solo 10,8 millones de parámetros reales en safetensors (el adaptador LoRA), pensado para ejecutarse junto a otros adaptadores hermanos (reparación semántica, selector de herramientas, traducción y lector de filtros) sobre el mismo base cuantizado a Q8_0.

El modelo está orientado a un uso muy específico en el dominio de datos estadísticos abiertos, con soporte para italiano e inglés, licencia Apache 2.0 y distribución en formato GGUF para llama.cpp. No es un modelo de propósito general: es un componente de un motor de consulta de datos que delega en él la selección estructurada de opciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 16) sobre transformer Qwen3.5-0.8B |
| Parametros totales | 10.822.656 (adaptador; el base Qwen3.5-0.8B no se incluye en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens en las evaluaciones; el prompt completo debe caber en la ventana (listados largos pueden superar 32.768 tokens) |
| Tipos de cuantizacion | Adaptador en F16 (GGUF); el base se sirve en Q8_0 |
| Idiomas soportados | italiano (it), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA F16, 21.671.008 bytes); base en GGUF Q8_0 |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3.5-0.8B, un transformer denso de la familia Qwen3.5, mediante LoRA de rango 16 y alpha 16 en bf16, con una tasa de aprendizaje de 2e-4, una época, 1.915 actualizaciones con batch 16 y cálculo de pérdida únicamente sobre la respuesta. El entrenamiento se realizó con Unsloth sobre el clúster Leonardo (CINECA). La tarea es de selección estructurada: la entrada es un mensaje de usuario que contiene la petición, qué se está eligiendo y una lista numerada de opciones (sin mensaje de sistema), y la salida es una lista de números de opción, uno por línea, o `- none`.

El conjunto de entrenamiento consta de 30.638 prompts (14.946 en italiano y 15.692 en inglés), con 3.472 adicionales reservados para validación. De ellos, 20.208 eligen entre los conjuntos de datos que devolvió una búsqueda de catálogo (incluidas tablas de portales municipales), y 1.134 de esos casos se responden con `none`; los 10.430 restantes eligen los valores de un paso de un conjunto de datos. Cada prompt fue generado por el propio motor y respondido por dos modelos mayores de familias distintas, conservándose solo los casos en que ambos dieron la misma respuesta (los mismos conjuntos en el mismo orden, los mismos valores de un paso, o ninguno). Se incluyeron peticiones que las pruebas de chat del motor identificaron como difíciles: un periodo preguntado frente al más reciente, un nivel territorial, una medida tomada como filtro, o cada miembro de una unión preguntado en lugar de su agregado. Ninguna petición ni conjunto de datos de los casos de evaluación está en el entrenamiento.

## Capacidades

- Selección de conjuntos de datos: dado un listado numerado de conjuntos devuelto por una búsqueda, elige cuáles responden a la petición o indica `- none`.
- Selección de valores de dimensión: para un paso concreto, elige entre los valores ofrecidos por el conjunto de datos (clase de edad, territorio, indicador, unidad).
- Salida estrictamente estructurada: números de opción uno por línea, ordenados de mejor a peor, o `- none`; nunca genera cifras ni texto libre.
- Manejo de listados largos: soporta prompts que superan los 32.768 tokens, con ventana de 65.536 tokens en las evaluaciones.
- Multilingüe limitado: italiano e inglés.
- Integración como adaptador: se carga sobre el base Qwen3.5-0.8B en Q8_0 junto a adaptadores hermanos (reparación, selector de herramientas, traducción, lector de filtros).
- No dispone de tool calling, capacidades de agente autónomo, visión ni audio según la información disponible.

## Casos de uso

- Selección de conjuntos de datos en un motor de datos abiertos: el motor construye una lista numerada con los conjuntos devueltos por una búsqueda de catálogo y el modelo devuelve los índices de los que responden a la petición, o `none` si ninguno lo hace; es adecuado porque su entrenamiento se centra exactamente en esta decisión y en distinguir un conjunto cercano de uno que responde realmente.
- Desambiguación de dimensiones en consultas estadísticas: para un paso de una petición (por ejemplo, una clase de edad o un nivel territorial), el modelo elige entre los valores que ofrece el conjunto de datos, lo que permite al motor construir la consulta final sin ambigüedad.
- Detección de peticiones sin respuesta: cuando ninguno de los conjuntos ofrecidos contiene lo pedido, el modelo responde `none`, lo que evita que el motor recupere datos irrelevantes; útil en pipelines que deben informar al usuario de que no hay datos disponibles.
- Filtrado previo en pipelines de recuperación de datos: el modelo actúa como segunda etapa tras un buscador de catálogo, reduciendo el número de candidatos que el motor debe inspeccionar y acelerando la resolución de la consulta.
- Integración en asistentes de portales de datos municipales: al incluir tablas de portales municipales en el entrenamiento, el modelo puede elegir entre conjuntos de datos de ciudades, adecuado para asistentes que responden preguntas estadísticas sobre territorios concretos.
- Procesamiento por lotes de peticiones en italiano e inglés: con una latencia mediana de 0,5 segundos por elección en un Apple M4 Pro, el modelo puede procesar lotes de peticiones en un servidor llama.cpp con el adaptador cargado, adecuado para tareas de curación o validación de catálogos.
- Componente de un sistema multi-adaptador: junto a los adaptadores hermanos de reparación semántica, selección de herramientas, traducción y lectura de filtros, el modelo cubre una etapa especializada de un motor de consulta de datos abiertos, lo que permite reutilizar un único base Q8_0 para varias tareas.

## Benchmarks y rendimiento

Los resultados son los declarados por el autor en el model-index de la model card; no están verificados de forma independiente.

| Tarea | Casos | Resultado |
|---|---|---|
| El conjunto de datos, con tablas de portales municipales entre las ofertas (respondidos como ambos modelos mayores) | 168 | 63,1 % (106) |
| De los cuales, un conjunto responde (nombrado primero) | 89 | 64 |
| De los cuales, responde una tabla de portal municipal (nombrada primero) | 46 | 35 |
| De los cuales, ninguno responde (respondido `none`) | 79 | 42 |
| El conjunto de datos, peticiones leídas por personas | 32 | 53,1 % (17) |
| Los valores de un paso | 44 | 72,7 % (32) |
| Peticiones cuyos conjuntos ofrecidos no contienen lo pedido (respondidas `none`) | 61 | 43 respondidas `none`, 8 con un conjunto, 10 con un conjunto ya no en catálogo |

Latencia: 0,5 segundos en la mediana por elección en un Apple M4 Pro. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador F16 ocupa unos 21,7 MB; el base Qwen3.5-0.8B en Q8_0 requiere aproximadamente 1 GB, por lo que el conjunto cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no se requiere A100 ni H100. Funciona en CPU y en Apple Silicon (la medición de latencia se hizo en un Apple M4 Pro).
- Cabe en GPU de consumo: sí, en cualquier RTX serie 20 o superior, así como en iGPU y CPU.
- Opciones de despliegue: llama.cpp con `llama-server`, cargando el base Q8_0 y el adaptador con `--lora`, `--jinja`, `-c 65536` y `--no-context-shift`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 0,5 segundos en la mediana por elección en Apple M4 Pro; no se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (adaptadores LoRA especializados en selección de conjuntos de datos sobre Qwen3.5-0.8B) en la información proporcionada. Como referencia del base, el adaptador se ejecuta sobre Qwen3.5-0.8B, pero no se aportan datos comparativos de rendimiento frente a alternativas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DataChooser-0.8B | 10,8 M (adaptador) | 65.536 | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cuando ninguno de los conjuntos ofrecidos responde, el modelo nombra uno en 37 de los 79 casos de tabla y en 9 de las 15 peticiones leídas por personas: tiende a tomar un conjunto cercano por el solicitado.
- Cuando un conjunto responde, dice `none` en 3 de 106 casos y nombra otro en 28.
- Un paso nunca se responde con `none`, porque ningún paso de su entrenamiento lo hace; esto limita su uso en pasos sin valor válido.
- Solo soporta italiano e inglés; no hay evidencia de otros idiomas.
- El modelo no genera cifras ni texto libre: su salida es una lista de índices, por lo que no sirve para otras tareas de generación.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente; además, el conjunto de evaluación se define por acuerdo entre dos modelos mayores, lo que puede introducir sesgo hacia sus respuestas.
- Requiere que el prompt completo quepa en la ventana de contexto; listados largos pueden superar los 32.768 tokens y necesitan la ventana de 65.536 tokens.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- Riesgo de alucinación limitado al formato de salida (índices), pero puede seleccionar opciones incorrectas en listados ambiguos o con conjuntos de datos muy similares.

## Enlaces

- Hugging Face: https://huggingface.co/Gramscii-IT/DataChooser-0.8B
- Base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Base Q8_0 usada por Gramscii: https://huggingface.co/Gramscii-IT/SemanticRepair-0.8B
- Adaptador hermano selector de herramientas: https://huggingface.co/Gramscii-IT/ToolChooser-0.8B
