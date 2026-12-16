# HenryBingleton/emma-4-E4B-json-repair-GGUF

## Resumen

Emma-4-E4B-json-repair-GGUF es un ajuste fino (fine-tune) del modelo Gemma 4 E4B instruction-tuned de Google, desarrollado por el usuario HenryBingleton bajo el paraguas del proyecto Signal Refinery. Su proposito es concreto: recibir JSON roto o contaminado y devolver exclusivamente JSON valido y parseable, preservando todas las claves y valores originales. El modelo se distribuye en formato GGUF cuantizado a Q8_0 (8 bits) con un tamano de repositorio de 8,0 GB, pensado para ejecutarse en local en equipos de consumo.

El problema que aborda es frecuente en pipelines de IA: las salidas de modelos, servidores y scripts suelen generar JSON casi correcto (streams cortados, comas faltantes, `True` de Python en lugar de `true`, envoltorios conversacionales del tipo "Aqui tienes tu JSON", lineas de log mezcladas). En lugar de confiar en un parser tolerante o en reintentos costosos, el modelo actua como motor de recuperacion estricto: se le pasa el texto roto y devuelve solo el JSON reparado.

Es relevante ahora porque el soporte de tool calling, MCP y salidas estructuradas se ha vuelto ubicuo en aplicaciones de agentes, y disponer de un modelo pequeno y local (7.518.069.290 parametros segun los metadatos del Hub) que garantice JSON valido reduce la necesidad de llamadas a APIs externas y simplifica la integracion en entornos con requisitos de privacidad o latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de google/gemma-4-E4B-it); detalles internos no disponibles |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (8 bits) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer instruction-tuned de Google. No se han publicado en la informacion disponible detalles sobre el numero de capas, dimensiones de atencion, mecanismos de atencion lineal o tecnicas de decodificacion especulativa del modelo base. El fine-tune se ha realizado sobre un dataset propio, HenryBingleton/signal-refinery-json-sample, con un proceso documentado en cuatro fases.

La generacion de datos consistio en crear payloads JSON validos y realistas en 18 dominios (manifiestos de Kubernetes, webhooks de Stripe, estado de Terraform, politicas IAM de AWS, llamadas a herramientas MCP, pipelines CI/CD y configuraciones de servidores LLM, entre otros). Cada payload se corrompio deliberadamente combinando ocho tipos de fallo: cortes de stream a mitad de cadena u objeto, truncamiento con llaves y corchetes sin cerrar, comas faltantes o sobrantes, volcados de diccionarios de Python/JavaScript (`True`/`False`/`None`, comillas simples, claves sin comillas), estilo de configuracion laxa con comentarios `//` y `#` y comas finales, desajustes de corchetes internos, envoltorios conversacionales de IA con bloques de codigo Markdown y logs ruidosos con marcas de tiempo y prefijos.

Cada ejemplo roto se paso por una herramienta determinista de reparacion (Signal Refinery V2) y se conservo unicamente si la reparacion coincidia al 100% con el original. El 99,6% se reparo solo con la herramienta y el 0,4% con ayuda de un modelo, pasando todos la comprobacion de coincidencia exacta. Se obtuvieron 2.500 ejemplos verificados, divididos en 2.250 de entrenamiento y 250 de test, balanceados por dominio y tipo de fallo y sin duplicados entre ambos conjuntos. Los hiperparametros del entrenamiento (metodo LoRA/QLoRA, epocas, tasa de aprendizaje, hardware) aparecen sin completar en la model card, por lo que se consideran no disponibles.

## Capacidades

- Reparacion de JSON roto: devuelve JSON valido y parseable a partir de texto corrupto, preservando claves y valores.
- Manejo de ocho tipos de fallo, a menudo combinados en un mismo ejemplo: cortes de stream, truncamiento, comas faltantes o extra, volcados de Python/JavaScript, configuracion laxa con comentarios, desajustes de corchetes, envoltorios conversacionales y logs ruidosos.
- Extraccion de payloads de configuracion embebidos en logs o texto desordenado.
- Generacion de texto y modo conversacional (etiqueta `conversational` en el Hub), con un system prompt especifico de entrenamiento.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con flujos de tool calling / function calling y MCP por el dominio de los datos de entrenamiento.
- Soporte de modo de razonamiento con etiquetas think: la model card menciona la posibilidad de entrenar en la pista de reparacion directa, con razonamiento (etiquetas think) o ambas, pero el dato concreto de este modelo no esta disponible.
- Idioma: ingles unicamente.

## Casos de uso

- Reparacion de salidas de LLM en produccion: cuando un modelo generador devuelve JSON con comas faltantes, comillas simples o un preambulo conversacional, este modelo lo normaliza antes de pasarlo a `json.loads()`, evitando reintentos costosos contra el modelo grande.
- Recuperacion de streams truncados: en respuestas en streaming que se cortan por timeout o limite de tokens, el modelo cierra correctamente llaves y corchetes y entrega el objeto completo con los datos recibidos hasta el corte.
- Extraccion de configuracion desde logs de servidores: en pipelines de observabilidad, se le pasan lineas de log con marcas de tiempo y prefijos mezclados con un payload JSON y devuelve solo el objeto limpio, util para alimentar sistemas de auditoria o CMDB.
- Normalizacion de configuraciones de infraestructura: manifiestos de Kubernetes, estado de Terraform o politicas IAM de AWS escritos con comentarios, comas finales o claves sin comillas se convierten en JSON estricto antes de aplicarlos con herramientas como `kubectl` o `terraform`.
- Validacion de llamadas a herramientas en agentes MCP: cuando un agente genera argumentos de tool call con tipos incorrectos (`True` en lugar de `true`) o claves sin comillas, el modelo los corrige antes de invocar la herramienta, reduciendo fallos en cadenas multi-paso.
- Procesamiento de webhooks y payloads de terceros: integraciones con Stripe u otros servicios que llegan con formato laxo o parcialmente corrupto se sanean en local antes de persistirlos en base de datos.
- Entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp o LM Studio, permite reparar JSON sensible (credenciales, configuraciones internas) sin enviar datos a APIs externas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 250 ejemplos reservados del entrenamiento, a temperatura 0,0. "Coincidencia exacta" significa que todas las claves y valores coinciden con los datos originales.

| Metrica | Gemma 4 E4B base | Este fine-tune | Cambio |
|---|---|---|---|
| Salida es JSON valido | 96,8% (242/250) | 100,0% (250/250) | +3,2 pts |
| Coincidencia exacta de clave y valor | 93,2% (233/250) | 98,0% (245/250) | +4,8 pts |

Desglose por tipos de fallo mas dificiles:

| Tipo de fallo | Base | Fine-tune | Cambio |
|---|---|---|---|
| Stream cortado a mitad de cadena | 76,7% (23/30) | 90,0% (27/30) | +13,3 pts |
| Payloads truncados | 89,7% (26/29) | 96,6% (28/29) | +6,9 pts |
| Volcados de dict de Python/JS (`True`, `None`, comillas simples) | 93,9% (31/33) | 100,0% (33/33) | +6,1 pts |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 9 y 10 GB libres para la unica cuantizacion disponible (Q8_0, 8,01 GB de fichero).
- GPU recomendadas: no se especifican en la model card; por tamano, encaja en GPU de consumo con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPU de datacenter (A100, H100) con holgura.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB de VRAM; en tarjetas de 8 GB no cabe la cuantizacion Q8_0 completa.
- Ejecucion en CPU: soportada, aunque el autor indica que en GPU es mucho mas rapida.
- Opciones de despliegue: llama.cpp (`llama-server` con servidor compatible con OpenAI), LM Studio, y cualquier runtime que consuma GGUF. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| emma-4-E4B-json-repair-GGUF (este) | 7.518.069.290 | no disponible | Reparacion de JSON | apache-2.0 | GGUF Q8_0 |
| google/gemma-4-E4B-it (base) | no disponible en la informacion | no disponible | Modelo general instruction-tuned | no disponible en la informacion | safetensors y derivados |
| Gemma-4-E4B-json-repair-V4-GGUF | no disponible | no disponible | Version posterior del mismo fine-tune | no disponible | GGUF |

La comparativa con alternativas de terceros especializadas en reparacion de JSON no esta disponible en la informacion proporcionada. El autor indica que existe una version mas reciente, Gemma-4-E4B-json-repair-V4-GGUF, que conviene evaluar antes de desplegar esta.

## Limitaciones y advertencias

- Idioma: solo ingles; el comportamiento con texto en castellano u otros idiomas no esta documentado.
- Longitud de contexto: no disponible, lo que impide garantizar el tratamiento de payloads muy grandes.
- Riesgo de alucinacion: aunque el entrenamiento exige coincidencia exacta con el original, no hay garantia formal de que el modelo no invente claves o valores en entradas fuera de distribucion; conviene validar contra esquema en produccion.
- El modelo puede devolver bloques de codigo Markdown alrededor del JSON; el autor recomienda limpiar las vallas o activar gramatica/esquema JSON en llama.cpp o LM Studio antes de parsear.
- Sesgos: no se han documentado sesgos especificos, pero al derivar de un modelo base general y entrenarse sobre un dataset sintetico de 18 dominios, su cobertura fuera de esos dominios es incierta.
- Restricciones de licencia: la model card declara apache-2.0, pero el modelo base google/gemma-4-E4B-it puede tener condiciones propias de Google que no se detallan en la informacion disponible; conviene revisar la licencia del base antes de uso comercial.
- Existe una version posterior (V4) publicada por el mismo autor; esta version puede quedar sin mantenimiento.
- El system prompt de entrenamiento es especifico; usarlo distinto puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenryBingleton/emma-4-E4B-json-repair-GGUF
- Version posterior (V4): https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-V4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/HenryBingleton/signal-refinery-json-sample
