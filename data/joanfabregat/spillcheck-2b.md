# joanfabregat/spillcheck-2b

## Resumen

SpillCheck 2B es un modelo de lenguaje de 1.881.825.088 parametros (~1,88 mil millones) desarrollado por joanfabregat como un ajuste fino (*fine-tuning*) de Qwen/Qwen3.5-2B. Su proposito es muy concreto: limpiar texto dictado en ingles y frances cambiando lo minimo posible. No es un asistente conversacional generico, sino una herramienta especializada que realiza tres operaciones sobre transcripciones de voz: conservar la version final cuando el hablante se autocorrige, corregir errores gramaticales y ortograficos, y convertir en emoji los nombres de emoji que el usuario menciona en voz alta.

El modelo nace para alimentar [SpillQuill](https://github.com/joanfabregat/spillquill), una aplicacion de dictado, y su relevancia practica radica en que resuelve una tarea de post-procesamiento de ASR con un modelo pequeno (menos de 2.000 millones de parametros) ejecutable en hardware modesto: la version cuantizada a 4 bits ocupa 1,29 GB y requiere alrededor de 1,5 GB de memoria total con el proceso de llama.cpp. Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y GGUF, y con prompts y parametros de generacion documentados de forma muy estricta (temperatura 0, plantilla de chat fija y etiquetas think vacias).

El autor publica tambien una variante menor, SpillCheck 0.8B, y una evaluacion comparativa entre ambas versiones que constituye la principal evidencia de rendimiento disponible. No hay publicados resultados en benchmarks estandar como MMLU o HumanEval, ya que el modelo esta entrenado y evaluado unicamente para la tarea de limpieza de dictado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo texto, `qwen3_5_text`; pesos derivados de Qwen/Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF de 1,29 GB); pesos completos en bfloat16 (safetensors de 3,8 GB) |
| Idiomas soportados | ingles y frances (entrenamiento y evaluacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (revision `15852e8c16360a2fea060d615a32b45270f8a8fc`, licencia Apache 2.0) y se ajusta mediante LoRA con rango 64 durante tres pasadas sobre los ejemplos, tras lo cual los adaptadores se fusionan en los pesos completos. El conjunto de entrenamiento consta de 28.718 ejemplos en ingles y frances. La mayoria de los ejemplos fueron generados por modelos Gemma 4 de 12B y 26B; para reducir ruido en las etiquetas, los errores y las frases correctas solo se conservaban si Gemma producia la misma correccion al ser consultado de nuevo. Unas 3.900 transcripciones proceden de habla real en YODAS-Granary, con correcciones anotadas por Gemma. Parte de los nombres de emoji proviene de Unicode CLDR.

No se documenta el uso de RLHF, DPO ni tecnicas como decodificacion especulativa. La innovacion principal no es arquitectonica, sino de entrenamiento y de contrato de uso: el modelo se entrena con un system prompt literal ("Correct the dictated text. Change as little as possible.") y con un formato de chat que incluye un bloque think vacio, de modo que se obtiene una salida determinista y minima con temperatura 0 y decodificacion codiciosa. El autor advierte explicitamente de que la salida debe validarse contra el texto original, porque el modelo puede reescribir frases correctas (por ejemplo, "you want one?" frente a "do you want one?").

## Capacidades

- Limpieza de texto dictado en ingles y frances con edicion minima: correccion ortografica, gramatical y de puntuacion.
- Resolucion de autocorrecciones del hablante: queda la version final ("Call me at two, no, at three." pasa a "Call me at three.").
- Conversion de nombres de emoji hablados a emoji Unicode ("thumbs up emoji" pasa a 👍).
- Conservacion de frases correctas sin cambios (109 de 109 en el conjunto de 663 frases apartadas).
- Generacion de texto corto y determinista, adecuada para post-procesamiento de ASR.
- No dispone de soporte documentado de tool calling o function calling.
- No dispone de soporte documentado de vision, audio ni modo de razonamiento activado: las etiquetas think deben ir vacias.
- Multilingue limitado a ingles y frances; no hay declaracion de otros idiomas.
- No apto como modelo conversacional: el autor indica que "ya no es un modelo de chat".

## Casos de uso

- Integracion en aplicaciones de dictado como SpillQuill: el modelo recibe la transcripcion cruda del ASR en el mensaje de usuario y devuelve una version limpia con el system prompt fijo; su tamano de 1,29 GB en Q4_K_M permite ejecutarlo en local junto al reconocedor de voz.
- Correccion de notas y actas dictadas en ingles o frances: frases con errores frecuentes de concordancia o tiempo verbal se corrigen con cambios minimos, preservando el estilo del hablante.
- Post-procesamiento en dispositivos personales (portatiles con Apple Silicon o GPUs de consumo): la memoria total con el modelo 4 bits ronda 1,5 GB y una frase tipica tarda 0,13 s en un Mac con M6, lo que permite transcripcion casi en tiempo real.
- Limpieza de transcripciones de reuniones o llamadas: las autocorrecciones del hablante ("a las dos, no, a las tres") se resuelven en favor de la ultima mencion, evitando ambiguedad en el texto final.
- Normalizacion de mensajes para envio a canales con soporte de emoji: los nombres de emoji dictados se transforman en el caracter Unicode correspondiente, util en clientes de mensajeria que aceptan texto plano.
- Filtrado previo a pipelines de datos: como paso de higiene sobre transcripciones automaticas en corpus ingleses y franceses, reduciendo errores gramaticales antes de alimentar otros sistemas.
- Banco de pruebas para evaluar ASR: comparar transcripciones crudas con la salida limpia permite aislar errores de reconocimiento de los errores gramaticales del usuario.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre tres conjuntos (89 frases de test propias, 663 frases apartadas del entrenamiento y correcciones habladas escuchadas por Parakeet Ultra), ejecutada con la version GGUF Q4_K_M, llama.cpp b13368 y un Mac con M6. Una respuesta cuenta como correcta solo si coincide exactamente con una respuesta esperada, salvo el punto final.

| Metrica | SpillCheck 0.8B | SpillCheck 2B |
|---|---:|---:|
| 89 frases de test propias (total) | 73 | 78 |
| - Autocorrecciones | 18 de 18 | 18 de 18 |
| - Emojis | 14 de 14 | 14 de 14 |
| - Errores de lengua | 19 de 25 | 24 de 25 |
| - Frases correctas sin tocar | 21 de 22 | 21 de 22 |
| - Palabras tecnicas mal oidas | 1 de 10 | 1 de 10 |
| 663 frases apartadas del entrenamiento (total) | 576 | 581 |
| - Autocorrecciones | 222 de 236 | 220 de 236 |
| - Emojis | 29 de 32 | 31 de 32 |
| - Errores de lengua | 66 de 75 | 71 de 75 |
| - Frases correctas sin tocar | 107 de 109 | 109 de 109 |
| - Textos de habla real | 152 de 211 | 150 de 211 |
| 85 correcciones habladas (Parakeet Ultra) | 65 | 67 |
| 43 textos largos con un error o correccion | 35 | 39 |
| Frase tipica | 0,07 s | 0,13 s |
| 70 palabras | 0,5 s | 1,0 s |
| Memoria con el fichero del modelo | ~0,75 GB | ~1,5 GB |

Como referencia, el autor indica que los modelos Qwen3.5 sin ajustar, con una instruccion mas larga y ejemplos, obtuvieron 41 de 89 aciertos en la version 0.8B y 50 de 89 en la 2B. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia: alrededor de 1,5 GB con la version GGUF Q4_K_M (1,29 GB de fichero) y aproximadamente 3,8 GB para los pesos completos en bfloat16 mas el overhead de activaciones.
- GPU recomendadas: no se especifican. No requiere GPU dedicada de datacenter; el autor reporta uso en un Mac con M6.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2-4 GB de VRAM libres para la version cuantizada a 4 bits (no se documentan pruebas concretas en tarjetas NVIDIA o AMD).
- Opciones de despliegue: llama.cpp (probado con la build b13368 mediante `llama-server`), Transformers 5.27.1 con `AutoModelForCausalLM`, y cuantizacion GGUF compatible con el ecosistema llama.cpp (Ollama y vLLM recomendados por el entorno no figuran en la documentacion del modelo).
- Latencia medida (4 bits, llama.cpp, Mac M6): 0,13 s por frase tipica y 1,0 s para 70 palabras; la version 0.8B logra 0,07 s y 0,5 s respectivamente.
- Advertencias de despliegue: usar temperatura 0, `enable_thinking=false` y `--cache-ram 0 --ctx-checkpoints 0` en llama.cpp; el prompt debe construirse exactamente como indica la model card, incluido el bloque think vacio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpillCheck 2B | 1,88 B | no disponible | 78 de 89 en el test del autor; 581 de 663 en el set apartado | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| SpillCheck 0.8B | no disponible | no disponible | 73 de 89; 576 de 663 | no disponible | Hugging Face |
| Qwen/Qwen3.5-2B (sin ajustar) | ~2 B | no disponible | 50 de 89 con instruccion larga y ejemplos | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (sin ajustar) | no disponible | no disponible | 41 de 89 con instruccion larga y ejemplos | no disponible | Hugging Face |

No hay otros modelos comparables de limpieza de dictado documentados en la informacion disponible.

## Limitaciones y advertencias

- Solo se ha entrenado y probado en ingles y frances; no hay garantia de comportamiento correcto en otros idiomas.
- En textos largos en frances, 4 de cada 10 errores no se corrigieron como se esperaba.
- No detecta ni resuelve frases que el hablante empieza y luego abandona.
- No repara palabras tecnicas o nombres propios mal transcritos por el ASR (1 acierto de 10 en la prueba del autor).
- Puede modificar frases correctas, por ejemplo cambiando "you want one?" por "do you want one?"; en produccion es necesario conservar el original y verificar que la salida no este vacia ni difiera demasiado.
- No debe usarse como modelo de chat ni para tareas distintas de la limpieza de dictado.
- Las etiquetas de evaluacion de las 663 frases fueron escritas o revisadas por otro modelo de lenguaje, no por personas, y las correcciones habladas proceden de voces sinteticas; no se ha medido el rendimiento en dictado real a gran escala.
- Los conjuntos de test se usaron para elegir entre versiones, por lo que cabe esperar resultados algo inferiores fuera de ese dominio.
- Requisitos de prompt rigidos: el system prompt y la plantilla de chat no deben modificarse, y la generacion debe hacerse con temperatura 0 y modo de razonamiento desactivado.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales de atribucion y declaracion de cambios; el proyecto es independiente y no esta respaldado por Alibaba Cloud, Google ni Unicode.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joanfabregat/spillcheck-2b
- Variante 0.8B: https://huggingface.co/joanfabregat/spillcheck-0.8b
- Aplicacion SpillQuill: https://github.com/joanfabregat/spillquill
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset YODAS-Granary: https://huggingface.co/datasets/espnet/yodas-granary
- Modelo Gemma 4 12B: https://huggingface.co/google/gemma-4-12B-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Unicode CLDR: https://cldr.unicode.org
