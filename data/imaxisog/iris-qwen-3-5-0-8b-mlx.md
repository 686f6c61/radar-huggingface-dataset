# ImAXISOG/iris-qwen-3.5-0.8b-mlx

## Resumen

Iris Qwen 3.5 0.8B (MLX) es un modelo de lenguaje de 752 millones de parámetros desarrollado por ImAXISOG como componente "Tiny" de Iris, una aplicación de escritura y corrección gramatical que se ejecuta localmente en el dispositivo. Se trata de un fine-tune mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, especializado en dos tareas muy concretas: la corrección de ortografía, gramática, mayúsculas y puntuación sin alterar el resto del texto (modo Fix), y la reescritura de mensajes con distintos tonos (Professional, Friendly, Shorter, Clearer, Funny).

El modelo está diseñado para hardware muy limitado: portátiles Windows con 4 GB de RAM, CPUs antiguas de doble o cuádruple núcleo y equipos Apple Silicon con poca memoria. En su variante MLX 4-bit ocupa 444 MB en disco y alcanza un pico de 0,87 GB de RAM, con una latencia de corrección en caliente de 0,08 s de mediana en Mac y 1,47 s en una VM Windows 11 de 2 vCPU y 4 GB. La versión 0.8.0 introduce un modo híbrido de corrección solo-edición que devuelve un único token de confirmación cuando el borrador está limpio, acelerando entre 4 y 4,7 veces ese caso.

Es relevante ahora porque demuestra que tareas de escritura asistida de calidad aceptable pueden resolverse en el extremo más bajo del espectro de hardware, sin GPU dedicada ni conexión a la nube. Está entrenado con mentalidad English-first: para hindi o hinglish el propio autor recomienda las variantes mayores (2B y E4B) de la misma familia. La licencia es Apache 2.0, con la salvedad de que se trata de una versión modificada de Qwen 3.5 0.8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5), fine-tune con LoRA |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (group size 64) en MLX; Q5_K en GGUF |
| Idiomas soportados | en, hi (ingles primero; hindi/hinglish limitado) |
| Licencia | Apache 2.0 (version modificada de Qwen 3.5 0.8B) |
| Formato de pesos | safetensors (MLX), GGUF (Q5_K) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 752 millones de parámetros, y se adapta mediante LoRA a las dos tareas de escritura de Iris. El autor no detalla la composición exacta del dataset de entrenamiento ni el número de tokens utilizados; sí indica que la versión 0.8.0 se entrenó con datos equilibrados de corrección solo-edición y de tonos, lo que habilita el comportamiento híbrido de Fix (token de confirmación cuando no hay errores, líneas de fragmento modificado cuando los hay, con fallback automático a corrección plana).

La innovación técnica destacable es ese esquema de edición selectiva: en lugar de regenerar el texto completo, el modelo emite solo los fragmentos cambiados, lo que reduce la longitud de salida de forma drástica (ejemplo citado por el autor: de 83 a 19 tokens en borradores largos con un único error). Los pesos MLX se distribuyen en 4-bit con group size 64, y la variante GGUF emplea Q5_K tras eliminar los pesos MTP no utilizados (blk.24.*) mediante --no-mtp, quedando en 320 tensores sin pérdida. No se documentan detalles sobre RLHF o DPO.

## Capacidades

- Corrección de ortografía, gramática, mayúsculas y puntuación en inglés, preservando el vocabulario, las abreviaturas, el argot y el registro casual del usuario.
- Devolución del texto intacto (token de confirmación) cuando el borrador no contiene errores.
- Reescritura con cinco tonos: Professional, Friendly, Shorter, Clearer y Funny, manteniendo todos los puntos, quién hace qué y las preguntas como preguntas.
- Edición selectiva por fragmentos en borradores con errores localizados, con fallback a corrección plana.
- Generación de texto conversacional básica (pipeline text-generation).
- Soporte limitado de hindi y hinglish, con conversión a inglés; el autor recomienda modelos mayores para estos idiomas.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Corrección integrada en un editor de texto de escritorio: el modelo procesa el borrador localmente y devuelve solo los fragmentos corregidos, con una latencia de 0,08 s de mediana en Mac y 1,47 s en un portátil Windows de 4 GB, sin enviar el texto a ningún servidor.
- Reescritura de correos profesionales: un usuario redacta un mensaje informal y solicita el tono Professional; el modelo conserva cada punto y cada pregunta y ajusta el registro para un contexto laboral.
- Acortado de mensajes para canales con límite de caracteres: el tono Shorter condensa el texto manteniendo la información esencial, útil en SMS, chats de soporte o formularios con restricciones.
- Clarificación de instrucciones internas: el tono Clearer reformula notas ambiguas de equipo para que las tareas y responsables queden explícitos antes de enviarlas.
- Asistencia de escritura en equipos sin GPU: al requerir menos de 0,9 GB de RAM en MLX y entre 0,79 y 0,85 GB de working set en Windows 11 con GGUF, puede desplegarse en parques de portátiles antiguos de 4 GB sin infraestructura adicional.
- Aplicación de mensajería con privacidad estricta: al ejecutarse completamente en el dispositivo, es apto para entornos donde el contenido de los mensajes no puede salir del equipo (sanidad, legal, administración pública).
- Preprocesado de textos antes de tareas posteriores: la corrección Fix puede normalizar borradores de entrada a un pipeline de traducción o de análisis sin alterar el estilo original del autor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Conjunto de prueba | Metrica | Resultado |
|---|---|---|---|
| English Fix | Iris blind test, English Fix (50 borradores) | accepted (%) | 72 |
| Professional and Friendly | Iris blind test (100 respuestas) | would send (%) | 67 |
| Shorter and Clearer | Iris blind test (100 respuestas) | would send (%) | 49 |
| Funny | Iris blind test (50 respuestas) | would send (%) | 20 |
| Hindi and Hinglish, Fix (hacia ingles) | Iris blind test (82 borradores) | accepted (%) | 21 |
| Hindi and Hinglish, tones (hacia ingles) | Iris blind test (120 respuestas) | would send (%) | 3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 0,87 GB de pico en MLX (444 MB de descarga); 0,79-0,85 GB de working set en Windows 11 con GGUF Q5_K (471 MB de descarga); 836 MB de pico en una VM Windows 11 de 2 vCPU y 4 GB, dejando 1,56 GB libres.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en Apple Silicon mediante MLX.
- Cabe en cualquier GPU de consumo, pero su objetivo son equipos sin GPU: portátiles Windows de 4 GB y CPUs antiguas de doble o cuádruple núcleo.
- Opciones de despliegue: MLX (Apple Silicon), llama.cpp y Ollama mediante la variante GGUF; no se documenta soporte de vLLM ni TGI.
- Latencia: 0,08 s de mediana por corrección en caliente en Mac; 1,47 s en VM Windows 11 de 2 vCPU y 4 GB. El modo de edición selectiva acelera entre 4,0 y 4,7 veces los borradores largos sin errores y entre 2,2 y 2,3 veces los borradores largos con un solo error en CPU x86 con AVX2.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iris-qwen-3.5-0.8b-mlx (Tiny) | 752 M | no disponible | Correccion y tonos en ingles, on-device | Apache 2.0 | MLX y GGUF |
| iris-qwen-3.5-2b-mlx (Fast) | 2 B (no confirmado) | no disponible | Correccion y tonos, mejor hindi/hinglish | Apache 2.0 | MLX y GGUF |
| iris-gemma-4-e4b-it-mlx (Best quality) | no disponible | no disponible | Correccion y tonos, maxima calidad | no disponible | MLX y GGUF |

Los tres modelos pertenecen a la misma familia Iris del mismo autor y se posicionan por requisitos de memoria: 0,87 GB de pico (Tiny), 1,4 GB (Fast) y 3,6 GB (Best quality). No se dispone de comparativas con modelos de corrección gramatical de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo English-first: el rendimiento en hindi y hinglish es bajo segun los propios benchmarks del autor (21 % de aceptacion en Fix y 3 % en tonos), por lo que no debe usarse como corrector multilingue.
- El tono Funny obtiene solo un 20 % de "would send", y Shorter and Clearer un 49 %; no son fiables para produccion sin revision humana.
- Riesgo de alucinacion y de alteracion no deseada del contenido en reescrituras, especialmente en textos largos o con estructura compleja.
- Longitud de contexto no documentada: no se recomienda para documentos extensos sin verificar el comportamiento en entradas largas.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente; el conjunto de prueba es propio (Iris blind test).
- La licencia Apache 2.0 se aplica a una version modificada de Qwen 3.5 0.8B; conviene revisar las condiciones heredadas del modelo base para uso comercial.
- El modelo esta entrenado exclusivamente para Fix y tonos: su uso como chatbot general o para generacion de codigo producira resultados pobres.
- La variante MLX requiere Apple Silicon; en Windows y Linux debe usarse la version GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-mlx
- Variante GGUF: https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-gguf
- Variante Fast (Qwen 3.5 2B): https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-mlx
- Variante Best quality (Gemma 4 E4B): https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-mlx
- Coleccion de modelos Iris: https://huggingface.co/collections/ImAXISOG/iris-writing-models-6afd5f1c54a5d9692f56c625
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
