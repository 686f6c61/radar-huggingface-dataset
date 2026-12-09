# hirundo-io/activationguard-glm-5.3-pi-cyber

## Resumen

ActivationGuard GLM-5.3 PI-Cyber es un modelo guardrail derivado de zai-org/GLM-5.3 mediante ajuste fino, publicado por hirundo-io. Su proposito no es la generacion generalista, sino la clasificacion y deteccion de dos familias de riesgo concretas: intentos de prompt injection y peticiones orientadas a uso malicioso en el ambito de ciberseguridad (cyber-misuse). Se distribuye como un modelo de seguridad autonomo que se situa delante o en paralelo de un LLM principal para filtrar entradas y salidas.

El modelo hereda la base arquitectonica de GLM-5.3, un transformer de gran escala desarrollado por Zhipu AI (organizacion zai-org), y se ha especializado mediante entrenamiento supervisado sobre el checkpoint base. El repositorio ocupa 0,2 GB, lo que sugiere pesos en precision reducida (probablemente cuantizacion de 8 o 4 bits) o un subconjunto de capas, aunque esta informacion no se detalla en la model card publica.

Es relevante ahora porque los despliegues de agentes y pipelines con tool calling exponen superficies de ataque nuevas (inyeccion indirecta via documentos, instrucciones maliciosas en contexto recuperado), y un guardrail dedicado y ligero permite aplicar defensas en linea sin penalizar la latencia del modelo principal. El acceso es restringido (gated) y la licencia es propia, lo que condiciona su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de zai-org/GLM-5.3 (detalle exacto no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el tamano del repo, 0,2 GB, sugiere pesos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | hirundo-activationguard-guard-license (licencia propia, acceso gated) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo parte del checkpoint zai-org/GLM-5.3 y se ha ajustado mediante fine-tuning supervisado para una tarea de clasificacion de seguridad binaria o multiclase (prompt injection y cyber-misuse). La informacion publica no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El nombre "ActivationGuard" sugiere que el ajuste podria apoyarse en senales internas de activacion del modelo base en lugar de unicamente en la salida textual, pero este extremo no se confirma en la informacion disponible.

No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. Tampoco se detalla si el entrenamiento congela capas del modelo base o ajusta la totalidad de los pesos.

## Capacidades

- Deteccion de prompt injection: clasificacion de entradas que intentan secuestrar instrucciones del sistema, incluida inyeccion directa e indirecta.
- Deteccion de cyber-misuse: identificacion de peticiones orientadas a explotacion de vulnerabilidades, malware, evasion o reconocimiento ofensivo.
- Filtrado como guardrail: pensado para ejecutarse antes (input guard) o despues (output guard) de un LLM principal.
- Integracion en servidores de inferencia: los tags incluyen vllm y sglang, lo que indica compatibilidad prevista con esos motores.
- Capacidades generales de generacion, razonamiento, codigo o vision: no disponibles como capacidades declaradas; el modelo esta especializado en seguridad.
- Soporte de tool calling y agentes: no disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Filtrado de entrada en atencion al cliente automatizada: el guardrail se ejecuta sobre cada mensaje del usuario antes de pasarlo al LLM conversacional, bloqueando intentos de manipulacion del prompt de sistema en conversaciones multi-turno.
- Proteccion de pipelines RAG: se clasifican los fragmentos recuperados de documentos externos antes de insertarlos en el contexto del modelo principal, mitigando inyeccion indirecta a traves de contenido envenenado.
- Defensa en agentes con tool calling: se valida cada instruccion y cada llamada a herramienta propuesta por el agente para detectar secuestros que intenten redirigir acciones hacia operaciones no autorizadas.
- Moderacion de asistentes de ciberseguridad: en plataformas que ofrecen ayuda defensiva (analisis de logs, hardening, respuesta a incidentes), el modelo separa consultas legitimas de peticiones de explotacion.
- Gate de salida en APIs publicas: se ejecuta como segunda barrera sobre la respuesta del LLM principal para bloquear contenido ofensivo generado por error o por manipulacion previa.
- Evaluacion de red teaming: se emplea como clasificador de referencia para medir la tasa de exito de ataques de prompt injection en suites de pruebas internas antes de desplegar un modelo.
- Cumplimiento y auditoria: registro de clasificaciones del guardrail como evidencia de controles de seguridad en revisiones de gobernanza de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio de 0,2 GB sugiere que los pesos caben en GPUs de consumo (8-16 GB) si se mantiene la cuantizacion publicada.
- GPU recomendadas: no disponibles; por tamano de repo, una RTX 4090 o RTX 3090 seria suficiente para inferencia en una sola GPU, aunque no se confirma.
- GPU de consumo: probablemente si, dado el tamano del artefacto, pero sin datos oficiales.
- Despliegue: los tags indican soporte previsto para vLLM y SGLang; llama.cpp u Ollama no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| ActivationGuard GLM-5.3 PI-Cyber | GLM-5.3 | Prompt injection + cyber-misuse | no disponible | Propia (guard license) | Gated |
| Llama Guard (Meta) | Llama | Moderacion general de contenido | no disponible en esta ficha | Llama Community License | Abierto |
| ShieldGemma (Google) | Gemma | Moderacion de contenido | no disponible en esta ficha | Gemma Terms | Abierto |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a categoria, base y regimen de licencia.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que impide descarga automatizada en CI/CD sin gestion de tokens y aprobacion previa.
- Licencia propia no estandar: la hirundo-activationguard-guard-license debe revisarse antes de cualquier uso comercial; no se garantiza permiso de redistribucion ni de uso en productos de terceros.
- Cero adopcion publica: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de calidad ni de robustez frente a ataques adversariales.
- Especializacion estrecha: cubre prompt injection y cyber-misuse; no sustituye a un moderador general de contenido (toxicidad, PII, sesgos).
- Riesgo de falsos positivos en dominios tecnicos: consultas legitimas de seguridad ofensiva autorizada (pentesting, CTF) pueden clasificarse como cyber-misuse.
- Riesgo de falsos negativos: los ataques ofuscados o multimodales pueden evadir un clasificador basado en texto.
- Idiomas: no declarados; el rendimiento fuera del ingles es incierto.
- Sin benchmarks publicados: no es posible estimar precision, recall ni latencia frente a alternativas establecidas.
- Dependencia del modelo base: hereda los sesgos y limitaciones de GLM-5.3, cuyo detalle no se documenta en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hirundo-io/activationguard-glm-5.3-pi-cyber
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Organizacion del autor: https://huggingface.co/hirundo-io
