# HenryBingleton/gemma-4-E4B-json-repair-GGUF

## Resumen

Gemma 4 E4B JSON Repair (GGUF) es un ajuste fino del modelo instruction-tuned google/gemma-4-E4B-it, desarrollado por el usuario HenryBingleton, orientado a una tarea muy concreta: convertir JSON roto o contaminado en JSON valido y parseable. El modelo recibe como entrada streams truncados, comas ausentes, dumps de Python o JavaScript, comentarios, fences de Markdown, lineas de log mezcladas y envoltorios conversacionales, y devuelve unicamente el JSON reparado preservando claves y valores.

El modelo base es Gemma 4 E4B, con 7.518.069.290 parametros segun los metadatos del Hub y una ventana de contexto que no se especifica en la informacion disponible. Se distribuye en formato GGUF con cuantizacion Q8_0 (8,01 GB), lo que permite ejecutarlo en CPU o en GPU de consumo con 9-10 GB de RAM/VRAM libres.

Su relevancia actual radica en que los pipelines de agentes, tool calling y MCP necesitan salidas JSON estrictas; un modelo pequeno especializado en reparacion reduce fallos de parseo en produccion sin depender de APIs externas. La licencia declarada es Apache 2.0 y el unico idioma soportado explicitamente es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base google/gemma-4-E4B-it; no se detalla en la informacion disponible) |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (8-bit); unico archivo publicado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo instruction-tuned google/gemma-4-E4B-it. La informacion disponible no detalla la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones) ni el metodo exacto de ajuste: la seccion de detalles de entrenamiento de la model card aparece sin completar, por lo que no se puede confirmar si se uso LoRA, ajuste completo u otra tecnica.

El proceso de construccion del dataset si esta descrito: se generaron payloads JSON validos y realistas en 18 dominios (manifiestos de Kubernetes, webhooks de Stripe, estado de Terraform, politicas IAM de AWS, llamadas a herramientas MCP, pipelines de CI/CD y configuraciones de servidores LLM, entre otros). Cada ejemplo se corrompio deliberadamente combinando ocho tipos de fallo: cortes de stream a mitad de cadena, truncamiento, comas ausentes o sobrantes, dumps de Python/JavaScript (`True`, `False`, `None`, comillas simples, claves sin comillas), estilo de configuracion laxa con comentarios `//` y `#` y comas finales, desajustes de corchetes internos, envoltorios conversacionales de IA con fences de Markdown y logs ruidosos con timestamps y prefijos. Cada ejemplo roto se paso por una herramienta determinista de reparacion (Signal Refinery V2) y se conservo solo si la reparacion coincidia al 100% con el original; el 99,6% se reparo solo con la herramienta y el 0,4% con ayuda de un modelo. El conjunto final de 2.500 ejemplos verificados se dividio en 2.250 para entrenamiento y 250 reservados para prueba, equilibrados por dominio y tipo de fallo y sin duplicados entre ambos.

No se mencionan datos sobre RLHF, DPO, numero de tokens de entrenamiento ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Reparacion de JSON roto: devuelve JSON valido a partir de entradas corruptas, preservando claves y valores originales.
- Manejo de ocho tipos de fallo: cortes de stream, truncamiento, comas ausentes o extra, dumps de Python/JavaScript, configuracion laxa con comentarios y comas finales, desajustes de corchetes, envoltorios conversacionales y logs ruidosos.
- Extraccion de payloads de configuracion embebidos en logs o texto no estructurado.
- Salida estricta: el modelo esta entrenado para responder unicamente con el JSON reparado, sin texto adicional.
- Compatibilidad con function calling y MCP como dominio de los datos de entrenamiento (llamadas a herramientas MCP aparecen entre los 18 dominios).
- Generacion de texto en ingles; no se declaran capacidades multilingues.
- No se declaran capacidades de vision, audio, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Reparacion de salidas de LLM en produccion: cuando un modelo generador devuelve JSON con fences de Markdown, texto conversacional alrededor o comas finales, este modelo actua como paso de post-procesado que devuelve JSON parseable antes de pasarlo a `json.loads()`.
- Recuperacion de streams truncados: en respuestas en streaming que se cortan a mitad de cadena u objeto, el modelo completa y cierra la estructura para que el consumidor pueda procesarla sin perder los datos recibidos.
- Limpieza de configuraciones de infraestructura: extraer manifiestos de Kubernetes, estado de Terraform o politicas IAM de AWS que llegan mezclados con logs o comentarios y devolverlos como JSON valido listo para aplicar.
- Normalizacion de dumps de Python/JavaScript: convertir diccionarios con `True`, `None`, comillas simples o claves sin comillas en JSON estandar, util en pipelines que reciben configuraciones de scripts o REPLs.
- Procesamiento de webhooks y eventos: reparar payloads de Stripe u otros webhooks que llegan truncados o con ruido de log antes de validarlos contra un esquema.
- Integracion en agentes y tool calling: sanear argumentos de llamadas a herramientas o mensajes MCP mal formados antes de ejecutar la herramienta, reduciendo fallos en cadenas de agentes.
- Extraccion de configuracion desde logs de servidores LLM: aislar el payload JSON relevante de lineas de log con timestamps y prefijos y devolver solo la configuracion limpia.
- Ejecucion local en entornos sin red: al ser un GGUF Q8_0 ejecutable en CPU o GPU de consumo, sirve para reparar JSON en entornos aislados o con requisitos de privacidad donde no se puede llamar a una API externa.

## Benchmarks y rendimiento

Evaluacion sobre 250 ejemplos reservados del entrenamiento, a temperatura 0.0. "Exact match" significa que todas las claves y valores coinciden exactamente con los datos originales.

| Metrica | Gemma 4 E4B base | Este ajuste fino | Cambio |
|---|---|---|---|
| Salida es JSON valido | 96,8% (242/250) | 100,0% (250/250) | +3,2 pts |
| Coincidencia exacta de claves y valores | 93,2% (233/250) | 98,0% (245/250) | +4,8 pts |

Desglose por tipo de fallo mas dificil:

| Tipo de fallo | Base | Ajuste fino | Cambio |
|---|---|---|---|
| Stream cortado a mitad de cadena | 76,7% (23/30) | 90,0% (27/30) | +13,3 pts |
| Payloads truncados | 89,7% (26/29) | 96,6% (28/29) | +6,9 pts |
| Dumps de dict de Python/JS (`True`, `None`, comillas simples) | 93,9% (31/33) | 100,0% (33/33) | +6,1 pts |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 9-10 GB libres para el archivo Q8_0 de 8,01 GB, segun la model card.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con al menos 10 GB de VRAM permite carga completa. En el rango de consumo, una RTX 3080 (10 GB), RTX 4070 Ti (12 GB), RTX 4080 (16 GB) o RTX 4090 (24 GB) pueden alojarlo; una RTX 3060 de 12 GB tambien entra en el limite.
- Ejecucion en CPU: soportada, aunque la model card indica que en GPU es mucho mas rapida.
- Opciones de despliegue: llama.cpp (`llama-server -hf HenryBingleton/Gemma-4-E4B-json-repair-GGUF --temp 0`) y LM Studio. El servidor de llama.cpp expone una API compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Temperatura recomendada: 0.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base google/gemma-4-E4B-it aparece en la evaluacion del autor con 96,8% de JSON valido y 93,2% de coincidencia exacta, frente al 100,0% y 98,0% del ajuste fino. No hay datos de otros modelos especializados en reparacion de JSON para comparar parametros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | JSON valido (250 ejemplos) | Exact match | Licencia |
|---|---|---|---|---|---|
| google/gemma-4-E4B-it (base) | 7.518.069.290 | No disponible | 96,8% | 93,2% | No disponible en esta ficha |
| HenryBingleton/gemma-4-E4B-json-repair-GGUF | 7.518.069.290 | No disponible | 100,0% | 98,0% | Apache 2.0 |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idioma: solo ingles declarado; el rendimiento con texto o claves en otros idiomas no esta evaluado.
- Contexto: la longitud de contexto no se especifica; entradas muy largas podrian truncarse antes de procesarse.
- Ambito: el modelo esta especializado en reparacion de JSON; no es adecuado para generacion general, razonamiento o tareas fuera de dominio.
- Formato de salida: la model card advierte de que, si la aplicacion parsea la respuesta con `json.loads()`, conviene eliminar primero los fences de Markdown o activar gramatica/esquema JSON en LM Studio o llama.cpp.
- Prompt de sistema: el modelo fue entrenado con un prompt de sistema concreto ("You are a strict JSON recovery engine..."); usar otro puede degradar el rendimiento.
- Alucinacion: en payloads truncados, el modelo debe inferir el cierre de estructuras; existe riesgo de completar valores no presentes en la entrada, aunque la evaluacion reporta 98,0% de coincidencia exacta.
- Licencia: Apache 2.0 declarada en el repositorio; no se detallan restricciones adicionales del modelo base en la informacion disponible.
- Versionado: la model card enlaza una version mas nueva (Gemma-4-E4B-json-repair-SR-V5-GGUF) y menciona un dataset V5 de pago (12.570 filas verificadas, 20 USD en Gumroad); esta ficha corresponde a la version publicada en este repositorio.
- Repositorio con 608 descargas y 0 likes en el momento de la consulta; no hay senales de adopcion amplia ni revision comunitaria.
- El archivo GGUF es unico (Q8_0); no hay cuantizaciones menores (Q4, Q5) publicadas en este repositorio, lo que limita el despliegue en GPUs con menos de 10 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HenryBingleton/gemma-4-E4B-json-repair-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Version mas nueva: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-SR-V5-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/HenryBingleton/signal-refinery-json-sample
- Dataset V5 de pago (Gumroad): https://powerstream.gumroad.com
