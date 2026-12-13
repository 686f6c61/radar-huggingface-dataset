# infosave/SmolLM2-1.7B-Instruct-Turbo-cmf

## Resumen

SmolLM2-1.7B-Instruct-Turbo-cmf es una cuantizacion del modelo SmolLM2-1.7B-Instruct de Hugging Face, empaquetada en formato CMF (propio del motor `cortiq`) por el usuario infosave. El modelo base es un transformer decoder-only de 1.700 millones de parametros entrenado en ingles, pensado para generacion de texto y conversacion, con una ventana de contexto nativa de 8.192 tokens segun la documentacion de Hugging Face (no confirmada de forma explicita en la model card de esta cuantizacion).

El objetivo de esta version no es mejorar el modelo original, sino reducir drasticamente el consumo de memoria en CPU. Segun el autor, con la gestion de cache K/V propia de `cortiq` un prompt de 7.000 tokens ocupa 1,53 GB en total (pesos incluidos) frente a 4,08 GB si se mantiene toda la cache K/V, y la velocidad de decodificacion pasa de 11,7 a 31,1 tok/s en una maquina de 8 vCPU. Se distribuye en dos variantes: q8_2f (1.716 MB, perplexity 7,98 en WikiText-2) y q4tp (942 MB, 4 bits con GPTQ y embeddings en 8 bits, perplexity 8,38), siendo esta ultima la opcion por defecto.

La relevancia actual es acotada: se trata de un artefacto muy especifico para el ecosistema `cortiq` (motor de inferencia en Rust, sin Python ni frameworks de ML), no compatible de forma directa con llama.cpp, vLLM u Ollama. Resulta util para desplegar un modelo pequeno en servidores con poca RAM o en CPU sin GPU, pero no para pipelines estandar de produccion basados en el stack Python habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2, modelo base de Hugging Face) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no confirmada en esta model card; el modelo base SmolLM2-1.7B-Instruct declara 8.192 tokens en su documentacion original (dato no verificado en esta ficha) |
| Tipos de cuantizacion | q8_2f (8 bits, 1.716 MB) y q4tp (4 bits con GPTQ, embeddings en 8 bits, 942 MB) |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (formato propio de `cortiq`); no safetensors ni GGUF |
| Tamano del repositorio | 2,7 GB |
| Libreria de inferencia | cortiq (Rust, sin Python ni framework de ML) |
| Modelo base | HuggingFaceTB/SmolLM2-1.7B-Instruct |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del SmolLM2-1.7B-Instruct original de Hugging Face: un transformer decoder-only con atencion por cabezas y mecanismo estandar de atencion causal. Esta model card no documenta el entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de SFT/DPO/RLHF); esa informacion corresponde a la model card oficial de Hugging FaceTB/SmolLM2-1.7B-Instruct y no se reproduce aqui. Lo que si describe el autor es el proceso de cuantizacion: la variante q8_2f usa pesos de 8 bits, y la variante q4tp aplica GPTQ a 4 bits manteniendo los embeddings en 8 bits, con una perdida de perplexity de 0,03 (7,98 frente a 7,95 del original) en el caso de 8 bits y de 0,43 (8,38) en el de 4 bits, medidas sobre WikiText-2 con 4.096 tokens y cache K/V completa.

La innovacion tecnica de este artefacto no esta en el modelo sino en el runtime: `cortiq` implementa una gestion de cache K/V que acota la memoria ocupada por prompts largos en CPU, de modo que un contexto de 7.000 tokens consume 1,53 GB en total en lugar de 4,08 GB. El autor reporta que de 48 codigos y contrasenas ocultos en textos de 2.000 a 5.950 tokens el modelo recupera los 48 tanto con cache acotada como con cache completa. En GPU (Metal, CUDA, Vulkan) el mismo fichero se ejecuta con la cache K/V completa.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, siguiendo la plantilla de chat propia del modelo.
- Razonamiento basico y respuesta a preguntas factuales (capitales, datos elementales, definiciones).
- Generacion de codigo en Python y explicacion del mismo, segun los ejemplos de la model card.
- Extraccion de informacion estructurada en JSON a partir de texto libre (fechas, lugares, precios).
- Clasificacion simple de sentimiento y reescritura de estilo (por ejemplo, formalizacion de frases).
- Traduccion no oficial: el ejemplo de la model card traduce al frances, aunque el modelo solo declara ingles como idioma soportado.
- Recuperacion de informacion en contexto largo (pass keys, codigos, nombres) en textos de hasta unas 5.950 tokens.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`) con streaming.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Resumen de documentos en servidores sin GPU: con 942 MB en disco y 1,53 GB de RAM para 7.000 tokens, el modelo puede resumir informes o correos en una maquina de 8 vCPU sin acelerador, usando el endpoint `/v1/chat/completions` con `stream: true`.
- Extraccion de campos a JSON en pipelines ligeros: convertir texto no estructurado (fechas, importes, ubicaciones) en JSON para alimentar un ETL, aprovechando el ejemplo de extraccion incluido en la model card.
- Clasificacion de texto y analisis de sentimiento en lotes: procesar resenas o tickets con `temperature: 0` y `--greedy` para obtener salidas deterministas en CPU.
- Recuperacion de datos clave en contextos largos: localizar codigos de acceso, contrasenas o identificadores embebidos en textos de hasta ~6.000 tokens, escenario validado por el autor con 48 aciertos sobre 48.
- Asistente de codigo basico en entornos sin Python: generar funciones sencillas y explicarlas dentro de un flujo `cortiq` en Rust, util en equipos que no quieren instalar el stack de ML.
- Reescritura y normalizacion de texto: formalizar mensajes, corregir estilo o adaptar tono en herramientas internas de documentacion.
- Servicio local compatible con OpenAI para prototipos: levantar `cortiq serve` en `127.0.0.1:8080` y apuntar cualquier cliente OpenAI (SDK de Python, por ejemplo) sin cambiar el codigo de la aplicacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de perplexity y de velocidad en CPU, no de benchmarks estandar (MMLU, HumanEval, GSM8K).

| Metrica | q8_2f | q4tp | Original (referencia) |
|---|---|---|---|
| Perplexity WikiText-2 (4.096 tokens, K/V completa) | 7,98 | 8,38 | 7,95 |
| Tamano de pesos | 1.716 MB | 942 MB | no disponible |
| Velocidad en CPU (8 vCPU) | no disponible por variante | 31,1 tok/s (cache acotada) / 11,7 tok/s (K/V completa) | no disponible |
| RAM con prompt de 7.000 tokens | no disponible por variante | 1,53 GB (cache acotada) / 4,08 GB (K/V completa) | no disponible |
| Recuperacion de pass keys (48 casos, 2.000-5.950 tokens) | no disponible | 48/48 | 48/48 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM de inferencia: 942 MB de pesos en q4tp y 1.716 MB en q8_2f; con cache acotada, un prompt de 7.000 tokens requiere 1,53 GB en total en CPU (q4tp).
- CPU: funciona en CPU sin GPU; el autor reporta 31,1 tok/s con cache acotada y 11,7 tok/s con K/V completa en 8 vCPU.
- GPU: soporta Metal, CUDA y Vulkan mediante `cortiq`; en GPU se usa la cache K/V completa salvo configuracion contraria. No se especifican modelos de GPU concretos ni cifras de throughput en GPU.
- GPU de consumo: por tamano (menos de 2 GB de pesos) cabe en cualquier GPU consumer con 4 GB o mas de VRAM, aunque el autor no publica cifras de rendimiento para esas tarjetas.
- Despliegue: exclusivamente mediante `cortiq` (binarios precompilados en la pagina de releases del repositorio `infosave2007/cmf`, o `cargo install cortiq-cli`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Servidor: `cortiq serve` expone una API compatible con OpenAI en el puerto indicado (ejemplo con `--port 8080 --host 127.0.0.1`).
- Latencia: no se publican cifras de latencia por token ni de time-to-first-token; solo la velocidad de decodificacion en CPU citada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-1.7B-Instruct-Turbo-cmf (este) | 1,7B | no confirmado (base: 8.192) | CMF / cortiq | Apache 2.0 | Hugging Face, 0 descargas |
| HuggingFaceTB/SmolLM2-1.7B-Instruct (original) | 1,7B | 8.192 (segun su model card) | safetensors / transformers, llama.cpp, etc. | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | safetensors, GGUF / transformers, llama.cpp, vLLM | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 | safetensors, GGUF / transformers, llama.cpp, vLLM | Llama 3.2 Community License | Hugging Face |

La comparativa se limita a parametros, contexto y disponibilidad; no hay datos de benchmarks en la informacion proporcionada para comparar rendimiento real entre estos modelos. La diferencia practica de esta cuantizacion frente a las alternativas es el consumo de RAM en CPU y su integracion exclusiva con `cortiq`, frente al ecosistema estandar (GGUF/llama.cpp, safetensors/transformers, vLLM).

## Limitaciones y advertencias

- Solo ingles declarado: aunque el ejemplo de traduccion al frances funciona, no hay garantia de calidad multilingue.
- Modelo de 1,7B: capacidad de razonamiento y conocimiento factual limitada; propenso a errores en tareas complejas y a alucinaciones en preguntas abiertas.
- No se documentan sesgos especificos de esta cuantizacion; los del modelo base SmolLM2 no se detallan en esta model card.
- La cuantizacion q4tp introduce una perdida de perplexity de 0,43 frente al original (8,38 vs 7,95); puede degradar tareas sensibles a precision.
- Dependencia total del runtime `cortiq` (Rust): no es compatible con llama.cpp, Ollama, vLLM, TGI ni transformers, lo que limita la integracion en stacks existentes.
- El autor exige `cortiq` 0.9.42 o superior; versiones anteriores pueden no cargar el fichero.
- La longitud de contexto efectiva de esta cuantizacion no se declara de forma explicita; el autor valida recuperacion hasta ~5.950 tokens, pero no confirma el limite maximo.
- Sin descargas ni likes en Hugging Face en el momento de la consulta (0/0): no hay validacion de la comunidad ni reportes independientes de calidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del runtime `cortiq` por separado.
- El endpoint compatible con OpenAI no documenta soporte de tool calling ni de parametros avanzados (logprobs, etc.).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/SmolLM2-1.7B-Instruct-Turbo-cmf
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Repositorio del runtime cortiq/CMF: https://github.com/infosave2007/cmf
- Binarios precompilados de cortiq: https://github.com/infosave2007/cmf/releases
- Organizacion del autor en Hugging Face: https://huggingface.co/infosave
- Organizacion Hugging Face: https://huggingface.co/HuggingFaceTB
