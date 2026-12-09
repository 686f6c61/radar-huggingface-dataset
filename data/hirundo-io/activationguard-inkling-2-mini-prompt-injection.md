# hirundo-io/activationguard-inkling-2-mini-prompt-injection

## Resumen

ActivationGuard-Inkling-2-Mini-Prompt-Injection es un modelo guardrail especializado en la detección de inyecciones de prompt, desarrollado por hirundo-io. Se construye como un fine-tuning del modelo base thinkingmachines/Inkling-2-Mini y forma parte de la familia ActivationGuard, orientada a la seguridad de sistemas basados en modelos de lenguaje. Su función es clasificar entradas sospechosas antes de que lleguen al modelo principal, actuando como una capa de defensa en pipelines de producción.

El modelo se distribuye a través de Hugging Face con acceso restringido (gated), lo que obliga a aceptar las condiciones de uso antes de la descarga. El repositorio figura con un tamaño de 0.0 GB en el momento de la consulta, lo que sugiere que los pesos no están publicados o que el contenido no es accesible sin autorización. No se han publicado descargas ni interacciones, lo que indica un lanzamiento muy reciente o de distribución limitada.

La relevancia del modelo radica en el auge de los ataques de inyección de prompt contra asistentes y agentes, un vector de riesgo crítico en despliegues con tool calling. Al derivarse de un modelo Mini, está pensado para ejecutarse con baja latencia y coste reducido, integrándose mediante vLLM en arquitecturas de guardrail en línea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tuning de thinkingmachines/Inkling-2-Mini) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | hirundo-activationguard-guard-license |
| Formato de pesos | no disponible (repositorio de 0.0 GB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base thinkingmachines/Inkling-2-Mini ni sobre el proceso de fine-tuning aplicado por hirundo-io. La nomenclatura ActivationGuard sugiere un enfoque basado en el análisis de activaciones internas del modelo para detectar patrones asociados a inyecciones de prompt, aunque este extremo no está confirmado en la información disponible.

Tampoco se han publicado datos sobre el volumen de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. El tag vllm indica compatibilidad prevista con el motor de inferencia vLLM, lo que apunta a un despliegue orientado a alto rendimiento en producción.

## Capacidades

- Clasificación de entradas para detectar intentos de inyección de prompt.
- Actuación como guardrail previo a un modelo principal en pipelines de generación.
- Integración con vLLM para servir el modelo con baja latencia.
- Especialización en seguridad de sistemas conversacionales y agentes.
- Capacidades multilingües: no disponibles.
- Soporte de tool calling: no disponible como capacidad del propio guardrail.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Filtrado de entrada en asistentes conversacionales: el guardrail evalúa cada mensaje del usuario antes de pasarlo al modelo principal, bloqueando instrucciones maliciosas que intenten alterar el comportamiento del sistema.
- Protección de agentes con tool calling: en pipelines donde el modelo puede invocar funciones externas, el guardrail intercepta prompts que intenten forzar llamadas no autorizadas o exfiltración de datos.
- Moderación en aplicaciones RAG: antes de recuperar documentos y generar respuestas, se clasifica la consulta para evitar inyecciones que manipulen el contexto recuperado.
- Defensa en capas en pasarelas de API: se despliega junto a otros guardrails (toxicidad, PII) para componer una política de seguridad completa en el punto de entrada.
- Evaluación de robustez en investigación: permite medir la eficacia de un clasificador especializado frente a conjuntos de ataques de prompt injection en entornos controlados.
- Monitorización en producción: registra y clasifica intentos de ataque para alimentar paneles de seguridad y ajustar reglas de bloqueo con datos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al no conocerse el tamaño del modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin datos de parámetros.
- Opciones de despliegue: vLLM (según tags del repositorio); otras opciones no confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con otros guardrails de inyección de prompt, dado que no se conocen los parámetros, el contexto ni los resultados de evaluación de este modelo.

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| ActivationGuard-Inkling-2-Mini-Prompt-Injection | no disponible | no disponible | hirundo-activationguard-guard-license | Restringido (gated) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El acceso está restringido: es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- La licencia hirundo-activationguard-guard-license no está detallada en la información disponible; debe revisarse antes de cualquier uso comercial.
- El repositorio aparece con 0.0 GB, por lo que los pesos podrían no estar publicados o no ser accesibles sin autorización.
- Al ser un clasificador especializado, puede generar falsos positivos que bloqueen entradas legítimas o falsos negativos frente a ataques novedosos.
- No se dispone de datos sobre sesgos, idiomas soportados ni robustez multilingüe.
- No se han publicado métricas de rendimiento que permitan estimar su eficacia en producción.
- Su utilidad depende del modelo base Inkling-2-Mini; cambios o retiradas de este afectan al guardrail.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/hirundo-io/activationguard-inkling-2-mini-prompt-injection)
- [Modelo base thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
