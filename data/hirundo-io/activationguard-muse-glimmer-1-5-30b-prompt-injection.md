# hirundo-io/activationguard-muse-glimmer-1.5-30b-prompt-injection

## Resumen

ActivationGuard Muse Glimmer 1.5 30B (prompt-injection) es un modelo guardrail desarrollado por hirundo-io, obtenido mediante ajuste fino del modelo base meta-models/Muse-Glimmer-1.5-30B. Su funcion principal es detectar y clasificar intentos de inyeccion de prompts (prompt injection), una de las amenazas mas frecuentes en aplicaciones basadas en LLM donde entradas no confiables pueden intentar secuestrar las instrucciones del sistema.

El modelo se enmarca en la familia ActivationGuard, orientada a mecanismos de seguridad y guardrails, y se distribuye con compatibilidad declarada para vLLM, lo que facilita su integracion como servicio de inferencia en arquitecturas de moderacion previa o posterior a un LLM principal. La ficha de Hugging Face esta en acceso restringido (gated), por lo que es necesario aceptar condiciones de uso antes de descargarlo.

Es relevante ahora porque la superficie de ataque por prompt injection crece con la adopcion de agentes y sistemas con tool calling, y los equipos de seguridad necesitan clasificadores especializados que puedan desplegarse en una capa aparte sin reentrenar el modelo generador. La informacion publica disponible es limitada y no detalla arquitectura interna, parametros activos ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado por fine-tuning de meta-models/Muse-Glimmer-1.5-30B) |
| Parametros totales | no disponible (el identificador indica 30B, dato no desglosado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | hirundo-activationguard-guard-license (licencia "other") |
| Formato de pesos | no disponible (tamano del repo: 0,1 GB) |
| Acceso | restringido (gated) |
| Compatibilidad declarada | vLLM |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Tarea | clasificacion de prompt injection / guardrail de seguridad |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo (tipo de transformer, atencion, uso de capas densas o MoE). Lo unico documentado es que se trata de un ajuste fino del modelo base meta-models/Muse-Glimmer-1.5-30B, con etiquetas que apuntan a la familia ActivationGuard y a un caso de uso de guardrail contra prompt injection. El identificador del repositorio sugiere un tamano de 30B parametros, aunque no se desglosan parametros totales ni activos, ni la composicion del dataset de ajuste.

Tampoco se especifica si el entrenamiento incluyo tecnicas de alineacion como RLHF o DPO, ni datos como numero de tokens, composicion del dataset (ejemplos maliciosos, benignos, adversarios), o si el ajuste se realizo sobre representaciones interiores. Cualquier afirmacion sobre decodificacion especulativa, atencion lineal o innovaciones tecnicas concretas seria especulativa y no se incluye.

## Capacidades

- Clasificacion de intentos de prompt injection sobre entradas de texto.
- Funcion como guardrail o filtro de seguridad en pipelines de LLM.
- Integracion declarada con vLLM para servir inferencias en produccion.
- No se documentan capacidades de generacion libre, vision, audio, tool calling ni agentes; la orientacion del modelo es de seguridad.
- Soporte multilingue: no disponible.
- Uso como capa previa (filtrado de entrada) o posterior (sancion de salida) a un modelo generador: inferible del caso de uso, pero no confirmado en la informacion disponible.

## Casos de uso

- Filtrado de entradas en chatbots de atencion al cliente: el modelo se ejecuta como servicio previo al LLM principal para bloquear mensajes de usuario con patrones de inyeccion antes de que lleguen al modelo generador, reduciendo el riesgo de secuestro de instrucciones del sistema.
- Proteccion de agentes con tool calling: en flujos donde un agente invoca APIs o funciones, el clasificador revisa las instrucciones recibidas de fuentes externas (correos, documentos, paginas web) antes de permitir una accion, evitando ejecucion de comandos no previstos.
- Moderacion en plataformas de contenido generado: se usa como guardrail de bajo coste para etiquetar entradas que intentan manipular asistentes, integrandose en colas de moderacion asincrona con vLLM.
- Seguridad en pipelines RAG: al recuperar fragmentos de documentos externos, el modelo evalua si esos fragmentos contienen texto disenado para inyectar instrucciones, un ataque documentado como indirect prompt injection.
- Evaluacion y auditoria de red-teaming: los equipos de seguridad pueden procesar lotes de prompts adversarios y obtener una señal de clasificacion automatizada para ampliar sus pruebas de robustez.
- Capa de defensa en aplicaciones multi-tenant: un proveedor de API puede ejecutar el modelo como servicio transversal para todos los clientes, aislado del modelo principal, de modo que una incidencia de seguridad no afecte al generador.
- Monitorizacion de trazas en produccion: clasificacion retrospectiva de historiales de conversacion para detectar intentos de ataque no bloqueados y generar alertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. Con un tamano de 30B y pesos en precision de 16 bits, la inferencia requeriria del orden de 60 GB de VRAM; en cuantizacion de 8 bits, alrededor de 30-35 GB; en 4 bits, alrededor de 18-20 GB. estas cifras son estimaciones por tamano y no valores publicados por el autor.
- El repositorio ocupa 0,1 GB segun los metadatos, lo que no es coherente con pesos de 30B en precision completa; puede tratarse de pesos cuantizados, de cabeceras de clasificacion o de un repositorio incompleto. No se puede confirmar.
- GPU recomendadas: no disponibles. Por tamano, cabria esperar GPU de datacenter como A100, H100 o L40S para precision alta, o GPU consumer de 24 GB solo en cuantizaciones agresivas.
- Compatibilidad consumer: no confirmada. Con cuantizacion de 4 bits podria entrar en GPU de 24 GB como RTX 4090 o RTX 3090, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: vLLM (soportado segun las etiquetas del repositorio). Otros runtimes como llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de la misma familia o del mismo caso de uso (clasificadores guardrail de prompt injection basados en LLM de 30B). Los modelos guardrail existentes suelen ser de menor tamano (clasificadores BERT o modelos de 1-7B), pero no se dispone de datos verificados para una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hirundo-io/activationguard-muse-glimmer-1.5-30b-prompt-injection | no disponible (identificador 30B) | no disponible | hirundo-activationguard-guard-license | Gated en Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentacion de sesgos de idioma, dominio o tipo de ataque.
- Riesgo de alucinacion: el modelo es de tipo guardrail, pero no se documenta su tasa de falsos positivos ni de falsos negativos en prompt injection. En produccion, un falso negativo implica un ataque no bloqueado; un falso positivo, una entrada legitima rechazada.
- Limitaciones de contexto e idioma: no disponibles. No se confirma soporte multilingue, lo que es critico si la aplicacion atiende usuarios fuera del idioma principal de entrenamiento.
- Cobertura de ataques: no se detalla si el modelo cubre inyeccion directa e indirecta, jailbreaks, codificacion ofuscada o ataques multi-turno.
- Licencia: hirundo-activationguard-guard-license es una licencia "other" no estandar; es imprescindible revisar sus terminos antes de uso comercial, ya que puede imponer restricciones de atribucion, de redistribucion o de uso en contexto de defensa. No se asume permisividad comercial.
- Acceso restringido (gated): la descarga requiere aceptar condiciones en Hugging Face, lo que puede bloquear automatizaciones de CI/CD si no se gestiona un token con permisos.
- Coherencia del repositorio: el tamano de 0,1 GB publica no concuerda con un modelo de 30B en precision completa; conviene verificar el contenido real antes de planificar el despliegue.
- No hay publicacion de benchmarks, por lo que no se puede validar su eficacia frente a clasificadores mas ligeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hirundo-io/activationguard-muse-glimmer-1.5-30b-prompt-injection
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- No se encontraron papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
