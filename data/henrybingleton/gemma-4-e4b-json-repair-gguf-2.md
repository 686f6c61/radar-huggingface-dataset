# HenryBingleton/Gemma-4-E4B-json-repair-GGUF

## Resumen

Gemma 4 E4B — Signal Refinery JSON Repair (GGUF) es un ajuste fino (fine-tune) del modelo instructivo de Google Gemma 4 E4B, publicado por el usuario HenryBingleton bajo licencia Apache 2.0. Su proposito es muy concreto: recibir texto con JSON roto o contaminado y devolver exclusivamente el JSON valido, preservando claves y valores. El modelo base es un transformer denso de aproximadamente 7.518 millones de parametros (segun los pesos en safetensors del repositorio), lo que lo situa en la gama de modelos pequenos ejecutables en hardware de consumo.

El problema que resuelve es recurrente en produccion: modelos LLM, servidores y scripts generan JSON casi correcto (streams cortados, comas faltantes, `True` de Python en lugar de `true`, envoltorios conversacionales, lineas de log mezcladas). En lugar de parchear cada caso con expresiones regulares o heuristica ad hoc, este fine-tune convierte la reparacion en una tarea de generacion de texto con salida determinista.

Es relevante ahora porque el ecosistema de agentes y function calling depende de salidas estructuradas fiables, y un modelo local de ~7.500 millones de parametros que garantiza JSON parseable (100% en su conjunto de prueba) reduce la necesidad de capas de validacion y reintentos en pipelines de automatizacion. La distribucion se hace en formato GGUF cuantizado Q8_0 (8,01 GB), pensado para llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Gemma 4 E4B) |
| Parametros totales | 7.518.069.290 (~7.500 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits); unico archivo publicado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del instructivo Gemma 4 E4B, que emplea una arquitectura transformer densa con atencion de contexto largo (la longitud exacta no se especifica en la informacion disponible). El ajuste se realizo sobre el checkpoint `google/gemma-4-E4B-it` y se distribuye unicamente en GGUF Q8_0, lo que implica que los pesos originales en safetensors no estan incluidos en este repositorio.

El proceso de construccion del dataset es el aspecto mas destacable: se generaron payloads JSON validos y realistas en 18 dominios (manifiestos de Kubernetes, webhooks de Stripe, estado de Terraform, politicas IAM de AWS, llamadas a herramientas MCP, pipelines de CI/CD, configuraciones de servidores LLM, entre otros); cada uno se corrompio deliberadamente combinando ocho tipos de fallo (cortes de stream, truncamiento, comas ausentes o extra, dumps de Python/JavaScript, estilo de configuracion laxa con comentarios, desajustes de corchetes, envoltorios conversacionales y logs ruidosos). Cada ejemplo roto se paso por una herramienta determinista de reparacion (Signal Refinery V2) y se conservo unicamente si la reparacion coincidia al 100% con el original (99,6% de los casos resueltos por la herramienta sola, 0,4% con ayuda de un modelo). El conjunto final de 2.500 ejemplos verificados se dividio en 2.250 para entrenamiento y 250 retenidos para prueba, sin duplicados entre ambos.

Los hiperparametros de entrenamiento (metodo LoRA/QLoRA, numero de epocas, tasa de aprendizaje, hardware y si se entreno con etiquetas think) no estan disponibles: la model card deja esos campos como plantillas sin rellenar. Tampoco se documenta si hubo RLHF o DPO; el ajuste parece ser un fine-tune supervisado sobre pares (texto roto, JSON reparado).

## Capacidades

- Reparacion de JSON roto: convierte texto invalido en JSON parseable preservando claves y valores, con una tasa de coincidencia exacta del 98,0% en su conjunto de prueba.
- Manejo de ocho tipos de fallo: cortes de stream, truncamiento, comas ausentes o extra, dumps de Python/JavaScript (`True`, `None`, comillas simples), configuracion laxa con comentarios `//` y `#`, desajustes de corchetes internos, envoltorios conversacionales y logs ruidosos.
- Extraccion de payloads embebidos: recupera el JSON subyacente de texto con prefijos de log, timestamps y lineas irrelevantes.
- Salida determinista con temperatura 0: disenado para producir siempre JSON parseable en ese regimen.
- Soporte de function calling y MCP: los datos de entrenamiento incluyen llamadas a herramientas MCP y payloads de function calling, por lo que reconoce esas estructuras.
- Integracion con servidores compatibles con OpenAI: funciona a traves de `llama-server` y de LM Studio, con soporte de gramatica JSON o enforcement de esquema.
- Capacidades multilingues: limitadas al ingles segun la model card; no se declaran otros idiomas.
- Generacion de texto general: heredada del modelo base, aunque el fine-tune esta orientado a la tarea de reparacion.

## Casos de uso

- Middleware de reparacion en pipelines de agentes: interceptar la salida de un LLM antes de parsearla con `json.loads()` y reparar automaticamente los casos en que el stream se corta o incluye texto conversacional, evitando reintentos costosos contra el modelo principal.
- Procesamiento de webhooks y eventos: limpiar payloads de Stripe u otros servicios que llegan con comas faltantes o truncados por limites de tamano, restaurando la estructura antes de persistirla en base de datos.
- Normalizacion de configuraciones de infraestructura: reparar manifiestos de Kubernetes, estado de Terraform o politicas IAM de AWS que han sido editados a mano con comentarios, comillas simples o comas finales, para validarlos contra su esquema.
- Limpieza de logs de servidores LLM: extraer el JSON de configuracion embebido en lineas de log con timestamps y prefijos, un escenario cubierto explicitamente por los datos de entrenamiento.
- Validacion en CI/CD: integrar el modelo como paso previo a la validacion de esquemas en pipelines, de modo que los ficheros de configuracion rotos se reparen antes de fallar el build.
- Reparacion de llamadas a herramientas MCP: normalizar las invocaciones de herramientas generadas por agentes que producen JSON invalido, manteniendo la compatibilidad con el protocolo.
- Post-procesado en aplicaciones de escritorio: ejecucion local en CPU o GPU de consumo para reparar JSON sin enviar datos a servicios en la nube, util en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 250 ejemplos retenidos del entrenamiento, a temperatura 0,0:

| Metrica | Gemma 4 E4B original | Este fine-tune | Cambio |
|---|---|---|---|
| Salida es JSON valido | 96,8% (242/250) | 100,0% (250/250) | +3,2 pts |
| Coincidencia exacta de clave y valor | 93,2% (233/250) | 98,0% (245/250) | +4,8 pts |

Desglose por tipo de fallo mas dificil:

| Tipo de fallo | Original | Fine-tune | Cambio |
|---|---|---|---|
| Stream cortado a mitad de string | 76,7% (23/30) | 90,0% (27/30) | +13,3 pts |
| Payloads truncados | 89,7% (26/29) | 96,6% (28/29) | +6,9 pts |
| Dumps de dict de Python/JS (`True`, `None`, comillas simples) | 93,9% (31/33) | 100,0% (33/33) | +6,1 pts |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 9-10 GB libres segun el autor, para el unico archivo GGUF Q8_0 de 8,01 GB.
- GPU recomendadas: cualquier GPU con 10 GB o mas de VRAM (RTX 3080 10 GB, RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100). Funciona tambien en CPU, aunque con mayor latencia.
- GPU de consumo: si, cabe en tarjetas de gama alta para consumidor; en tarjetas de 8 GB no entra en Q8_0 y requeriria una cuantizacion menor no publicada.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, y cualquier servidor compatible con la API de OpenAI. No se documenta soporte para vLLM ni TGI en formato GGUF.
- Latencia y throughput: no disponibles; el autor solo indica que la GPU es "mucho mas rapida" que la CPU, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 E4B JSON Repair (este) | ~7.500 M | no disponible | Reparacion de JSON | Apache 2.0 | GGUF Q8_0 |
| google/gemma-4-E4B-it (base) | ~7.500 M | no disponible | Proposito general instructivo | Gemma (terminos de Google) | safetensors |
| Herramientas deterministas de reparacion (p. ej. json-repair) | no aplica | no aplica | Reglas/heuristica | Variable | Libreria |

La comparacion con alternativas de la misma categoria es limitada: no se dispone de datos de otros fine-tunes especializados en reparacion de JSON con los que contrastar parametros, contexto o rendimiento. Frente al modelo base, la mejora medida es de +3,2 puntos en validez y +4,8 puntos en coincidencia exacta. Frente a librerias deterministas de reparacion, el modelo aporta tolerancia a ruido semantico (envoltorios conversacionales, logs) a cambio de un coste de inferencia.

## Limitaciones y advertencias

- Solo JSON: no esta disenado para CSV, XML, YAML ni otros formatos.
- Idioma: unicamente ingles segun la model card; el rendimiento en textos con contenido en otros idiomas no esta evaluado.
- Longitud de contexto: no documentada; los payloads muy largos pueden exceder la ventana y degradar la reparacion.
- Alucinacion: aunque la coincidencia exacta es del 98,0%, en el 2% restante el modelo puede alterar valores o claves; en produccion conviene validar contra un esquema.
- Salida con cercas Markdown: el autor advierte que la respuesta puede incluir bloques de codigo; hay que eliminarlas antes de `json.loads()` o activar enforcement de gramatica JSON.
- Temperatura: el modelo esta entrenado y evaluado a temperatura 0,0; temperaturas mayores no estan caracterizadas.
- Datos de entrenamiento sinteticos: los ejemplos se generaron y corrompieron de forma programatica en 18 dominios, lo que puede no cubrir la variedad de fallos del mundo real.
- Hiperparametros de entrenamiento no publicados: dificulta la reproducibilidad del ajuste.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Gemma tiene sus propios terminos de uso que deben respetarse en la cadena de derivacion.
- Popularidad minima: 6 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/HenryBingleton/signal-refinery-json-sample
- Repositorio de llama.cpp (despliegue): https://github.com/ggml-org/llama.cpp
- LM Studio (despliegue): https://lmstudio.ai
