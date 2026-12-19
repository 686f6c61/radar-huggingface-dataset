# HenryBingleton/emma-4-E4B-json-repair-GGUF

## Resumen

emma-4-E4B-json-repair-GGUF es un ajuste fino (fine-tune) del modelo google/gemma-4-E4B-it, publicado por el usuario HenryBingleton, orientado a la reparacion de JSON roto. El modelo recibe texto con JSON malformado (streams cortados, comas ausentes, dumps de Python con `True`/`None`, envoltorios conversacionales del tipo "Sure! Here's your JSON:", lineas de log mezcladas, etc.) y devuelve exclusivamente el JSON reparado y valido, preservando claves y valores.

El modelo se distribuye en formato GGUF con cuantizacion Q8_0 (8,01 GB) y esta pensado para ejecutarse en local, tanto en CPU como en GPU, en equipos de consumo. Su relevancia radica en que aborda un problema muy frecuente en pipelines de agentes, function calling y salidas estructuradas de LLM, donde una salida casi-JSON rompe el parseo aguas abajo.

El repositorio tiene 608 descargas y 0 likes en el momento de la consulta, y el autor indica una version mas reciente (Gemma-4-E4B-json-repair-SR-V5-GGUF) enlazada desde la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E4B-it; detalles internos no disponibles) |
| Parametros totales | 7.518.069.290 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits); no se listan otras cuantizaciones en el repositorio |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune de google/gemma-4-E4B-it, del que hereda la arquitectura base (no se detallan en la informacion disponible capas, atencion, ni ventana de contexto). El entrenamiento se realizo sobre el dataset HenryBingleton/signal-refinery-json-sample, construido de forma sintetica: se generaron payloads JSON validos en 18 dominios realistas (manifiestos de Kubernetes, webhooks de Stripe, estado de Terraform, politicas IAM de AWS, llamadas a herramientas MCP, pipelines de CI/CD y configuraciones de servidores LLM, entre otros), se corrompieron deliberadamente con combinaciones de ocho tipos de fallo y se conservaron solo los ejemplos cuya reparacion por una herramienta determinista (Signal Refinery V2) coincidia al 100% con el original.

El conjunto final consta de 2.500 ejemplos verificados, divididos en 2.250 para entrenamiento y 250 reservados para evaluacion, equilibrados por dominio y tipo de fallo y sin duplicados entre ambos conjuntos. La model card menciona que el 99,6% de las reparaciones las resolvio la herramienta determinista sola y el 0,4% restante con ayuda de un modelo. El metodo de ajuste (LoRA, full fine-tune, etc.) no esta detallado en la informacion disponible. No se menciona RLHF ni DPO.

## Capacidades

- Reparacion de JSON malformado: streams cortados a mitad de cadena u objeto, truncamiento con llaves o corchetes sin cerrar, comas ausentes o sobrantes, dumps de Python/JavaScript (`True`, `False`, `None`, comillas simples, claves sin comillas), estilo de configuracion laxa (comentarios `//` y `#`, comas finales), desajustes de corchetes internos, envoltorios conversacionales de LLM y fences de Markdown, y lineas de log ruidosas con timestamps y prefijos.
- Salida estructurada estricta: devuelve unicamente JSON valido y parseable, preservando todas las claves y valores.
- Soporte de function calling y de llamadas a herramientas MCP (etiquetado en el repositorio y presente en los dominios de entrenamiento).
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Reparacion de salidas de LLM en pipelines de agentes: cuando un modelo genera JSON con comas ausentes, envoltorios conversacionales o fences de Markdown, este modelo devuelve el JSON limpio antes de pasarlo a `json.loads()`, reduciendo fallos de parseo en produccion.
- Recuperacion de streams truncados: en respuestas en streaming que se cortan a mitad de objeto (por timeout o limite de tokens), el modelo cierra la estructura y preserva los campos ya emitidos.
- Normalizacion de configuraciones en CI/CD: convertir dumps de Python o configuraciones con comentarios y comas finales en JSON estandar antes de aplicar manifiestos de Kubernetes, Terraform o politicas IAM.
- Extraccion de payloads desde logs: aislar el objeto JSON relevante en logs con timestamps, prefijos y lineas irrelevantes mezcladas, util en sistemas de observabilidad y post-mortem.
- Limpieza de argumentos en function calling y MCP: reparar los argumentos de llamadas a herramientas generados por otros modelos antes de ejecutarlos, evitando errores de esquema.
- Procesamiento local de datos sensibles: al ejecutarse en local con llama.cpp o LM Studio, permite reparar configuraciones que contienen credenciales o datos internos sin enviarlos a una API externa.
- Preprocesado en pipelines ETL: normalizar registros JSON corruptos procedentes de webhooks (por ejemplo, de Stripe) antes de ingerirlos en una base de datos.

## Benchmarks y rendimiento

Evaluacion sobre 250 ejemplos reservados (no vistos en entrenamiento), a temperatura 0,0. "Exact match" exige que todas las claves y valores coincidan con el original.

| Metrica | Gemma 4 E4B base | Este fine-tune | Cambio |
|---|---|---|---|
| Salida es JSON valido | 96,8% (242/250) | 100,0% (250/250) | +3,2 pts |
| Coincidencia exacta de claves y valores | 93,2% (233/250) | 98,0% (245/250) | +4,8 pts |

Desglose por tipo de fallo mas dificil:

| Tipo de fallo | Base | Fine-tune | Cambio |
|---|---|---|---|
| Stream cortado a mitad de cadena | 76,7% (23/30) | 90,0% (27/30) | +13,3 pts |
| Payloads truncados | 89,7% (26/29) | 96,6% (28/29) | +6,9 pts |
| Dumps de dict de Python/JS (`True`, `None`, comillas simples) | 93,9% (31/33) | 100,0% (33/33) | +6,1 pts |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 9-10 GB libres para la unica cuantizacion publicada (Q8_0, 8,01 GB de pesos).
- GPU recomendadas: no se especifican modelos concretos; por tamano, encaja en GPU de consumo con 12 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPU de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB de VRAM; tambien puede ejecutarse en CPU, aunque la model card indica que con GPU es mucho mas rapido.
- Opciones de despliegue: llama.cpp (`llama-server -hf HenryBingleton/Gemma-4-E4B-json-repair-GGUF --temp 0`), LM Studio, y servidor local compatible con la API de OpenAI; la model card sugiere activar gramatica JSON o enforcement de esquema en LM Studio o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emma-4-E4B-json-repair-GGUF | 7.518.069.290 | no disponible | Reparacion de JSON (fine-tune de Gemma 4 E4B) | apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-E4B-it | no disponible | no disponible | Modelo base instruction-tuned | no disponible en la informacion | Hugging Face |
| Gemma-4-E4B-json-repair-SR-V5-GGUF | no disponible | no disponible | Version mas reciente del mismo fine-tune | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos especializados en reparacion de JSON en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado unicamente en ingles; su comportamiento con texto en otros idiomas no esta documentado.
- Riesgo de alucinacion: aunque la evaluacion reporta 98,0% de coincidencia exacta, un 2,0% de los casos (5 de 250) no reprodujo claves y valores correctamente; en produccion conviene validar la salida contra un esquema cuando los datos sean criticos.
- La evaluacion se realizo a temperatura 0,0; no hay datos sobre el comportamiento con temperaturas mayores.
- La model card indica que, si la aplicacion parsea la respuesta con `json.loads()`, hay que eliminar posibles fences de Markdown o activar enforcement de gramatica/esquema JSON.
- El modelo espera un system prompt concreto ("You are a strict JSON recovery engine..."); usarlo sin ese prompt puede degradar los resultados.
- Restricciones de licencia: el repositorio declara apache-2.0, pero el modelo base es de Google y su licencia no se detalla en la informacion disponible; conviene verificar los terminos de Gemma antes de un uso comercial.
- El autor comercializa el dataset de entrenamiento V5 en Gumroad (20 USD) con permiso de fine-tuning comercial; el dataset de este repositorio no detalla condiciones de uso.
- Existe una version mas reciente (SR-V5) enlazada desde la model card; esta ficha corresponde a la version anterior.
- Tamano del repo: 8,0 GB, lo que implica requisitos de almacenamiento y de memoria considerables para un modelo de este tipo.
- No se documentan datos sobre sesgos, contexto maximo ni rendimiento en dominios distintos a los 18 dominios de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HenryBingleton/emma-4-E4B-json-repair-GGUF
- Version mas reciente (SR-V5): https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-SR-V5-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/HenryBingleton/signal-refinery-json-sample
- Dataset V5 en Gumroad: https://powerstream.gumroad.com
