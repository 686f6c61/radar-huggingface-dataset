# hirundo-io/activationguard-inkling-2-mini-pi-cyber

## Resumen

ActivationGuard Inkling-2 Mini PI-Cyber es un modelo guardrail desarrollado por hirundo-io, especializado en la deteccion de prompt injection y de intentos de uso cibernetico malicioso. Se trata de un fine-tuning del modelo base thinkingmachines/Inkling-2-Mini, orientado a tareas de clasificacion y filtrado de seguridad dentro de pipelines de aplicaciones basadas en LLM.

El modelo pertenece a la familia ActivationGuard, cuyo enfoque combina senales de activacion interna con clasificacion de texto para identificar entradas adversariales. Su relevancia actual reside en la creciente necesidad de capas de defensa dedicadas frente a ataques de prompt injection y abusos de tipo cibernetico en sistemas en produccion, donde los modelos generativos generales no ofrecen garantias suficientes por si solos.

La informacion publica disponible es muy limitada: el repositorio no expone pipeline, idiomas, tamano de pesos ni datos de entrenamiento, y el acceso esta restringido (gated) en Hugging Face.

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
| Formato de pesos | no disponible (tamano de repo: 0.0 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura del modelo en la informacion disponible. Se conoce unicamente que es un fine-tuning del modelo base thinkingmachines/Inkling-2-Mini, lo que sugiere una arquitectura transformer heredada del modelo original, pero no se especifican el numero de parametros, la longitud de contexto ni la composicion del dataset de entrenamiento.

El nombre y las etiquetas del repositorio indican que el entrenamiento se ha orientado a dos tareas de seguridad: deteccion de prompt injection y deteccion de ciber-misuse (uso malicioso de capacidades ciberneticas). No hay datos publicados sobre el numero de tokens de entrenamiento, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Clasificacion de entradas para detectar prompt injection.
- Deteccion de intentos de uso cibernetico malicioso (cyber-misuse).
- Funcionamiento como guardrail o capa de filtrado en pipelines de LLM.
- Integracion con vLLM, segun las etiquetas del repositorio.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos especiales como thinking mode.

## Casos de uso

- Filtrado de entradas en chatbots de atencion al cliente: el modelo se situa delante del LLM principal para bloquear mensajes que contengan patrones de prompt injection antes de que lleguen al generador, reduciendo el riesgo de manipulacion de instrucciones del sistema.
- Proteccion de agentes autonomos: en pipelines con tool calling, el guardrail analiza las entradas del usuario y las respuestas intermedias para detectar intentos de desviar al agente hacia acciones no autorizadas.
- Defensa en aplicaciones RAG: antes de recuperar documentos o generar respuestas, el modelo clasifica la consulta del usuario y descarta aquellas que intenten exfiltrar el prompt del sistema o forzar el acceso a datos no permitidos.
- Moderacion de contenido cibernetico: en plataformas que ofrecen asistencia tecnica, el modelo puede marcar peticiones relacionadas con explotacion de vulnerabilidades, malware o acceso no autorizado para su revision humana.
- Seguridad en entornos de desarrollo asistido por IA: integrado en un IDE o en un asistente de codigo, filtra peticiones que intenten obtener codigo malicioso o instrucciones de ataque.
- Monitorizacion de trafico en API de LLM: desplegado con vLLM como servicio independiente, clasifica en tiempo real las peticiones entrantes y permite aplicar politicas de bloqueo o escalado a revision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no conocerse el numero de parametros del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (mencionado en las etiquetas del repositorio); no se confirma soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes (parametros, contexto, benchmarks, licencia completa) para establecer una comparativa fiable con alternativas de la misma categoria. No disponible.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar el modelo.
- Licencia personalizada (hirundo-activationguard-guard-license): deben revisarse los terminos antes de cualquier uso comercial o redistribucion.
- No se ha publicado informacion sobre sesgos, tasas de falsos positivos o falsos negativos, ni sobre el rendimiento en idiomas distintos del que se haya usado en el entrenamiento.
- Al ser un modelo de seguridad, existe riesgo de falsos positivos que bloqueen peticiones legitimas y de falsos negativos frente a ataques novedosos; se recomienda combinarlo con otras capas de defensa.
- El tamano del repositorio aparece como 0.0 GB, por lo que no se puede verificar el formato ni la integridad de los pesos desde la informacion disponible.
- No hay datos publicados sobre el modelo base Inkling-2-Mini en esta ficha, por lo que las capacidades heredadas no pueden confirmarse.

## Enlaces

- Hugging Face: https://huggingface.co/hirundo-io/activationguard-inkling-2-mini-pi-cyber
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
