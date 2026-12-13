# HenryBingleton/emma-4-E4B-json-repair-GGUF

## Resumen

Emma-4-E4B-json-repair es un ajuste fino (fine-tune) del modelo instructivo google/gemma-4-E4B-it, publicado por HenryBingleton bajo el paraguas del proyecto "Signal Refinery". Su proposito es muy concreto: recibir texto JSON roto o contaminado y devolver exclusivamente JSON valido, preservando todas las claves y valores originales. El modelo parte de una base de aproximadamente 7.500 millones de parametros y se distribuye unicamente en formato GGUF cuantizado a 8 bits (Q8_0), con un peso de repositorio de 8 GB.

El problema que aborda es cotidiano en ingenieria: los LLM, los servidores y los scripts generan con frecuencia JSON casi correcto (cortes a mitad de stream, comas faltantes, `True` de Python en lugar de `true`, envoltorios conversacionales del tipo "Aqui tienes tu JSON:", lineas de log mezcladas). Este fine-tune convierte esa salida defectuosa en JSON parseable y fiel al dato original, lo que lo hace util como capa de saneamiento dentro de pipelines, agentes y sistemas de function calling.

La relevancia actual viene de su enfoque de entrenamiento verificado: cada ejemplo de entrenamiento fue corregido por una herramienta determinista y solo se conservo si la reparacion coincidia al 100 % con el original. El autor reporta una mejora sustancial frente al modelo base en pruebas retenidas, y su tamano permite ejecutarlo en un ordenador convencional. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-4-E4B-it); detalles internos no disponibles |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits); unico archivo publicado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint instructivo google/gemma-4-E4B-it, por lo que conserva la arquitectura del modelo base (transformer decoder-only, segun la nomenclatura del autor). No se detallan en la informacion disponible ni el numero de capas, ni la dimension oculta, ni la ventana de contexto efectiva, ni si el modelo base incorpora mecanismos especiales como atencion lineal o mezcla de expertos. El unico artefacto publicado es un GGUF Q8_0 de 8,01 GB.

El proceso de construccion del dataset esta descrito con detalle y es el rasgo mas distintivo del proyecto. Primero se generaron payloads JSON validos y realistas en 18 dominios (manifiestos de Kubernetes, webhooks de Stripe, estado de Terraform, politicas IAM de AWS, llamadas de herramientas MCP, pipelines CI/CD y configuraciones de servidores LLM, entre otros). Despues se corrompieron deliberadamente combinando ocho tipos de fallo: cortes de stream, truncamiento, comas faltantes o sobrantes, volcados de Python/JavaScript (`True`/`False`/`None`, comillas simples, claves sin comillas), estilo de configuracion laxa con comentarios `//` y `#` y comas finales, desajustes de corchetes internos, envoltorios conversacionales de IA y lineas de log ruidosas. Cada ejemplo roto se paso por la herramienta determinista Signal Refinery V2 y solo se conservo si la reparacion coincidia exactamente con el original (99,6 % resueltos solo por la herramienta, 0,4 % con ayuda de un modelo). El conjunto final son 2.500 ejemplos verificados, divididos en 2.250 de entrenamiento y 250 de test, equilibrados por dominio y tipo de fallo y sin duplicados entre particiones. Los hiperparametros de entrenamiento (metodo LoRA/QLoRA, epocas, tasa de aprendizaje, hardware) aparecen como campos sin rellenar en la model card y no estan disponibles.

## Capacidades

- Reparacion de JSON roto: devuelve JSON valido y fiel al dato original a partir de entradas corruptas.
- Manejo de cortes de stream y truncamiento: reconstruye payloads que terminan a mitad de cadena u objeto.
- Normalizacion de sintaxis Python/JavaScript: convierte `True`, `False`, `None`, comillas simples y claves sin comillas a JSON estandar.
- Limpieza de estilo de configuracion laxa: elimina comentarios `//` y `#` y comas finales.
- Eliminacion de envoltorios conversacionales: retira prefacios del tipo "Sure! Here's your JSON:" y vallas de codigo Markdown.
- Filtrado de ruido: separa el payload de lineas de log, marcas de tiempo y prefijos ajenos.
- Correccion de desajustes de corchetes y llaves internos.
- Salida orientada a structured output y function calling, lo que encaja con flujos de agentes y llamadas MCP.
- Capacidad multilingue limitada al ingles (idioma declarado).
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Saneamiento de respuestas de LLM en produccion: se intercala el modelo entre la salida de un LLM generativo y el parser de la aplicacion para garantizar que `json.loads()` nunca falle; su entrenamiento especifico en envoltorios conversacionales y vallas Markdown lo hace adecuado para este rol.
- Reparacion de streams truncados en APIs: cuando una respuesta se corta por timeout o limite de tokens, el modelo reconstruye las llaves y corchetes de cierre y completa la estructura, apoyandose en el tipo de fallo donde el autor reporta mayor mejora (cortes a mitad de cadena).
- Normalizacion de configuraciones en pipelines CI/CD: convierte fragmentos de configuracion con comentarios, comas finales o sintaxis Python en JSON estricto antes de pasarlos a herramientas de validacion o despliegue.
- Limpieza de logs de servidores y agentes: extrae el payload JSON embebido en lineas de log con marcas de tiempo y prefijos, util para sistemas de observabilidad que necesitan estructurar eventos.
- Preprocesado para function calling y MCP: normaliza las llamadas a herramientas generadas por otros modelos antes de entregarlas al ejecutor, reduciendo errores de esquema en flujos de agentes multi-paso.
- Migracion de configuraciones legacy: transforma volcados de diccionarios de Python o JavaScript (estado de Terraform, politicas IAM, manifiestos de Kubernetes) en JSON valido para su consumo por herramientas modernas.
- Validacion y reparacion en pipelines de datos: capa de correccion previa a la ingesta, con temperatura 0 para maximizar la determinacion de la salida.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 250 ejemplos retenidos (no vistos en entrenamiento), a temperatura 0,0:

| Metrica | Gemma 4 E4B base | Este fine-tune | Cambio |
|---|---|---|---|
| Salida es JSON valido | 96,8 % (242/250) | 100,0 % (250/250) | +3,2 pts |
| Coincidencia exacta de clave y valor | 93,2 % (233/250) | 98,0 % (245/250) | +4,8 pts |

Desglose por tipo de fallo mas dificil:

| Tipo de fallo | Base | Fine-tune | Cambio |
|---|---|---|---|
| Stream cortado a mitad de cadena | 76,7 % (23/30) | 90,0 % (27/30) | +13,3 pts |
| Payloads truncados | 89,7 % (26/29) | 96,6 % (28/29) | +6,9 pts |
| Volcados de dict Python/JS (`True`, `None`, comillas simples) | 93,9 % (31/33) | 100,0 % (33/33) | +6,1 pts |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 9-10 GB libres, segun el autor, para el unico archivo Q8_0 de 8,01 GB.
- Cabe en GPU de consumo: si, en tarjetas con 10-12 GB o mas de VRAM (por ejemplo RTX 3080/4080/4090 en configuraciones con suficiente memoria); en GPUs de 8 GB requeriria descarga parcial a CPU.
- Funciona en CPU, aunque el autor indica que con GPU es mucho mas rapido.
- Despliegue: llama.cpp (`llama-server -hf HenryBingleton/Gemma-4-E4B-json-repair-GGUF --temp 0`), LM Studio, y servidores compatibles con la API de OpenAI. No se mencionan vLLM ni TGI para este artefacto GGUF.
- Recomendacion operativa: temperatura 0 y uso del system prompt exacto de entrenamiento; opcionalmente activar gramatica JSON o enforcement de esquema en LM Studio o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Emma-4-E4B-json-repair (este) | 7,52 B | no disponible | Reparacion de JSON verificado | Apache 2.0 | GGUF Q8_0 |
| google/gemma-4-E4B-it (base) | 7,52 B (heredado) | no disponible | Modelo instructivo general | Gemma (terminos propios) | safetensors y otros |
| Gemma-4-E4B-json-repair-V3-GGUF | no disponible | no disponible | Version posterior del mismo autor | Apache 2.0 (declarada en el enlace) | GGUF |

No se dispone de datos para comparar con otros reparadores de JSON especializados en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y declarado unicamente para ingles; el rendimiento en entradas con texto en otros idiomas no esta documentado.
- Especializado en una sola tarea: no es un modelo generalista y su uso fuera de la reparacion de JSON producira resultados pobres.
- Riesgo de alucinacion controlado pero no nulo: el 2 % de los casos retenidos no coincidio exactamente con el original, por lo que en produccion conviene validar el resultado contra un esquema antes de confiar en el.
- La salida puede incluir vallas Markdown; el autor recomienda eliminarlas o activar gramatica JSON antes de parsear.
- Requiere el system prompt exacto de entrenamiento y temperatura 0 para reproducir el comportamiento reportado; desviarse de esta configuracion puede degradar los resultados.
- Los benchmarks son los reportados por el propio autor sobre su conjunto de test; no hay validacion independiente.
- Los hiperparametros de entrenamiento no estan documentados, lo que dificulta la reproducibilidad.
- Existe una version posterior (V3) enlazada por el autor; conviene evaluar esa variante antes de fijar esta en produccion.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Gemma 4 E4B-it deben revisarse los terminos de uso del modelo base de Google.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenryBingleton/emma-4-E4B-json-repair-GGUF
- Version posterior (V3): https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-V3-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de ejemplo: HenryBingleton/signal-refinery-json-sample (referenciado en la model card; no se proporciona URL directa)
