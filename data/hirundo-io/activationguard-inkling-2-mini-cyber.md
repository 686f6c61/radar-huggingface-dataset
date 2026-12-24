# hirundo-io/activationguard-inkling-2-mini-cyber

## Resumen

ActivationGuard Inkling-2-Mini Cyber es un modelo guardrail desarrollado por hirundo-io, construido como un fine-tune del modelo base thinkingmachines/Inkling-2-Mini. Su proposito es la deteccion de intentos de uso indebido en el ambito de ciberseguridad (cyber-misuse) mediante una tecnica propietaria de la familia ActivationGuard. Es un modelo especializado en tareas de moderacion y seguridad, no un modelo de proposito general.

El modelo se distribuye bajo la licencia propietaria hirundo-activationguard-guard-license y requiere acceso restringido (gated) en Hugging Face, es decir, hay que aceptar las condiciones de uso antes de poder descargarlo. El repositorio fue creado el 28 de noviembre de 2026 y actualizado el 14 de diciembre de 2026, con un tamano de repo de 0,0 GB en el momento de la consulta, lo que indica que los pesos no estaban disponibles en el momento de la recogida de datos.

Su relevancia radica en el creciente interes por guardrails basados en activaciones (activation-level guardrails) como alternativa o complemento a filtros de texto superficiales, especialmente para el dominio de ciberseguridad, donde los clasificadores tradicionales tienen dificultades para distinguir investigacion legitima de uso ofensivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de thinkingmachines/Inkling-2-Mini) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | hirundo-activationguard-guard-license |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo es un fine-tune del modelo thinkingmachines/Inkling-2-Mini, segun los metadatos de la model card. La familia ActivationGuard de hirundo-io se especializa en guardrails que operan a nivel de activaciones internas del modelo, lo que permite detectar intenciones maliciosas en dominios sensibles como la ciberseguridad. No se han publicado detalles tecnicos sobre la arquitectura exacta, los datos de entrenamiento, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO en la informacion disponible.

No se dispone de informacion publica sobre innovaciones tecnicas especificas, procesamiento de atencion o tecnicas de decodificacion utilizadas en este modelo. El tag "vllm" en los metadatos sugiere compatibilidad con el motor de inferencia vLLM.

## Capacidades

- Deteccion de intentos de cyber-misuse: el modelo esta disenado como guardrail para identificar peticiones o contenido con potencial de uso ofensivo en ciberseguridad.
- Funcionamiento como modelo guardrail: activacion a nivel de representaciones internas, segun la notacion ActivationGuard.
- Compatibilidad con vLLM: el tag vllm indica soporte para despliegue en ese motor de inferencia.
- Capacidades de generacion de texto general: no disponibles mas alla del proposito de guardrail.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Moderacion de asistentes de ciberseguridad: como filtro previo a un LLM generalista que asiste a investigadores, detectando peticiones que intentan obtener exploits o tecnicas ofensivas disfrazadas de consultas legitimas.
- Seguridad en plataformas de analisis de codigo: integrado en un pipeline que procesa repositorios, para marcar peticiones sospechosas cuando el modelo de codigo actua como agente.
- Filtrado en sistemas de atencion al cliente tecnicos: interceptar consultas que intentan obtener informacion sobre vulnerabilidades o lo que podria ser un ataque real en lugar de soporte legitimo.
- Proteccion de APIs de modelos: como clasificador de entrada o salida en un gateway de inferencia que enruta cada peticion a modelos downstream, añadiendo una capa de deteccion de cyber-misuse.
- Monitorizacion de contenido en foros y chats de desarrollo: clasificar mensajes de la comunidad que contienen posibles intentos de fraude o extorsion tecnica.
- Auditoria de red teams internos: evaluar si las promociones de modelos o logs de agentes contienen indicios de uso indebido en pruebas de penetracion internas.
- Puente en sistemas multiagente: si un agente detecta que otro solicita informacion sensible de ciberseguridad, usar este modelo como arbitro de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano de parametros del modelo base thinkingmachines/Inkling-2-Mini no se ha publicado en la informacion proporcionada.
- GPU recomendadas: no disponibles.
- Compatibilidad con consumer GPU: no disponible.
- Opciones de despliegue: el tag vllm indica compatibilidad con vLLM; no se confirman otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hirundo-io/activationguard-inkling-2-mini-cyber | no disponible | no disponible | no disponible | hirundo-activationguard-guard-license | Gated en HF |
| Modelos guardrail generales (Llama Guard, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicos sobre modelos comparables de guardrails basados en activaciones en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha publicado informacion sobre sesgos del modelo.
- Riesgo de alucinacion: al ser un fine-tune de un modelo de lenguaje, existe riesgo de clasificacion erronea o falsos positivos/negativos; no hay datos publicados de rendimiento.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; no hay datos sobre el contexto maximo.
- Restricciones de licencia: la licencia hirundo-activationguard-guard-license puede imponer condiciones para uso comercial; es necesario revisar los terminos antes de integrar el modelo en produccion.
- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face; no es posible su descarga automatica sin autorizacion.
- Tamano del repo de 0,0 GB: en el momento de la consulta los pesos no estaban disponibles, lo que puede indicar que el modelo aun no esta listo para uso o que la informacion de despliegue no se ha publicado.
- Uso en produccion: la ausencia de benchmarks publicados y de datos sobre el modelo base supone un riesgo importante para entornos productivos; no se recomienda su uso sin evaluacion propia.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/hirundo-io/activationguard-inkling-2-mini-cyber)
- Modelo base: [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) (segun metadatos)
- Paper de ActivationGuard: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
