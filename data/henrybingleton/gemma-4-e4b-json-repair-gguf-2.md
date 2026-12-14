# HenryBingleton/Gemma-4-E4B-json-repair-GGUF

## Resumen

Gemma-4-E4B-json-repair-GGUF es un fine-tune del modelo instructivo google/gemma-4-E4B-it, desarrollado por HenryBingleton, especializado en una tarea muy concreta: reparar JSON roto o malformado y devolver únicamente JSON valido y parseable. El problema que aborda es cotidiano en produccion: los LLM, servidores y scripts generan JSON casi correcto (streams cortados a mitad, comas ausentes, `True` de Python en lugar de `true`, envoltorios conversacionales, lineas de log mezcladas) que rompe los parsers posteriores. Este modelo convierte esa salida defectuosa en JSON limpio preservando todas las claves y valores.

El modelo se distribuye unicamente en formato GGUF con cuantizacion Q8_0, ocupa 8,01 GB y esta pensado para ejecutarse en local en un ordenador convencional, con unos 9-10 GB de RAM o VRAM libres. La licencia es Apache 2.0 y el unico idioma declarado es el ingles. Los metadatos del Hub indican 7.518.069.290 parametros en los pesos completos del modelo base, aunque la nomenclatura "E4B" del modelo base sugiere una variante de tamano efectivo reducido; no se dispone de detalle adicional sobre la arquitectura interna en la informacion proporcionada.

Su relevancia actual radica en que ataca un fallo silencioso pero critico en pipelines de agentes, function calling y servidores MCP: la validez estructural de la salida. Segun la model card, el fine-tune alcanza el 100 % de JSON valido y el 98 % de coincidencia exacta clave-valor en un conjunto de 250 ejemplos reservados, frente al 96,8 % y 93,2 % del modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de google/gemma-4-E4B-it) |
| Parametros totales | 7.518.069.290 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits), unico archivo publicado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. El modelo es un fine-tune del instructivo google/gemma-4-E4B-it, y el repositorio solo publica pesos en GGUF Q8_0. La model card no especifica el metodo de ajuste (LoRA, QLoRA u otro), el numero de epocas, la tasa de aprendizaje ni el hardware de entrenamiento; esos campos aparecen como plantillas sin rellenar en el README.

El proceso de construccion del dataset si esta documentado con cierto detalle. Primero se generaron payloads JSON validos y realistas en 18 dominios (manifiestos de Kubernetes, webhooks de Stripe, estado de Terraform, politicas IAM de AWS, llamadas a herramientas MCP, pipelines CI/CD y configuraciones de servidores LLM, entre otros). Despues se corrompio cada ejemplo de forma deliberada combinando ocho tipos de fallo: cortes de stream, truncamiento, comas ausentes o sobrantes, volcados de Python/JavaScript, estilo de configuracion laxa con comentarios y comas finales, desajustes de corchetes, envoltorios conversacionales de IA y lineas de log ruidosas. Cada ejemplo roto se paso por una herramienta determinista de reparacion (Signal Refinery V2) y solo se conservo si la reparacion coincidia al 100 % con el original; el 99,6 % se corrigio solo con la herramienta y el 0,4 % con ayuda de un modelo. El conjunto final de 2.500 ejemplos verificados se dividio en 2.250 para entrenamiento y 250 reservados para prueba, equilibrados por dominio y tipo de fallo y sin duplicados entre ambos.

## Capacidades

- Reparacion de JSON roto: recupera la estructura valida a partir de streams cortados, truncamientos, comas ausentes o sobrantes y corchetes desajustados.
- Normalizacion de tipos: convierte `True`/`False`/`None` y comillas simples de volcados de Python o JavaScript a la sintaxis JSON estandar.
- Limpieza de envoltorios conversacionales: elimina prefijos del tipo "Sure! Here's your JSON:" y vallas de codigo Markdown.
- Extraccion desde texto ruidoso: aisla el payload JSON de lineas de log con marcas de tiempo y prefijos irrelevantes.
- Manejo de estilo de configuracion laxa: procesa comentarios `//` y `#` y comas finales.
- Preservacion de claves y valores: el objetivo del ajuste es la coincidencia exacta, no solo la validez sintactica.
- Integracion con function calling y MCP: el dataset de entrenamiento incluye llamadas a herramientas MCP y configuraciones de servidores LLM.
- Salida determinista recomendada: el autor indica temperatura 0 para uso en produccion.
- No se documentan capacidades de vision, audio, modo de razonamiento extendido ni soporte multilingue mas alla del ingles.

## Casos de uso

- Reparacion de salidas de LLM en pipelines de agentes: cuando un modelo generador devuelve JSON con un corte de stream o un envoltorio conversacional, este fine-tune se intercala como paso de saneamiento antes de `json.loads()`, evitando fallos en cascada en el orquestador.
- Recuperacion de configuraciones truncadas: un manifiesto de Kubernetes o un estado de Terraform que llega incompleto por un timeout se puede reconstruir a partir del fragmento disponible, ya que el entrenamiento cubre explicitamente truncamientos y cierres de corchetes ausentes.
- Limpieza de logs de servidores LLM: extraer el payload JSON de un fichero de log con marcas de tiempo y lineas mezcladas, un escenario presente en el dataset de entrenamiento (configuraciones de servidores LLM y lineas de log ruidosas).
- Saneamiento de llamadas a herramientas MCP: normalizar los argumentos de una tool call antes de ejecutarla, reduciendo errores de validacion de esquema en servidores MCP.
- Preprocesado en pipelines CI/CD: validar y reparar ficheros de configuracion generados automaticamente antes de aplicarlos, dado que el entrenamiento incluye pipelines CI/CD entre sus 18 dominios.
- Normalizacion de webhooks: convertir payloads de Stripe u otros servicios que llegan con comillas simples o tipos de Python a JSON estandar antes de persistirlos.
- Ejecucion local y offline: al caber en unos 9-10 GB de RAM o VRAM y distribuirse en GGUF, es viable en estaciones de trabajo sin GPU dedicada o en entornos con requisitos de privacidad que impiden llamar a APIs externas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 250 ejemplos reservados, temperatura 0,0. "Coincidencia exacta" significa que cada clave y valor coincide con los datos originales.

| Metrica | Gemma 4 E4B original | Este fine-tune | Cambio |
|---|---|---|---|
| Salida es JSON valido | 96,8 % (242/250) | 100,0 % (250/250) | +3,2 pts |
| Coincidencia exacta clave y valor | 93,2 % (233/250) | 98,0 % (245/250) | +4,8 pts |

Desglose por tipo de fallo mas dificil:

| Tipo de fallo | Original | Fine-tune | Cambio |
|---|---|---|---|
| Stream cortado a mitad de string | 76,7 % (23/30) | 90,0 % (27/30) | +13,3 pts |
| Payloads truncados | 89,7 % (26/29) | 96,6 % (28/29) | +6,9 pts |
| Volcados de dict de Python/JS (`True`, `None`, comillas simples) | 93,9 % (31/33) | 100,0 % (33/33) | +6,1 pts |

El autor resume la mejora como aproximadamente un 70 % menos de errores (de 17 fallos a 5 sobre 250) y ninguna salida no parseable. No se publican resultados en benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 9 y 10 GB libres para el unico archivo Q8_0 de 8,01 GB, segun la model card.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que funciona en CPU pero que una GPU es mucho mas rapida. Por el tamano, encaja en GPUs consumer con 12 GB o mas de VRAM (por ejemplo, RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090), aunque estas cifras son una estimacion por tamano y no un dato publicado.
- Cabe en GPU consumer: si, siempre que se disponga de al menos 12 GB de VRAM para cargar el archivo completo; con menos memoria habria que recurrir a offloading a RAM o a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y cualquier servidor compatible con la API de OpenAI que cargue GGUF. El autor no menciona vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos de reparacion de JSON en la informacion proporcionada. La comparacion mas directa disponible es contra el modelo base sin ajustar, que se recoge en la tabla de benchmarks: el fine-tune mejora la validez al 100 % y la coincidencia exacta al 98 %. Como referencia de categoria, se trata de un modelo pequeno (7.518.069.290 parametros en los pesos completos), en formato GGUF Q8_0, con licencia Apache 2.0 y solo ingles; cualquier alternativa deberia compararse en esos mismos ejes, pero no hay datos publicados para hacerlo aqui.

## Limitaciones y advertencias

- Idioma: solo se declara ingles; el rendimiento en textos con contenido en otros idiomas no esta documentado.
- Ambito muy estrecho: el modelo esta ajustado exclusivamente para reparacion de JSON; no es adecuado como modelo generalista de conversacion, codigo o razonamiento.
- Riesgo de reconstruccion incorrecta: aunque la coincidencia exacta es del 98 %, en 5 de 250 casos de prueba el modelo produjo JSON valido pero con claves o valores distintos de los originales; en produccion conviene validar contra un esquema cuando los datos sean criticos.
- Dependencia del prompt de sistema: el autor indica que debe usarse el prompt de sistema exacto con el que se entreno el modelo; otros prompts pueden degradar el resultado.
- Vallas Markdown en la salida: si la aplicacion parsea con `json.loads()`, hay que eliminar las vallas de codigo o activar la gramatica JSON en LM Studio o llama.cpp.
- Version desactualizada: el propio autor enlaza una version mas reciente (Gemma-4-E4B-json-repair-V3-GGUF), por lo que este repositorio puede quedar sin mantenimiento.
- Documentacion incompleta: los detalles de entrenamiento (metodo, epocas, tasa de aprendizaje, hardware) no estan rellenados en la model card.
- Adopcion baja: 447 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion por terceros.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Gemma conviene revisar los terminos del modelo base de Google por si imponen condiciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-GGUF
- Version mas reciente: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-V3-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/HenryBingleton/signal-refinery-json-sample
