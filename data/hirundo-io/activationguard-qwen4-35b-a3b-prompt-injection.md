# hirundo-io/activationguard-qwen4-35b-a3b-prompt-injection

## Resumen

ActivationGuard Qwen4 35B-A3B Prompt Injection es un modelo guardrail publicado por hirundo-io, derivado mediante fine-tuning de Qwen/Qwen4-35B-A3B, disenado especificamente para detectar intentos de prompt injection en entradas de usuario. El modelo pertenece a la familia "ActivationGuard", orientada a seguridad y filtrado de contenido malicioso en pipelines de LLM, y se distribuye bajo una licencia propia denominada hirundo-activationguard-guard-license con acceso restringido en Hugging Face.

El modelo se apoya en el backbone Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que permite inferencia con un coste computacional cercano al de un modelo de 3B pese a su tamano total. Su proposito es actuar como capa de proteccion intermedia entre las entradas del usuario y un LLM generativo, clasificando o etiquetando texto sospechoso de manipular instrucciones del sistema.

Es relevante ahora porque los despliegues de agentes y aplicaciones con tool calling amplian la superficie de ataque de prompt injection, y los guardrails especializados basados en modelos abiertos ofrecen una alternativa auditable frente a APIs cerradas de moderacion. El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere pesos cuantizados o adaptadores, aunque la informacion disponible no detalla el formato exacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (segun el identificador del modelo base) |
| Parametros activos | A3B, aproximadamente 3B activos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | hirundo-activationguard-guard-license (acceso restringido) |
| Formato de pesos | no disponible (repo de 0,1 GB, posiblemente cuantizado o adaptadores) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del backbone Qwen/Qwen4-35B-A3B, un transformer con capas MoE en las que solo una fraccion de los expertos se activa por token. Sobre esa base, hirundo-io aplica un fine-tuning orientado a la tarea de deteccion de prompt injection, segun indican los tags del repositorio (activationguard, prompt-injection, guardrail, safety). No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas del proceso de ajuste.

El tag "activationguard" sugiere que el enfoque podria apoyarse en el analisis de activaciones internas del modelo para clasificar entradas maliciosas, aunque la informacion disponible no confirma el mecanismo exacto ni si se combina con clasificacion a nivel de salida. Tampoco se detalla si el modelo devuelve una etiqueta binaria, una puntuacion de riesgo o una explicacion textual.

## Capacidades

- Deteccion de prompt injection: clasificacion de entradas de usuario que intentan sobrescribir, ignorar o manipular instrucciones del sistema.
- Uso como guardrail: pensado para intercalarse entre el usuario y un LLM generativo en pipelines de produccion.
- Compatibilidad con vLLM: el tag "vllm" indica soporte previsto para despliegue con el motor de inferencia vLLM.
- Clasificacion de seguridad: orientado a tareas de safety y moderacion, segun los tags del repositorio.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas soportados.

## Casos de uso

- Filtrado de entradas en chatbots de atencion al cliente: el modelo se situa delante del LLM principal para bloquear mensajes que intenten extraer el prompt del sistema o forzar comportamientos no permitidos antes de que lleguen al generador.
- Proteccion de agentes con tool calling: en pipelines donde el LLM puede invocar funciones externas, el guardrail analiza la entrada del usuario para detectar instrucciones que induzcan llamadas no autorizadas a herramientas.
- Moderacion en aplicaciones RAG: antes de recuperar documentos o construir el prompt aumentado, el modelo clasifica la consulta del usuario y descarta intentos de injection que podrian contaminar el contexto recuperado.
- Capa de seguridad en APIs internas de LLM: integrado como microservicio con vLLM, el modelo actua como pre-filtro para todas las peticiones entrantes, registrando y bloqueando patrones maliciosos.
- Evaluacion de datasets y red teaming: el modelo puede usarse para etiquetar automaticamente corpus de prompts y construir conjuntos de datos de ataques para auditorias de seguridad.
- Proteccion de asistentes de codigo: en entornos donde el asistente lee issues, commits o documentacion externa, el guardrail detecta instrucciones maliciosas embebidas en ese contenido antes de que el LLM las procese.
- Cumplimiento y auditoria: como modelo abierto con licencia propia, permite a equipos de seguridad inspeccionar el comportamiento del filtro y adaptarlo a politicas internas sin depender de APIs cerradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 35B parametros totales y aproximadamente 3B activos, una cuantizacion en 4 bits requeriria del orden de 18-20 GB solo para pesos, aunque el repo de 0,1 GB sugiere que la distribucion podria ser un adaptador o una version muy comprimida; no se confirma.
- GPU recomendadas: no disponible. Por tamano del backbone, serian razonables A100 40/80 GB, H100 o configuraciones multi-GPU consumer, pero no hay datos oficiales.
- Cabe en consumer GPU: no confirmado; con cuantizacion agresiva y offloading podria ser viable en GPUs de 24 GB, pero es una estimacion no verificada.
- Opciones de despliegue: vLLM (segun el tag del repositorio); otras opciones como llama.cpp, Ollama o TGI no estan confirmadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ActivationGuard Qwen4 35B-A3B Prompt Injection | 35B totales / ~3B activos | no disponible | Guardrail de prompt injection | hirundo-activationguard-guard-license | Gated en Hugging Face |
| Llama Guard (familia) | 8B / 70B segun version | no disponible en esta ficha | Guardrail de seguridad general | Llama Community License | Abierto con registro |
| ShieldGemma | 2B / 9B / 27B | no disponible en esta ficha | Moderacion de contenido | Gemma Terms | Abierto con aceptacion |
| WildGuard | 7B | no disponible en esta ficha | Moderacion e injection | Licencia abierta | Abierto |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo de hirundo-io para contrastar con estas alternativas, y las cifras de contexto y benchmarks de los modelos comparados no se han verificado en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se ha publicado informacion sobre sesgos del modelo o de su dataset de ajuste.
- Riesgo de alucinacion: no evaluado; al ser un modelo derivado de un LLM generativo, podria producir clasificaciones erroneas o explicaciones inventadas si se le pide justificar sus decisiones.
- Limitaciones de contexto o idioma: no disponibles; se desconoce la ventana de contexto efectiva y los idiomas cubiertos por el ajuste.
- Restricciones de licencia: la licencia hirundo-activationguard-guard-license no es una licencia abierta estandar; el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. Es imprescindible revisar los terminos antes de cualquier uso comercial.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado benchmarks; no hay evidencia publica de su eficacia en entornos reales.
- Formato de pesos incierto: el tamano de 0,1 GB para un backbone de 35B sugiere que el repositorio podria contener solo adaptadores o una version cuantizada, lo que condiciona el proceso de carga y despliegue.
- Dependencia del modelo base: el rendimiento del guardrail esta ligado a Qwen4-35B-A3B, cuyas condiciones de uso y disponibilidad deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/hirundo-io/activationguard-qwen4-35b-a3b-prompt-injection
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del autor: no disponible
- Paper o blog tecnico: no disponible
- Demo: no disponible
