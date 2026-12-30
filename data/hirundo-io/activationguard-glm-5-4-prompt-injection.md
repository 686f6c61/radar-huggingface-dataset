# hirundo-io/activationguard-glm-5.4-prompt-injection

## Resumen

ActivationGuard GLM-5.4 Prompt Injection es un clasificador guardrail publicado por hirundo-io y construido como un ajuste fino (finetune) sobre el modelo base `zai-org/GLM-5.4-FP8`. Su propósito es detectar intentos de prompt injection en el tráfico de entrada a un sistema basado en LLM, funcionando como una capa de seguridad previa o intermedia en lugar de como un modelo generativo de propósito general.

El repositorio ocupa aproximadamente 0,1 GB, lo que indica que no contiene los pesos completos del modelo base de GLM, sino un conjunto reducido de artefactos propios del guardrail (se desconoce si son cabezas clasificadoras, pesos de adaptación o módulos de activaciones, puesto que la model card no está incluida en la información disponible). El acceso está restringido (gated): es necesario aceptar las condiciones de la licencia `hirundo-activationguard-guard-license` en Hugging Face.

Es relevante ahora porque los sistemas con tool calling y agentes son cada vez más expuestos a ataques por instrucciones inyectadas en documentos, correos, páginas web o salidas de herramientas. Un clasificador dedicado, entrenado sobre un LLM grande, permite añadir una capa de detección sin reentrenar el modelo de producción. El pipeline declarado no está disponible, los idiomas soportados no están documentados y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Finetune de un LLM Transformer sobre `zai-org/GLM-5.4-FP8` (arquitectura concreta del guardrail: no disponible) |
| Parametros totales | No disponible (el repositorio ocupa 0,1 GB, compatible con artefactos parciales) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 en el modelo base; cuantizaciones del guardrail: no disponible |
| Idiomas soportados | No disponible |
| Licencia | hirundo-activationguard-guard-license (licencia propia, categoría "other") |
| Formato de pesos | No disponible (tamaño de repo 0,1 GB) |
| Pipeline | No disponible |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |
| Modelo base | zai-org/GLM-5.4-FP8 |
| Fecha de creacion | 2026-12-30 |
| Ultima actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint FP8 `zai-org/GLM-5.4-FP8` de zai-org, según los campos `base_model` y `base_model:finetune` del repositorio. Los tags `activationguard`, `prompt-injection`, `guardrail` y `safety` indican que el afinado está orientado a una tarea de clasificación o detección de inyección de prompts, probablemente explotando representaciones internas (activaciones) del modelo base, aunque la model card no detalla el mecanismo exacto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de seguridad, la existencia de RLHF/DPO ni sobre innovaciones técnicas concretas del guardrail. Tampoco se indica si se congelan los pesos de GLM-5.4 o si se entrena una cabeza adicional.

## Capacidades

- Detección de intentos de prompt injection en entradas de texto, según la denominación y los tags del repositorio.
- Clasificación de seguridad orientada a guardrail en pipelines de LLM.
- Integración prevista con vLLM (tag `vllm`), lo que sugiere despliegue como servidor de inferencia.
- Construcción sobre un modelo de propósito general (`GLM-5.4-FP8`), con posible aprovechamiento de sus representaciones internas.
- No hay evidencia de soporte de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- Idiomas soportados: no disponibles.

## Casos de uso

- Filtrado de entrada en chatbots: ejecutar el guardrail antes de pasar el mensaje del usuario al LLM principal y rechazar solicitudes que contengan patrones de inyección, reduciendo el riesgo de secuestro de instrucciones.
- Protección de sistemas RAG: analizar los fragmentos recuperados de documentos antes de insertarlos en el prompt, ya que los textos externos son un vector habitual de inyección indirecta.
- Seguridad en agentes con tool calling: inspeccionar salidas de herramientas (correos, resultados de búsqueda, contenido web) antes de que el agente las interprete como instrucciones.
- Moderación en API públicas: colocar el clasificador en una pasarela de inferencia para bloquear o marcar peticiones sospechosas antes de consumir cuota del modelo generativo.
- Auditoría y monitorización: registrar la puntuación del guardrail junto con cada petición para detectar campañas de ataque y ajustar umbrales de bloqueo.
- Evaluación de robustez: usar el modelo en pruebas internas para medir la tasa de detección de conjuntos de prompts maliciosos antes de desplegar un sistema en producción.
- Defensa en profundidad con vLLM: desplegar el guardrail como servidor complementario al modelo principal dentro de la misma infraestructura, aprovechando la compatibilidad declarada con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,1 GB, por lo que los artefactos del guardrail son muy ligeros; sin embargo, al estar basado en `GLM-5.4-FP8`, la inferencia podría requerir cargar el modelo base, cuyos requisitos exactos no están disponibles en la información proporcionada.
- VRAM estimada para el guardrail aislado: no disponible; por el tamaño del repositorio (0,1 GB) sería del orden de cientos de MB, pero no se puede confirmar sin la model card.
- Si se requiere el modelo base GLM-5.4-FP8 completo, la VRAM dependería del número de parámetros, que no está documentado aquí; FP8 suele implicar aproximadamente 1 byte por parámetro.
- GPU recomendadas: no disponibles; se recomienda consultar los requisitos de `zai-org/GLM-5.4-FP8` para el modelo base.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: vLLM (tag explícito en el repositorio). Otras opciones (llama.cpp, Ollama, TGI) no están declaradas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| ActivationGuard GLM-5.4 Prompt Injection | Guardrail sobre LLM FP8 | No disponible | No disponible | hirundo-activationguard-guard-license | Gated |
| Llama Prompt Guard 2 (Meta) | Clasificador de prompt injection | ~86M / ~22M | No disponible | Llama license | Abierto |
| ProtectAI deberta-v3-base-prompt-injection | Clasificador de prompt injection | ~184M | 512 tokens | Apache 2.0 | Abierto |
| GLM-5.4-FP8 (base) | LLM generalista | No disponible en esta ficha | No disponible | No disponible | Público |

Nota: los datos de los modelos comparables son los conocidos públicamente y no proceden del repositorio evaluado; su inclusión sirve de referencia por categoría. Para obtener cifras exactas, consúltese cada tarjeta.

## Limitaciones y advertencias

- Licencia `hirundo-activationguard-guard-license` (categoría "other"): es imprescindible revisar las condiciones antes de cualquier uso comercial, ya que no es una licencia abierta estándar.
- El acceso está restringido (gated): requiere aceptar las condiciones en Hugging Face y puede no ser adecuado para despliegues automáticos sin flujo de aprobación.
- La tarjeta del modelo no está disponible en la información consultada, lo que impide conocer métricas de precisión, tasa de falsos positivos y comportamiento ante ataques adversariales; no debe asumirse una cobertura concreta.
- Al ser un modelo de seguridad, existe riesgo de falsos positivos que bloqueen peticiones legítimas y de falsos negativos ante ataques novedosos u ofuscados.
- Idiomas soportados no documentados: no se recomienda asumir cobertura multilingüe sin pruebas.
- Dependencia del modelo base `GLM-5.4-FP8`: cualquier despliegue debe contemplar los requisitos y la licencia de ese modelo, no solo los del guardrail.
- Repositorio recién creado y con 0 descargas/0 likes: no existe evidencia pública de uso en producción ni validación externa.
- No se especifica el pipeline ni el formato de pesos; la integración puede requerir pasos de ingeniería adicionales para convertirlo a formatos estándar.

## Enlaces

- Hugging Face: https://huggingface.co/hirundo-io/activationguard-glm-5.4-prompt-injection
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-FP8
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
