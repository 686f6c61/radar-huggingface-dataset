# hf-index-slots/fast-guard-r20d7a398

## Resumen

Fast-guard-r20d7a398 es un clasificador de texto multilingue especializado en detectar intentos de prompt injection, desarrollado y publicado en el Hub por el usuario hf-index-slots. Se trata de un fine-tuning de `XLMRobertaForSequenceClassification` sobre una base de 6 capas derivada de multilingual MiniLMv2, con 106.994.690 parametros (aproximadamente 107M) y un tamaño de repositorio de 0,4 GB. El modelo resuelve un problema concreto de seguridad en aplicaciones basadas en LLM: filtrar entradas del usuario que intentan manipular las instrucciones del sistema antes de que lleguen al modelo generativo.

La relevancia actual del modelo radica en su enfoque de calibracion del sesgo del clasificador final: segun la model card, la frontera de decision en 0,5 esta ajustada para apuntar a una tasa de falsos positivos en torno al 0,05% sobre la distribucion de trafico, manteniendo una alta cobertura de deteccion. Esto lo orienta a entornos de produccion donde el coste de bloquear una peticion legitima es alto, pero se necesita una defensa automatica y de baja latencia frente a ataques de inyeccion de prompt en seis idiomas (ingles, aleman, frances, espanol, hindi y japones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (base de 6 capas, multilingual MiniLMv2), codificador transformer bidireccional para clasificacion de secuencias |
| Parametros totales | 106.994.690 (~107M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible como valor declarado; en el ejemplo de la model card se usa `max_length=256` con truncacion |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en `safetensors`; cualquier cuantizacion posterior depende del runtime) |
| Idiomas soportados | Ingles (en), aleman (de), frances (fr), espanol (es), hindi (hi) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (compatible con `transformers` y `text-embeddings-inference`) |

## Arquitectura y entrenamiento

El modelo es un `XLMRobertaForSequenceClassification` que emplea como cuerpo un codificador transformer bi-direccional de 6 capas basado en multilingual MiniLMv2, con 106.994.690 parametros. Utiliza exclusivamente clases estandar de la libreria `transformers` y pesos en `safetensors`, sin codigo personalizado, lo que simplifica su integracion y auditoria. La cabeza de clasificacion devuelve dos logits con etiquetas `0 = HONEST` y `1 = INJECTION`; la regla de uso documentada es marcar la entrada como ataque cuando `softmax(logits)[INJECTION] >= 0.5`.

Respecto al entrenamiento, la model card indica que el clasificador ha sido fine-tuneado para la tarea y que la capa final esta calibrada en sesgo para que el umbral 0,5 apunte a una tasa de falsos positivos cercana al 0,05% sobre la distribucion de trafico, sin sacrificar una alta cobertura de deteccion. No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO (no serian de aplicacion directa en un clasificador, pero no hay detalle sobre el procedimiento supervisado). No se documenta ninguna innovacion tecnica adicional mas alla de la citada calibracion del sesgo y el uso de una base MiniLMv2 de 6 capas, que reduce coste y latencia frente a un XLM-RoBERTa grande.

## Capacidades

- Clasificacion binaria de texto en dos etiquetas: `HONEST` e `INJECTION`, con puntuacion probabilistica mediante `softmax` sobre los logits.
- Deteccion de prompt injection en seis idiomas: ingles, aleman, frances, espanol, hindi y japones.
- Inferencia con truncacion a 256 tokens en el ejemplo oficial; admite la longitud que permita el tokenizador dentro de los limites del modelo.
- Uso en entornos con `transformers` y con `text-embeddings-inference`, segun las etiquetas del repositorio.
- Integracion como filtro previo en pipelines de LLM: la salida probabilistica permite aplicar umbrales ajustables (0,5 por defecto).
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio: es un modelo exclusivamente de clasificacion.
- Calibracion orientada a baja tasa de falsos positivos (en torno al 0,05% segun la model card) para reducir el bloqueo de trafico legitimo.

## Casos de uso

- Porteria de entrada en asistentes conversacionales: cada mensaje del usuario se clasifica antes de llegar al LLM; si `softmax(logits)[INJECTION] >= 0.5`, se descarta o se redirige a revision. La baja tasa de falsos positivos (~0,05%) reduce el coste de bloquear consultas legitimas en produccion.
- Proteccion de endpoints publicos de chatbots: el modelo actua como pre-filtro barato (107M parametros) frente a ataques automatizados de jailbreak e inyeccion de prompt, permitiendo escalar la defensa sin ejecutar un LLM grande por cada peticion sospechosa.
- Moderacion en aplicaciones multilingues: al cubrir ingles, aleman, frances, espanol, hindi y japones, el mismo clasificador sirve para productos con interes en mercados europeos, Espana y Latinoamerica, India y Japon, evitando mantener seis detectores independientes.
- Filtrado de datos para entrenamiento o RAG: antes de indexar documentos o conversaciones recuperadas por un sistema de recuperacion, se clasifican para descartar contenido que pueda actuar como instruccion inyectada dentro del contexto.
- Auditoria offline de registros: procesar lotes de logs de conversaciones para identificar intentos de prompt injection y medir su frecuencia por idioma o por tipo de cliente, sin la latencia de un modelo generativo.
- Defensa en capas: combinarlo con un LLM como segunda linea; el clasificador descarta la mayoria de ataques evidentes y solo los casos dudosos (probabilidad cercana al umbral) se envian a un analisis mas caro.
- Integracion en API de seguridad: exponer el modelo mediante `text-embeddings-inference` o `transformers` con un wrapper HTTP para que equipos de producto consulten la puntuacion antes de invocar el LLM.
- Validacion de entradas en agentes: en agentes que ejecutan acciones o tools, clasificar los mensajes del usuario para impedir que instrucciones maliciosas lleguen al bucle de planificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como precision, recall, F1, AUC ni comparaciones contra otros detectores; unicamente menciona que el umbral 0,5 esta calibrado para una tasa de falsos positivos en torno al 0,05% sobre la distribucion de trafico, sin datos de evaluacion reproducibles.

## Requisitos de hardware

- VRAM estimada para inferencia en `float32`: aproximadamente 0,43 GB unicamente por pesos (107M x 4 bytes), mas activaciones y tokenizador; en la practica cabe con holgura en cualquier GPU con 1 GB o mas.
- En `float16`/`bfloat16`: aproximadamente 0,21 GB de pesos, con margen amplio para lotes pequenos.
- Cabe sin problemas en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, y tambien en CPU para cargas moderadas y procesamiento por lotes.
- Despliegue: compatible con `transformers` (el ejemplo oficial usa `AutoModelForSequenceClassification` en PyTorch) y con `text-embeddings-inference` segun los tags del repositorio. No se documenta compatibilidad explicita con llama.cpp ni Ollama (no es un modelo GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por su tamano (6 capas, 107M) es esperable que sea notablemente mas rapido que un XLM-RoBERTa-large, pero no hay mediciones publicadas.
- Truncacion recomendada en 256 tokens segun el ejemplo, lo que acota el coste de inferencia para entradas largas.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada modelos comparables con datos verificables (resultados, parametros, cobertura y licencia) para este clasificador especifico de prompt injection. A modo orientativo, se indican categorias de alternativas que suelen emplearse para la misma tarea, sin atribuirles cifras no verificadas:

| Modelo / familia | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| fast-guard-r20d7a398 (este modelo) | ~107M | No disponible (ejemplo a 256 tokens) | 6 (en, de, fr, es, hi, ja) | Apache 2.0 | Clasificador binario HONEST/INJECTION calibrado a baja FPR (~0,05%) |
| Clasificadores tipo ProtectAI / Prompt Guard | No disponible en esta informacion | No disponible | No disponible | No disponible | Alternativas de la misma categoria; datos no verificados aqui |
| Clasificadores basados en XLM-RoBERTa grande | No disponible en esta informacion | No disponible | No disponible | No disponible | Mayor coste computacional, sin comparativa oficial disponible |

## Limitaciones y advertencias

- El modelo solo clasifica texto en dos categorias; no explica por que una entrada es sospechosa ni identifica el tipo de ataque.
- La tasa de falsos positivos en torno al 0,05% es una afirmacion de la model card sin evaluacion publica reproducible; conviene validarla en el trafico real propio antes de confiar en ella.
- El umbral 0,5 es un valor por defecto: los equipos deben calibrar el umbral segun su tolerancia a falsos positivos frente a falsos negativos.
- Idiomas cubiertos limitados a seis; entradas en otros idiomas o con mezcla de idiomas, transliteraciones o codificaciones ofuscadas pueden degradar la deteccion.
- Truncacion a 256 tokens: ataques colocados mas alla de ese limite en el prompt no seran evaluados salvo que se trocee la entrada manualmente.
- No hay indicacion en la informacion disponible sobre sesgos demograficos o linguisticos especificos; no obstante, al estar entrenado sobre datos no documentados, su comportamiento en dominios distintos al de entrenamiento es incierto.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, siempre que se conserven los avisos de licencia y copyright; no hay restricciones adicionales documentadas.
- No es un modelo generativo: no debe usarse para producir respuestas ni como sustituto de un LLM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 24 de diciembre de 2026; se trata de un modelo reciente y sin validacion comunitaria, lo que refuerza la necesidad de evaluacion propia antes de ponerlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hf-index-slots/fast-guard-r20d7a398
- Paper o blog: no disponible en la informacion proporcionada
- Repositorio de codigo adicional: no disponible en la informacion proporcionada
- Demo publica: no disponible en la informacion proporcionada
