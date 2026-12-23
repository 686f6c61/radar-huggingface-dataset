# infosave/SLM4ALL-v1-Turbo-cmf

## Resumen

SLM4ALL-v1-Turbo-cmf es una version cuantizada del modelo de chat en ingles SLM4ALL-v1 (135 millones de parametros), publicada por el usuario infosave y empaquetada en formato CMF para el motor de inferencia `cortiq`, escrito en Rust sin dependencias de Python ni de frameworks de machine learning. El objetivo del proyecto es ejecutar un modelo conversacional en servidores con poca memoria, manteniendo un consumo de RAM acotado incluso con prompts muy largos mediante una gestion selectiva de las filas de la cache K/V.

La pieza diferencial es esa gestion de la cache: en CPU, un prompt de 7 000 tokens ocupa 277 MB en total (pesos incluidos) frente a 564 MB si se conservase la cache K/V completa, y genera a 201 tok/s frente a 86,8 tok/s en 8 vCPU con la cache completa. El repositorio ocupa 0,2 GB e incluye dos ficheros: `SLM4ALL-v1-Turbo-q8_2f.cmf` (138 MB, pesos en 8 bits, opcion por defecto, perplejidad 15,96 en WikiText-2) y `SLM4ALL-v1-Turbo-q4tp.cmf` (87 MB, 4 bits con GPTQ y embeddings en 8 bits, perplejidad 17,29). Los pesos originales sin cuantizar obtienen 15,85 en el mismo texto.

Es relevante ahora porque propone una via alternativa a los runners habituales (llama.cpp, vLLM, Ollama) para despliegues en CPU con RAM limitada, con servidor compatible con la API de OpenAI incluido y soporte de GPU (Metal, CUDA, Vulkan) para el mismo fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SLM4ALL-v1); detalles internos no disponibles |
| Parametros totales | 135 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No se indica un maximo explicito; la model card demuestra prompts de hasta 5 950 tokens con cache K/V reducida |
| Tipos de cuantizacion | 8 bits (`q8_2f`, por defecto) y 4 bits con GPTQ con embeddings en 8 bits (`q4tp`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (ficheros `.cmf` para el motor `cortiq`) |

## Arquitectura y entrenamiento

El modelo base SLM4ALL-v1 es un modelo de lenguaje pequeno de 135 millones de parametros orientado a chat en ingles. La informacion disponible no detalla la arquitectura interna (numero de capas, dimensiones, atencion, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta el proceso de cuantizacion mas alla de indicar que la variante `q4tp` usa GPTQ con embeddings en 8 bits y que la variante `q8_2f` usa pesos de 8 bits.

La innovacion tecnica destacable no esta en el modelo sino en el formato y el motor: `cortiq` implementa una cache K/V que retiene solo un subconjunto de filas en memoria, de modo que el consumo de RAM en CPU queda acotado aunque el prompt crezca. La model card reporta que, de 48 codigos y contrasenas ocultos en textos de entre 2 000 y 5 950 tokens, el modelo recupera 43 con la cache reducida frente a 42 con la cache K/V completa. En GPU (Metal, CUDA, Vulkan) el mismo fichero se ejecuta con la cache K/V completa. El servidor permite ademas varios chats concurrentes compartiendo pesos: cuatro conversaciones de 5 950 tokens simultaneas ocupan 581 MB en total, frente a 1,66 GB con la cache completa.

## Capacidades

- Generacion de texto en ingles con plantilla de chat propia del modelo.
- Razonamiento basico y conocimiento general (capitales, simbolos quimicos, datos factuales sencillos).
- Generacion de codigo: la model card muestra una funcion Python correcta para comprobar si un numero es primo.
- Clasificacion de sentimiento y resumen de textos cortos.
- Recuperacion de informacion enterrada en contextos largos (pass keys, codigos, nombres y numeros en textos de casi 6 000 tokens).
- Servidor HTTP compatible con la API de OpenAI: endpoints `/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz` y panel web en `/`.
- Streaming de respuestas (`stream: true`) y modo greedy determinista (`--greedy`).
- Multiples conversaciones concurrentes con pesos compartidos (`CMF_SERVE_SLOTS`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo gestiona conversaciones multi-turno con contexto de varios miles de tokens manteniendo un consumo de RAM fijo y bajo, adecuado para VPS o servidores pequenos.
- Extraccion de datos en documentos largos: recuperacion de codigos, referencias o identificadores enterrados en informes de hasta ~6 000 tokens, con una tasa de acierto reportada de 43/48.
- Clasificacion y enrutado de tickets: la model card demuestra clasificacion de sentimiento; el modelo puede etiquetar resenas o mensajes como positivos o negativos antes de derivarlos.
- Resumen de informes: resumen en una frase de textos como noticias o notas de prensa, integrado en un pipeline mediante la API compatible con OpenAI.
- Asistente de programacion ligero: generacion de funciones Python sencillas en entornos sin GPU ni frameworks de ML, usando `cortiq` en CPU.
- Despliegue en dispositivos con poca memoria: el fichero `q4tp` de 87 MB cabe en telefonos o Raspberry Pi; la model card menciona velocidades medidas en telefonos con `cortiq` 0.9.44.
- Servicio multi-cliente en un servidor modesto: cuatro chats concurrentes de 5 950 tokens consumen 581 MB en total, lo que permite atender varias sesiones en una maquina con 1 GB de RAM.
- Procesamiento por lotes en CPU: ejecucion con `--prompt-file` sobre ficheros de texto para tareas repetitivas sin dependencias de Python.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad WikiText-2, `q8_2f` (8 bits) | 15,96 |
| Perplejidad WikiText-2, `q4tp` (4 bits + GPTQ) | 17,29 |
| Perplejidad WikiText-2, pesos originales | 15,85 |
| Recuperacion de codigos en contexto largo (cache reducida) | 43 de 48 |
| Recuperacion de codigos en contexto largo (cache K/V completa) | 42 de 48 |
| Velocidad en CPU, 8 vCPU, prompt de 7 000 tokens (cache reducida) | 201 tok/s |
| Velocidad en CPU, 8 vCPU, prompt de 7 000 tokens (cache completa) | 86,8 tok/s |
| RAM con prompt de 7 000 tokens (cache reducida, pesos incluidos) | 277 MB |
| RAM con prompt de 7 000 tokens (cache completa) | 564 MB |
| RAM con 4 chats concurrentes de 5 950 tokens (cache reducida) | 581 MB |
| RAM con 4 chats concurrentes de 5 950 tokens (cache completa) | 1,66 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 87 MB de pesos en `q4tp` y 138 MB en `q8_2f`; con prompt de 7 000 tokens el consumo total en CPU es de 277 MB con la cache reducida.
- GPU recomendadas: no se especifican modelos concretos; el motor soporta Metal (macOS), CUDA (compilacion con `--features cuda`), Vulkan y DX12. En GPU se usa la cache K/V completa, por lo que el consumo crece con el contexto.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos ~0,5 GB de VRAM libre para el fichero `q8_2f` y contextos cortos; con contextos largos el requisito crece por la cache completa.
- Despliegue: `cortiq` (CLI y servidor), instalable con `cargo install cortiq-cli` o mediante binarios precompilados en la pagina de releases del repositorio. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 201 tok/s en CPU de 8 vCPU con prompt de 7 000 tokens y cache reducida (86,8 tok/s con cache completa). La model card indica que `cortiq` 0.9.44 incluye mejoras de velocidad en telefonos, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| SLM4ALL-v1-Turbo-cmf | 135 M | Hasta ~6 000 tokens demostrados | CMF / `cortiq` | Apache 2.0 | Cache K/V reducida en CPU, 277 MB con 7 000 tokens |
| SLM4ALL-v1 (original) | 135 M | No disponible | Pesos originales (formato no disponible) | Apache 2.0 | Perplejidad 15,85 en WikiText-2 |
| Alternativas de 135 M en formato GGUF (p. ej. SmolLM-135M) | 135 M | No disponible en esta ficha | GGUF / llama.cpp | No disponible en esta ficha | Comparativa no verificada con datos de la busqueda |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada; la unica comparacion documentada es interna, entre las dos cuantizaciones y los pesos originales de SLM4ALL-v1.

## Limitaciones y advertencias

- Modelo muy pequeno (135 M de parametros): la precision factual y el razonamiento complejo son limitados; los ejemplos de la model card son tareas sencillas.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion alto en preguntas abiertas o fuera del dominio de entrenamiento, propio de un modelo de este tamano.
- La recuperacion en contexto largo es imperfecta: 43 de 48 codigos recuperados, es decir, un 10 % de fallos en la prueba reportada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de cuantizacion deben verificarse por separado si se redistribuye.
- El servidor `cortiq serve` no comprueba API key por defecto y escucha en todas las interfaces salvo que se pase `--host 127.0.0.1`; es un riesgo de seguridad en produccion.
- El formato CMF solo es utilizable con el motor `cortiq`; no hay conversion documentada a GGUF ni a safetensors.
- En CPU la cache K/V reducida puede degradar tareas que requieran atencion precisa sobre todo el contexto; en GPU se usa la cache completa, con mayor consumo de memoria.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/SLM4ALL-v1-Turbo-cmf
- Modelo base: https://huggingface.co/slm4all/SLM4ALL-v1
- Organizacion SLM4ALL: https://huggingface.co/slm4all
- Repositorio del formato y motor CMF: https://github.com/infosave2007/cmf
- Releases de `cortiq` (binarios precompilados): https://github.com/infosave2007/cmf/releases
- Crate `cortiq-core` en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
