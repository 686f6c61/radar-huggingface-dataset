# HYDRACODEX/Ajax-Router

## Resumen

Ajax Router es un adaptador LoRA de tipo router diseñado por HYDRACODEX para seleccionar las herramientas relevantes que se ofrecen a un modelo mayor, Ajax-9B, dentro del framework Odysseus. En cada paso de una conversación o tarea de agente, el router recibe el catálogo completo de herramientas disponibles (unos 91 en el ecosistema Odysseus) y devuelve las 8 más adecuadas para el contexto actual, reduciendo así el número de definiciones que debe procesar el modelo principal.

El adaptador está construido sobre el modelo base mstrasser/jeff-base, una variante ajustada de Qwen 3.5 0.8B (1,7 GB), y se entrenó con LoRA de rango 16 durante 509 pasos. El repositorio ocupa 0,1 GB e incluye pesos en formato safetensors compatibles con la librería PEFT. Su relevancia práctica radica en que permite mantener catálogos de herramientas grandes sin saturar la ventana de contexto del modelo principal ni incrementar innecesariamente la latencia de selección.

Según la model card, el router acierta en 46 de 48 peticiones cotidianas al elegir entre las 91 herramientas de Odysseus, con un coste de unos 33 ms por decisión en una RTX 4090 D. Existe además un adaptador complementario, ajax-think-router, que decide si el modelo debe activar un modo de razonamiento previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer base (Qwen 3.5 0.8B ajustado) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 0,8B de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Ajax Router es un adaptador LoRA de rango 16 (r=16) entrenado durante 509 pasos sobre mstrasser/jeff-base, una versión ajustada de Qwen 3.5 0.8B. No se trata de un modelo completo, sino de un add-on de 42 MB que se carga junto con el modelo base mediante la librería PEFT. La tarea entrenada es de clasificación y selección: dado un mensaje y un conjunto de definiciones de herramientas, el modelo devuelve un subconjunto de 8 herramientas de entre aproximadamente 91 candidatas.

La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica la arquitectura interna del modelo base más allá de su origen en Qwen 3.5 0.8B. El adaptador complementario ajax-think-router sigue el mismo esquema (42 MB, LoRA sobre la misma base) y se entrenó para una tarea binaria de decisión: determinar si conviene activar un modo de razonamiento antes de responder.

## Capacidades

- Selección de herramientas: elige las 8 más relevantes de un catálogo de 91 herramientas de Odysseus para el contexto del mensaje.
- Enrutado de tool calling: sirve como capa previa al modelo principal Ajax-9B, que recibe solo las definiciones seleccionadas.
- Decisión de razonamiento (en ajax-think-router): determina si el modelo debe activar un modo de pensamiento previo a la respuesta.
- Inferencia de baja latencia: aproximadamente 33 ms por decisión en una RTX 4090 D.
- Integración con Odysseus: se instala y ejecuta de forma automática al lanzar Ajax desde el Cookbook del framework.
- Compatibilidad con PEFT: los adaptadores pueden cargarse sobre el modelo base mediante la librería estándar de Hugging Face.
- Capacidades multilingües: no disponibles (no se especifican idiomas soportados).

## Casos de uso

- Atención al cliente con catálogo amplio de herramientas: el router filtra las 8 herramientas pertinentes de un conjunto de unas 91 antes de que el modelo principal genere la respuesta, reduciendo el tamaño del prompt y el riesgo de confusión entre herramientas.
- Agentes multi-paso en producción: en cada turno de una tarea de agente, el router decide qué herramientas ofrecer, manteniendo el contexto del modelo principal acotado y predecible.
- Integración en pipelines de automatización de soporte: el router permite añadir o retirar herramientas del catálogo sin reentrenar el modelo principal, ya que es el adaptador quien selecciona.
- Control de activación de razonamiento: con ajax-think-router, un sistema puede decidir cuándo activar un modo de razonamiento extendido, ahorrando latencia y coste en consultas simples.
- Despliegue en entornos con restricciones de memoria: al ser un adaptador de 42 MB sobre una base de 1,7 GB, cabe en GPU de consumo y salva la necesidad de cargar un router de mayor tamaño.
- Experimentación con enrutado de herramientas en investigación: el adaptador sirve como referencia reproducible (LoRA r=16, 509 pasos) para estudiar selección de herramientas con modelos base pequeños.

## Benchmarks y rendimiento

| Metrica | Resultado | Detalle |
|---|---|---|
| Acierto en selección de herramientas | 46 de 48 peticiones cotidianas | ajax-router, catálogo de 91 herramientas de Odysseus |
| Acierto en decisión de razonamiento | 138 de 143 mensajes | ajax-think-router |
| Latencia por decisión | ~33 ms | RTX 4090 D |
| Tamaño del adaptador | 42 MB | LoRA r=16, safetensors |
| Pasos de entrenamiento | 509 | ajax-router |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,8B (1,7 GB en precisión original) más el adaptador de 42 MB; con cuantización no especificada, el margen es holgado en GPU de consumo.
- GPU recomendadas: RTX 4090 D (latencia de referencia de ~33 ms por decisión); cualquier GPU con suficiente VRAM para el modelo base debería ser suficiente.
- Cabe en GPU de consumo: sí, el modelo base ocupa 1,7 GB y el adaptador 42 MB.
- Opciones de despliegue: librería PEFT sobre transformers; no se documentan opciones específicas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ~33 ms por decisión en RTX 4090 D; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ajax Router | 0,8B base + LoRA de 42 MB | No disponible | Seleccionar herramientas (top-8 de 91) | Apache 2.0 | Hugging Face (HYDRACODEX/Ajax-Router) |
| ajax-think-router | 0,8B base + LoRA de 42 MB | No disponible | Decidir si activar razonamiento | No disponible | Referenciado en la model card de Ajax Router |
| Ajax-9B | 9B | No disponible | Modelo principal de agentes y tool calling | No disponible | Hugging Face (pewdsiepie/Ajax-9B) |
| Qwen 3.5 0.8B | 0,8B | No disponible | Modelo base generalista | No disponible | Hugging Face (Qwen/Qwen3.5-0.8B) |

No se dispone de datos cuantitativos para compara el rendimiento frente a routers alternativos de terceros.

## Limitaciones y advertencias

- El adaptador está entrenado específicamente para el catálogo de herramientas de Odysseus (unas 91); su rendimiento fuera de ese conjunto no está documentado.
- Las métricas de acierto (46/48 y 138/143) proceden de la model card del autor y no se han verificado de forma independiente.
- No se documenta el idioma o idiomas de entrenamiento ni el comportamiento multilingüe.
- No se especifica la longitud de contexto máxima, lo que dificulta planificar su uso con conversaciones largas.
- Requiere cargar el modelo base mstrasser/jeff-base (1,7 GB) además del adaptador; la latencia total incluye la inferencia del base.
- La licencia Apache 2.0 cubre el adaptador publicado; las condiciones de licencia del modelo base y de Ajax-9B deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de uso en producción.
- La model card referencia rutas de imágenes (`pewdsiepie/Ajax-Router`) distintas del ID del repositorio (`HYDRACODEX/Ajax-Router`), lo que puede indicar un repositorio derivado o replicado.

## Enlaces

- Hugging Face: https://huggingface.co/HYDRACODEX/Ajax-Router
- Modelo base: https://huggingface.co/mstrasser/jeff-base
- Ajax-9B: https://huggingface.co/pewdsiepie/Ajax-9B
- Odysseus: https://github.com/odysseus-dev/odysseus
- Qwen 3.5 0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Jeff (código del modelo base): https://github.com/firelex/jeff
