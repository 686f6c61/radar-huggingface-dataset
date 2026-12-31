# hirundo-io/activationguard-mistral-5-nano-prompt-injection

## Resumen

ActivationGuard Mistral 5 Nano Prompt Injection es un modelo guardrail publicado por hirundo-io, un fine-tune de mistralai/NemoChonk-Nano-95B-A7B-Preview especializado en la detección de ataques de prompt injection. Su función es clasificar entradas de usuario antes de que lleguen al modelo principal, actuando como filtro de seguridad en pipelines de inferencia.

El modelo forma parte de la familia ActivationGuard, orientada a guardrails basados en activaciones internas. Está pensado para despliegues con vLLM y se distribuye bajo una licencia específica (hirundo-activationguard-guard-license) con acceso restringido: es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

Con un repositorio de 0,2 GB, el modelo es lo bastante ligero para ejecutarse junto al modelo principal en la misma infraestructura, lo que facilita su integración como capa de defensa sin añadir una latencia significativa en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | hirundo-activationguard-guard-license (acceso restringido) |
| Formato de pesos | no disponible |

Datos adicionales del repositorio: tamaño de 0,2 GB, modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, etiquetas `activationguard`, `prompt-injection`, `guardrail`, `safety`, `vllm`.

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo guardrail ni sobre el proceso de entrenamiento (datos utilizados, número de tokens, técnicas de ajuste como RLHF o DPO). El modelo se presenta como un fine-tune del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, cuyo nombre sugiere una arquitectura Mixture of Experts con 95B de parámetros totales y 7B activos, aunque esta información no está confirmada en la ficha del repositorio.

La principal innovación declarada es su enfoque en guardrails basados en activaciones (ActivationGuard), orientado a detectar intentos de prompt injection, y su compatibilidad explícita con vLLM como motor de inferencia.

## Capacidades

- Detección y clasificación de ataques de prompt injection en entradas de usuario.
- Actuación como guardrail de seguridad previo a la ejecución del modelo principal.
- Integración con vLLM para despliegue en producción.
- Compatibilidad con el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview.
- No se dispone de información sobre capacidad de generación de texto libre, tool calling, agentes, multilingüismo u otras capacidades adicionales.

## Casos de uso

- Filtrado previo en chatbots de atención al cliente: el guardrail analiza cada mensaje del usuario antes de pasarlo al modelo principal, bloqueando intentos de manipulación del sistema y registrando los eventos para auditoría.
- Protección de agentes autónomos: en pipelines donde el modelo principal ejecuta herramientas, el guardrail intercepta instrucciones maliciosas que intentan redirigir el comportamiento del agente.
- Seguridad en aplicaciones RAG: antes de incorporar la consulta del usuario al contexto de recuperación, el guardrail evalúa si contiene patrones de inyección que podrían contaminar el contexto.
- Cumplimiento y auditoría regulatoria: integrado en un gateway de inferencia con vLLM, genera una capa de trazabilidad sobre intentos de ataque, útil para informes de seguridad.
- Defensa en profundidad en entornos empresariales: combinado con moderación de contenido y filtros de salida, añade una capa específica contra prompt injection en el stack de seguridad.
- Evaluación de proveedores y red teaming: utilizado para medir la resistencia de sistemas LLM frente a conjuntos de ataques de inyección conocidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,2 GB, lo que sugiere que los pesos son ligeros y caben en GPU de consumo, aunque el formato y la cuantización no están confirmados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamaño del repositorio, pero no confirmada.
- Opciones de despliegue: vLLM (soporte explícito en las etiquetas del repositorio); otras opciones no disponibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Acceso |
|---|---|---|---|---|---|
| hirundo-io/activationguard-mistral-5-nano-prompt-injection | no disponible | no disponible | no disponible | hirundo-activationguard-guard-license | Restringido |
| Alternativas de guardrails para prompt injection | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa con modelos comparables.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar las condiciones de la licencia en Hugging Face antes de usar los pesos.
- Licencia personalizada (hirundo-activationguard-guard-license): es necesario revisar sus términos antes de cualquier uso comercial o redistribución.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de falsos positivos y falsos negativos.
- Riesgo de elusión: como todo guardrail, puede ser vulnerable a ataques adversariales no vistos durante su entrenamiento.
- No se dispone de datos de benchmarks que permitan estimar su eficacia en producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validación comunitaria significativa.

## Enlaces

- Hugging Face: https://huggingface.co/hirundo-io/activationguard-mistral-5-nano-prompt-injection
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
