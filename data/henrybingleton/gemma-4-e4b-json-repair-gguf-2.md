# HenryBingleton/Gemma-4-E4B-json-repair-GGUF

## Resumen

Gemma-4-E4B-json-repair-GGUF es un ajuste fino (fine-tune) del modelo instructivo google/gemma-4-E4B-it de Google, publicado por el usuario HenryBingleton bajo licencia Apache 2.0. Su proposito es concreto: recibir JSON roto o contaminado (streams cortados, comas ausentes, dumps de Python con `True`/`None`, comentarios, fences de Markdown, lineas de log mezcladas) y devolver unicamente JSON valido y parseable, preservando todas las claves y valores originales. Se distribuye en formato GGUF cuantizado en Q8_0, con un tamano de repositorio de 8,0 GB.

El modelo esta pensado para ejecutarse en local en un equipo convencional: el autor recomienda entre 9 y 10 GB de RAM o VRAM libres, funciona en CPU aunque con GPU es notablemente mas rapido. La relevancia practica esta en el ambito de los pipelines de agentes, tool calling y salidas estructuradas, donde los LLM producen con frecuencia JSON casi valido que rompe el parseo en produccion. El ajuste se entreno sobre un dataset propio (HenryBingleton/signal-refinery-json-sample) de 2.500 ejemplos verificados por igualdad exacta contra el JSON original, repartidos en 2.250 de entrenamiento y 250 de test.

El autor advierte de que existe una version mas reciente: Gemma-4-E4B-json-repair-V4-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E4B-it; detalles de arquitectura del modelo base no disponibles) |
| Parametros totales | 7.518.069.290 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits), unico fichero GGUF publicado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Otros datos del repositorio: pipeline `text-generation`, etiquetas `gguf`, `json-repair`, `structured-output`, `function-calling`, `mcp`, `fine-tuned`, `signal-refinery`, `conversational`, `endpoints_compatible`. Tamano del repo: 8,0 GB. Descargas registradas: 605. Creado el 2026-12-10, actualizado el 2026-12-14.

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo instructivo de aproximadamente 7.500 millones de parametros, y se especializa mediante ajuste fino supervisado para una tarea unica de reparacion de JSON. La model card no detalla la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones) ni los hiperparametros del ajuste: los campos de metodo (LoRA/QLoRA, epocas, learning rate, pista de entrenamiento, hardware) aparecen como plantillas sin rellenar en el README.

El proceso de construccion del dataset si esta documentado en cuatro pasos: generacion de payloads JSON validos y realistas en 18 dominios (manifiestos de Kubernetes, webhooks de Stripe, estado de Terraform, politicas IAM de AWS, llamadas a herramientas MCP, pipelines de CI/CD, configuraciones de servidores LLM, entre otros); corrupcion deliberada con combinaciones de ocho tipos de fallo (cortes de stream, truncamiento, comas ausentes o sobrantes, dumps de Python/JS, estilo de config laxa con comentarios y comas finales, desajustes de corchetes internos, envoltorios conversacionales de LLM y logs ruidosos); reparacion verificada con una herramienta determinista (Signal Refinery V2), conservando solo los ejemplos cuya reparacion coincidia al 100% con el original (el 99,6% se resolvio solo con la herramienta y el 0,4% con ayuda de un modelo); y particion en 2.250 ejemplos de entrenamiento y 250 de test, sin duplicados entre ambos conjuntos y balanceados por dominio y tipo de fallo.

## Capacidades

- Reparacion de JSON roto: reconstruye payloads a partir de streams cortados a mitad de cadena u objeto, truncamientos sin llaves o corchetes de cierre, comas ausentes o extra, corchetes internos desajustados, comentarios de estilo `//` y `#`, comas finales y dumps de Python/JavaScript (`True`/`False`/`None`, comillas simples, claves sin comillas).
- Extraccion desde texto ruidoso: aisla el payload JSON de envoltorios conversacionales del tipo "Sure! Here's your JSON:", fences de codigo Markdown, marcas de tiempo, prefijos de log y lineas de log no relacionadas intercaladas.
- Preservacion de claves y valores: el objetivo declarado es devolver exactamente el JSON original reparado, no una version reinterpretada.
- Salida estructurada: la tarea es emitir unicamente JSON valido y parseable, sin texto adicional.
- Integracion en flujos de function calling y MCP: el dataset de entrenamiento incluye llamadas a herramientas MCP y configuraciones de pipelines, por lo que el modelo esta orientado a esos escenarios.
- Conversacional: etiquetado como `conversational`, con un system prompt especifico de entrenamiento.
- No se declaran capacidades de vision, audio, razonamiento extendido ni generacion de codigo general fuera del ambito JSON.

## Casos de uso

- Saneamiento de salidas de LLM en produccion: colocar el modelo como paso posterior a cualquier generador de texto que deba emitir JSON (respuestas de API, extraccion de datos, clasificacion) para garantizar que la salida sea parseable antes de pasarla a `json.loads()`. El autor reporta un 100% de salida JSON valido en su conjunto de test, frente al 96,8% del modelo base.
- Pipelines de agentes y tool calling: cuando un agente genera argumentos de funcion o llamadas MCP con comas ausentes, comillas simples o envoltorios conversacionales, el modelo recupera la llamada limpia y permite reintentar la ejecucion sin fallo de parseo.
- Extraccion de configuracion desde logs: en entornos de observabilidad, recuperar manifiestos de Kubernetes, politicas IAM de AWS o estados de Terraform que aparecen mezclados con marcas de tiempo y lineas de log no relacionadas.
- Post-procesado de webhooks y eventos: reparar payloads de Stripe u otros servicios que llegan truncados o con formato laxo (comentarios, comas finales) antes de validarlos contra un esquema.
- Recuperacion de streams interrumpidos: cuando una respuesta en streaming se corta a mitad de cadena por timeout o desconexion, el modelo reconstruye el objeto completo a partir del fragmento recibido; es el tipo de fallo donde el autor reporta la mayor mejora (de 76,7% a 90,0% de acierto exacto).
- Normalizacion de configuraciones escritas a mano: ficheros de configuracion con estilo permisivo (comentarios, comillas simples, claves sin comillas) se convierten en JSON estricto para consumo por herramientas que no toleran esas variantes.
- Ejecucion local en estaciones de trabajo: al caber en 9-10 GB de RAM o VRAM, puede desplegarse en el propio portatil o servidor del desarrollador mediante llama.cpp o LM Studio, sin depender de API externas, util en entornos con requisitos de privacidad o sin conectividad.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 250 ejemplos reservados del entrenamiento, a temperatura 0,0. "Exact match" significa coincidencia perfecta de todas las claves y valores con el JSON original.

| Metrica | Gemma 4 E4B base | Este fine-tune | Cambio |
|---|---|---|---|
| Salida es JSON valido | 96,8% (242/250) | 100,0% (250/250) | +3,2 puntos |
| Coincidencia exacta de claves y valores | 93,2% (233/250) | 98,0% (245/250) | +4,8 puntos |

Desglose por tipo de fallo (solo los tres publicados en la model card):

| Tipo de fallo | Base | Fine-tune | Cambio |
|---|---|---|---|
| Stream cortado a mitad de cadena | 76,7% (23/30) | 90,0% (27/30) | +13,3 puntos |
| Payloads truncados | 89,7% (26/29) | 96,6% (28/29) | +6,9 puntos |
| Dumps de dict de Python/JS (`True`, `None`, comillas simples) | 93,9% (31/33) | 100,0% (33/33) | +6,1 puntos |

El autor indica que los datos por categoria de los otros cinco tipos de fallo (comas ausentes, config laxa con comentarios, envoltorio conversacional, desajuste de corchetes internos, logs ruidosos) quedan como filas opcionales sin rellenar en la model card. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 9-10 GB libres para el unico fichero GGUF Q8_0 de 8,01 GB, segun el autor.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que funciona en CPU pero que una GPU es mucho mas rapida.
- GPU de consumo: el requisito de 9-10 GB encaja en tarjetas con 12 GB o mas de VRAM (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4080, RTX 4090); en tarjetas de 8 GB no cabria la cuantizacion Q8_0 publicada.
- Opciones de despliegue: llama.cpp (`llama-server -hf HenryBingleton/Gemma-4-E4B-json-repair-GGUF --temp 0`, servidor compatible con OpenAI en el puerto 8080 por defecto) y LM Studio (busqueda por el ID del repositorio y temperatura 0). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en reparacion de JSON | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-json-repair-GGUF | 7.518.069.290 | no disponible | 100% JSON valido y 98,0% exact match en el test del autor (250 ejemplos) | Apache 2.0 | GGUF Q8_0 en Hugging Face |
| google/gemma-4-E4B-it (modelo base) | 7.518.069.290 | no disponible | 96,8% JSON valido y 93,2% exact match en el mismo test | Apache 2.0 (segun el fine-tune) | Hugging Face |
| Gemma-4-E4B-json-repair-V4-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (version posterior recomendada por el autor) |

No se dispone de datos de otros modelos especializados en reparacion de JSON para comparar parametros, contexto ni rendimiento.

## Limitaciones y advertencias

- El modelo esta entrenado y etiquetado unicamente para ingles; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- El conjunto de evaluacion es propio (250 ejemplos generados sinteticamente y corrompidos de forma controlada); los porcentajes de acierto no equivalen a un benchmark independiente y pueden no trasladarse a distribuciones de fallos distintas de las ocho categorias cubiertas.
- El autor recomienda usar el system prompt de entrenamiento exacto ("You are a strict JSON recovery engine..."); desviarse de el puede degradar el comportamiento.
- La salida puede incluir fences de Markdown; el autor aconseja eliminarlos antes de `json.loads()` o activar gramatica JSON o validacion por esquema en LM Studio o llama.cpp.
- Con temperatura 0,0 es como se obtuvieron los resultados publicados; temperaturas mayores no estan evaluadas y podrian introducir variabilidad.
- El modelo esta orientado a una tarea unica de reparacion; no debe esperarse de el generacion general, razonamiento ni codigo fuera de ese ambito.
- Existe una version mas reciente (V4) que el autor recomienda en lugar de esta.
- Riesgo de alucinacion: al reconstruir JSON truncado, el modelo debe inferir contenido ausente; aunque el entrenamiento exige coincidencia exacta con el original, en casos fuera de distribucion podria inventar claves o valores plausibles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Google y conviene verificar los terminos de Gemma que apliquen en la practica.
- La model card no documenta hiperparametros de entrenamiento ni detalles de arquitectura del modelo base; la reproducibilidad del ajuste no esta garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-GGUF
- Version posterior recomendada: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-V4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/HenryBingleton/signal-refinery-json-sample
