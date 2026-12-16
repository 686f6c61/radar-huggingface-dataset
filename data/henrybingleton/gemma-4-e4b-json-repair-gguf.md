# HenryBingleton/gemma-4-E4B-json-repair-GGUF

## Resumen

Gemma-4-E4B-json-repair-GGUF es un ajuste fino del modelo Google Gemma 4 E4B (variante instruction-tuned) especializado en una tarea muy concreta: convertir JSON roto, truncado o contaminado en JSON valido y parseable. Lo publica el usuario HenryBingleton bajo licencia Apache 2.0 y se distribuye unicamente en formato GGUF cuantizado a Q8_0 (8,01 GB), pensado para ejecutarse en local con llama.cpp, LM Studio o cualquier servidor compatible con la API de OpenAI.

El problema que resuelve es frecuente en produccion: modelos, servidores y scripts generan salidas que casi son JSON pero fallan al parsear por comas ausentes, comillas simples, valores Python (`True`, `None`), bloques cortados a mitad de cadena, comentarios, fences de Markdown o lineas de log mezcladas. Segun la model card, el ajuste eleva la tasa de JSON valido del 96,8 % al 100 % y la coincidencia exacta de claves y valores del 93,2 % al 98,0 % sobre 250 ejemplos reservados.

El modelo base tiene 7.518.069.290 parametros de pesos completos segun los metadatos del Hub, aunque la nomenclatura E4B sugiere una arquitectura con parametros efectivos reducidos; la informacion disponible no detalla la arquitectura interna ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de google/gemma-4-E4B-it) |
| Parametros totales | 7.518.069.290 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base en la informacion proporcionada. El ajuste se realizo sobre google/gemma-4-E4B-it y se distribuye como un unico fichero GGUF Q8_0 de 8,01 GB. El pipeline de generacion de datos es el elemento mas documentado: se generaron payloads JSON validos en 18 dominios realistas (manifiestos de Kubernetes, webhooks de Stripe, estado de Terraform, politicas IAM de AWS, llamadas a herramientas MCP, pipelines de CI/CD y configuraciones de servidores LLM, entre otros), se corrompieron deliberadamente con combinaciones de ocho tipos de fallo y se validaron con una herramienta determinista de reparacion (Signal Refinery V2). Solo se conservaron los ejemplos cuya reparacion coincidia al 100 % con el original: el 99,6 % se corrigio solo con la herramienta y el 0,4 % con ayuda de un modelo.

El conjunto final son 2.500 ejemplos verificados, divididos en 2.250 para entrenamiento y 250 reservados para evaluacion, balanceados por dominio y tipo de fallo y sin duplicados entre ambos. Los hiperparametros de entrenamiento (metodo, epocas, tasa de aprendizaje, hardware) aparecen como marcadores vacios en la model card, por lo que no estan disponibles. Tampoco se especifica si el entrenamiento cubrio reparacion directa, reparacion con etiquetas think o ambas.

## Capacidades

- Reparacion de JSON roto: reconstruye payloads con claves y valores preservados y devuelve unicamente JSON valido.
- Manejo de ocho tipos de fallo: cortes de stream a mitad de cadena u objeto, truncamiento con llaves o corchetes sin cerrar, comas ausentes o sobrantes, volcados de Python/JavaScript (`True`, `False`, `None`, comillas simples, claves sin comillas), estilo de configuracion laxo (comentarios `//` y `#`, comas finales), desajustes de corchetes internos, envoltorios conversacionales tipo "Sure! Here's your JSON:" con fences de Markdown y logs ruidosos con marcas de tiempo o lineas ajenas.
- Extraccion de payload desde texto mixto: separa la configuracion relevante de lineas de log o ruido circundante.
- Salida determinista a temperatura 0, orientada a integracion directa con `json.loads()`.
- No se documentan capacidades de razonamiento general, codigo, matematicas, vision, tool calling nativo ni agentes; el ajuste esta focalizado en la tarea de reparacion.

## Casos de uso

- Middleware de saneamiento en pipelines LLM: interceptar la salida de otro modelo antes de pasarla a `json.loads()` y reparar comas, comillas o truncamientos; el ajuste reduce los fallos de parseo al 0 % en la evaluacion publicada.
- Recuperacion de respuestas truncadas por limite de tokens: cuando una generacion se corta a mitad de objeto, el modelo cierra la estructura y devuelve el JSON completo con los campos ya emitidos.
- Limpieza de configuraciones escritas a mano: ficheros con comentarios `//`, comas finales o valores `True`/`None` se normalizan a JSON estricto antes de cargarlos en servicios que no toleran sintaxis laxa.
- Extraccion de payloads desde logs de servidor: aisla el objeto de configuracion o el evento relevante de lineas de log con marcas de tiempo y prefijos, util en post-mortems y auditoria.
- Validacion de llamadas a herramientas MCP: normaliza argumentos de function calling generados por modelos que producen JSON imperfecto antes de invocar la herramienta.
- Preprocesado en CI/CD: reparar manifiestos de Kubernetes, estado de Terraform o politicas IAM alterados por plantillas o scripts antes de aplicarlos, evitando fallos de despliegue por sintaxis.
- Normalizacion de webhooks: convertir cargas de Stripe u otros servicios que llegan con formato mixto o parcialmente serializado en JSON estricto para su ingesta.

## Benchmarks y rendimiento

Evaluacion sobre 250 ejemplos reservados, temperatura 0,0, comparando el modelo base con el ajuste:

| Metrica | Gemma 4 E4B base | Este ajuste | Cambio |
|---|---|---|---|
| Salida es JSON valido | 96,8 % (242/250) | 100,0 % (250/250) | +3,2 pts |
| Coincidencia exacta de clave y valor | 93,2 % (233/250) | 98,0 % (245/250) | +4,8 pts |

Desglose por tipo de fallo mas dificil:

| Tipo de fallo | Base | Ajuste | Cambio |
|---|---|---|---|
| Stream cortado a mitad de cadena | 76,7 % (23/30) | 90,0 % (27/30) | +13,3 pts |
| Payloads truncados | 89,7 % (26/29) | 96,6 % (28/29) | +6,9 pts |
| Volcados de dict Python/JS (`True`, `None`, comillas simples) | 93,9 % (31/33) | 100,0 % (33/33) | +6,1 pts |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 9-10 GB libres segun la model card para el unico fichero Q8_0 de 8,01 GB.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que funciona en CPU pero que una GPU es mucho mas rapida.
- Cabe en GPU de consumo: si, en tarjetas con al menos 10-12 GB de VRAM (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090); en tarjetas de 8 GB habria que recurrir a offload parcial a RAM o a una cuantizacion menor no publicada en este repo.
- Opciones de despliegue: llama.cpp (`llama-server` con API compatible con OpenAI), LM Studio y cualquier runtime que cargue GGUF; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-E4B-json-repair-GGUF (este) | 7.518.069.290 (pesos completos) | no disponible | Reparacion de JSON | Apache 2.0 | GGUF Q8_0 |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | Proposito general | no disponible en esta ficha | no disponible |
| HenryBingleton/Gemma-4-E4B-json-repair-V4-GGUF | no disponible | no disponible | Version posterior de reparacion de JSON | no disponible | GGUF |

La model card indica que existe una version mas reciente, Gemma-4-E4B-json-repair-V4-GGUF, que conviene evaluar antes de adoptar esta. No se dispone de datos de otros modelos de reparacion de JSON comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta orientado a una unica tarea; no debe usarse como modelo conversacional general ni para generacion de codigo o razonamiento fuera del ambito de reparacion de JSON.
- Solo se declara soporte de ingles; el comportamiento con texto o claves en otros idiomas no esta documentado.
- La coincidencia exacta es del 98,0 %: en 5 de 250 casos el modelo devolvio JSON valido pero con alguna clave o valor incorrecto, por lo que en flujos criticos conviene validar el resultado contra un esquema.
- El modelo puede envolver la salida en fences de Markdown; la propia model card recomienda eliminarlos o activar gramatica/esquema JSON en LM Studio o llama.cpp para garantizar el parseo.
- Requiere usar el system prompt de entrenamiento ("You are a strict JSON recovery engine...") y temperatura 0 para reproducir los resultados publicados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Google y no se detallan en esta ficha las condiciones adicionales que pudieran aplicar al modelo original.
- Riesgo de alucinacion en campos ausentes por truncamiento: cuando el payload original se corta, el modelo no puede recuperar valores que nunca se emitieron y podria completar estructuras de forma plausible pero incorrecta.
- Los hiperparametros de entrenamiento no estan documentados, lo que dificulta reproducir el ajuste.
- Existe una version V4 mas reciente; esta version puede quedar sin mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenryBingleton/gemma-4-E4B-json-repair-GGUF
- Version posterior: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-V4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/HenryBingleton/signal-refinery-json-sample
