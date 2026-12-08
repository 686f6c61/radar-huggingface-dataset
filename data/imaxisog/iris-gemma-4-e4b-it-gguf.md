# ImAXISOG/iris-gemma-4-e4b-it-gguf

## Resumen

Iris Gemma 4 E4B (GGUF) es un ajuste fino mediante LoRA del modelo google/gemma-4-E4B-it, publicado por el desarrollador ImAXISOG como parte de la familia de modelos de escritura Iris, una aplicación de corrección gramatical y de tono que se ejecuta en el propio dispositivo. El modelo está especializado en dos tareas concretas y no se ha entrenado para ninguna otra: la función "Fix", que corrige ortografía, gramática, mayúsculas y puntuación sin alterar el resto del texto, y la función "Tones", que reescribe un mensaje en un registro profesional, amistoso, más corto, más claro o divertido.

El modelo lee inglés, hindi en escritura devanagari y hinglish (hindi escrito con caracteres latinos), pero siempre responde en inglés. Con 7.463.013.674 parámetros totales según los pesos en safetensors, se distribuye en formato GGUF cuantizado para su uso con llama.cpp, con una variante Q4_K_M de 4,61 GB que incluye una imatrix calibrada con 600 bloques y una tabla de palabras por capa.

Su relevancia actual radica en que ofrece corrección y reescritura de texto de calidad en hardware de consumo, con una ventana de trabajo de unos 5,5 GB de memoria en Windows, y en que cubre el hueco de los modelos pequeños especializados en edición de texto para inglés, hindi e hinglish, un caso de uso poco atendido por los modelos generalistas de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base google/gemma-4-E4B-it), ajuste fino con LoRA |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4,61 GB) con imatrix de 600 bloques y tabla de palabras por capa (Q4_K); variante MLX 4-bit (4,54 GB) publicada aparte |
| Idiomas soportados | en, hi (devanagari), hinglish (hindi en caracteres latinos); salida siempre en ingles |
| Licencia | apache-2.0 (version modificada de la licencia Gemma 4) |
| Formato de pesos | GGUF (llama.cpp); MLX 4-bit en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer decoder-only de la familia Gemma 4, y se ha ajustado mediante LoRA para dos tareas de edicion de texto. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, pero si indica que el ajuste se ha realizado con datos equilibrados de Fix en modo solo-edicion y de datos de tono.

La innovacion tecnica mas destacable de la version v0.8.0 es el llamado "Hybrid Edit-only Fix" (simbolo de verificacion mas lineas de fragmento `§k`): los borradores sin errores devuelven un unico token de confirmacion, lo que reduce un 94,1 % los caracteres de salida en borradores limpios de varias frases y un 69,2 % en borradores limpios de una sola frase; los borradores con errores localizados emiten solo las lineas de fragmento modificadas, con una reduccion del 62,5 % de caracteres de salida en borradores sucios de varias frases, y existe un mecanismo de reserva que vuelve al modo Fix plano. La cuantizacion GGUF emplea una imatrix calibrada especificamente con datos de Iris y una tabla de palabras por capa para preservar la calidad del vocabulario tras la cuantizacion.

## Capacidades

- Correccion de texto ("Fix"): ortografia, gramatica, mayusculas y puntuacion, sin alterar las palabras, las formas abreviadas, el argot ni el registro casual del usuario; un mensaje sin errores se devuelve sin cambios.
- Reescritura de tono ("Tones"): Professional, Friendly, Shorter, Clearer y Funny, conservando todos los puntos, quien hace que y las preguntas como preguntas.
- Modo de edicion compacta: token unico de confirmacion para textos limpios y lineas de fragmento `§k` para errores localizados, con reserva automatica a Fix plano.
- Comprension de hindi en devanagari y de hinglish (hindi en caracteres latinos), con salida siempre en ingles.
- Generacion de texto conversacional (pipeline text-generation).
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Correccion de correos y mensajes en el propio dispositivo: el modelo aplica Fix sobre borradores en ingles sin modificar el estilo del usuario, lo que permite integrarlo en clientes de correo o mensajeria que funcionan sin conexion y sin enviar el texto a un servidor.
- Reescritura de tono en comunicaciones profesionales: un mensaje escrito de forma brusca se puede convertir a registro Professional o Friendly conservando todos los puntos y las preguntas, util en herramientas de asistencia a la redaccion para equipos de atencion al cliente.
- Atencion a usuarios de hindi e hinglish: el modelo corrige borradores en devanagari o en hindi transliterado y los devuelve en ingles, adecuado para equipos de soporte que reciben mensajes en hinglish y necesitan respuestas en ingles.
- Acortado y clarificado de documentacion interna: la funcion Shorter o Clearer permite condensar notas y resumenes manteniendo la informacion esencial, con la ventaja de que el modelo esta entrenado exclusivamente para esta tarea y no divaga.
- Integracion en aplicaciones de escritorio con llama.cpp: al distribuirse en GGUF Q4_K_M de 4,61 GB, se puede empaquetar en una app de escritorio para Windows con unos 5,5 GB de memoria de trabajo, sin GPU dedicada.
- Filtro de calidad en pipelines de publicacion: el modo de edicion compacta (token de confirmacion para textos limpios y lineas `§k` para errores) reduce el coste de salida y facilita el procesamiento por lotes de borradores en flujos editoriales.
- Prototipado de asistentes de escritura bilingues: sirve como base para experimentar con correccion y reescritura en contextos donde se mezcla ingles e hindi, gracias a su licencia Apache 2.0 y a su tamano manejable en equipos de consumo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente) en la prueba ciega "Iris blind test":

| Tarea | Conjunto | Metrica | Valor |
|---|---|---|---|
| English Fix | 50 borradores | accepted (%) | 90 |
| Professional and Friendly | 100 respuestas | would send (%) | 93 |
| Shorter and Clearer | 100 respuestas | would send (%) | 90 |
| Funny | 50 respuestas | would send (%) | 66 |
| Hindi and Hinglish, Fix (into English) | 82 borradores | accepted (%) | 95 |
| Hindi and Hinglish, tones (into English) | 240 respuestas | would send (%) | 76 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: unos 5,5 GB de memoria de trabajo en Windows con la cuantizacion Q4_K_M de 4,61 GB; la variante MLX 4-bit de 4,54 GB requiere 3,6 GB de pico en Mac.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el autor orienta el modelo a equipos con 16 GB de memoria o mas.
- Cabe en GPU de consumo: si, en equipos con 16 GB o mas de memoria; el autor recomienda esta variante para Mac con 16 GB o mas y para PC Windows con 16 GB o mas. Para equipos de 8 GB recomienda la variante Fast (Qwen 3.5 2B).
- Opciones de despliegue: llama.cpp (formato GGUF), con variante MLX para Mac; no se documentan otras opciones como vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iris-gemma-4-e4b-it-gguf | 7.463.013.674 | no disponible | Correccion y tono en ingles, hindi y hinglish | apache-2.0 | GGUF y MLX en Hugging Face |
| iris-qwen-3.5-2b-gguf | no disponible | no disponible | Misma tarea, variante "Fast" | no disponible | GGUF y MLX en Hugging Face |
| iris-qwen-3.5-0.8b-gguf | no disponible | no disponible | Misma tarea, variante "Tiny" | no disponible | GGUF y MLX en Hugging Face |
| iris-gemma-4-e2b-it-gguf | no disponible | no disponible | Variante ligera anterior basada en Gemma 4 E2B | no disponible | GGUF en Hugging Face |

Los datos de parametros, contexto y licencia de las variantes Fast, Tiny y E2B no estan disponibles en la informacion proporcionada. Segun el autor, la variante E4B es la de mayor calidad y la recomendada cuando el hindi o el hinglish son prioritarios, con una aceptacion del 89-95 % en Hindi Fix, por delante de los modelos mas pequenos.

## Limitaciones y advertencias

- Modelo especializado: solo hace Fix y Tones; no esta entrenado para otras tareas y no debe usarse como modelo generalista.
- Salida siempre en ingles: aunque comprende hindi y hinglish, no genera respuestas en esos idiomas.
- Rendimiento desigual por tono: la tarea Funny obtiene un 66 % de "would send" y los tonos en hindi y hinglish un 76 %, muy por debajo de las tareas de correccion.
- Riesgo de alucinacion y de alteracion no deseada: aunque el diseno busca no cambiar el contenido, en reescrituras de tono puede omitir o reformular matices; conviene revisar el resultado en contextos sensibles.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Licencia: Apache 2.0, descrita como version modificada de la licencia Gemma 4; conviene revisar los terminos enlazados antes de un uso comercial.
- Requisitos de memoria: no es adecuado para equipos con menos de 16 GB si se busca la maxima calidad; para esos casos el autor remite a las variantes Fast y Tiny.
- No se documentan sesgos conocidos ni limitaciones de longitud de contexto en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante MLX: https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-mlx
- Variante Fast (Qwen 3.5 2B): https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-gguf
- Variante Tiny (Qwen 3.5 0.8B): https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-gguf
- Variante anterior (Gemma 4 E2B): https://huggingface.co/ImAXISOG/iris-gemma-4-e2b-it-gguf
- Coleccion de modelos de escritura Iris: https://huggingface.co/collections/ImAXISOG/iris-writing-models-6afd5f1c54a5d9692f56c625
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
