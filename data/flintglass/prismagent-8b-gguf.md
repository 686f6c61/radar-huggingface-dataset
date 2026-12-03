# flintglass/PrismAgent-8B-GGUF

## Resumen

PrismAgent-8B es un modelo de lenguaje de 8.190 millones de parámetros desarrollado por Flintglass Labs, especializado en la ejecución local de agentes: function calling nativo mediante etiquetas tool_call, cumplimiento estricto de JSON Schema, generación de SQL ejecutable para SQLite y síntesis de código Python. Está construido sobre una base de la familia Qwen3 (según la etiqueta `qwen3` de la model card) y entrenado con RLVR (Reinforcement Learning with Verifiable Rewards), una técnica que optimiza el modelo contra recompensas verificables automáticamente, lo que encaja bien con tareas de ejecución donde la corrección es comprobable.

La versión aquí descrita es la cuantización GGUF oficial publicada por el mismo autor, pensada para su uso con llama.cpp, Ollama y llama-server. El modelo base se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio GGUF ocupa 26,3 GB e incluye cuatro niveles de cuantización (Q4_K_M, Q5_K_M, Q6_K y Q8_0), desde 4,7 GB hasta 8,2 GB.

Su relevancia actual radica en que ofrece un perfil de agente local de 8B con rendimiento declarado superior a Qwen3-8B, Qwen2.5-7B-Instruct y Hermes-3-Llama-3.1-8B en una batería de cinco benchmarks de ejecución (media del 80,11 % frente al 78,59 % de Qwen3-8B), con soporte multilingüe para siete idiomas y despliegue sencillo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base de la familia Qwen3, segun etiquetas de la model card; detalles internos no disponibles) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama-server usa `--ctx-size 8192`) |
| Tipos de cuantizacion | Q4_K_M (4,7 GB), Q5_K_M (5,5 GB), Q6_K (6,3 GB), Q8_0 (8,2 GB); referencia BF16 en el modelo base |
| Idiomas soportados | en, zh, ko, es, fr, de, ja, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `qwen3`, que situa el modelo base en la familia Qwen3 de Alibaba. Se trata, por tanto, de un transformer decoder-only de 8,19B parametros, sin indicios de que sea un modelo de mezcla de expertos. El entrenamiento se realizo con RLVR (Reinforcement Learning with Verifiable Rewards), un paradigma en el que el modelo se optimiza contra recompensas que pueden comprobarse de forma automatica, como la validez sintactica de un JSON, la ejecutabilidad de una consulta SQL o el paso de tests unitarios en codigo Python.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de SFT o DPO. La evaluacion se realizo sobre 4.775 tareas de ejecucion retenidas (held-out), repartidas entre BFCL v3 Live (2.233 tareas), JSONSchema (1.000), SQLite SQL (1.000), HumanEval+ (164) y MBPP+ (378). El modelo soporta un modo de razonamiento controlable: la model card menciona que puede desactivarse mediante `chat_template_kwargs` con `enable_thinking: false` para maximizar velocidad y concision, lo que sugiere la presencia de etiquetas think en la plantilla de chat.

## Capacidades

- Function calling nativo con etiquetas tool_call, incluyendo la capacidad de abstenerse de invocar herramientas cuando no procede.
- Cumplimiento estricto de JSON Schema, con soporte para esquemas anidados complejos.
- Generacion de SQL ejecutable para SQLite, incluida la resolucion de joins multiples.
- Sintesis de codigo Python, evaluada mediante HumanEval+ y MBPP+.
- Razonamiento multi-paso orientado a agentes y ejecucion de tareas encadenadas.
- Modo de pensamiento (thinking) activable o desactivable mediante la plantilla de chat.
- Soporte multilingue para ingles, chino, coreano, espanol, frances, aleman y japones.
- Compatibilidad con la API de chat completions de OpenAI a traves de llama-server, incluyendo los campos `tools` y `response_format`.
- Integracion directa con Ollama y llama.cpp.

## Casos de uso

- Agentes locales de automatizacion: el modelo puede orquestar llamadas a herramientas en un bucle de razonamiento multi-paso, con la ventaja de ejecutarse en una GPU de 8 GB gracias a la cuantizacion Q4_K_M.
- Generacion de SQL en produccion: a partir de un esquema de base de datos y una pregunta en lenguaje natural, produce consultas SQLite ejecutables, lo que permite construir interfaces de consulta sobre bases de datos locales o embebidas.
- Cumplimiento de JSON Schema en pipelines de datos: util para extraer informacion estructurada de texto libre y validarla contra un esquema estricto antes de insertarla en un sistema downstream.
- Asistente de codigo integrado en el editor: la sintesis de Python evaluada en HumanEval+ y MBPP+ lo hace adecuado para autocompletado y generacion de funciones en entornos con recursos limitados.
- Atencion al cliente con tool calling: puede gestionar conversaciones multi-turno e invocar funciones de consulta de pedidos, devoluciones o estado de cuenta, con la posibilidad de abstenerse cuando la peticion no encaja en ninguna herramienta.
- Despliegue en dispositivos de borde o portatiles: la version Q4_K_M (4,7 GB) cabe en 8 GB de VRAM o en 16 GB de memoria unificada en Apple Silicon, lo que permite agentes que funcionan sin conexion.
- Prototipado rapido de agentes con Ollama: el comando de una linea permite tener un endpoint compatible con OpenAI en local para probar flujos de agentes antes de pasar a produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el modelo base en BF16, evaluados sobre 4.775 tareas de ejecucion retenidas:

| Modelo | Media 5-bench | BFCL v3 Live (2.233) | JSONSchema (1.000) | SQLite SQL (1.000) | HumanEval+ (164) | MBPP+ (378) |
|---|---:|---:|---:|---:|---:|---:|
| NousResearch/Hermes-3-Llama-3.1-8B | 62,65 % | 61,98 % | 86,00 % | 77,90 % | 46,34 % | 41,01 % |
| Qwen/Qwen2.5-7B-Instruct | 76,93 % | 71,47 % | 89,40 % | 78,80 % | 76,22 % | 68,78 % |
| Qwen/Qwen3-8B (Base /no_think) | 78,59 % | 75,77 % | 86,20 % | 80,40 % | 76,22 % | 74,34 % |
| flintglass/PrismAgent-8B | 80,11 % | 77,43 % | 91,70 % | 82,10 % | 76,83 % | 72,49 % |

El modelo supera a sus comparables en BFCL v3 Live, JSONSchema, SQLite SQL y HumanEval+, y queda por debajo de Qwen3-8B en MBPP+ (72,49 % frente a 74,34 %). No se han publicado resultados de benchmarks para las versiones cuantizadas GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q4_K_M, 6-7 GB con Q5_K_M, 7-8 GB con Q6_K y 9-10 GB con Q8_0, considerando el peso de los pesos mas la cache KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100. Para Q4_K_M basta una GPU de 8 GB de VRAM.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 8 GB o superiores; Q6_K y Q8_0 requieren 12 GB o mas.
- Apple Silicon: la model card recomienda 16 GB de memoria unificada para Q4_K_M y 16-24 GB para Q6_K.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama, y cualquier runtime compatible con GGUF. La model card no menciona vLLM ni TGI para esta version GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 5-bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismAgent-8B | 8,19B | no disponible | 80,11 % | Apache 2.0 | HF (safetensors y GGUF) |
| Qwen3-8B | 8B | no disponible | 78,59 % | Apache 2.0 | HF |
| Qwen2.5-7B-Instruct | 7B | no disponible | 76,93 % | Apache 2.0 | HF |
| Hermes-3-Llama-3.1-8B | 8B | no disponible | 62,65 % | Llama 3.1 Community | HF |

PrismAgent-8B se posiciona como la opcion con mejor media en tareas de ejecucion de agentes entre los modelos de su tamano comparados, con la ventaja adicional de una licencia Apache 2.0 sin las restricciones de la licencia comunitaria de Llama 3.1.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor del modelo; no se dispone de verificacion independiente en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente en razonamiento de multiples pasos y en esquemas JSON muy complejos.
- El modelo esta especializado en tareas de ejecucion (tool calling, SQL, JSON, Python); su rendimiento en conversacion general o conocimiento abierto puede ser inferior al de modelos de proposito general del mismo tamano.
- La longitud de contexto no se especifica en la model card; el ejemplo de despliegue usa 8.192 tokens, por lo que conviene validar el comportamiento con contextos largos antes de usarlo en produccion.
- El soporte multilingue esta declarado para siete idiomas, pero los benchmarks publicados son en ingles; el rendimiento en espanol, coreano, japones y demas idiomas no esta cuantificado.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base deriva de la familia Qwen3; conviene revisar las condiciones de la licencia original de Qwen3 si se redistribuye.
- Las cuantizaciones GGUF pueden degradar ligeramente la precision en esquemas JSON anidados y SQL con joins multiples; la model card recomienda Q5_K_M o superior para esos casos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismAgent-8B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismAgent-8B
- Perfil del autor: https://huggingface.co/flintglass
