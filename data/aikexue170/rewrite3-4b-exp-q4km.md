# aikexue170/rewrite3-4b-exp-q4km

## Resumen

rewrite3-exp-4B es un modelo de 4.326.350.848 parametros (4,33 mil millones) desarrollado por aikexue170 (autor del repositorio) y basado en el trabajo del proyecto bei-leng/rewrite, especializado en una tarea muy concreta: reescribir texto generado por IA en chino para que se parezca mas a prosa humana, manteniendo el significado original. El modelo no es un asistente generalista, sino un "editor" que analiza el texto, detecta patrones de escritura tipicos de IA (estructura repetitiva, frases de relleno, exceso de paralelismos) y devuelve una version reescrita.

La version publicada en este repositorio es un GGUF cuantizado en Q4_K_M, orientado a inferencia en local con llama.cpp. El modelo destaca por incorporar razonamiento en cadena (chain of thought, "etiquetas think") entrenado de forma endogena: primero analiza el texto frase a frase, evalua el grado de "artificialidad" de cada frase y luego produce la reescritura. Es una variante experimental ("exp") de la serie rewrite3, concebida para reducir la longitud del texto (objetivo de 0,4 a 1,0 veces la longitud original, mediana en 0,7), ya que el texto generado por IA suele ser mas extenso que el texto humano equivalente.

El modelo es relevante para desarrolladores que trabajan en pipelines de post-procesado de texto en chino, particularmente en el dominio de la novela web, donde el detectar y eliminar "flavor AIGC" se ha convertido en una necesidad practica. Su base es Qwen3.5-4B, con un cabezal MTP (multi-token prediction) entrenado para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Qwen3.5-4B) con cabezal MTP para decodificacion especulativa |
| Parametros totales | 4.326.350.848 (4,33 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuracion recomendada de llama.cpp |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | no disponible (tarea y datos en chino) |
| Licencia | no disponible en el repositorio; el autor remite a la licencia del modelo base Qwen3.5 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y se afino mediante LoRA SFT, con posterior fusion de los adaptadores. Sobre esta base, se entreno un cabezal MTP (multi-token prediction) para acelerar la decodificacion especulativa, integrado directamente en los pesos: "teacher-forced top1 72,8 %", "accept_proxy 83,7 %". El repositorio GGUF consume este cabezal con `--spec-type draft-mtp --spec-draft-n-max 3` y `block_count=33`, sin necesidad de un modelo draft separado.

El entrenamiento se basa en un corpus de 20.000 textos humanos de novelas web (SFW y NSFW) de buena calidad. A partir de ellos se generaron pares de datos: se resumio un catalogo de mas de 100 patrones de estilo "AIGC" (estructura, ritmo, tono, imagenes, transiciones, explicaciones) y se "degradaron" los textos humanos usando un modelo generador (deepseek v4.1 flash 1017) para obtener textos malos. Un modelo maestro `jevnovel3` de 27B asigno a cada frase una probabilidad de "frase horrible" (ranura de 0 a 1). Finalmente, un modelo generador (gemini 4 argon) construyo cadenas de analisis (por que una frase es mala, en que consiste el problema, que dice la puntuacion, como la escribiria un humano) que se usaron como entrenamiento de CoT junto con las reescrituras. El CoT se entrena, no se inyecta con prompt. La tarea de este lote experimental es "reduccion": la longitud de salida siempre es menor que la de entrada (0,4 a 1,0 veces, mediana 0,7).

## Capacidades

- Generacion de texto en chino orientada a reescritura preservando la intencion original.
- Razonamiento en cadena entrenado ("etiquetas think"): primero analiza cada frase y el plan de edicion, luego produce la reescritura.
- Deteccion de patrones de escritura "AIGC" (frases plantilla, relleno explicativo, paralelismos forzados, exceso emocional, transiciones mecanicas).
- Integracion de puntuaciones externas `jevnovel` a nivel de frase en la entrada (formato `【0,04】`, o `【NA】` si no hay puntuacion) para modular la agresividad de la edicion.
- Capacidad de procesar textos extensos sin troceado manual (gracias al CoT, con mejor generalizacion de longitud que la generacion anterior).
- Decodificacion especulativa con cabezal MTP embebido.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Post-procesado de novelas web generadas por IA: el modelo recibe el texto marcado frase a frase con puntuaciones de jevnovel y devuelve una version reescrita mas corta y mas natural, reduciendo la longitud tipica a un 0,7 del original. Es el caso de uso principal para el que se ha entrenado.
- Deteccion y "limpieza" de muletillas AIGC antes de publicar: en un pipeline editorial, el modelo identifica frases con patrones artificiales y las sustituye por formulaciones mas humanas; util para autores que quieren revisar rapido y luego ajustar a mano.
- Integracion con SillyTavern (酒馆): el backend de referencia (github.com/bei-leng/rewrite) permite conectar el modelo para reescribir conversaciones de rol, eliminando el tono de IA en la generacion.
- Servicio de API de reescritura: el backend expone un puerto que permite a aplicaciones de terceros enviar textos y recibir la reescritura, util para plataformas editoriales o herramientas de escritura.
- Preparacion de datos de entrenamiento: sirve para sintetizar pares (texto AI, texto reescrito) y ampliar datasets de deteccion de generacion o de estilometria en chino.
- Control de calidad en plataformas de fanfic: los moderadores pueden pasar borradores por el modelo para reducir la senal de "texto generado", sin perder el hilo argumental.
- Investigacion en CoT de reescritura: el modelo es un caso de estudio de entrenamiento de CoT endogeno con puntuaciones auxiliares; util para experimentos reproductibles dado que el repositorio incluye `samples_autotavern.jsonl` y `SHA256SUMS`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona metricas internas del cabezal MTP en la decodificacion especulativa ("teacher-forced top1 72,8 %", "accept_proxy 83,7 %"), pero no evaluaciones de tarea como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 2,8 GB y el autor indica que "16 GB de GPU es suficiente" para la cuantizacion Q4_K_M.
- GPU recomendadas: 16 GB o superior (RTX 4090, RTX 4080, A100, H100). En tarjetas de 16 GB entra con holgura.
- Cabe en GPU de consumo: si, con 16 GB (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090). En tarjetas de 8-12 GB el margen es limitado por el contexto (8192 tokens) y los buffers de KV.
- Opciones de despliegue: llama.cpp / llama-server (requiere soporte de Qwen3.5 MTP, b11946 o posterior), con la opcion `--spec-type draft-mtp --spec-draft-n-max 3` para activar la decodificacion especulativa. No se documenta vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible (no se publican mediciones). Se menciona que la decodificacion especulativa con MTP acelera en tarjetas de gama baja.
- Parametros de muestreo recomendados: `temperature=0,9`, `top_p=0,95`, `repetition_penalty=1,05`, `max_tokens=6144` (el CoT suele consumir 3.000-4.000 tokens, por lo que un limite bajo puede provocar cortes sin reescritura).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| rewrite3-exp-4B (este) | 4,33 B | 8192 | Reescritura humana de texto chino con CoT | no disponible (base Qwen3.5) | experimental, archivado |
| rewrite2-4b (beileng, GGUF) | ~4 B | no disponible | Reescritura sin CoT | no disponible | generacion anterior |
| Qwen3.5-4B (base) | ~4 B | no disponible | LLM generalista | Qwen3.5 | disponible |
| Modelo generico instruct 4B (p. ej. Qwen3 4B) | ~4 B | no disponible | Generalista | no disponible | disponible |

La comparacion con modelos generalistas es poco significativa: rewrite3-exp-4B esta especializado en una unica tarea y no tiene capacidades de chat general, razonamiento matematico ni codigo. En la misma categoria, su predecesor rewrite2-4b carece de CoT y requiere troceado manual del texto. No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor la califica como "experimental" (exp): es un lote previo a rewrite3 oficial, sin actualizaciones y con mejora sustancial anunciada para la version definitiva.
- La salida es siempre mas corta que la entrada (objetivo 0,4-1,0, mediana 0,7). No puede conservar la longitud original; no es un fallo, sino la definicion de la tarea.
- Depende fuertemente de las puntuaciones jevnovel en la entrada. Sin ellas (`【NA】`) la edicion suele ser timida y menos efectiva.
- Esta entrenada y evaluada en chino; no hay evidencia de calidad en castellano ni en otros idiomas.
- Entrena sobre novelas web, incluyendo contenido NSFW; el dominio y el sesgo del corpus pueden sesgar el estilo hacia generos de ficcion.
- Riesgo de alucinacion en la reescritura: aunque el objetivo es preservar el significado, el modelo podria cambiar matices o inventar detalles. Requiere revision humana en produccion.
- El CoT consume 3.000-4.000 tokens; con `max_tokens` insuficiente el modelo devuelve solo analisis sin reescritura.
- Licencia no disponible de forma explicita en este repositorio: debe verificarse la del modelo base Qwen3.5 antes de usar en produccion o en productos comerciales.
- Incluye un cabezal MTP embebido; requiere una version de llama.cpp con soporte de Qwen3.5 MTP (b11946 o posterior), lo que restringe las alternativas de despliegue.
- Repositorio con 107 descargas y 0 likes: proyecto pequeno y sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/aikexue170/rewrite3-4b-exp-q4km
- Repositorio de backend de reescritura: https://github.com/bei-leng/rewrite
- Modelo jevnovel 0.8B (puntuador de referencia): https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Modelo predecesor rewrite2-4b: https://huggingface.co/beileng/rewrite2-4b-gguf
