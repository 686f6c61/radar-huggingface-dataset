# hirundo-io/activationguard-qwen4-35b-a3b-prompt-injection

## Resumen

ActivationGuard Qwen4-35B-A3B Prompt Injection es un modelo derivado de Qwen/Qwen4-35B-A3B, afinado por hirundo-io para funcionar como guardrail especializado en la deteccion de inyeccion de prompts. A diferencia de los clasificadores de seguridad convencionales que operan sobre la salida textual, este modelo se presenta bajo la marca ActivationGuard, lo que sugiere un enfoque basado en el analisis de activaciones internas del transformer para identificar patrones adversariales antes de que se materialicen en la respuesta.

El modelo hereda la arquitectura Mixture-of-Experts del Qwen4-35B-A3B subyacente, con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, lo que lo hace computacionalmente tratable para despliegue en produccion con vLLM. El repositorio ocupa 0,3 GB, un tamano muy inferior al esperado para los pesos completos de un modelo de 35B, lo que indica que probablemente distribuye un adaptador (LoRA u similar) o un subconjunto de pesos especializados para la tarea de guardrail.

Es relevante ahora porque la inyeccion de prompts se ha consolidado como uno de los vectores de ataque mas explotados en sistemas LLM en produccion, y los enfoques basados en activaciones ofrecen potencialmente mayor robustez frente a variantes adversariales que los filtros superficiales. El acceso esta restringido (gated) y la licencia es propietaria (hirundo-activationguard-guard-license), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (heredada de Qwen4-35B-A3B) |
| Parametros totales | 35B (modelo base) |
| Parametros activos | ~3B por token (MoE, modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | hirundo-activationguard-guard-license (propietaria) |
| Formato de pesos | no disponible (repo de 0,3 GB, probablemente adaptador) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts de 35B parametros totales y aproximadamente 3B activos por token. Sobre esta base, hirundo-io ha realizado un afinado especifico para la deteccion de inyeccion de prompts bajo el paraguas tecnico "ActivationGuard". El nombre sugiere que el mecanismo de deteccion no se limita a la capa de texto de entrada, sino que aprovecha las representaciones internas (activaciones) del modelo para clasificar si una entrada contiene un intento de manipulacion del comportamiento del sistema.

No se dispone de informacion publica sobre el volumen de datos de entrenamiento, la composicion del dataset de ataques (familias de inyeccion cubiertas, proporciones de ejemplos benignos frente a maliciosos), ni sobre si se emplearon tecnicas de RLHF, DPO o entrenamiento supervisado clasico. Tampoco se detalla si el afinado congela el modelo base o modifica todas las capas. El tamano del repositorio (0,3 GB) apunta a que se distribuye un adaptador de bajo rango o un conjunto de pesos parciales, no el modelo completo.

## Capacidades

- Deteccion de inyeccion de prompts: clasificacion de entradas que intentan sobrescribir instrucciones del sistema, exfiltrar el prompt de sistema o redirigir el comportamiento del modelo.
- Guardrail de seguridad: funcionamiento como capa de filtrado previa o paralela a un LLM conversacional en produccion.
- Analisis basado en activaciones: la marca ActivationGuard indica inspeccion de estados internos, potencialmente mas robusta ante parafraseos y ofuscaciones que filtros lexicos.
- Despliegue con vLLM: el tag vllm confirma soporte para servir el modelo con ese runtime de inferencia de alto rendimiento.
- Herencia del modelo base: conserva, en principio, las capacidades de Qwen4-35B-A3B, aunque el afinado puede haber degradado el rendimiento general en favor de la tarea de clasificacion.
- Tool calling y agentes: no confirmado especificamente para este derivado; disponible en el modelo base segun su model card.
- Capacidades multilingues: no disponibles para este derivado; dependen del modelo base.

## Casos de uso

- Filtrado de entrada en asistentes conversacionales: el modelo se situa delante del LLM principal para clasificar cada mensaje del usuario y bloquear intentos de inyeccion antes de que lleguen al modelo de generacion, reduciendo la superficie de ataque en produccion.
- Proteccion de agentes autonomos: en pipelines con tool calling, detectar instrucciones inyectadas en contenido recuperado (RAG, correos, paginas web) que intenten forzar al agente a ejecutar acciones no autorizadas.
- Moderacion de contenido generado por usuarios en plataformas: clasificar entradas de usuarios en foros o chats antes de procesarlas con LLM, marcando aquellas que contienen payloads adversariales conocidos.
- Auditoria de seguridad de sistemas LLM: usar el modelo como herramienta de red teaming para evaluar la robustez de un asistente propio frente a familias de ataques de inyeccion.
- Defensa en profundidad en pipelines RAG: analizar documentos recuperados antes de insertarlos en el contexto del modelo principal, ya que la inyeccion indirecta via documentos es un vector frecuente.
- Cumplimiento y trazabilidad: registrar las clasificaciones del guardrail como evidencia de controles de seguridad en auditorias de sistemas de IA desplegados en entornos regulados.
- Investigacion en seguridad de LLM: estudiar la eficacia de la deteccion basada en activaciones comparandola con clasificadores superficiales sobre el mismo corpus de ataques.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para este derivado. Si se carga el modelo base completo en BF16, se requeririan aproximadamente 70 GB; en cuantizacion de 4 bits, alrededor de 18-20 GB. El adaptador de 0,3 GB se suma a los requisitos del modelo base.
- GPU recomendadas: para el modelo base en BF16, A100 80GB o H100; para cuantizacion 4-bit, una RTX 4090 (24 GB) podria ser suficiente para el modelo base, aunque no se confirma para este derivado.
- Cabe en GPU consumer: probablemente si, con el modelo base cuantizado a 4 bits en GPUs de 24 GB, pero no confirmado.
- Opciones de despliegue: vLLM (tag oficial); otras opciones como llama.cpp, Ollama o TGI no estan confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Acceso |
|---|---|---|---|---|---|
| ActivationGuard Qwen4-35B-A3B Prompt Injection | 35B (3B activos) | no disponible | Guardrail basado en activaciones | Propietaria (hirundo) | Gated |
| Llama Guard (Meta) | 8B / variantes | 4K-128K segun version | Clasificador de seguridad textual | Llama Community License | Abierto |
| ShieldGemma (Google) | 2B / 9B / 27B | 8K | Clasificador de seguridad textual | Gemma Terms | Abierto |
| Prompt Guard (Meta) | 86M / 22M | 512 | Clasificador de inyeccion textual | Llama Community License | Abierto |

La comparativa es orientativa: no hay datos publicos de rendimiento de ActivationGuard que permitan una comparacion cuantitativa con Llama Guard, ShieldGemma o Prompt Guard. La principal diferencia es el enfoque basado en activaciones y el mayor tamano del modelo base, frente a clasificadores mas ligeros y de acceso abierto.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita la evaluacion independiente y la reproducibilidad.
- Licencia propietaria: hirundo-activationguard-guard-license condiciona el uso comercial; es imprescindible revisar sus terminos antes de desplegar en produccion.
- Sin benchmarks publicos: no hay evidencia cuantitativa de tasa de deteccion, falsos positivos o robustez frente a ataques novedosos.
- Sesgos desconocidos: no se ha publicado informacion sobre la composicion del dataset de entrenamiento ni sobre sesgos potenciales en la clasificacion.
- Riesgo de alucinacion: si el modelo se usa como generador (heredando el comportamiento del base), persiste el riesgo de respuestas incorrectas; su uso previsto es como clasificador.
- Cobertura de ataques limitada al dataset de entrenamiento: las inyecciones que empleen tecnicas no vistas durante el afinado pueden evadir la deteccion.
- Idiomas no declarados: no se confirma el soporte multilingue del guardrail, lo que puede generar falsos negativos en entradas no inglesas.
- Dependencia del modelo base: cualquier limitacion o actualizacion de Qwen4-35B-A3B afecta al derivado; no se especifica la version exacta del base.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hirundo-io/activationguard-qwen4-35b-a3b-prompt-injection
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organizacion: https://huggingface.co/hirundo-io
