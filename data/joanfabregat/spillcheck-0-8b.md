# joanfabregat/spillcheck-0.8b

## Resumen

SpillCheck 0.8B es un modelo de generacion de texto de 752.393.024 parametros, ajustado a partir de Qwen/Qwen3.5-0.8B por el desarrollador joanfabregat. Su unica tarea es la limpieza de texto dictado en ingles y frances: aplica correcciones gramaticales minimas, resuelve autocorrecciones del hablante (conserva la version final) y convierte nombres de emojis en el emoji correspondiente. Fue creado para integrarse en SpillQuill, una aplicacion de dictado.

El modelo no es un asistente conversacional general. Requiere un system prompt fijo ("Correct the dictated text. Change as little as possible.") y una plantilla de chat concreta con etiquetas think vacias, y se recomienda usarlo en modo determinista (temperatura 0). Se publica en dos formatos: pesos completos en safetensors (1,5 GB) para Transformers y una cuantizacion Q4_K_M en GGUF (0,53 GB) para llama.cpp.

Su relevancia radica en que un modelo de menos de 1.000 millones de parametros consigue, segun la model card, un rendimiento competitivo frente a su hermano SpillCheck 2B en tareas de correccion de dictado, con latencias de 0,07 s por frase tipica y un consumo de memoria en torno a 0,75 GB en llama.cpp. Existe tambien una variante SpillCheck 2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen/Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos completos en bfloat16 |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (1,5 GB), GGUF (0,53 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de Qwen/Qwen3.5-0.8B, con arquitectura de tipo qwen3_5_text segun los metadatos del Hub. La model card no detalla la arquitectura interna (atencion, capas, tamaño del contexto), por lo que solo se puede confirmar que se trata de un transformer de la familia Qwen3.5 de 0,8B con la taxonomia `qwen3_5_text`.

El entrenamiento se realizo en tres pasadas sobre 28.718 ejemplos en ingles y frances. La mayoria de ejemplos fueron generados por Gemma 4 12B y Gemma 4 26B, filtrando los errores y las frases correctas solo cuando Gemma daba la misma correccion en una segunda pasada. Cerca de 3.900 textos proceden de transcripciones de habla real de YODAS-Granary, corregidas por Gemma. Parte de los nombres de emojis provienen de Unicode CLDR. Se entrenaron todas las capas excepto los embeddings de palabras. No se menciona RLHF ni DPO.

## Capacidades

- Correccion gramatical y tipografica minima de texto dictado en ingles y frances.
- Resolucion de autocorrecciones del hablante: cuando el hablante interrumpe una frase y la reinicia, se conserva la version final ("Call me at two, no, at three." -> "Call me at three.").
- Preservacion de frases ya correctas, con cambios minimos.
- Conversion de nombres de emojis dictados al emoji correspondiente ("Thanks a lot, thumbs up emoji." -> "Thanks a lot 👍").
- No soporta tool calling ni function calling.
- No es un modelo de agentes ni de razonamiento multi-paso.
- No dispone de capacidades multimedia (vision, audio); el audio es responsabilidad de la aplicacion de dictado.
- Deteccion de contexto: se desactiva el modo pensamiento (etiquetas think vacias) mediante `enable_thinking=false`.

## Casos de uso

- Limpieza de dictado en aplicaciones de escritorio: es el caso de uso principal para el que se creo (aplicacion SpillQuill). El modelo se ejecuta localmente en llama.cpp con cuantizacion Q4_K_M y ~0,75 GB de memoria, procesando una frase tipica en 0,07 s.
- Post-procesado de transcripciones de ASR en ingles: las salidas de un sistema de reconocimiento de voz (por ejemplo, Parakeet Ultra) se pasan por SpillCheck para corregir errores gramaticales leves y resolver autocorrecciones del hablante antes de mostrar el texto final.
- Post-procesado de transcripciones de ASR en frances: mismo flujo, corrigiendo errores como "Il faut que je fais ça" -> "Il faut que je fasse ça".
- Notas de voz transcritas en entornos sin conexion: al ser un modelo de 0,8B con 0,53 GB en GGUF, cabe en portatiles y dispositivos de memoria limitada para procesar notas de voz de forma local.
- Mensajeria por voz: convertir dictados de mensajes cortos en mensajes pulidos, incluyendo la generacion de emojis a partir de nombres dictados, antes de enviarlos.
- Normalizacion de contenido en pipelines de subtitulado o actas: limpieza de transcripciones en ingles o frances con instrucciones minimas constantes y generacion determinista (temperatura 0), facilitando la integracion reproducible en scripts.

## Benchmarks y rendimiento

La model card presenta resultados del modelo comparado con SpillCheck 2B, con la version 4-bit de llama.cpp (build b13368) en un Mac con M6. Una respuesta solo cuenta como correcta si coincide exactamente con una respuesta esperada, salvo el punto final.

| Conjunto de prueba | SpillCheck 0.8B | SpillCheck 2B |
|---|---:|---:|
| 89 frases de prueba propias | 73 | 78 |
| Autocorrecciones (89 frases) | 18 de 18 | 18 de 18 |
| Emojis (89 frases) | 14 de 14 | 14 de 14 |
| Errores de lengua (89 frases) | 19 de 25 | 24 de 25 |
| Frases correctas sin tocar (89 frases) | 21 de 22 | 21 de 22 |
| Palabras tecnicas mal oidas (89 frases) | 1 de 10 | 1 de 10 |
| 663 frases apartadas del entrenamiento | 576 | 581 |
| Autocorrecciones (663 frases) | 222 de 236 | 220 de 236 |
| Emojis (663 frases) | 29 de 32 | 31 de 32 |
| Errores de lengua (663 frases) | 66 de 75 | 71 de 75 |
| Frases correctas sin tocar (663 frases) | 107 de 109 | 109 de 109 |
| Textos de habla real (663 frases) | 152 de 211 | 150 de 211 |
| 85 correcciones habladas (Parakeet Ultra) | 65 | 67 |
| 43 textos largos con un error o correccion | 35 | 39 |
| Frase tipica (latencia) | 0,07 s | 0,13 s |
| 70 palabras (latencia) | 0,5 s | 1,0 s |
| Memoria con el archivo del modelo | ~0,75 GB | ~1,5 GB |

Como referencia, la model card indica que los Qwen3.5 sin entrenar obtuvieron 41/89 (0,8B) y 50/89 (2B) con una instruccion mas larga y ejemplos. Las respuestas esperadas de las 663 frases fueron escritas o revisadas por otro modelo de lenguaje, no por personas; las correcciones habladas proceden de voces sintetizadas. Los propios tests se usaron para elegir entre versiones, por lo que cabe esperar resultados algo menores fuera de estos conjuntos.

## Requisitos de hardware

- VRAM/RAM estimada en inferencia: ~0,75 GB con el archivo GGUF Q4_K_M (0,53 GB) en llama.cpp; aproximadamente 1,5 GB para cargar los pesos completos en bfloat16 con Transformers, mas overhead de runtime.
- GPU recomendadas: no se especifican en la informacion disponible; el modelo cabe sobradamente en cualquier GPU de consumo actual y tambien en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con al menos ~1 GB de memoria disponible; el propio autor lo probo en un Mac con Apple Silicon M6.
- Despliegue: llama.cpp (`llama-server` con `--chat-template-kwargs '{"enable_thinking":false}' --cache-ram 0 --ctx-checkpoints 0`) y Transformers 5.27.1 (`AutoModelForCausalLM` en bfloat16). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput publicados: 0,07 s por frase tipica y 0,5 s para 70 palabras en llama.cpp 4-bit sobre Mac M6 (SpillCheck 2B: 0,13 s y 1,0 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (89 frases) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SpillCheck 0.8B | 752.393.024 | no disponible | 73/89 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| SpillCheck 2B | no disponible | no disponible | 78/89 | no disponible | Hugging Face (joanfabregat/spillcheck-2b) |
| Qwen/Qwen3.5-0.8B (base) | ~0.8B | no disponible | 41/89 con instrucciones y ejemplos | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base, referencia) | ~2B | no disponible | 50/89 con instrucciones y ejemplos | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo fue entrenado y probado en ingles y frances.
- En textos largos en frances, 4 de cada 10 errores no se corrigieron como se esperaba.
- No detecta ni elimina algunas frases comenzadas y abandonadas por el hablante.
- No repara palabras tecnicas ni nombres mal oidos: solo 1 de 10 en el conjunto de prueba.
- Puede alterar frases que ya eran correctas (por ejemplo, "you want one?" pasa a "do you want one?"); se recomienda conservar el texto original y verificar que la salida no este vacia ni muy distinta.
- Ya no es un modelo conversacional; no debe usarse para otras tareas distintas de la correccion de dictado.
- Requiere el system prompt y la plantilla exactos indicados en la model card (incluido el bloque think vacio en llama.cpp); cambiar el prompt degrada el comportamiento.
- Riesgo de alucinacion no cuantificado; la salida se evalua contra respuestas esperadas y se advierte de que los propios tests se usaron para elegir versiones.
- Las respuestas esperadas de los tres conjuntos de prueba fueron generadas o revisadas por otro modelo de lenguaje y las correcciones habladas por voces sintetizadas, no por evaluacion humana a gran escala.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y avisos del proyecto base Qwen/Qwen3.5-0.8B; revisar el cumplimiento de ambas licencias si se redistribuye.

## Enlaces

- [joanfabregat/spillcheck-0.8b (Hugging Face)](https://huggingface.co/joanfabregat/spillcheck-0.8b)
- [Qwen/Qwen3.5-0.8B (modelo base)](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- [joanfabregat/spillcheck-2b (variante 2B)](https://huggingface.co/joanfabregat/spillcheck-2b)
- [Repositorio SpillQuill](https://github.com/joanfabregat/spillquill)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Dataset espnet/yodas-granary](https://huggingface.co/datasets/espnet/yodas-granary)
- [Google Gemma 4 12B](https://huggingface.co/google/gemma-4-12B-it)
- [Unicode CLDR](https://cldr.unicode.org)
