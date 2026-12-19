# flintglass/PrismJMESPath-4B-GGUF

## Resumen

PrismJMESPath-4B-GGUF es la distribucion en formato GGUF del modelo flintglass/PrismJMESPath-4B, un modelo de lenguaje de 4.205.751.296 parametros (~4,2 B) especializado en la generacion y validacion de expresiones JMESPath, el lenguaje de consulta JSON usado por la AWS CLI y otros clientes de nube. Lo desarrolla el usuario flintglass y se publica bajo licencia Apache-2.0, con un unico idioma declarado (ingles).

El modelo esta afinado sobre el corpus flintglass/PrismJMESPath-Hard-Corpus y, segun la model card, alcanza un 81,00 % de All-3-Payload Pass@1 y un 93,60 % de expresiones JMESPath validas, lo que supone +80,60 puntos frente al modelo base. La relevancia practica esta en que cubre una tarea muy concreta de DevOps (escribir filtros JMESPath correctos para salidas JSON de AWS CLI) donde los modelos generalistas fallan con frecuencia.

Esta variante GGUF esta pensada para ejecucion local con llama.cpp y Ollama, e incluye una cuantizacion Q4_K_M de 2,55 GB, lo que permite desplegarla en equipos de consumo sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, detalles no publicados) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada, 2,55 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en formato no especificado |

## Arquitectura y entrenamiento

No se han publicado detalles de la arquitectura interna en la informacion disponible: la model card solo indica que se trata de una cuantizacion GGUF del modelo flintglass/PrismJMESPath-4B y que el pipeline es text-generation. Por el tamano (~4,2 B de parametros) y el ecosistema (llama.cpp, Ollama), se trata de un transformer denso, pero no hay confirmacion explicita del tipo de atencion, numero de capas ni dimensiones.

El entrenamiento se realizo sobre el dataset flintglass/PrismJMESPath-Hard-Corpus, un corpus orientado a consultas JMESPath dificiles. No se especifican el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion destacable es la especializacion extrema en una tarea: la model card reporta 81,00 % de All-3-Payload Pass@1 y 93,60 % de validez sintactica JMESPath, con una mejora de +80,60 puntos respecto al modelo base, lo que sugiere un ajuste fino muy agresivo sobre el dominio.

## Capacidades

- Generacion de texto en ingles orientada a tareas de DevOps.
- Generacion de expresiones JMESPath para filtrar, proyectar y transformar salidas JSON, en particular las de AWS CLI.
- Validacion implicita de sintaxis JMESPath: la model card reporta un 93,60 % de expresiones validas.
- Razonamiento de un solo paso sobre payloads JSON; no hay evidencia publicada de soporte multi-step ni de modo thinking.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidades de vision o audio: no disponibles.
- Integracion con llama.cpp y Ollama mediante el formato GGUF.

## Casos de uso

- Automatizacion de consultas a AWS CLI: el modelo puede generar filtros JMESPath correctos para comandos como `aws ec2 describe-instances --query ...`, reduciendo el tiempo de iteracion de ingenieros que no dominan la sintaxis.
- Asistentes de IDE o terminal para DevOps: integrado como plugin que sugiere la expresion `--query` adecuada a partir de una descripcion en lenguaje natural y un ejemplo de salida JSON.
- Generacion de scripts de automatizacion en pipelines CI/CD: el modelo produce expresiones JMESPath embebidas en scripts de shell o Python para extraer campos concretos de respuestas de APIs de AWS.
- Validacion y correccion de expresiones existentes: dado un filtro JMESPath y un payload JSON, el modelo puede proponer una version corregida cuando la consulta falla o devuelve un resultado inesperado.
- Formacion y documentacion interna: generacion de ejemplos comentados de consultas JMESPath para guias de equipo, aprovechando el corpus Hard-Corpus como referencia de casos dificiles.
- Chatbot de soporte para herramientas cloud: asistente conversacional que responde dudas sobre sintaxis JMESPath y muestra ejemplos aplicados a salidas reales de AWS CLI.
- Ejecucion local en estaciones de trabajo: al caber en 2,55 GB en Q4_K_M, puede desplegarse en portatiles de desarrollo sin GPU dedicada para uso offline en entornos con restricciones de red.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son sobre el corpus flintglass/PrismJMESPath-Hard-Corpus:

| Metrica | Valor |
|---|---|
| All-3-Payload Pass@1 | 81,00 % |
| Mejora frente al modelo base | +80,60 puntos |
| Expresiones JMESPath validas | 93,60 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en Q4_K_M (pesos de 2,55 GB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090); en datacenter, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/PrismJMESPath-4B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han identificado modelos comparables especializados en JMESPath en la informacion disponible. Como referencia generica de modelos de ~4 B en GGUF:

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismJMESPath-4B-GGUF | ~4,2 B | no disponible | JMESPath / AWS CLI | Apache-2.0 | Hugging Face (GGUF) |
| Alternativas generalistas de ~4 B | ~4 B | no disponible | proposito general | variable | Hugging Face |
| Modelos comparables en JMESPath | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa con alternativas no esta disponible porque no se han publicado datos de modelos equivalentes en la misma tarea.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado solo en ingles y en un dominio muy acotado, es previsible un rendimiento pobre fuera de JMESPath y AWS CLI.
- Riesgo de alucinacion: aunque el 93,60 % de expresiones son validas sintacticamente, un 6,40 % no lo son, y la validez sintactica no garantiza que la consulta devuelva el resultado esperado.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta publicada, lo que impide planificar cargas con payloads JSON grandes.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones relevantes, con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats para produccion: solo existe una cuantizacion (Q4_K_M), lo que limita el ajuste fino de precision; el numero de descargas (183) y likes (0) es bajo, por lo que no hay una comunidad amplia que haya validado el modelo en escenarios reales; conviene evaluar el modelo sobre el propio corpus antes de integrarlo en pipelines criticos.
- El modelo esta especializado en una unica tarea: no debe usarse como modelo generalista de chat o generacion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismJMESPath-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismJMESPath-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus
