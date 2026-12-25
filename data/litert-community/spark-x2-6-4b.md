# litert-community/Spark-X2.6-4B

## Resumen

Spark-X2.6-4B es un modelo de lenguaje denso de 4.110 millones de parametros desarrollado por el SparkLLM Team y publicado en Hugging Face bajo el identificador XHToken/Spark-X2.6-4B. Es el primer modelo de la serie Spark-X2.6 y, segun su model card, se construye sobre Spark-X2.5-4B manteniendo su arquitectura e incorporando mejoras en el post-entrenamiento. El modelo esta orientado al razonamiento: genera sus cadenas de pensamiento mediante etiquetas think antes de emitir la respuesta final.

La ficha que nos ocupa, litert-community/Spark-X2.6-4B, es una conversion del modelo original a LiteRT-LM, el formato `.litertlm` de Google AI Edge para ejecucion en dispositivo (on-device y edge). La conversion se realizo con litert-torch 0.9.3 para LiteRT-LM 0.19.0 y se distribuye en tres variantes cuantizadas: int4 (2.483 MB), int8 (4.238 MB) e int8 con cache KV recortada a 2.048 tokens (4.238 MB). Su relevancia actual radica en que permite ejecutar un modelo de razonamiento de 4B con ventana de contexto de 131.072 tokens en portatiles, telefonos Android (Galaxy S26, Pixel 11 Pro) y CPUs de escritorio, con tasas de decodificacion de hasta 91,2 tok/s en la GPU de un Mac Studio M4 Max.

La licencia Apache-2.0 del modelo original y de la conversion facilita su adopcion comercial, y la verificacion reportada por el autor de la conversion cubre tokenizador, plantilla de chat, precision en GSM8K y comportamiento multi-turno, lo que aporta trazabilidad practica para equipos que evaluen despliegues en edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso con atencion hibrida: 3 capas de ventana deslizante (512 tokens) por cada capa de atencion completa; puertas sigmoides por cabeza en la salida de atencion; MLPs con activacion GELU exacta y gating; 36 capas, hidden size 2560, 16 cabezas de consulta y 4 cabezas KV de 256 |
| Parametros totales | 4,11B (4.110 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (ventana de entrenamiento del modelo base); en la variante int8-kv2048 la cache KV se recorta a 2.048 tokens |
| Tipos de cuantizacion | int4 (blockwise-128 + OCTAV en capas lineales, tabla de embeddings int8 en seccion separada), int8 dinamica por canal, e int8 con cache KV de 2.048 tokens; activaciones en fp32 para GPU en los tres ficheros |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; el tokenizador maneja Latin-1, Latin Extended-A, CJK y emoji) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); tres ficheros: `Spark-X2.6-4B_int4.litertlm` (2.483 MB), `Spark-X2.6-4B_int8.litertlm` (4.238 MB), `Spark-X2.6-4B_int8-kv2048.litertlm` (4.238 MB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer decoder denso de 36 capas con hidden size de 2560, 16 cabezas de consulta y 4 cabezas KV de dimension 256 (atencion agrupada). Combina capas de atencion completa con capas de ventana deslizante de 512 tokens en una proporcion de tres deslizantes por cada completa, lo que reduce coste de atencion en contextos largos manteniendo acceso global periodico. La salida de atencion pasa por puertas sigmoides por cabeza, los MLPs son lineales con activacion GELU exacta y gating, y el vocabulario de 131.072 entradas esta atado (tied) con la matriz de embeddings. El contexto nominal es de 131.072 tokens.

En cuanto al entrenamiento, la model card indica que Spark-X2.6-4B construye sobre Spark-X2.5-4B, conserva la arquitectura y obtiene su mejora de capacidad mediante un post-entrenamiento mejorado. No se especifican en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset, ni si se emplearon tecnicas concretas de RLHF, DPO o RL con verificables; estos datos figuran como no disponibles. El modelo es de razonamiento y emite su cadena de pensamiento con etiquetas think antes de la respuesta, y la conversion a LiteRT-LM declara un canal `thought` para que el runtime mantenga el razonamiento separado de la respuesta.

La conversion a `.litertlm` se realizo con litert-torch 0.9.3 para LiteRT-LM 0.19.0. El fichero int4 aplica cuantizacion blockwise de tamano 128 mas OCTAV en las capas lineales, con la tabla de embeddings en int8 en su propia seccion, y utiliza operaciones compuestas de GPU de LiteRT-LM para las escrituras de cache KV y los productos de atencion sin modificar los pesos. Los ficheros int8 usan cuantizacion dinamica por canal en todas las capas lineales y en el embedding. Los tres ficheros declaran activaciones fp32 para GPU.

## Capacidades

- Generacion de texto y razonamiento explicito: el modelo produce cadenas de pensamiento mediante etiquetas think antes de responder, lo que permite invocar modos de esfuerzo de razonamiento (`reasoning_effort` alto, bajo o no definido) segun el runtime.
- Aritmetica y matematicas basicas: en la bateria de 8 preguntas cortas con respuesta unica (dos aritmeticas, una capital, una traduccion, una comparacion decimal, un opuesto, los dias de la semana y una rima) obtiene 8/8 en CPU y GPU tanto en int4 como en int8. En GSM8K (primeras 100 preguntas de test, greedy, pensamiento activo, 0-shot) obtiene 90 en int8 (CPU y GPU), 93 en int8 en GPU y 89 en int4 en GPU, frente a 90 del modelo bf16.
- Comprension y generacion multilingue limitada: el tokenizador cubre Latin-1, Latin Extended-A, CJK, emoji, digitos y espacios, y la bateria de pruebas incluye una traduccion, pero no se publica la lista oficial de idiomas soportados.
- Conversacion multi-turno: verificado en conversaciones de 3 turnos (plantar un hecho, hacer aritmetica y recuperar el hecho) con el runtime descartando el pensamiento de cada turno de la cache KV antes del siguiente; el fichero int8 pasa en CPU y GPU, y el int4 pasa en GPU.
- Ejecucion en dispositivo: funciona en telefonos Android (Galaxy S26 y Pixel 11 Pro) con el wheel Android de LiteRT-LM 0.19.0, y en CPU y GPU de Mac.
- Compatibilidad de tokenizador y plantilla: el tokenizador coincide byte a byte con el `tokenizer.json` original y codifica 234 de 234 cadenas de prueba a los mismos ids que la libreria `tokenizers`; la plantilla de chat renderiza de forma identica a la `chat_template.jinja` del proveedor en 54 combinaciones de prueba.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente; el modo de razonamiento con etiquetas think es la unica mecanica descrita.
- Vision o audio: no disponible; el pipeline declarado es text-generation.

## Casos de uso

- Asistente de razonamiento en telefonos Android: desplegar la variante int8 (5,3 tok/s en la CPU del Galaxy S26; 8,2 tok/s con el fichero kv2048 a esfuerzo bajo) para responder consultas aritmeticas, comparaciones y tareas de conocimiento general con respuesta razonada, manteniendo el pensamiento fuera de la respuesta gracias al canal `thought`.
- Generacion de codigo y respuestas tecnicas en portatiles: usar la variante int4 en un Mac con GPU dedicada (91,2 tok/s en Mac Studio M4 Max) para autocompletado, explicaciones y generacion de fragmentos cortos en herramientas locales sin subir datos a la nube.
- Evaluacion de modelos en pipelines de investigacion: ejecutar el fichero int8 en CPU (con 90 en GSM8K, equivalente al bf16) para comparar cadenas de pensamiento y politicas de esfuerzo de razonamiento sin provisionar GPUs de datacenter.
- Prototipado de asistentes conversacionales multi-turno: la verificacion de 3 turnos con descarte del pensamiento y la equivalencia byte a byte de la plantilla de chat permiten integrar el modelo en un stack LiteRT-LM existente y validar conversaciones antes de escalar.
- Procesamiento de documentos largos con contexto extendido: el modelo base admite 131.072 tokens de contexto; en la practica, la variante int8 con cache de 4.096 tokens permite resumir o extraer datos de notas extensas en entornos con memoria limitada, y la variante kv2048 sirve para tareas de esfuerzo bajo donde el prompt, el pensamiento y la respuesta caben en 2.048 tokens.
- Aplicaciones offline en entornos sin conectividad: la conversion cuantizada reduce el espacio de pesos a 2,5-4,2 GB, lo que facilita distribuir el modelo en aplicaciones moviles o equipos de campo y ejecutar tareas de razonamiento corto sin red.
- Generacion de respuestas cortas en motores de busqueda o asistentes embebidos: las pruebas de 8 preguntas con respuesta unica (8/8 en todos los ficheros y plataformas) respaldan escenarios de preguntas y respuestas de una sola vuelta con verificacion de formato (respuesta `#### numero`).

## Benchmarks y rendimiento

Los datos disponibles en la model card cubren GSM8K (primeras 100 preguntas de test, greedy, pensamiento activo, prompt 0-shot de cadena de pensamiento con respuesta en `#### <numero>`, 3.584 tokens de salida) y se comparan con el modelo bf16 de referencia. No hay benchmarks de MMLU, HumanEval ni de tareas fuera de GSM8K en la informacion proporcionada.

| Modelo / fichero | Dispositivo | GSM8K (100 preguntas) |
|---|---|---|
| Spark-X2.6-4B bf16 | Referencia | 90 |
| Spark-X2.6-4B int4 (`.litertlm`) | GPU (Mac) | 89 |
| Spark-X2.6-4B int8 (`.litertlm`) | GPU (Mac) | 93 |
| Spark-X2.6-4B int8 (`.litertlm`) | CPU (Mac) | 90 |
| Spark-X2.6-4B int8-kv2048, esfuerzo bajo | CPU (Mac / Pixel 11 Pro) | 93 (referencia bf16 a esfuerzo bajo: 92) |

Mediciones de velocidad reportadas:

| Fichero | Dispositivo | Velocidad |
|---|---|---|
| int4 | GPU de Mac Studio M4 Max (prefill 1.024 tokens, 256 generados) | 91,2 tok/s |
| int8 | GPU de Mac Studio M4 Max | 49,8 tok/s (45 % mas lento que int4) |
| int8 | CPU del Galaxy S26 | 5,3 tok/s |
| int8-kv2048, esfuerzo bajo | CPU del Galaxy S26 | 8,2 tok/s (x1,49 respecto a int8) |
| int8-kv2048, esfuerzo bajo | CPU de Mac (comparacion lado a lado) | x1,40 respecto a int8 |

## Requisitos de hardware

- VRAM o memoria para inferencia: los ficheros pesan 2.483 MB (int4) y 4.238 MB (int8 e int8-kv2048), por lo que la huella en memoria debe incluir el peso mas la cache KV y las activaciones en fp32 de GPU.
- GPU recomendadas: en la documentacion se han medido GPU de Apple M4 Max (Mac Studio) con 91,2 tok/s para int4 y 49,8 tok/s para int8. No se publican mediciones para A100, H100 ni RTX 4090; el objetivo del formato `.litertlm` es la ejecucion en dispositivo, no en datacenter.
- Cabida en GPU de consumo: si, el fichero int4 (2,5 GB) y el int8 (4,2 GB) entran en GPU de consumo con 6-8 GB o mas, segun el runtime LiteRT-LM; no se dan tasas para esas GPUs.
- CPU: el fichero int8 funciona en la CPU del Mac (90 en GSM8K) y en la CPU del Galaxy S26; el fichero kv2048 se recomienda para CPU con esfuerzo bajo.
- Opciones de despliegue: LiteRT-LM 0.19.0 (CLI `litert-lm`, API de Python y wheel de Android); el CLI de las versiones 0.15.0 a 0.19.2 carga los tres ficheros en CPU, salvo el int4 en 0.15.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 91,2 tok/s en GPU de Mac para int4, 49,8 tok/s para int8, 5,3 tok/s en CPU de Galaxy S26 para int8 y 8,2 tok/s para kv2048 a esfuerzo bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea / destino | Licencia |
|---|---|---|---|---|
| Spark-X2.6-4B (LitERT-LM) | 4,11B | 131.072 (recorte opcional a 2.048 en kv2048) | Razonamiento en dispositivo, formato `.litertlm` | Apache-2.0 |
| Spark-X2.6-4B (original, XHToken) | 4,11B | 131.072 | Texto y razonamiento, checkpoint original | Apache-2.0 |
| Spark-X2.5-4B | No disponible | No disponible | Predecesor en la serie Spark-X2; base arquitectonica del 2.6 | No disponible en la informacion proporcionada |
| Otros modelos 4B para edge (p. ej., familias Qwen o Llama 4B) | No disponible | No disponible | No comparable con datos de la fuente | No disponible |

La unica comparacion con numeros publicados en la fuente es contra el modelo bf16 original: int4 obtiene 89 en GSM8K frente a 90 del bf16, e int8 obtiene 90 en CPU y 93 en GPU. No se han publicado en la informacion disponible resultados frente a modelos comparables de otros proveedores, por lo que la comparativa externa queda marcada como no disponible.

## Limitaciones y advertencias

- Alucinaciones: los benchmarks reportados se limitan a GSM8K, 8 preguntas cortas y una conversacion de 3 turnos; no hay evaluacion de factualidad ni de sesgos en la informacion disponible, y el riesgo de alucinacion no esta cuantificado.
- Comportamiento defectuoso del fichero int4 en CPU: en la comprobacion multi-turno, el fichero int4 dio una tercera respuesta vacia en 3 de 8 conversaciones (4 procesos) en CPU, mientras que en GPU paso. El autor recomienda int8 para CPU.
- Limitacion de contexto de kv2048: la variante `int8-kv2048` recorta la cache a 2.048 tokens, que debe cubrir prompt, pensamiento y respuesta; no es apta para el presupuesto de 3.584 tokens del esfuerzo por defecto y esta pensada para `reasoning_effort` `low`.
- Compatibilidad de versiones: el fichero int4 no carga en LiteRT-LM 0.15.0 en CPU; las pruebas se hicieron con 0.19.0.
- Idiomas: la lista de idiomas soportados no esta publicada; aunque el tokenizador cubre varios alfabetos y una de las preguntas de prueba es de traduccion, no hay garantia formal de cobertura multilingue.
- Licencia: Apache-2.0 en el modelo base y en la conversion, por lo que no impone restricciones no comerciales; aun asi, conviene revisar las condiciones del runtime LiteRT-LM para el uso en produccion.
- Falta de datos de hardware no Apple: no hay cifras publicadas para GPU NVIDIA, lo que impide estimar rentabilidad en despliegues distintos de Mac y moviles Android.
- Calidad dependiente del esfuerzo: las cifras de GSM8K varian entre esfuerzo por defecto y `low` (89-93 segun fichero y dispositivo), por lo que debe validarse el compromiso velocidad/precision en cada caso.

## Enlaces

- Repositorio Hugging Face de la conversion: https://huggingface.co/litert-community/Spark-X2.6-4B
- Modelo base original: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- LiteRT (Google AI Edge): no disponible como enlace directo en la informacion proporcionada
- Paper o blog tecnico del modelo original: no disponible en la informacion proporcionada
