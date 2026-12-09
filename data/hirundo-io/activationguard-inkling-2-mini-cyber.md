# hirundo-io/activationguard-inkling-2-mini-cyber

## Resumen

ActivationGuard-Inkling-2-Mini-Cyber es un modelo derivado (fine-tune) del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario hirundo-io en Hugging Face. Su proposito declarado, segun las etiquetas del repositorio, es actuar como guardrail especializado en la deteccion y mitigacion de uso malicioso en el ambito de ciberseguridad (etiquetas "cyber-misuse", "guardrail", "safety" y "activationguard"). Se trata, por tanto, de un modelo de seguridad y no de un modelo generativo de proposito general.

El modelo se distribuye bajo la licencia propietaria "hirundo-activationguard-guard-license" y cuenta con acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de poder descargarlo. El repositorio no expone informacion sobre arquitectura, parametros, contexto ni idiomas soportados en la informacion disponible.

La relevancia de este tipo de modelos radica en la creciente necesidad de capas de proteccion especificas para dominios de alto riesgo como la ciberseguridad, donde los modelos genericos de seguridad suelen presentar tasas elevadas de falsos positivos y negativos. No obstante, la ausencia de documentacion tecnica publica limita seriamente cualquier evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de thinkingmachines/Inkling-2-Mini) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | hirundo-activationguard-guard-license (propietaria) |
| Formato de pesos | no disponible (repo de 0.0 GB, sin pesos visibles) |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura del modelo base thinkingmachines/Inkling-2-Mini ni sobre el proceso de fine-tune aplicado por hirundo-io. La etiqueta "activationguard" sugiere que el ajuste podria basarse en intervenciones sobre activaciones internas (activation steering o clasificadores de activaciones) en lugar de un simple fine-tune supervisado, pero se trata de una inferencia a partir del nombre y no de un dato confirmado.

Tampoco se documentan el volumen de datos de entrenamiento, la composicion del dataset, la existencia de RLHF/DPO ni innovaciones tecnicas concretas. El tamano del repositorio (0.0 GB) indica que los pesos no estan publicados de forma abierta o que el acceso esta completamente restringido tras la aceptacion de condiciones.

## Capacidades

- Clasificacion y filtrado de contenido relacionado con uso malicioso en ciberseguridad (etiqueta "cyber-misuse").
- Funcion de guardrail: previsiblemente evalua entradas o salidas de otro modelo para bloquear peticiones de riesgo.
- Integracion declarada con vLLM (etiqueta "vllm"), lo que sugiere despliegue como servidor de inferencia.
- Capacidades generativas, de razonamiento, codigo o tool calling: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Moderacion de asistentes de ciberseguridad: el modelo se colocaria como capa previa o posterior a un LLM generativo para bloquear peticiones de explotacion, malware o reconocimiento ofensivo no autorizado. Es adecuado por su especializacion declarada en "cyber-misuse".
- Filtrado en plataformas de bug bounty: validar que las consultas de los usuarios se mantienen dentro del alcance etico y legal antes de pasarlas a un modelo generativo que redacte el informe.
- Guardrail en pipelines SOC (Security Operations Center): clasificar alertas o consultas de analistas para evitar que un LLM auxiliar genere instrucciones operativas peligrosas.
- Proteccion de APIs de LLM en produccion: desplegado con vLLM como servicio independiente que inspecciona prompts y respuestas antes de llegar al usuario final.
- Evaluacion de red teaming: usar el modelo como juez para etiquetar respuestas de otros modelos en pruebas de robustez frente a ataques de ingenieria social o generacion de exploits.
- Cumplimiento normativo: documentar una capa de control adicional en despliegues que deban demostrar mitigacion de riesgos de uso indebido (por ejemplo, requisitos de AI Act para sistemas de alto riesgo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (se desconoce el numero de parametros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la etiqueta "vllm" sugiere soporte para vLLM; otros motores (llama.cpp, Ollama, TGI) no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparacion fundamentada con otros guardrails de ciberseguridad (por ejemplo, Llama Guard, ShieldGemma o WildGuard).

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre arquitectura, datos de entrenamiento, evaluacion ni sesgos.
- Acceso restringido (gated): requiere aceptar la licencia "hirundo-activationguard-guard-license" antes de su descarga, cuyos terminos no se detallan en la informacion disponible.
- Licencia propietaria: no es open source; el uso comercial y la redistribucion dependen de condiciones no publicadas.
- Riesgo de falsos positivos y negativos inherente a cualquier guardrail de dominio especifico, agravado por la falta de benchmarks publicos.
- Posible dependencia del modelo base thinkingmachines/Inkling-2-Mini: si este cambia o se retira, la reproducibilidad del fine-tune queda comprometida.
- Repositorio de 0.0 GB: no se confirma que los pesos esten efectivamente disponibles tras la aprobacion del acceso.
- Sin garantias de cobertura multilingue ni de robustez frente a ataques adversariales de evasion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hirundo-io/activationguard-inkling-2-mini-cyber
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
