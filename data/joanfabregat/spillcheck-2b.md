# joanfabregat/spillcheck-2b

## Resumen

SpillCheck 2B es un modelo de generacion de texto de 1.881.825.088 parametros (~1,88 B), desarrollado por joanfabregat como ajuste fino (fine-tune) de Qwen/Qwen3.5-2B. Su proposito es acotado y muy especifico: limpiar texto dictado en ingles y frances aplicando el minimo numero de cambios posible. El modelo resuelve tres tareas concretas: resolver autocorrecciones del hablante (quedarse con la version final), corregir errores gramaticales y ortograficos, y escribir los emojis que se nombran en voz alta.

El modelo nace como pieza central de SpillQuill, una aplicacion de dictado de codigo abierto, y se distribuye con licencia Apache 2.0 tanto en safetensors (3,8 GB, bfloat16) como en GGUF cuantizado a 4 bits (1,29 GB). Su relevancia ahora radica en que demuestra que un modelo de menos de 2 B de parametros, ajustado con LoRA sobre datos sinteticos verificados y transcripciones reales, puede sustituir a modelos mucho mayores en una tarea de postprocesado de ASR con latencias de decimas de segundo.

La informacion disponible no detalla la longitud de contexto ni la arquitectura interna del modelo base; los unicos datos tecnicos confirmados son el identificador de arquitectura `qwen3_5_text`, el numero de parametros y los formatos de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformers); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 1,29 GB); pesos completos en bfloat16 (safetensors, 3,8 GB) |
| Idiomas soportados | en, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Modelo base | Qwen/Qwen3.5-2B (fine-tune) |
| Libreria | transformers (probado con 5.27.1) |
| Pipelines compatibles | llama.cpp, endpoints compatibles |

## Arquitectura y entrenamiento

Se trata de un fine-tune del modelo Qwen/Qwen3.5-2B, cuya arquitectura interna concreta (atencion, capas, normalizacion) no se describe en la informacion proporcionada. El ajuste se realizo con LoRA de rango 64 durante tres pasadas sobre el conjunto de ejemplos, y posteriormente las matrices LoRA se fusionaron en los pesos completos. No se documenta si hubo entrenamiento con RLHF, DPO o refuerzo posterior.

El conjunto de entrenamiento consta de 28.718 ejemplos en ingles y frances. La mayoria fueron generados por Gemma 4 12B y Gemma 4 26B, con un filtro de consistencia: los errores y las frases correctas se conservaban solo si Gemma producia la misma correccion al preguntarle de nuevo. Unos 3.900 textos provienen de transcripciones de habla real del dataset espnet/yodas-granary, corregidas tambien por Gemma. Parte de los nombres de emojis se obtuvieron de Unicode CLDR. El modelo se entrena con un prompt de sistema fijo, `Correct the dictated text. Change as little as possible.`, y se recomienda desactivar el modo de razonamiento (`enable_thinking=false`), dejando un bloque think vacio en la plantilla si se construye el prompt manualmente.

## Capacidades

- Limpieza de texto dictado con edicion minima: mantiene la mayor parte del texto original sin reescribirlo.
- Resolucion de autocorrecciones del hablante, quedandose con la ultima version emitida.
- Correccion gramatical y ortografica en ingles y frances.
- Conversion de nombres de emojis dictados a su caracter Unicode.
- Generacion de texto con plantilla de chat estilo Qwen (`im_start`/`im_end`).
- Inferencia determinista con temperatura 0.
- No es un modelo conversacional: la model card indica explicitamente que no debe usarse para otras tareas.

## Casos de uso

- Postprocesado de dictado en aplicaciones de escritura: insertar SpillCheck 2B entre el ASR y el campo de texto del usuario para eliminar correcciones y arreglar gramatica antes de mostrar el resultado.
- Integracion en una app de dictado movil o de escritorio (como SpillQuill): con el GGUF Q4_K_M de 1,29 GB y ~1,5 GB de memoria total, cabe en portatiles y equipos personales.
- Automatizacion de notas de voz: transcribir reuniones o mensajes de voz y limpiar el texto en lote, usando temperatura 0 para obtener salida reproducible.
- Accesibilidad auditiva: procesar transcripciones de personas con habla disfluente, eliminando reinicios y falsos arranques de frase.
- Correccion de subtitulos o transcripciones bilingues ingles-frances: aplicar la correccion en una unica pasada manteniendo identidad de idioma, con la cautela de que en frances los textos largos tienen degradacion documentada.
- Preprocesado de contenido generado por ASR antes de un revisor humano: reducir el ruido gramatical para que el revisor edite menos.
- Traduccion de nombres de emojis dictados: convertir expresiones como "thumbs up emoji" en el emoji correspondiente dentro de pipelines de mensajeria.

## Benchmarks y rendimiento

La model card publica resultados sobre evaluaciones propias (no benchmark estandar). Los datos corresponden al GGUF de 4 bits ejecutado con llama.cpp b13368 en un Mac con M6. Una respuesta cuenta como correcta solo si coincide exactamente con una respuesta esperada, salvo el punto final.

| Metrica | SpillCheck 0.8B | SpillCheck 2B |
|---|---:|---:|
| 89 frases de test propias | 73 | 78 |
| Autocorrecciones (de 18) | 18 | 18 |
| Emojis (de 14) | 14 | 14 |
| Errores de idioma (de 25) | 19 | 24 |
| Frases correctas sin tocar (de 22) | 21 | 21 |
| Palabras tecnicas mal oidas (de 10) | 1 | 1 |
| 663 frases apartadas del entrenamiento | 576 | 581 |
| Autocorrecciones (de 236) | 222 | 220 |
| Emojis (de 32) | 29 | 31 |
| Errores de idioma (de 75) | 66 | 71 |
| Frases correctas sin tocar (de 109) | 107 | 109 |
| Habla real (de 211) | 152 | 150 |
| 85 correcciones habladas (Parakeet Ultra) | 65 | 67 |
| 43 textos largos con un error | 35 | 39 |
| Frase tipica | 0,07 s | 0,13 s |
| 70 palabras | 0,5 s | 1,0 s |
| Memoria total | ~0,75 GB | ~1,5 GB |

Referencia adicional: los modelos Qwen3.5 sin ajustar, con instruccion larga y ejemplos en el prompt, obtuvieron 41 aciertos (0.8B) y 50 (2B) sobre esas 89 frases.

## Requisitos de hardware

- VRAM/memoria estimada: ~1,5 GB en total con el GGUF Q4_K_M (modelo de 1,29 GB); los pesos completos en bfloat16 suman 3,8 GB y requieren algo mas de 4 GB de memoria.
- Cabe con holgura en GPU de consumo: RTX 4090, RTX 3090, RTX 3060 de 12 GB y cualquier GPU con 6 GB o mas.
- Tambien funciona en CPU y Apple Silicon; los datos publicados se midieron en un Mac con M6.
- Despliegue recomendado: llama.cpp (`llama-server` con `--chat-template-kwargs '{"enable_thinking":false}' --cache-ram 0 --ctx-checkpoints 0`) y transformers (probado con la version 5.27.1). No se documenta soporte para vLLM, TGI u Ollama.
- Latencia: 0,13 s por frase tipica y 1,0 s para un texto de 70 palabras en el configuracion medida (2B, Q4, Mac M6, temperatura 0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (89 frases propias) |
|---|---:|---|---|---:|
| SpillCheck 2B | ~1,88 B | no disponible | Apache 2.0 | 78 |
| SpillCheck 0.8B | ~0,8 B (aprox., no confirmado) | no disponible | no disponible | 73 |
| Qwen/Qwen3.5-2B (base, sin ajuste) | ~2 B | no disponible | no disponible | 50 |
| Qwen3.5 sin ajuste (variante 0.8B) | ~0,8 B | no disponible | no disponible | 41 |

No hay datos de comparacion con modelos de correccion gramatical de terceros (GECToR, modelos de limpieza de dictado, etc.) en la informacion disponible.

## Limitaciones y advertencias

- Solo debe usarse con ingles y frances. En otros idiomas dano el texto correcto: en una prueba con seis idiomas, el 0.8B cambio 5 de 10 frases correctas y el 2B ninguna.
- En textos largos en frances, 4 de 10 errores no se corrigieron como esperado.
- No detecta frases que el hablante empieza y abandona.
- No repara palabras tecnicas ni nombres mal reconocidos por el ASR.
- Puede modificar frases ya correctas: por ejemplo, "you want one?" paso a "do you want one?". Conviene conservar el texto original y comprobar que la salida no sea vacia ni muy distinta.
- No es un modelo conversacional; no debe usarse para generacion de chat ni otras tareas fuera del dictado.
- La evaluacion procede de conjuntos usados para elegir entre versiones, por lo que el rendimiento en otros datos sera probablemente algo inferior.
- Las respuestas esperadas de las 663 frases apartadas fueron escritas o revisadas por otro modelo de lenguaje, no por personas, y las correcciones habladas se leyeron con voces sinteticas. No hay medicion a gran escala con dictado real.
- El model card indica que el proyecto es independiente y no cuenta con el respaldo de Alibaba Cloud, Google ni Unicode.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las obligaciones de atribucion si se redistribuye el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/joanfabregat/spillcheck-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 0.8B: https://huggingface.co/joanfabregat/spillcheck-0.8b
- Aplicacion SpillQuill: https://spillquill.joanfabregat.com/
- Repositorio SpillQuill: https://github.com/joanfabregat/spillquill
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset YODAS-Granary: https://huggingface.co/datasets/espnet/yodas-granary
- Unicode CLDR: https://cldr.unicode.org
- Gemma 4 12B: https://huggingface.co/google/gemma-4-12B-it
