# AQ-MedAI/Ichnia

## Resumen

Ichnia-base es un modelo de investigación profunda (deep research) de 35.951.822.704 parámetros totales con arquitectura Mixture of Experts (MoE) que activa aproximadamente 3.000 millones de parámetros por token. Lo desarrolla el Ichnia Project Team de Ant Group y se publica bajo el identificador AQ-MedAI/Ichnia en Hugging Face, con un checkpoint general que excluye los pesos especializados de la variante médica (Ichnia-med).

El modelo está afinado sobre el backbone Qwen/Qwen3.6-35B-A3B y resuelve un problema concreto: investigar preguntas a través de múltiples fuentes, contrastar respuestas candidatas contra evidencia y llevar un registro explícito de lo que queda por verificar. Su ventana de contexto es de 262.144 tokens y el runtime de Ichnia le proporciona herramientas (`search`, `visit`, `find`, `read`, `commit_research_state`) para recuperar páginas, inspeccionar texto almacenado y registrar estado de investigación estructurado.

Es relevante ahora porque los benchmarks publicados por el autor en tareas de navegación y búsqueda profunda son altos (BrowseComp 88,1 %, DeepSearchQA 94,3 % de Macro F1) y porque el modelo se distribuye en BF16 con licencia Apache 2.0, lo que permite evaluarlo en infraestructura propia con vLLM. La evaluación, eso sí, mide el agente completo con las herramientas de Ichnia, no el modelo aislado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), 8 de 256 expertos enrutados por token |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 262.144 tokens (el ejemplo de despliegue local usa 32.768) |
| Tipos de cuantizacion | No disponible (el checkpoint publicado es BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (44 shards, BF16, aproximadamente 72 GB) |

Otros datos del repositorio: tamano del repo 71,9 GB, libreria transformers, pipeline text-generation, modelo base Qwen/Qwen3.6-35B-A3B, dataset de entrenamiento AQ-MedAI/Ichnia-base-dataset, paper arXiv 2612.34550. El repositorio incluye pesos, configuracion, tokenizer, configuracion de processor y chat template.

## Arquitectura y entrenamiento

El backbone es Qwen3.6-35B-A3B, un transformer de arquitectura Mixture of Experts con 256 expertos enrutados de los que se activan 8 por token, lo que da un ratio de activacion bajo (unos 3.000 millones de parametros activos sobre 35.951.822.704 totales). El autor no detalla en la informacion disponible innovaciones adicionales de atencion ni mecanismos de decodificacion especulativa.

El entrenamiento parte del modelo base y afina el modelo completo sobre trayectorias de investigacion, supervisando razonamiento, llamadas a herramientas, actualizaciones de estado y respuestas finales. Despues, un proceso de reinforcement learning asincrono produjo tres variantes desde un mismo punto de partida, cuyos parametros se combinaron mediante una media ponderada para obtener Ichnia-base. El subconjunto de entrenamiento publicado contiene 6.309 trayectorias repartidas en 9.572 segmentos de contexto, ya que una misma investigacion puede abarcar varios segmentos a medida que el agente arrastra evidencia. No se indica en la informacion proporcionada el numero total de tokens de entrenamiento ni la composicion detallada del dataset, ni si hubo fases de RLHF o DPO al margen del RL mencionado.

Un detalle operativo relevante del diseno: el runtime de Ichnia valida, antes de sustituir turnos anteriores por el registro estructurado, que las citas y URLs propuestas en la actualizacion de estado aparezcan realmente en las salidas de las herramientas. El modelo propone las llamadas a herramientas; la aplicacion las ejecuta.

## Capacidades

- Generacion de texto conversacional y razonamiento orientado a investigacion, con soporte de modo de razonamiento configurable en el servidor (parser de razonamiento qwen3).
- Llamada a herramientas (tool calling / function calling), con parser de tool calls qwen3_coder y soporte de eleccion automatica de herramienta en vLLM.
- Uso de agentes con razonamiento multi-paso: el modelo encadena busqueda, apertura de paginas, localizacion de pasajes y lectura de texto almacenado.
- Gestion de estado de investigacion estructurado mediante `commit_research_state`, registrando respuestas candidatas, evidencia a favor y en contra, y preguntas abiertas.
- Verificacion de evidencia y resolucion de conflictos entre fuentes (por ejemplo, distinguir fecha de publicacion de fecha de entrada en vigor).
- Reutilizacion de paginas ya guardadas para verificar un pasaje concreto sin repetir la busqueda.
- Capacidades multilingues limitadas a ingles y chino.
- Capacidad de vision declarada en los tags del repositorio (image-text-to-text), aunque la model card no describe el uso de imagenes ni se publican evaluaciones multimodales.
- No se documentan capacidades de audio en la informacion disponible.

## Casos de uso

- Investigacion web automatizada con citas: el modelo encadena `search`, `visit`, `find` y `read` sobre una ventana de 262.144 tokens, lo que permite mantener en contexto decenas de paginas y verificar un pasaje concreto sin repetir la busqueda. Es adecuado porque su entrenamiento se basa precisamente en trayectorias de investigacion con evidencia.
- Resolucion de preguntas con informacion contradictoria: ante dos avisos con fechas distintas, el modelo identifica el documento decisivo y explica por que prevalece, como muestra el ejemplo de la model card sobre tarifas de transporte. Util para verificacion documental en entornos regulatorios o administrativos.
- Asistentes de busqueda profunda para analistas: con un presupuesto de hasta 300 turnos de investigacion por tarea, el modelo puede descomponer una pregunta amplia en subconsultas y consolidar resultados, un patron que encaja con los resultados publicados en WideSearch (Item F1 Max@4 de 84,0 %).
- Integracion en pipelines de agentes propios: la aplicacion define las herramientas y ejecuta las llamadas que el modelo propone, de modo que se puede conectar a un indice interno, un buscador corporativo o una base documental en lugar de la web abierta.
- Generacion de informes con trazabilidad de fuentes: el registro estructurado de estado conserva que evidencia respalda cada afirmacion y que queda pendiente de verificar, lo que facilita auditar el resultado antes de publicarlo.
- Evaluacion comparativa de agentes de investigacion: al publicarse pesos, dataset de trayectorias y configuracion de servidor vLLM, el modelo sirve como linea base reproducible para medir mejoras en estrategias de recuperacion o de planificacion.
- Despliegue en entornos con datos sensibles: al ser Apache 2.0 y ejecutarse en GPU propias con vLLM, puede operar sobre fuentes internas sin enviar consultas a servicios externos.

## Benchmarks y rendimiento

Los resultados publicados por el autor miden el agente completo con las herramientas de investigacion de Ichnia y un presupuesto de hasta 300 turnos de investigacion por tarea. El propio autor advierte de que los resultados de busqueda, la disponibilidad de las paginas y la configuracion de las herramientas afectan al rendimiento.

| Benchmark | Metrica | Resultado |
|---|---|---|
| BrowseComp | Accuracy | 88,1 % |
| BrowseComp-ZH | Accuracy | 84,8 % |
| Humanity's Last Exam, solo texto y con herramientas | Accuracy | 63,5 % |
| DeepSearchQA | Macro F1 | 94,3 % |
| LiveBrowseComp | Accuracy | 57,6 % |
| WideSearch | Item F1 Max@4 | 84,0 % |

No se han publicado en la informacion disponible resultados de benchmarks clasicos de modelo aislado (MMLU, HumanEval, GSM8K) ni comparaciones directas con modelos alternativos.

## Requisitos de hardware

- El checkpoint publicado es BF16 y ocupa aproximadamente 72 GB en 44 shards de safetensors, por lo que no cabe en una GPU de consumo individual en precision completa.
- El ejemplo oficial de despliegue usa `--tensor-parallel-size 2` con `--dtype bfloat16`, es decir, dos GPU con al menos unos 36 GB de pesos cada una, mas memoria adicional para la cache KV y el runtime. En la practica esto apunta a A100 80 GB, H100 80 GB o aceleradores con memoria equivalente.
- Con `--max-model-len 32768` se reduce el consumo de memoria frente a la ventana completa de 262.144 tokens; el autor recomienda reducir `--max-model-len` o aumentar el tensor parallelism si la memoria es limitada.
- No se documentan en la informacion disponible pesos GGUF ni cuantizaciones oficiales, por lo que no hay datos confirmados de ejecucion en GPU de consumo (RTX 4090, etc.) con llama.cpp u Ollama.
- Opciones de despliegue documentadas: vLLM con una version reciente que soporte `Qwen3_5MoeForConditionalGeneration`, con `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y `--reasoning-parser qwen3`. El repositorio usa la libreria transformers y el pipeline text-generation.
- No se publican datos de latencia ni de throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ichnia-base (AQ-MedAI) | 35.951.822.704 totales, unos 3.000 millones activos (MoE) | 262.144 tokens | Apache 2.0 | Pesos en Hugging Face, safetensors BF16 | Afinado para deep research y tool calling; benchmarks de agente publicados |
| Qwen3.6-35B-A3B (modelo base) | 35B clase A3B (MoE) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face | Backbone del que parte Ichnia; sin las trayectorias de investigacion |
| Ichnia-med | No disponible | No disponible | No disponible | Excluido de esta release | Variante especializada en medicina que el autor menciona pero no incluye |

No se dispone en la informacion proporcionada de datos de benchmarks de los modelos comparables, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Los benchmarks publicados evaluan el agente completo con las herramientas de Ichnia y hasta 300 turnos de investigacion; no son comparables con evaluaciones de modelo aislado y dependen de la calidad del buscador y de la disponibilidad de las paginas.
- El modelo solo propone llamadas a herramientas: sin una aplicacion que defina las herramientas y devuelva sus resultados, las capacidades de investigacion no funcionan.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en citas y URLs: el runtime de Ichnia realiza una comprobacion de que las citas y URLs propuestas aparezcan en las salidas de las herramientas, lo que sugiere que sin esa validacion el modelo puede producir referencias no respaldadas.
- El checkpoint publicado es solo la variante general; los pesos especializados de Ichnia-med no se incluyen en esta release.
- La licencia Apache 2.0 cubre los pesos y archivos del repositorio, pero el dataset de entrenamiento tiene sus propios terminos de publicacion, que deben revisarse por separado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El despliegue en precision BF16 exige memoria de GPU elevada (aproximadamente 72 GB de pesos), lo que restringe el uso a infraestructura con varias GPU o aceleradores de 80 GB.
- La capacidad de vision aparece en los tags del repositorio, pero no se describe ni se evalua en la model card, por lo que no debe asumirse un soporte multimodal robusto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AQ-MedAI/Ichnia
- Archivos del modelo: https://huggingface.co/AQ-MedAI/Ichnia/tree/main
- Licencia: https://huggingface.co/AQ-MedAI/Ichnia/blob/main/LICENSE
- Dataset de trayectorias de entrenamiento: https://huggingface.co/datasets/AQ-MedAI/Ichnia-base-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper: https://arxiv.org/abs/2612.34550
