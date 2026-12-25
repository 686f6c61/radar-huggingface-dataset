# badhon1234/vibetwin-shared-v1

## Resumen
VibeTwin (shared advisor v1) es un modelo experimental de generacion de texto derivado de Qwen3-4B-Instruct-2507 y publicado por el usuario badhon1234. Su proposito es sugerir respuestas breves cuando un agente de programacion solicita confirmacion o informacion al desarrollador. Se distribuye como un unico archivo GGUF cuantizado a Q4_K_M (2,5 GB) y esta pensado para ejecutarse localmente con llama.cpp dentro de la herramienta AgentDeck.

El modelo se obtuvo mediante fine-tuning QLoRA sobre tan solo 1.232 mensajes cortos escritos por el autor mientras dirigia agentes de codigo, con filtrado previo de mensajes que contenian datos personales, credenciales, informacion financiera o laboral. Se trata de una adaptacion muy acotada: el objetivo no es ser un asistente general, sino proponer borradores de respuesta que el usuario revisa y envia manualmente.

Su relevancia practica es limitada y su evaluacion publicada es modesta: el autor indica que acierta la categoria de respuesta un 25% de las veces (igual que predecir siempre la categoria mas frecuente) y un 47% en el subconjunto de preguntas del agente (tambien equivalente a la linea base). Debe considerarse un prototipo de investigacion sobre automatizacion de interacciones humanas con agentes, no una herramienta de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-4B-Instruct-2507 (no disponible el detalle fino de capas/attention) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); el fine-tuning QLoRA uso cuantizacion de 4 bits para entrenar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorio de 2,5 GB con el archivo vibetwin-shared-v1-q4_k_m.gguf |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (4,02 B parametros, licencia Apache 2.0) y ha sido modificado mediante QLoRA fine-tuning sobre un conjunto propio de 1.232 mensajes cortos redactados por el autor al dirigir agentes de programacion. Posteriormente se fusionaron los adaptadores y se cuantizo a GGUF Q4_K_M. Los mensajes que contenian nombres, contactos, credenciales de acceso, asuntos economicos o profesionales fueron excluidos del dataset.

No se documentan datos sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, la duracion del entrenamiento, hiperparametros ni si hubo etapas de RLHF o DPO adicionales. Tampoco se describe ninguna innovacion tecnica propia: el modelo hereda la arquitectura y el entrenamiento del base de Qwen y solo anade la adaptacion de dominio descrita.

## Capacidades
- Generacion de texto conversacional breve en ingles, orientada a sugerir respuestas a un agente de codigo.
- Sugerencias de respuesta del tipo "si", "no", aclaraciones o peticiones de informacion en flujos de desarrollo.
- Uso integrado en el flujo de la herramienta AgentDeck, que descarga el modelo y lo ejecuta localmente con llama.cpp.
- Compatible con endpoints (tag endpoints_compatible) para despliegue en infraestructura de inferencia standard.
- Sin soporte documentado de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue no disponible: solo ingles segun la model card.

## Casos de uso
- Borradores de respuesta en desarrollo asistido: cuando un agente de programacion pregunta al usuario si desea aplicar un cambio, el modelo propone una respuesta corta que el usuario revisa y envia. Solo es adecuado si el usuario valida manualmente cada propuesta.
- Prototipos de interaccion humano-agente: servir como banco de pruebas para investigar como un modelo pequeno puede ahorrar pulsaciones al dirigir agentes de codigo, con evaluacion cuidadosa por su baja precision.
- Ejecucion local sin GPU dedicada: el archivo GGUF Q4_K_M de 2,5 GB y ~3,3 GB de memoria en ejecucion permite probarlo en un portatil con llama.cpp y sin cloud.
- Integracion en pipelines de IDE/CLI de desarrollo: siempre que la salida del modelo se muestre como sugerencia editable y nunca se transmita automaticamente al agente.
- Experimentos academicos sobre fine-tuning de bajo rango (QLoRA) con datos propios y pequenos, como referencia reproducible de un caso extremo.
- Evaluacion comparativa de cuantizacion Q4_K_M en modelos de 4 B: estudiar la degradacion frente al modelo base Qwen3-4B-Instruct-2507 en tareas de texto corto.
- No recomendado como asistente general, chatbot, generacion de codigo autonoma ni gestion sin supervision de operaciones destructivas.

## Benchmarks y rendimiento
El autor publica una autoevaluacion cualitativa (no tablas de benchmarks estandar) sobre situaciones no vistas:

| Evaluacion | Resultado | Referencia del autor |
|---|---|---|
| Acierto de tipo de respuesta (60 casos) | 25 % | Igual que predecir siempre la clase mas comun |
| Acierto en preguntas del agente (15 casos) | 47 % | Igual que adivinar la clase mas comun |

No se han publicado resultados de benchmarks como MMLU, HumanEval, GSM8K ni equivalentes en la informacion disponible. La model card subraya que el rendimiento debe considerarse modesto y propio de un borrador rapido.

## Requisitos de hardware
- VRAM/memoria para inferencia: aproximadamente 3,3 GB de memoria al ejecutar el archivo Q4_K_M de 2,5 GB.
- GPU recomendadas: no se especifican; por tamano puede ejecutarse en GPUs consumer con 4 GB o mas de VRAM, como RTX 3050 6 GB, RTX 3060, RTX 4060 o superiores. No requiere A100/H100.
- Cabe en GPUs consumer: si, en cualquier GPU con al menos 4 GB de VRAM; tambien en CPU con llama.cpp y RAM suficiente.
- Opciones de despliegue: llama.cpp (via AgentDeck o directamente) y servicios compatibles con endpoints/gruf; no se documenta soporte especifico en vLLM, TGI, Ollama ni transformers por el formato GGUF, aunque puede convertirse.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| badhon1234/vibetwin-shared-v1 | 4,02 B | No disponible | Autoevaluacion 25 %/47 % (linea base) | Apache 2.0 | GGUF Q4_K_M, 2,5 GB |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02 B | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, safetensors y GGUF comunitarios |
| Otros asistentes Qwen3-4B fine-tuned | ~4 B | No disponible | No disponible | Apache 2.0 o variable | Variable, no verificado en esta ficha |

La unica comparacion directa posible es con su modelo base Qwen3-4B-Instruct-2507. VibeTwin especializa el modelo base en un dominio muy estrecho (respuestas a agentes de codigo) con una evaluacion propia equivalente a la linea base trivial; el modelo base, pese a carecer de fine-tuning de dominio, conserva capacidades generales, multilinguales y de razonamiento mucho mas amplias. No se dispone de modelos comparables publicados con la misma tarea y formato para una comparativa adicional.

## Limitaciones y advertencias
- Sesgo de aquiescencia: el modelo tiende a decir "si", incluso a peticiones destructivas como borrar datos. La model card advierte que AgentDeck mitiga esto con comprobaciones en codigo, pero fuera de esa aplicacion el modelo no tiene ninguna proteccion.
- Riesgo de alucinacion en datos sensibles: cuando se le pide un login o un dato personal, inventa una respuesta. Esas respuestas no son reales y no deben usarse.
- Nunca debe responder automaticamente a un agente sin validacion humana previa (leer y pulsar Enter manualmente).
- Rendimiento practico equiparable a la linea base trivial (25 % y 47 % en las evaluaciones publicadas); no es fiable como asistente autonomo.
- Entrenado solo con 1.232 mensajes en ingles, con un dataset pequeno y filtrado; el dominio de aplicacion es muy limitado.
- Idioma unico: ingles. No se documenta capacidad multilingue.
- Longitud de contexto no especificada; no se recomienda usar para conversaciones largas ni tareas de razonamiento extendido.
- Licencia Apache 2.0: permite uso comercial segun los terminos de esa licencia, pero el proyecto se auto-declara experimental y sin garantias de rendimiento.
- Repositorio con 0 descargas y creado el 2026-12-24: no existe comunidad ni soporte, y no se recomienda su adopcion en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/badhon1234/vibetwin-shared-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Herramienta AgentDeck (VibeFlow): https://vibeflow.tech
