# Kimen79/Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC-Q4_K_M-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF en Q4_K_M del modelo DavidAU/Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC, un fine-tune de Mistral Nemo 2407 (12B) orientado a escritura creativa, narracion de ficcion y roleplay sin filtros de contenido. La conversion a GGUF la ha realizado el usuario Kimen79 mediante el espacio gguf-my-repo de ggml.ai, con el objetivo de permitir la inferencia en llama.cpp y entornos compatibles con GGUF.

El modelo subyacente parte de la arquitectura Mistral Nemo de 12.247.782.400 parametros, con una ventana de contexto que la model card etiqueta como "128k-256k", y ha sido afinado sobre tres datasets de razonamiento de alta calidad (TeichAI claude-4.5-opus-high-reasoning-250x, gemini-3-pro-preview-high-reasoning-250x y gpt-5.2-high-reasoning-250x). El resultado es un modelo con modo de razonamiento (etiquetas think) y capacidades multilingues en ocho idiomas, pensado para generacion de prosa vivida, tramas, sub-tramas y continuacion de escenas.

Su relevancia practica radica en que ofrece un checkpoint de 12B ejecutable en hardware de consumo (el repositorio pesa 7,5 GB en Q4_K_M) con contexto muy largo y un estilo de escritura deliberadamente sin censura, lo que lo hace atractivo para proyectos de narrativa interactiva y roleplay local. Hay que tener en cuenta que se trata de un derivado comunitario sin licencia declarada y con un fine-tune agresivo, por lo que su uso en produccion comercial exige precaucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Mistral Nemo 2407 12B) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128k-256k segun etiquetas de la model card; no verificado en esta ficha |
| Tipos de cuantizacion | Q4_K_M (esta version); el modelo base se distribuye en bfloat16 |
| Idiomas soportados | en, fr, de, es, it, pt, ru, zh, ja |
| Licencia | no disponible |
| Formato de pesos | GGUF (este repo); safetensors/bfloat16 en el modelo base |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Mistral Nemo 2407 12B, un transformer denso de 12.247.782.400 parametros. Sobre esa base, el autor DavidAU aplico un proceso de desbloqueo de contenido ("uncensored", "abliterated", "heretic") y un ajuste fino con datos de razonamiento generados a partir de tres conjuntos TeichAI (claude-4.5-opus-high-reasoning-250x, gemini-3-pro-preview-high-reasoning-250x y gpt-5.2-high-reasoning-250x), cada uno de 250 ejemplos segun la nomenclatura de los datasets.

La model card original no detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. El modelo incorpora un modo de razonamiento que produce etiquetas think antes de la respuesta, herencia directa de los datos de destilacion de modelos de razonamiento. La cuantizacion Q4_K_M de este repositorio se genero con llama.cpp a traves del espacio gguf-my-repo de ggml.ai, sin reentrenamiento adicional.

## Capacidades

- Generacion de texto en modo de razonamiento (etiquetas think) y en modo directo.
- Escritura creativa y narrativa: generacion de tramas, sub-tramas, continuacion de escenas, prosa vivida y ficcion en todos los generos (ciencia ficcion, romance, terror, etc.).
- Roleplay y conversacion multi-turno con personajes, sin restricciones de lenguaje ("swearing", "rp").
- Capacidades multilingues en ocho idiomas: ingles, frances, aleman, espanol, italiano, portugues, ruso, chino y japones.
- Contexto largo (etiquetado como 128k-256k) para mantener coherencia en textos extensos.
- Compatibilidad con llama.cpp (CLI y servidor), lo que habilita integracion en pipelines locales.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Escritura de ficcion asistida: el modelo puede continuar escenas, generar tramas y sub-tramas y mantener la voz narrativa a lo largo de capitulos extensos gracias a su contexto largo (etiquetado hasta 256k). Es adecuado por su entrenamiento especifico en prosa vivida y narrativa de genero.
- Roleplay interactivo local: con el modo de razonamiento y la ausencia de filtros de contenido, sirve para personajes que requieren dialogos sin restricciones, ejecutandose en llama.cpp sobre GPU de consumo.
- Generacion de guiones y dialogos para videojuegos: permite producir arboles de dialogo ramificados y variaciones de personaje en los ocho idiomas soportados.
- Asistente de escritura en espanol: aunque el foco es el ingles, el soporte de espanol permite redactar borradores, reescribir pasajes y proponer giros argumentales en castellano.
- Prototipado de novelas interactivas o "text adventures": el contexto largo y el modo de razonamiento permiten mantener el estado de la partida y razonar sobre consecuencias narrativas.
- Investigacion sobre desbloqueo de contenido (abliteration): util como objeto de estudio para comparar comportamientos de modelos censurados frente a derivados "uncensored" en tareas de escritura.
- Generacion de material creativo en lote: mediante llama-server se pueden procesar prompts masivos de sinopsis, fichas de personaje o descripciones de escenarios en un servidor local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio Q4_K_M pesa 7,5 GB, por lo que se necesita aproximadamente 8-10 GB de VRAM para cargar los pesos con overhead de contexto; con contexto muy largo (128k-256k) el consumo de KV cache crece de forma significativa y puede superar los 16-24 GB.
- GPU recomendadas: RTX 4070 Ti / RTX 4080 / RTX 4090 para Q4_K_M con contexto moderado; A100 o H100 si se quiere explotar el contexto completo de 128k-256k.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas para contexto corto (por ejemplo RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070).
- Opciones de despliegue: llama.cpp (CLI y llama-server), y cualquier runtime compatible con GGUF (Ollama, LM Studio, koboldcpp). vLLM y TGI no soportan GGUF de forma nativa para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Mistral-Nemo-2407-12B-Thinking-...-Q4_K_M) | 12.247.782.400 | 128k-256k (segun etiquetas) | Escritura creativa, roleplay, uncensored | no disponible | GGUF en HF |
| Mistral Nemo 2407 12B (original) | 12B | 128k | Modelo generalista multilingue | Apache 2.0 (segun el modelo original) | safetensors y GGUF |
| DavidAU/Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC | 12.247.782.400 | 128k-256k (segun etiquetas) | Modelo base de este GGUF, bfloat16 | no disponible | safetensors en HF |

El modelo original de Mistral ofrece una licencia permisiva y un comportamiento mas alineado, mientras que este derivado prioriza la creatividad sin filtros y el modo de razonamiento a costa de perder garantias de licencia y de seguridad. No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un fine-tune "uncensored" y "abliterated", es probable que reproduzca contenido sensible, lenguaje soez y estereotipos sin las salvaguardas habituales; no se han publicado evaluaciones de sesgo.
- Riesgo de alucinacion: los modelos de 12B con datos de destilacion de razonamiento pueden generar razonamientos plausibles pero incorrectos; no hay benchmarks que cuantifiquen esta tasa.
- Limitaciones de contexto o idioma: el contexto de 128k-256k procede de etiquetas de la model card y no esta verificado; el rendimiento en los ocho idiomas distintos del ingles no esta documentado.
- Restricciones de licencia: la licencia no esta disponible, lo que impide asumir uso comercial sin consultar al autor original y al autor del fine-tune.
- Caveat de produccion: es un modelo comunitario con 0 descargas y 0 likes en el momento de la consulta, sin garantia de mantenimiento; el modo de razonamiento (etiquetas think) puede complicar el parseo de respuestas en sistemas que esperan texto limpio.
- La cuantizacion Q4_K_M introduce perdida de calidad frente al bfloat16 original, especialmente apreciable en tareas de razonamiento y contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kimen79/Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC-Q4_K_M-GGUF
- Modelo base (bfloat16): https://huggingface.co/DavidAU/Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC
- Espacio gguf-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- llama.cpp: https://github.com/ggerganov/llama.cpp
