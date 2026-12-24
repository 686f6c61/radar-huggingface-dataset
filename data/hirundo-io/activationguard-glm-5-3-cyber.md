# hirundo-io/activationguard-glm-5.3-cyber

## Resumen

ActivationGuard GLM-5.3 Cyber es un modelo guardrail desarrollado por hirundo-io, construido como fine-tune de zai-org/GLM-5.3, orientado a la deteccion y mitigacion de usos maliciosos en el ambito de ciberseguridad (cyber-misuse). A diferencia de un modelo generativo generalista, su proposito es actuar como capa de seguridad: evalúa solicitudes y respuestas para bloquear peticiones asociadas a actividades maliciosas, como generacion de exploit, reconocimiento ofensivo o asistencia a ciberataques.

El modelo se distribuye con acceso restringido (gated) en Hugging Face, requiere aceptar condiciones y usa la licencia propietaria hirundo-activationguard-guard-license. Incorpora etiquetas y soporte declarado para despliegue con vLLM y SGLang, lo que indica un enfoque de integracion en pipelines de inferencia de alta concurrencia. La informacion publica disponible es muy limitada: no se detallan parametros, contexto ni idiomas.

Su relevancia radica en la creciente necesidad de guardrails especializados en dominios tecnicos de alto riesgo, donde los filtros genericos de contenido suelen producir demasiados falsos positivos o no detectan peticiones tecnicamente validas pero ofensivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de zai-org/GLM-5.3; arquitectura base no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | hirundo-activationguard-guard-license (licencia propietaria «other»; acceso restringido) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo es un fine-tune de zai-org/GLM-5.3, segun las etiquetas base_model y base_model:finetune del repositorio. No se ha publicado informacion sobre la arquitectura interna, el numero de parametros, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF, DPO o clasificacion supervisada. El nombre «ActivationGuard» sugiere el uso de tecnicas de monitorizacion o intervencion sobre activaciones internas, pero la informacion disponible no permite confirmar el mecanismo exacto de entrenamiento.

Las etiquetas indican compatibilidad declarada con vLLM y SGLang, lo que apunta a un diseno pensado para inferencia en servidor con motores de alto rendimiento. No hay datos publicados sobre tokens de entrenamiento, composicion del corpus, procesos de filtrado de datos ni innovaciones tecnicas concretas.

## Capacidades

- Deteccion de uso malicioso en ambito cibernetico (cyber-misuse): orientado a identificar peticiones y respuestas relacionadas con actividades ofensivas.
- Funcion de guardrail: actua como filtro de seguridad sobre entradas y salidas de otros modelos.
- Integracion en pipelines de inferencia mediante vLLM y SGLang, segun las etiquetas del repositorio.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Filtrado de entrada en plataformas de asistencia a desarrolladores: el modelo se situa delante de un LLM general para bloquear peticiones con intencion ofensiva (explotacion, bypass de controles) antes de que lleguen al generador.
- Proteccion de asistentes de codigo en entornos corporativos: se usa como capa de moderacion sobre prompts y respuestas en herramientas de autocompletado o generacion de codigo, reduciendo el riesgo de que el asistente produzca artefactos maliciosos.
- SOC y triaje de seguridad: integrado en pipelines de analisis de amenazas para clasificar contenido generado o recibido y marcar indicios de cyber-misuse.
- Cumplimiento normativo y auditoria: registro y clasificacion de interacciones en sistemas de IA para demostrar que existen controles frente a usos abusivos.
- Modo de evaluacion de seguridad (red teaming): uso como clasificador de referencia para medir la tasa de fallos de otros modelos ante prompts maliciosos.
- Despliegue como servicio sidecar en arquitecturas de inferencia: con soporte para vLLM y SGLang, puede ejecutarse junto al modelo principal para inspeccionar peticiones sin salir del cluster.
- Educacion y formacion en ciberseguridad: analisis de casos practicos donde se necesita distinguir peticiones legitimas de peticiones maliciosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se conocen parametros ni cuantizaciones).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: etiquetas del repositorio indican vLLM y SGLang; otras opciones no disponibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| ActivationGuard GLM-5.3 Cyber | no disponible | no disponible | hirundo-activationguard-guard-license | Restringido (gated) |
| Llama Guard (familia) | no disponible en la informacion proporcionada | no disponible | Licencia Llama | Abierto con registro |
| ShieldGemma (familia) | no disponible en la informacion proporcionada | no disponible | Licencia Gemma | Abierto con registro |
| WildGuard (familia) | no disponible en la informacion proporcionada | no disponible | no disponible | Abierto |

Nota: los datos de los modelos comparables no proceden de la informacion proporcionada en esta busqueda y deben verificarse antes de usarse en produccion.

## Limitaciones y advertencias

- No hay informacion publica sobre sesgos, tasas de falsos positivos o falsos negativos.
- El modelo hereda las limitaciones del modelo base zai-org/GLM-5.3, cuyas capacidades y sesgos no se detallan en la informacion disponible.
- Riesgo de alucinacion en la funcion de clasificacion: no se han publicado metricas de precision o recall.
- Cobertura linguistica desconocida: los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: la licencia hirundo-activationguard-guard-license es propietaria y el acceso esta restringido; es imprescindible revisar los terminos antes de cualquier uso comercial.
- El repositorio figura con 0.0 GB y 0 descargas, lo que sugiere que los pesos no estan publicados o no son accesibles publicamente.
- No se dispone de informacion sobre el procedimiento de entrenamiento ni de evaluacion independiente, por lo que no se recomienda su uso en produccion sin una validacion propia.
- La fecha de creacion (2026-11-28) y ultima actualizacion (2026-12-14) indican un lanzamiento reciente sin historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/hirundo-io/activationguard-glm-5.3-cyber
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
