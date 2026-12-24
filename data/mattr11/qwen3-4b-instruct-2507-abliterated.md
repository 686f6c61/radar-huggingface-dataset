# mattr11/Qwen3-4B-Instruct-2507-abliterated

## Resumen

Qwen3-4B-Instruct-2507-abliterated es una version modificada del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por el usuario mattr11 en Hugging Face. La modificacion consiste en un proceso de "abliteration": se elimina la direccion de rechazo (refusal direction) mediante ortogonalizacion, de modo que el modelo deja de negarse a responder peticiones que el modelo base rechazaria. El proceso se realizo con la herramienta Heretic y un ajuste de hiperparametros con Optuna.

El modelo base es un transformer denso de 4.022.468.096 parametros (aproximadamente 4.000 millones), con licencia Apache 2.0, orientado a conversacion instruida. Esta version se distribuye unicamente en formato GGUF cuantizado en Q4_K_M, con un tamano de repositorio de 2,5 GB, lo que permite ejecutarlo en hardware de consumo mediante llama.cpp, Ollama y otros runtimes compatibles con GGUF.

Su relevancia es acotada pero clara: para desarrolladores y researchers que necesitan un modelo pequeno, ligero y sin rechazos para investigacion sobre seguridad, red teaming, analisis de sesgos o generacion de contenido sin filtros en entornos controlados. No es un modelo recomendado para produccion orientada al publico sin una capa de moderacion propia. El autor advierte explicitamente de que el cambio de comportamiento es deliberado y que la responsabilidad del uso recae en quien lo ejecuta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507; no se detallan capas ni dimensiones en la informacion disponible) |
| Parametros totales | 4.022.468.096 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado: `Qwen3-4B-heretic-Q4_K_M.gguf`, 2,5 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y runtimes GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros. La informacion disponible no detalla el numero de capas, dimensiones de atencion, ni la composicion del dataset de entrenamiento original del modelo base; esos datos corresponden a la model card de Qwen y no se reproducen aqui.

La modificacion propia de esta version es la abliteration: se identifica la direccion de rechazo en el espacio de activaciones y se ortogonaliza respecto a ella, eliminando la tendencia del modelo a declinar peticiones. Segun la model card, el proceso se ejecuto con Heretic y un ajuste de hiperparametros mediante Optuna, con 120 trials de busqueda; el mejor trial fue el numero 49, con 0/100 rechazos y una divergencia KL de 12,997 respecto al modelo base. La evaluacion final reporta 0/100 rechazos en el conjunto de evaluacion y 0 rechazos en un "wide refusal gate" de 5.000 prompts, con una KL de 13,02 frente al base. No se indica si hubo entrenamiento adicional, RLHF o DPO tras la abliteration.

La divergencia KL de 13,02 es elevada y sugiere que la modificacion altera de forma sustancial la distribucion de salida del modelo respecto al base, mas alla de una simple eliminacion de rechazos; el autor no cuantifica el impacto en capacidades generales.

## Capacidades

- Generacion de texto y conversacion multi-turno en el estilo instructivo del modelo base.
- Generacion de codigo y tareas de razonamiento heredadas de Qwen3-4B-Instruct-2507 (no se detallan evaluaciones especificas en la informacion disponible).
- Respuestas sin rechazo: el modelo no declina peticiones, incluido contenido que el modelo base rechazaria.
- Compatible con runtimes GGUF (llama.cpp, Ollama, PocketPal y cualquier runtime que cargue GGUF).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no se especifican.
- Modo de pensamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de LLM: el modelo sirve para estudiar como se comporta un sistema sin capa de rechazo, medir la efectividad de tecnicas de jailbreak y evaluar mecanismos de moderacion externos sobre un modelo que ya no se autoprotege.
- Red teaming y evaluacion de guardrails: permite probar clasificadores de contenido, filtros de salida y sistemas de moderacion frente a un generador que no aplica rechazos propios, en entornos aislados y con supervision.
- Analisis de sesgos y contenido sensible en investigacion academica: util para generar corpus que exploren respuestas del modelo a temas controvertidos, siempre en el marco de estudios eticos aprobados.
- Prototipado local en equipos de consumo: al ser un GGUF Q4_K_M de 2,5 GB, puede ejecutarse en portatiles y equipos con GPU consumer mediante Ollama o llama.cpp para experimentos rapidos sin conexion.
- Generacion de ficcion o guiones sin filtros editoriales automaticos: el modelo no rechazara contenido narrativo controvertido, lo que puede interesar a escritores que quieren evitar negativas del modelo en borradores.
- Evaluacion comparativa de abliteration: permite medir la perdida de capacidades frente al Qwen3-4B-Instruct-2507 original, usando la KL reportada y evaluaciones propias sobre tareas estandar.
- Despliegue en entornos air-gapped: el formato GGUF y el tamano reducido facilitan la ejecucion local en maquinas sin acceso a red, con control total sobre los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta metricas del proceso de abliteration:

| Metrica | Valor |
|---|---|
| Rechazos en evaluacion post-abliteration | 0/100 |
| Rechazos en wide refusal gate | 0/5000 prompts |
| Divergencia KL frente al modelo base | 13,02 |
| Mejor trial de busqueda (Optuna) | #49 de 120 (0/100 rechazos, KL 12,997) |

## Requisitos de hardware

- VRAM estimada para inferencia: el unico archivo publicado es un GGUF Q4_K_M de 2,5 GB, que requiere aproximadamente 3-4 GB de memoria para cargar pesos y KV cache con contexto moderado.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM, como RTX 3060, RTX 4060, RTX 4070 o superiores. En GPUs de datacenter (A100, H100) funciona sin problema, aunque el modelo es muy pequeno para aprovecharlas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer reciente con al menos 4 GB de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, PocketPal y cualquier runtime compatible con GGUF. No hay pesos safetensors publicados, por lo que vLLM y TGI no son opciones directas con los archivos disponibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-abliterated (este) | ~4,0 B | No disponible | Apache 2.0 | GGUF Q4_K_M | Sin rechazos; KL 13,02 frente al base |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4,0 B | No disponible | Apache 2.0 | safetensors y GGUF (segun repo oficial) | Modelo original con comportamiento de rechazo estandar |
| Otras versiones abliterated de Qwen3-4B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada para comparar |

La comparativa mas directa es con el modelo base: misma arquitectura y mismo numero de parametros, pero con comportamiento de rechazo eliminado y una divergencia KL elevada que probablemente reduce la fidelidad respecto al original en tareas generales. No se dispone de datos sobre otras alternativas abliterated de la misma familia en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de rechazos: el modelo respondera a peticiones que el base rechazaria, incluido contenido sensible o potencialmente danino. Requiere moderacion externa obligatoria si se expone a usuarios.
- Divergencia KL de 13,02 frente al modelo base: indica cambios sustanciales en la distribucion de salida, con posible degradacion de capacidades generales no cuantificada.
- Riesgo de alucinacion: inherente a modelos de 4.000 millones de parametros; no se han publicado evaluaciones de fidelidad factual.
- Idiomas soportados no disponibles: no se puede garantizar un buen rendimiento multilingue sin evaluacion propia.
- Longitud de contexto no disponible: se desconoce la ventana efectiva maxima del GGUF publicado.
- Licencia Apache 2.0: permite uso comercial, pero el autor advierte de que la responsabilidad del uso recae en el operador; conviene revisar implicaciones legales segun jurisdiccion.
- Unico archivo Q4_K_M: no hay opciones de cuantizacion mayores (Q8, FP16) ni safetensors, lo que limita el ajuste fino o el despliegue en servidores de alto rendimiento.
- Procedencia y trazabilidad: el repositorio tiene 342 descargas y 0 likes en el momento de la consulta; el proceso de abliteration no esta acompanado de un paper ni de una evaluacion exhaustiva de capacidades, lo que reduce la confianza en entornos criticos.
- No se recomienda su uso en produccion orientada al publico sin una capa de moderacion robusta y revision legal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mattr11/Qwen3-4B-Instruct-2507-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
