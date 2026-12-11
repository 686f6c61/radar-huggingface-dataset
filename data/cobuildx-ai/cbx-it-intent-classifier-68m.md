# CobuildX-AI/cbx-it-intent-classifier-68M

## Resumen

cbx-it-intent-classifier-68M es un modelo de clasificación de texto desarrollado por CobuildX-AI, especializado en detectar la intención de tickets de soporte técnico (IT service desk). Clasifica cada ticket en una de 50 intenciones de TI, como `PASSWORD_RESET`, `VPN_ISSUE`, `SOFTWARE_INSTALL` o `PHISHING_REPORT`, e incluye categorías de escape como `OUT_OF_SCOPE` para peticiones no técnicas e `INSUFFICIENT_INFORMATION` para tickets sin petición clara. Está afinado a partir del encoder Ettin encoder 68m de JHU-CLSP.

El modelo es un encoder transformer de 68,4 millones de parámetros con una ventana de entrada de 1.024 tokens (unas 750 palabras). Su propuesta de valor es clara: ofrece un 88,0% de accuracy en el benchmark propio de 3.000 tickets con una latencia de 7,6 ms por ticket en CPU de portátil, lo que permite ejecutarlo localmente sin coste por llamada y con una latencia muy inferior a la de APIs remotas de decisión.

Es relevante ahora porque muchas organizaciones necesitan enrutar automáticamente tickets de helpdesk sin depender de servicios en la nube ni de modelos generativos grandes. Este modelo cubre ese nicho con licencia Apache-2.0, pesos safetensors y compatibilidad con `transformers` y text-embeddings-inference, lo que facilita su despliegue en entornos ITSM existentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / Ettin encoder 68m) |
| Parámetros totales | 68.432.946 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (entrada; texto más largo se trunca) |
| Tipos de cuantización | no disponible (los pesos se publican en safetensors; fp16 usado en GPU según la model card) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, concretamente un fine-tune de Ettin encoder 68m de JHU-CLSP, con 68,4 millones de parámetros. La tarea es clasificación de texto multietiqueta cerrada sobre 50 intenciones organizadas en diez familias (identidad y acceso, software, hardware, red, colaboración, datos e infraestructura, seguridad, ciclo de vida del empleado y otras). La entrada es un ticket en texto plano (asunto y/o cuerpo) de hasta 1.024 tokens; la salida es la intención, su descripción de una línea, su familia, una confianza y las tres intenciones más probables.

El entrenamiento se realizó íntegramente con datos sintéticos: 30.000 tickets de service desk escritos por CobuildX, 600 por intención, con mezcla de longitudes (desde una línea hasta hilos largos con firmas y errores pegados) y estilos (formal, telegráfico, con erratas, inglés no nativo, estilo chat). No se menciona uso de RLHF ni DPO; es un fine-tune supervisado de clasificación. Un detalle técnico relevante es que se entrenó sin label smoothing, lo que provoca que la confianza superior sea a menudo cercana a 1,0 incluso en respuestas incorrectas; el autor recomienda fijar umbrales de revisión o derivación con los tickets propios de cada organización. El modelo se publica con revisión `v0.1` y también existe una variante de 17M.

## Capacidades

- Clasificación de tickets de soporte técnico en 50 intenciones de TI, con familias y descripciones de una línea definidas en `intent_config.json`.
- Detección de peticiones fuera de alcance (`OUT_OF_SCOPE`) y de tickets sin información suficiente (`INSUFFICIENT_INFORMATION`).
- Salida estructurada con intención, descripción, familia, confianza y top-3 de intenciones.
- Procesamiento de tickets de hasta 1.024 tokens, suficiente para correos cortos e hilos con firmas y errores pegados.
- Ejecución local de baja latencia (7,6 ms por ticket en CPU de portátil, 10,7 ms en GPU TITAN RTX en fp16).
- Integración con `transformers` (`pipeline("text-classification")`) y con text-embeddings-inference (`endpoints_compatible`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un clasificador puro de una intención por ticket.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Enrutamiento automático de tickets en un ITSM (ServiceNow, Jira Service Management, Zendesk): el modelo clasifica cada ticket entrante en una de las 50 intenciones y lo asigna al equipo o cola correspondiente, reduciendo el triaje manual y el tiempo de primera respuesta.
- Detección y priorización de incidentes de seguridad: las intenciones `PHISHING_REPORT`, `MALWARE_REPORT` y `SECURITY_INCIDENT_REPORT` permiten desviar estos tickets a un flujo de respuesta a incidentes con prioridad, sin que pasen por la cola general.
- Automatización de reseteos de contraseña y desbloqueos: `PASSWORD_RESET` y `ACCOUNT_UNLOCK` son candidatos naturales a resolución automática mediante integración con el directorio activo o el IdP, dado que el modelo identifica la intención con alta confianza y baja latencia.
- Filtrado de tickets fuera de alcance: `OUT_OF_SCOPE` e `INSUFFICIENT_INFORMATION` permiten devolver automáticamente al usuario una solicitud de aclaración o redirigir la petición al canal correcto, reduciendo la carga sobre el equipo de soporte.
- Analítica y reporting de la demanda de soporte: al clasificar históricos de tickets se pueden construir dashboards de volumen por intención y familia, detectar picos (`SERVICE_OUTAGE`, `VPN_ISSUE`) y planificar capacidad.
- Preprocesamiento para modelos generativos: usar el clasificador como primer paso barato (7,6 ms en CPU) que etiqueta el ticket y alimenta un LLM o un sistema de respuestas solo en las categorías que lo requieran, reduciendo coste y latencia del pipeline completo.
- Despliegue en entornos con requisitos de soberanía del dato: al ejecutarse localmente con licencia Apache-2.0, es apto para organizaciones que no pueden enviar tickets a APIs externas por motivos de cumplimiento.

## Benchmarks y rendimiento

Evaluación sobre el benchmark propio de CobuildX: 3.000 tickets en inglés, 60 por intención, separados del entrenamiento y no usados para seleccionar checkpoint ni para redactar los tickets de entrenamiento. Accuracy y macro F1 sobre las 50 intenciones.

| Modelo | Accuracy | Macro F1 | Latencia por ticket (CPU) | Latencia por ticket (GPU) |
|---|---|---|---|---|
| Jev (API de modelo de decisión), zero-shot | 90,6% | 0,903 | 289 ms (API remota) | n/a (API remota) |
| **cbx-it-intent-classifier-68M (este modelo)** | **88,0%** | 0,877 | 7,6 ms | 10,7 ms |
| cbx-it-intent-classifier-17M | 81,2% | 0,808 | 1,5 ms | 4,9 ms |
| GLiClass large v1.0, zero-shot | 56,3% | 0,558 | 270 ms | 25,9 ms |

Notas de la evaluación: la latencia se midió ticket a ticket, incluyendo tokenización, mediana de 3 ejecuciones sobre los mismos 1.000 tickets del benchmark; CPU Apple M4 (4 hilos) y GPU NVIDIA TITAN RTX (modelos CBX en fp16). Jev es una API remota: el tiempo incluye el viaje de red completo, una llamada a la vez, media de 100 llamadas. En el split sintético de test (3.000 tickets retenidos de la distribución de entrenamiento) el modelo obtiene 95,9% de accuracy y macro F1 de 0,959.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 68,4M de parámetros, los pesos en fp32 ocupan unos 274 MB y en fp16 unos 137 MB, más el overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; la model card reporta mediciones en NVIDIA TITAN RTX en fp16. No requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline de text-classification), text-embeddings-inference (tag `endpoints_compatible`), y el wrapper propio `cbx_intent` incluido en el repo.
- Latencia y throughput: 7,6 ms por ticket en CPU Apple M4 con 4 hilos y 10,7 ms en GPU TITAN RTX en fp16, según la model card. El throughput agregado no está publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (benchmark CobuildX) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-it-intent-classifier-68M | 68,4M | 1.024 tokens | 88,0% | Apache-2.0 | Hugging Face, local |
| cbx-it-intent-classifier-17M | no disponible | no disponible | 81,2% | Apache-2.0 (según repo del autor) | Hugging Face, local |
| Jev (TypeSafe System One) | no disponible (API) | no disponible | 90,6% | no disponible (API comercial) | API remota |
| GLiClass large v1.0 | no disponible | no disponible | 56,3% | no disponible | zero-shot, local |

El modelo se sitúa entre la variante pequeña de 17M (más rápida pero 6,8 puntos menos de accuracy) y la API remota Jev (2,6 puntos más de accuracy pero con coste por llamada y latencia unas 38 veces mayor en CPU). Frente a GLiClass large en zero-shot, la ventaja es muy amplia (88,0% frente a 56,3%), atribuible al fine-tune específico sobre el dominio ITSM.

## Limitaciones y advertencias

- Datos de entrenamiento completamente sintéticos: el texto real de tickets, los nombres de sistemas internos y la jerga de cada empresa pueden diferir; el autor recomienda probar con tickets propios antes de confiar en el modelo.
- Una sola intención por ticket: si un ticket contiene dos peticiones, el modelo devuelve una única intención (la principal), lo que puede requerir lógica de división previa.
- Calibración de confianza deficiente: al entrenarse sin label smoothing, la confianza superior suele estar cerca de 1,0 incluso en respuestas erróneas; hay que fijar umbrales de revisión o derivación con datos propios.
- Mayor tasa de confusión en pares de intenciones relacionadas: `DEVICE_REPLACEMENT` frente a `HARDWARE_FAILURE`, `ACCOUNT_CREATE` frente a `EMPLOYEE_ONBOARDING`, `EMPLOYEE_OFFBOARDING` frente a `ACCESS_REVOKE`, y `MFA_SETUP` / `SOFTWARE_LICENSE` frente a `IT_INFORMATION_REQUEST`.
- Solo inglés: no soporta tickets en castellano ni en otros idiomas.
- Ventana de 1.024 tokens: los tickets más largos se truncan, con posible pérdida de información relevante.
- Riesgo de alucinación: no aplica en el sentido generativo (es un clasificador), pero sí existe riesgo de clasificación errónea con alta confianza.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar los términos del modelo base Ettin encoder 68m.
- Versión v0.1: el autor recomienda fijar `revision="v0.1"` para evitar cambios inesperados; el modelo es reciente y con pocas descargas (57) y likes (1), por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-it-intent-classifier-68M
- Variante de 17M: https://huggingface.co/CobuildX-AI/cbx-it-intent-classifier-17M
- Modelo base Ettin encoder 68m: https://huggingface.co/jhu-clsp/ettin-encoder-68m
