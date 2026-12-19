# infosave/SmolLM2-360M-Instruct-Turbo-cmf

## Resumen

SmolLM2-360M-Instruct-Turbo-cmf es una version cuantizada del modelo SmolLM2-360M-Instruct de Hugging Face, publicada por el usuario infosave en formato CMF (Cortiq Model Format) para el motor de inferencia cortiq, escrito en Rust y sin dependencias de Python ni de frameworks de machine learning. El modelo base es un transformer de 360 millones de parametros orientado a generacion de texto y conversacion en ingles, y esta cuantizacion busca reducir el consumo de memoria en servidores con poca RAM, especialmente en CPU.

La propuesta principal es la gestion de contexto largo con memoria fija: segun la model card, en CPU un prompt de 7 000 tokens ocupa 567 MB en total (pesos incluidos), frente a 1,07 GB si se mantiene todo el K/V cache, y genera a 93,2 tok/s frente a 44,6 tok/s en 8 vCPU. Se ofrecen dos ficheros: una cuantizacion de 8 bits (q8_2f, 366 MB, perplexity 11,14 en WikiText-2) y otra de 4 bits con GPTQ y embeddings en 8 bits (q4tp, 214 MB, perplexity 11,86), frente a 11,11 de los pesos originales.

Es relevante para despliegues en entornos con restricciones de memoria (edge, servidores pequenos, contenedores ligeros) que necesitan un chat en ingles con contexto largo sin GPU dedicada, a cambio de aceptar un ecosistema de inferencia poco comun (cortiq) y un modelo base pequeno con capacidades limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base SmolLM2-360M-Instruct); cuantizacion CMF para el motor cortiq |
| Parametros totales | 360 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la model card demuestra prompts de hasta 5 950 tokens con memoria fija en CPU |
| Tipos de cuantizacion | q8_2f (8 bits, 366 MB) y q4tp (4 bits con GPTQ, embeddings en 8 bits, 214 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (Cortiq Model Format); tamano del repo 0,6 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del SmolLM2-360M-Instruct de Hugging Face, un transformer denso de 360 millones de parametros afinado con instrucciones para conversacion en ingles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base dentro de la informacion proporcionada.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la cuantizacion y el runtime: el formato CMF esta disenado para cortiq, un motor de inferencia en Rust sin Python ni framework de ML. La model card destaca que en CPU el modelo mantiene una cantidad fija de memoria para el contexto (los "rows that stay in memory" son una fraccion del total del K/V), lo que permite procesar prompts largos con RAM acotada. En GPU (Metal, CUDA, Vulkan) el mismo fichero funciona con el K/V completo. La cuantizacion q4tp emplea GPTQ para los pesos en 4 bits y mantiene los embeddings en 8 bits. En una prueba de recuperacion de codigos ocultos en textos de 2 000 a 5 950 tokens, el modelo encuentra 39 de 48, frente a 38 del modelo con K/V completo.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles con plantilla de chat propia.
- Razonamiento basico y respuesta a preguntas factuales sencillas (por ejemplo, simbolos quimicos).
- Generacion de codigo basico (la model card muestra una funcion Python para comprobar numeros primos).
- Clasificacion de sentimiento y reescritura de texto (formalizacion de frases).
- Recuperacion de informacion en contexto largo: localiza codigos, claves y datos numericos enterrados en textos de hasta casi 6 000 tokens.
- Resumen de documentos largos mediante la API compatible con OpenAI de cortiq.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Servidor de chat en CPU con poca RAM: desplegar `cortiq serve` en una maquina sin GPU y servir peticiones compatibles con la API de OpenAI (`/v1/chat/completions`) para tareas de chat y resumen, con un consumo total de unos 567 MB para prompts de 7 000 tokens.
- Extraccion de datos en documentos largos: procesar informes o articulos de hasta 6 000 tokens para localizar codigos, numeros de referencia o claves, aprovechando la memoria fija del K/V en CPU y el rendimiento de 93,2 tok/s en 8 vCPU.
- Clasificacion y moderacion de texto ligera: analisis de sentimiento y etiquetado de resenas o comentarios en pipelines por lotes donde no se justifica una GPU.
- Asistente de reescritura y correccion: formalizacion de mensajes, generacion de respuestas breves y resumenes en aplicaciones de productividad que corren en hardware modesto.
- Generacion de codigo asistida en entornos de desarrollo locales: autocompletado y explicaciones de funciones sencillas en Python, integrable via API local en editores o scripts.
- Prototipado y pruebas de pipelines LLM: validar integraciones con clientes OpenAI antes de migrar a modelos mayores, con un fichero de 214 MB (q4tp) facil de distribuir.
- Educacion e investigacion: experimentar con cuantizacion, motores de inferencia en Rust y tecnicas de gestion de contexto largo en un modelo pequeno y con licencia permisiva.

## Benchmarks y rendimiento

| Metrica | q8_2f | q4tp | Pesos originales |
|---|---|---|---|
| Perplexity, WikiText-2 (4 096 tokens, K/V completo) | 11,14 | 11,86 | 11,11 |
| Recuperacion de codigos ocultos (48 casos, textos de 2 000 a 5 950 tokens) | 39/48 | No disponible | 38/48 (K/V completo) |
| Velocidad en CPU, 8 vCPU, prompt de 7 000 tokens | 93,2 tok/s (frente a 44,6 tok/s con K/V completo) | No disponible | No disponible |
| Memoria en CPU, prompt de 7 000 tokens | 567 MB (pesos incluidos) frente a 1,07 GB con K/V completo | No disponible | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: en CPU, 567 MB totales para un prompt de 7 000 tokens con el fichero q8_2f (pesos incluidos); el fichero q4tp ocupa 214 MB en disco, por lo que su huella en memoria sera menor.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que el mismo fichero funciona en GPU con Metal (Mac), CUDA (con build `--features cuda`) y Vulkan/DX12, manteniendo el K/V completo.
- Cabe en cualquier GPU consumer y en CPUs modestas; el caso de uso principal declarado es CPU con poca RAM.
- Opciones de despliegue: motor cortiq (CLI `cortiq run` y servidor `cortiq serve` con API compatible con OpenAI); no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 93,2 tok/s en CPU con 8 vCPU y prompt de 7 000 tokens (q8_2f, modo greedy); no se proporcionan datos de latencia ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-Turbo-cmf (q8_2f) | 360M | Hasta ~6 000 tokens demostrados | CMF / cortiq | Apache 2.0 | Perplexity 11,14 en WikiText-2; memoria fija en CPU |
| SmolLM2-360M-Instruct (original) | 360M | No disponible en la informacion | safetensors / transformers | Apache 2.0 | Perplexity 11,11 en WikiText-2; requiere framework Python |
| SmolLM2-360M-Instruct-Turbo-cmf (q4tp) | 360M | Hasta ~6 000 tokens demostrados | CMF / cortiq | Apache 2.0 | 214 MB en disco; perplexity 11,86 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno (360M): capacidad de razonamiento, conocimiento factual y calidad de codigo limitadas; no es adecuado para tareas complejas de multiples pasos.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion alto en preguntas factuales fuera de su dominio, como es habitual en modelos de este tamano.
- El formato CMF solo es compatible con el motor cortiq; no se puede cargar directamente en transformers, llama.cpp, vLLM ni Ollama, lo que limita la portabilidad.
- La cuantizacion q4tp degrada la perplexity (11,86 frente a 11,11 del original) y no hay datos de su rendimiento en la prueba de recuperacion de contexto largo.
- La gestion de contexto con memoria fija en CPU implica descartar parte del K/V; la model card reporta 39/48 frente a 38/48 del K/V completo en su prueba, pero no se detalla el comportamiento en tareas que requieran atencion precisa sobre todo el contexto.
- No se documenta soporte de tool calling ni de agentes, lo que descarta su uso en pipelines que dependan de function calling.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base y la cuantizacion deben verificarse contra los terminos de Hugging Face para el modelo original.
- El proyecto cortiq y el formato CMF son poco conocidos (203 descargas, 1 like en el momento de la consulta); el soporte y la comunidad son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/SmolLM2-360M-Instruct-Turbo-cmf
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio del motor cortiq y formato CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
