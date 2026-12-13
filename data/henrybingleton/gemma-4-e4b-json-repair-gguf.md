# HenryBingleton/gemma-4-E4B-json-repair-GGUF

## Resumen

Gemma 4 E4B JSON Repair es un ajuste fino del modelo instructivo google/gemma-4-E4B-it, publicado por HenryBingleton bajo licencia Apache 2.0. Su proposito es muy concreto: recibir texto con JSON roto o contaminado (cortes de stream, comas ausentes, valores de Python como True o None, comentarios, envoltorios conversacionales, lineas de log mezcladas) y devolver exclusivamente el JSON reparado, preservando claves y valores exactos. No es un modelo de proposito general, sino una herramienta especializada de recuperacion estructurada.

El modelo parte de un transformer denso de aproximadamente 7.518 millones de parametros (segun los pesos en safetensors del repositorio), empaquetado en formato GGUF en cuantizacion Q8_0 con un tamano de 8,01 GB. Esta pensado para ejecutarse en local, en CPU o en GPU de consumo, y expone una interfaz compatible con OpenAI a traves de llama.cpp o LM Studio. La model card declara unicamente el idioma ingles.

Su relevancia practica radica en el problema que ataca: los pipelines que consumen salidas de LLM, webhooks o logs suelen fallar por JSON invalido. El autor reporta, sobre 250 ejemplos retenidos, una tasa de JSON valido del 100 % frente al 96,8 % del modelo base, y una coincidencia exacta de claves y valores del 98 % frente al 93,2 %. Existe una version posterior (V3) publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de google/gemma-4-E4B-it) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint instructivo Gemma 4 E4B de Google, por lo que hereda su arquitectura transformer densa. El repositorio solo distribuye pesos GGUF en Q8_0; no se publican pesos en safetensors ni otras cuantizaciones. La model card no detalla hiperparametros de entrenamiento: los campos de metodo (LoRA/QLoRA), epocas, tasa de aprendizaje, pista de entrenamiento (reparacion directa o con etiquetas think) y hardware aparecen como plantillas sin rellenar, de modo que esa informacion no esta disponible.

El proceso de construccion de datos si esta descrito con detalle. Se generaron payloads JSON validos y realistas en 18 dominios (manifiestos de Kubernetes, webhooks de Stripe, estado de Terraform, politicas IAM de AWS, llamadas de herramientas MCP, pipelines CI/CD, configuraciones de servidores LLM, entre otros). Cada payload se corrompio deliberadamente combinando ocho tipos de fallo: cortes de stream, truncamiento, comas ausentes o sobrantes, volcados de Python/JavaScript (True, False, None, comillas simples, claves sin comillas), estilo de configuracion laxa con comentarios // y #, desajustes de corchetes internos, envoltorios conversacionales de LLM con vallas Markdown y logs ruidosos con marcas de tiempo. Cada ejemplo roto se paso por una herramienta determinista de reparacion (Signal Refinery V2) y solo se conservo si la reparacion coincidia al 100 % con el original; el 99,6 % se corrigio con la herramienta sola y el 0,4 % con ayuda de un modelo. El conjunto final son 2.500 ejemplos verificados, divididos en 2.250 de entrenamiento y 250 de test, balanceados por dominio y tipo de fallo y sin duplicados entre particiones.

## Capacidades

- Reparacion de JSON roto: reconstruye payloads con cortes de stream, truncamiento, comas ausentes o sobrantes y corchetes desajustados.
- Normalizacion de sintaxis: convierte volcados de Python y JavaScript (True, False, None, comillas simples, claves sin comillas) a JSON estandar.
- Limpieza de configuracion laxa: elimina comentarios // y # y comas finales.
- Extraccion desde texto conversacional: retira envoltorios del tipo "Sure! Here's your JSON:" y vallas de codigo Markdown.
- Filtrado de ruido: aisla el payload JSON de lineas de log con marcas de tiempo y prefijos.
- Salida estricta: con el system prompt de entrenamiento y temperatura 0, devuelve solo JSON parseable.
- Integracion con tooling: funciona con llama.cpp, LM Studio y servidores locales compatibles con la API de OpenAI; admite gramatica JSON o enforcement de esquema en esos entornos.
- Capacidades del modelo base (generacion de texto, razonamiento, codigo) teoricamente presentes, aunque el ajuste esta orientado exclusivamente a la tarea de reparacion.
- Sin soporte declarado de vision, audio ni modo thinking especifico en esta ficha.

## Casos de uso

- Saneamiento de salidas de LLM en produccion: colocar el modelo como etapa posterior a un LLM generador para garantizar que la respuesta final sea JSON parseable antes de pasarla a `json.loads()`, reduciendo fallos en pipelines que dependen de salida estructurada.
- Parsing de webhooks y eventos de terceros: reparar payloads de Stripe u otros servicios que llegan truncados o con formato irregular antes de validarlos contra un esquema.
- Recuperacion de llamadas de herramientas MCP: normalizar los argumentos de tool calling emitidos por agentes que a veces incluyen texto adicional o comillas incorrectas, de modo que el orquestador pueda ejecutarlos.
- Limpieza de configuraciones en CI/CD: extraer y reparar fragmentos de Terraform state, manifiestos de Kubernetes o ficheros de configuracion con comentarios y comas finales embebidos en logs de build.
- Procesamiento de logs de servidores LLM: aislar el payload JSON de lineas de log con marcas de tiempo y prefijos, util para auditoria y monitorizacion.
- Preprocesado en pipelines de datos: etapa de reparacion determinista-asistida antes de ingerir eventos en un almacen estructurado, con coste bajo al ejecutarse en local sobre CPU o GPU de consumo.
- Herramienta de desarrollo: utilidad de linea de comandos o endpoint local para depurar JSON malformado durante el desarrollo, sin enviar datos a servicios externos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 250 ejemplos retenidos, temperatura 0,0. "Coincidencia exacta" exige que todas las claves y valores coincidan con el dato original.

| Metrica | Gemma 4 E4B base | Este ajuste fino | Cambio |
|---|---|---|---|
| Salida es JSON valido | 96,8 % (242/250) | 100,0 % (250/250) | +3,2 pts |
| Coincidencia exacta de clave y valor | 93,2 % (233/250) | 98,0 % (245/250) | +4,8 pts |

Desglose por tipo de fallo mas dificil:

| Tipo de fallo | Base | Ajuste fino | Cambio |
|---|---|---|---|
| Stream cortado a mitad de cadena | 76,7 % (23/30) | 90,0 % (27/30) | +13,3 pts |
| Payloads truncados | 89,7 % (26/29) | 96,6 % (28/29) | +6,9 pts |
| Volcados de dict de Python/JS (True, None, comillas simples) | 93,9 % (31/33) | 100,0 % (33/33) | +6,1 pts |

No se han publicado resultados para el resto de las cinco categorias de fallo ni benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 9 y 10 GB libres, segun la model card, para la unica cuantizacion Q8_0 de 8,01 GB.
- Funciona en CPU, aunque con latencia notablemente mayor; se recomienda GPU para uso interactivo o de alto volumen.
- Cabe en GPU de consumo con 12 GB o mas de VRAM (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4080, RTX 4090). En GPUs de 8 GB no cabe en Q8_0 sin offloading parcial a RAM.
- GPUs de datacenter (A100, H100) sobredimensionadas para este modelo; su uso solo tendria sentido por agregacion de peticiones.
- Despliegue: llama.cpp (`llama-server`), LM Studio, y cualquier servidor compatible con la API de OpenAI que cargue GGUF. No se documenta soporte de vLLM ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 E4B JSON Repair (este) | 7.518 M | no disponible | Reparacion de JSON | apache-2.0 | GGUF Q8_0 |
| google/gemma-4-E4B-it (base) | 7.518 M | no disponible | Proposito general instruct | licencia de Gemma (segun modelo base) | safetensors y derivados |
| Gemma-4-E4B-json-repair-V3 (mismo autor) | no disponible | no disponible | Reparacion de JSON, version posterior | apache-2.0 (segun repositorio) | GGUF |

La comparativa con alternativas de la misma categoria (reparadores de JSON especializados de otros autores) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: la model card declara solo ingles; el rendimiento con texto en castellano u otros idiomas no esta verificado.
- Ambito estrecho: el ajuste esta orientado a reparacion de JSON; su uso como modelo general puede degradar el comportamiento respecto al base.
- Riesgo de alucinacion: al reconstruir payloads truncados, el modelo podria inferir valores ausentes; la evaluacion reporta un 98 % de coincidencia exacta, es decir, un 2 % de casos con discrepancias en claves o valores.
- Dependencia del prompt: requiere el system prompt exacto de entrenamiento y temperatura 0 para el comportamiento declarado; otros prompts pueden alterar la salida.
- Salida potencialmente envuelta en vallas Markdown: la propia model card recomienda activar gramatica JSON o eliminar las vallas antes de `json.loads()`.
- Una unica cuantizacion (Q8_0) y un unico formato (GGUF); no hay pesos en safetensors para reentrenamiento o conversion a otros formatos en el repositorio.
- Version superada: el autor indica que existe una version V3 mas reciente; conviene evaluar esa antes de adoptar esta.
- Sin datos publicados de contexto maximo, lo que impide garantizar el comportamiento con payloads muy largos.
- Uso comercial permitido por Apache 2.0, pero conviene revisar las condiciones del modelo base Gemma de Google por si imponen restricciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HenryBingleton/gemma-4-E4B-json-repair-GGUF
- Version posterior V3: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-V3-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de ejemplo: HenryBingleton/signal-refinery-json-sample (referenciado en la model card; no se proporciona URL directa)
