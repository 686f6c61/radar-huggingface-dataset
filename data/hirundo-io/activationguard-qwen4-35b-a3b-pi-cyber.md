# hirundo-io/activationguard-qwen4-35b-a3b-pi-cyber

## Resumen

ActivationGuard Qwen4 35B A3B PI Cyber es un modelo guardrail especializado en la deteccion de prompt injection y contenido malicioso de tematica ciberseguridad, desarrollado por hirundo-io. Se construye como un fine-tuning de Qwen/Qwen4-35B-A3B, un modelo base de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que le confiere un coste de inferencia cercano al de un modelo de 3B pese a su capacidad representacional de 35B.

La propuesta del modelo es actuar como una capa de seguridad ("guardrail") en pipelines de aplicaciones basadas en LLM: clasifica o filtra entradas y salidas para detectar intentos de inyeccion de prompts, jailbreaks y contenido de ciberseguridad ofensivo. Su relevancia actual radica en que los despliegues agenticos con tool calling y acceso a herramientas externas amplian la superficie de ataque, y un guardrail dedicado y ejecutable en local con vLLM permite mitigar esos riesgos sin depender de APIs de terceros.

El modelo se distribuye con acceso restringido (gated) en Hugging Face, requiere aceptar las condiciones de la licencia `hirundo-activationguard-guard-license` y su repo ocupa 0,2 GB, lo que sugiere pesos en cuantizacion o artefactos ligeros mas que un checkpoint completo en precision nativa. No hay informacion publica sobre idiomas soportados ni sobre el pipeline de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | A3B, aproximadamente 3.000 millones activos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo de 0,2 GB sugiere distribucion cuantizada, sin detalle publicado) |
| Idiomas soportados | no disponible |
| Licencia | hirundo-activationguard-guard-license (licencia propia, acceso restringido) |
| Formato de pesos | no disponible (tags indican compatibilidad con vLLM) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen4-35B-A3B, un transformer con capas de mezcla de expertos dispersa: de los 35B de parametros totales solo se activan aproximadamente 3B por token, lo que reduce el coste computacional de decodificacion manteniendo una capacidad de representacion alta. El tag `activationguard` y el nombre del modelo apuntan a tecnicas de monitorizacion o intervencion sobre activaciones internas para reforzar el comportamiento de guardrail, aunque no se ha publicado documentacion tecnica detallada sobre el mecanismo exacto.

No hay informacion disponible sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o filtrado supervisado especifico. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. Los tags indican que el modelo esta orientado a despliegue con vLLM y que la especializacion cubre dos dominios: prompt injection y ciberseguridad.

## Capacidades

- Deteccion de prompt injection: clasificacion de entradas disenadas para secuestrar instrucciones del sistema o anular restricciones del modelo.
- Deteccion de jailbreaks y contenido de ciberseguridad ofensivo: filtrado de peticiones relacionadas con explotacion, malware o reconocimiento de redes con fines maliciosos.
- Actuacion como guardrail en pipelines: el modelo esta pensado para evaluar prompts y respuestas de otros LLM, no necesariamente como asistente general.
- Compatibilidad con vLLM: el tag `vllm` indica soporte de despliegue de alta concurrencia.
- Herencia del modelo base: al derivar de Qwen4-35B-A3B, conserva las capacidades generales del base (generacion de texto, razonamiento, codigo) aunque el fine-tuning las orienta a la tarea de seguridad.
- Soporte de tool calling y agentes: no disponible explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Proteccion de agentes con tool calling: el modelo se coloca delante del agente para inspeccionar entradas del usuario y detectar instrucciones que intenten invocar herramientas no autorizadas o exfiltrar datos, actuando como filtro previo a la ejecucion.
- Defensa frente a prompt injection indirecta: en aplicaciones RAG o de navegacion web, el modelo evalua el contenido recuperado antes de pasarlo al LLM principal, detectando instrucciones maliciosas embebidas en documentos o paginas.
- Moderacion de contenido de ciberseguridad en plataformas: foros tecnicos, plataformas de bug bounty o comunidades de seguridad pueden usar el modelo para distinguir consultas legítimas de peticiones de explotacion ofensiva.
- Guardrail en pipelines de CI/CD para asistentes de codigo: el modelo revisa prompts y respuestas de copilotos de codigo en busca de intentos de inyeccion o generacion de exploits antes de que lleguen al desarrollador.
- Evaluacion de seguridad de aplicaciones LLM: equipos de red team pueden desplegar el modelo como clasificador de referencia para medir la tasa de exito de sus propios ataques de prompt injection.
- Cumplimiento y auditoria: registro de decisiones de filtrado con un modelo ejecutable en local (via vLLM), lo que evita enviar datos sensibles a APIs externas y facilita requisitos de soberania del dato.
- Filtrado de entrada en chatbots de atencion al cliente: el modelo inspecciona mensajes de usuario antes de que el LLM conversacional los procese, reduciendo el riesgo de manipulacion del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un MoE de 35B totales y ~3B activos, la inferencia en precision BF16 requeriria aproximadamente 70 GB de VRAM (pesos completos), mientras que una cuantizacion de 4 bits reduciria el requisito a unos 18-20 GB; el repo de 0,2 GB sugiere que la distribucion publicada ya esta cuantizada, pero no se detalla el esquema.
- GPU recomendadas: para pesos completos en BF16, A100 80GB, H100 80GB o H200; para cuantizacion 4 bits, una RTX 4090 (24 GB) o A6000 (48 GB) seria suficiente en teoria.
- Cabe en consumer GPU: probablemente si con cuantizacion de 4 bits en GPUs de 24 GB como la RTX 4090, aunque no hay confirmacion oficial.
- Opciones de despliegue: vLLM (explicitamente etiquetado); llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No hay datos publicados de rendimiento ni especificaciones detalladas suficientes para establecer una comparativa rigurosa. Como referencia estructural, se compara con el modelo base y con guardrails genericos de la misma familia:

| Modelo | Parametros | Contexto | Especializacion | Licencia | Acceso |
|---|---|---|---|---|---|
| ActivationGuard Qwen4 35B A3B PI Cyber | 35B totales / ~3B activos | no disponible | Prompt injection y ciberseguridad | hirundo-activationguard-guard-license | Gated |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Proposito general | no disponible en la informacion | Publico (segun el ID) |
| Guardrails genericos basados en clasificadores (p. ej. Llama Guard) | no disponible | no disponible | Moderacion general | no disponible | no disponible |

La comparativa con alternativas concretas queda pendiente de datos publicos de benchmarks y de la licencia del modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un fine-tuning sobre un base general, puede heredar sesgos del modelo Qwen4 subyacente.
- Riesgo de alucinacion: como clasificador de seguridad, puede producir falsos positivos y falsos negativos; no se han publicado tasas de error ni curvas ROC.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados, lo que impide garantizar cobertura multilingue.
- Restricciones de licencia: la licencia `hirundo-activationguard-guard-license` es propia y el acceso es restringido (gated); es imprescindible revisar los terminos antes de cualquier uso comercial o redistribucion.
- Caveat de produccion: el repo ocupa solo 0,2 GB, por lo que la distribucion publicada probablemente no contiene los pesos completos en precision nativa; conviene verificar el formato y la precision antes de planificar el despliegue.
- Dependencia del modelo base: cualquier cambio en la licencia o disponibilidad de Qwen/Qwen4-35B-A3B afecta a este derivado.
- Sin benchmarks publicados: no es posible validar su eficacia frente a ataques reales sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/hirundo-io/activationguard-qwen4-35b-a3b-pi-cyber
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
