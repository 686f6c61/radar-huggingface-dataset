# HenryBingleton/Gemma-4-E4B-json-repair-GGUF

## Resumen
Gemma-4-E4B-json-repair-GGUF es un ajuste fino (fine-tune) del modelo google/gemma-4-E4B-it de Google, publicado por el usuario HenryBingleton bajo licencia Apache 2.0. Su proposito es especifico: recibir JSON roto, truncado o contaminado con ruido (logs, texto conversacional, fences de Markdown, sintaxis de Python/JavaScript) y devolver unicamente el JSON reparado, preservando todas las claves y valores originales. El modelo se distribuye en formato GGUF cuantizado en Q8_0 con un tamano de repositorio de 8,0 GB.

El modelo base tiene 7.518.069.290 parametros (aproximadamente 7,5 mil millones) segun los metadatos del Hub, y esta orientado a generacion de texto en ingles. El fine-tune se entreno con el dataset HenryBingleton/signal-refinery-json-sample, compuesto por 2.500 ejemplos verificados (2.250 de entrenamiento y 250 de test) generados a partir de 18 dominios reales como manifiestos de Kubernetes, webhooks de Stripe, estado de Terraform, politicas IAM de AWS, llamadas a herramientas MCP y configuraciones de CI/CD.

La relevancia practica del modelo radica en su especializacion: en lugar de confiar en un modelo generalista para tareas de reparacion de JSON, ofrece un modelo pequeno (apto para ejecucion local en CPU o GPU de consumo) con una tasa de exito del 100% en validez JSON y del 98% en coincidencia exacta de claves y valores sobre el conjunto de test, segun los datos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: google/gemma-4-E4B-it, transformer decoder-only segun la familia Gemma) |
| Parametros totales | 7.518.069.290 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (8 bits) en el repositorio; otras cuantizaciones GGUF no disponibles en este repo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo es un fine-tune del modelo instruction-tuned google/gemma-4-E4B-it de Google. No se detalla en la informacion disponible la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones ocultas, mecanismos de innovacion como atencion lineal o decodificacion especulativa). Los metadatos del Hub indican 7.518.069.290 parametros totales, lo que situa al modelo en la categoria de aproximadamente 7,5B.

El proceso de entrenamiento del fine-tune se describe en la model card en cuatro fases: (1) generacion de payloads JSON validos y realistas en 18 dominios; (2) corrupcion deliberada con combinaciones de ocho tipos de fallo (cortes de stream, truncamiento, comas faltantes o sobrantes, dumps de Python/JavaScript con `True`/`False`/`None` y comillas simples, estilo de configuracion laxa con comentarios `//` y `#` y comas finales, desajustes de corchetes internos, envoltorios conversacionales de IA y fences de Markdown, y logs ruidosos con timestamps y lineas irrelevantes); (3) verificacion determinista mediante la herramienta Signal Refinery V2, conservando solo los ejemplos cuya reparacion coincidia al 100% con el original (99,6% reparados por la herramienta sola, 0,4% con ayuda de un modelo); y (4) division en 2.250 ejemplos de entrenamiento y 250 de test, equilibrados por dominio y tipo de fallo, sin duplicados entre ambos conjuntos. No se especifica el metodo de ajuste (LoRA, full fine-tuning, etc.) ni hiperparametros como tasa de aprendizaje, numero de epocas o composicion exacta del dataset.

## Capacidades
- Reparacion de JSON roto: convierte JSON invalido, truncado o contaminado en JSON valido y parseable, preservando claves y valores.
- Manejo de ocho tipos de fallo: cortes de stream a mitad de cadena u objeto, truncamiento (falta de corchetes o llaves de cierre), comas faltantes o sobrantes, dumps de Python/JavaScript (`True`/`False`/`None`, comillas simples, claves sin comillas), estilo de configuracion laxa (comentarios `//` y `#`, comas finales), desajustes de corchetes internos, envoltorios conversacionales de IA ("Sure! Here's your JSON:" y fences de Markdown) y logs ruidosos con timestamps y prefijos.
- Extraccion de payload desde texto mixto: identifica la configuracion JSON dentro de logs o texto con ruido y la devuelve limpia.
- Soporte de function calling y llamadas a herramientas MCP: el dataset de entrenamiento incluye llamadas a herramientas MCP, lo que indica capacidad para este tipo de estructuras.
- Generacion de texto en ingles: el modelo esta orientado a texto y su idioma declarado es unicamente ingles.
- Modo conversacional: la pipeline es text-generation con formato conversacional (chat), con un system prompt especifico de entrenamiento.

## Casos de uso
- Reparacion de salidas de LLM en produccion: cuando un modelo generativo devuelve JSON con fences de Markdown, texto conversacional alrededor o comas finales, este fine-tune puede actuar como capa de post-procesado para devolver JSON limpio antes de pasarlo a `json.loads()`. Es adecuado porque fue entrenado especificamente con envoltorios conversacionales y fences de Markdown.
- Recuperacion de configuraciones truncadas en pipelines de CI/CD: si un stream de salida se corta a mitad de objeto (por timeout, limite de tokens o error de red), el modelo reconstruye el cierre de llaves y corchetes. El autor reporta un 96,6% de coincidencia exacta en payloads truncados frente al 89,7% del modelo base.
- Limpieza de logs de servidores: extraer el payload JSON de configuracion mezclado con timestamps, prefijos de log y lineas irrelevantes. El modelo fue entrenado con ejemplos de logs ruidosos y configuraciones de servidores LLM.
- Normalizacion de configuraciones de infraestructura: convertir manifiestos de Kubernetes, estado de Terraform, politicas IAM de AWS o configuraciones con comentarios `//` y `#` en JSON estricto y parseable. Es adecuado porque estos dominios forman parte del dataset de entrenamiento.
- Conversion de dumps de Python/JavaScript a JSON: transformar diccionarios con `True`, `False`, `None`, comillas simples y claves sin comillas a JSON valido. El autor reporta un 100% de coincidencia exacta en este tipo de fallo (33/33) frente al 93,9% del modelo base.
- Preprocesado en agentes y sistemas MCP: cuando un agente recibe llamadas a herramientas MCP mal formadas o parcialmente corruptas, el modelo puede repararlas antes de ejecutarlas. El dataset incluye llamadas a herramientas MCP como dominio.
- Ejecucion local en entornos con recursos limitados: al ser un GGUF Q8_0 de 8,01 GB, puede ejecutarse en CPU o en GPU de consumo con 9-10 GB de RAM/VRAM libres, lo que lo hace apto para despliegues en estaciones de trabajo o edge sin acceso a la nube.

## Benchmarks y rendimiento
Los datos publicados por el autor corresponden a 250 ejemplos reservados del entrenamiento, evaluados a temperatura 0,0. "Exact match" significa que cada clave y valor coincide perfectamente con el dato original.

| Metrica | Gemma 4 E4B stock | Este fine-tune | Cambio |
|---|---|---|---|
| Salida es JSON valido | 96,8% (242/250) | 100,0% (250/250) | +3,2 pts |
| Coincidencia exacta de clave y valor | 93,2% (233/250) | 98,0% (245/250) | +4,8 pts |

Desglose por tipo de fallo mas dificil:

| Tipo de fallo | Stock | Fine-tune | Cambio |
|---|---|---|---|
| Stream cortado a mitad de cadena | 76,7% (23/30) | 90,0% (27/30) | +13,3 pts |
| Payloads truncados | 89,7% (26/29) | 96,6% (28/29) | +6,9 pts |
| Dumps de Python/JS (`True`, `None`, comillas simples) | 93,9% (31/33) | 100,0% (33/33) | +6,1 pts |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son evaluaciones propias del autor sobre el conjunto de test de su dataset.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: aproximadamente 9-10 GB libres para la cuantizacion Q8_0 de 8,01 GB, segun indica el autor.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por el tamano de la cuantizacion, cabe en GPU de consumo con 12 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPU de datacenter (A100, H100) sin problemas.
- Cabe en GPU de consumo: si, en aquellas con al menos 10-12 GB de VRAM libres. Tambien puede ejecutarse en CPU, aunque el autor indica que con GPU es mucho mas rapido.
- Opciones de despliegue: llama.cpp (via `llama-server -hf HenryBingleton/Gemma-4-E4B-json-repair-GGUF --temp 0`), LM Studio (busqueda directa del repositorio), y servidores compatibles con OpenAI a traves de llama.cpp o LM Studio. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en reparacion JSON | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-json-repair-GGUF (este) | 7,52B | No disponible | 100% JSON valido; 98,0% exact match (250 ejemplos) | Apache 2.0 | GGUF Q8_0 en Hugging Face |
| google/gemma-4-E4B-it (base) | 7,52B | No disponible | 96,8% JSON valido; 93,2% exact match (250 ejemplos) | Apache 2.0 (segun el fine-tune) | Hugging Face |
| Gemma-4-E4B-json-repair-SR-V5-GGUF (version nueva del mismo autor) | No disponible | No disponible | No disponible | No disponible | Hugging Face (enlace en la model card) |

No se dispone de datos de otros modelos comparables de reparacion de JSON en la informacion proporcionada.

## Limitaciones y advertencias
- Idioma: el modelo esta declarado unicamente para ingles; no hay evidencia de soporte multilingue.
- Contexto: no se especifica la longitud de contexto del modelo base ni del fine-tune, lo que impide valorar su comportamiento con payloads muy largos.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: aunque el modelo esta entrenado para preservar claves y valores, el autor reporta un 98,0% de coincidencia exacta en el conjunto de test, lo que implica un 2% de casos con diferencias. En produccion conviene validar el resultado contra un esquema o hacer comprobaciones adicionales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es de Google y el autor no detalla si existen terminos adicionales de la licencia de Gemma que apliquen al fine-tune.
- Caveat de parseo: si la aplicacion parsea la respuesta con `json.loads()`, el autor recomienda eliminar primero los fences de Markdown o activar la aplicacion de gramatica/esquema JSON en LM Studio o llama.cpp.
- Dependencia del system prompt: el modelo fue entrenado con un system prompt concreto ("You are a strict JSON recovery engine..."); usarlo es recomendable para obtener el comportamiento esperado.
- Temperatura: el autor recomienda temperatura 0 para resultados deterministicos.
- Metodo de entrenamiento no especificado: no se detalla si se uso LoRA, full fine-tuning ni los hiperparametros, lo que limita la reproducibilidad.
- Dataset de entrenamiento limitado: 2.250 ejemplos de entrenamiento y 250 de test; el rendimiento en dominios o tipos de fallo no cubiertos por el dataset puede degradarse.
- Version nueva disponible: la model card enlaza a una version posterior (Gemma-4-E4B-json-repair-SR-V5-GGUF) que podria ser preferible para nuevos despliegues.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/HenryBingleton/signal-refinery-json-sample
- Version nueva del modelo: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-SR-V5-GGUF
- Dataset Signal Refinery V5 (de pago, 20 USD): https://powerstream.gumroad.com
