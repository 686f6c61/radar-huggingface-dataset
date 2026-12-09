# hirundo-io/activationguard-inkling-2-mini-pi-cyber

## Resumen

ActivationGuard Inkling 2 Mini PI-Cyber es un modelo guardrail desarrollado por hirundo-io, construido como un fine-tune del modelo base thinkingmachines/Inkling-2-Mini. Su propósito específico es la detección de prompt injection (PI) y de usos maliciosos en el dominio de ciberseguridad (cyber-misuse), actuando como una capa de seguridad que clasifica entradas y salidas de otros modelos antes de que lleguen al usuario final o al sistema que los consume.

El modelo se distribuye bajo la familia de licencias propietarias hirundo-activationguard-guard-license y con acceso restringido (gated) en Hugging Face, lo que implica que cualquier uso requiere aceptar condiciones adicionales en la plataforma. Está etiquetado para despliegue con vLLM, lo que sugiere que el equipo lo ha preparado para servir en producción con motores de inferencia de alto rendimiento.

La información pública disponible es muy limitada: el repositorio aparece con 0 GB de tamaño, 0 descargas y 0 likes en el momento de la consulta, y no se han publicado especificaciones técnicas, benchmarks ni detalles de entrenamiento en la información proporcionada. Esta ficha refleja exclusivamente lo que consta en los metadatos del repositorio y marca explícitamente como "no disponible" todo aquello que no se ha podido verificar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de thinkingmachines/Inkling-2-Mini) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | hirundo-activationguard-guard-license (propietaria, acceso gated) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna del modelo en la información proporcionada. Al tratarse de un fine-tune de thinkingmachines/Inkling-2-Mini, hereda la arquitectura del modelo base, pero no se especifica en los metadatos si se trata de un transformer denso, un modelo MoE o una arquitectura híbrida. Tampoco se detalla el número de parámetros ni la longitud de contexto soportada.

Respecto al entrenamiento, los tags indican que el modelo está especializado en dos tareas: detección de prompt injection (prompt-injection) y detección de uso malicioso en ciberseguridad (cyber-misuse). No se ha publicado información sobre el volumen de datos de entrenamiento, la composición del dataset, si se emplearon técnicas de RLHF/DPO ni qué innovaciones técnicas (por ejemplo, activaciones internas para detección, de ahí el nombre "ActivationGuard") se han aplicado. El tag vllm sugiere compatibilidad con el motor de inferencia vLLM, pero no se aportan más detalles.

## Capacidades

- Clasificación de seguridad orientada a la detección de prompt injection en entradas de usuario.
- Detección de intentos de uso malicioso en el dominio de ciberseguridad (cyber-misuse), como la generación de contenido ofensivo o la solicitud de ayuda para actividades ilícitas.
- Función de guardrail: pensado para interponerse entre el usuario y un modelo generativo, o entre un modelo generativo y el consumidor final.
- Despliegue con vLLM según los tags del repositorio.
- No se ha documentado soporte de tool calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modos de razonamiento extendido.

## Casos de uso

- Moderación de entradas en asistentes conversacionales: el modelo puede clasificar cada mensaje del usuario antes de pasarlo al LLM principal, bloqueando intentos de prompt injection dirigidos a manipular instrucciones del sistema.
- Protección de agentes autónomos: en pipelines donde un agente ejecuta acciones, el guardrail filtra instrucciones maliciosas inyectadas en contenido externo (webs, documentos, correos) antes de que el agente las procese.
- Filtrado de contenido en herramientas de ciberseguridad: detección de peticiones que buscan asistencia para actividades ofensivas (explotación, malware, evasión), permitiendo al operador rechazar o escalar esas solicitudes.
- Cumplimiento y auditoría: registro de clasificaciones de seguridad para construir trazas auditables de qué entradas fueron bloqueadas y por qué, útil en entornos regulados.
- Defensa en profundidad en plataformas de terceros: integración como capa adicional en APIs que exponen LLMs a usuarios no confiables, reduciendo la superficie de ataque de manipulación de instrucciones.
- Investigación en seguridad de LLMs: uso como baseline o componente de evaluación en experimentos de red-teaming y medición de robustez frente a ataques de inyección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamaño del modelo base, no especificado).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (según tags del repositorio); otras opciones no confirmadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente sobre este modelo (parámetros, contexto, rendimiento) para establecer una comparativa fiable con alternativas de la misma categoría. Los guardrails de prompt injection comparables habituales en el ecosistema open source (por ejemplo, clasificadores dedicados de la familia Llama Guard o modelos específicos de detección de inyección) no pueden contrastarse aquí sin datos del modelo evaluado.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ActivationGuard Inkling 2 Mini PI-Cyber | no disponible | no disponible | hirundo-activationguard-guard-license | gated |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información pública es mínima: no hay especificaciones de tamaño, contexto, idiomas ni datos de entrenamiento, lo que dificulta evaluar su idoneidad para producción.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede ralentizar la integración.
- Licencia propietaria (hirundo-activationguard-guard-license): no se detallan los términos de uso comercial, redistribución ni modificación; es imprescindible revisarlos antes de desplegar.
- Al ser un clasificador de seguridad, puede producir falsos positivos (bloqueo de peticiones legítimas de investigación en ciberseguridad) y falsos negativos (ataques de inyección novedosos que evadan la detección).
- No se ha documentado el comportamiento multilingüe; si el modelo base está optimizado para inglés, su eficacia en castellano u otros idiomas puede ser limitada.
- No se han publicado evaluaciones de sesgo ni de robustez frente a ataques adversariales.
- El repositorio aparece con 0 GB de tamaño y 0 descargas, lo que sugiere que los pesos pueden no estar disponibles públicamente o que el modelo es muy reciente; conviene verificar la integridad de los artefactos antes de usarlos.
- No debe considerarse un sustituto de otras capas de seguridad: su eficacia depende del modelo principal con el que se combine y del contexto de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hirundo-io/activationguard-inkling-2-mini-pi-cyber
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
