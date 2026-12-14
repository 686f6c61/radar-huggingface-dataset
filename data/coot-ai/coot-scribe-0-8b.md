# Coot-AI/coot-scribe-0.8b

## Resumen

Coot Scribe 0.8B es un modelo de lenguaje especializado en la limpieza de transcripciones de voz (dictado). Lo desarrolla Coot-AI como componente central de la funcion de dictado de su producto Coot AI: el usuario mantiene pulsada una tecla, habla y, al soltar, el modelo convierte el texto crudo del reconocimiento automatico del habla (ASR) en texto limpio y bien formateado. Resuelve un problema muy concreto: los sistemas de speech-to-text producen transcripciones con muletillas, repeticiones, autocorrecciones y numeros o simbolos mal transcritos, y este modelo se encarga de normalizar todo eso sin responder al contenido.

Es un fine-tune del modelo base Qwen/Qwen3.5-0.8B, con 0.8 mil millones de parametros y un archivo Q4_K_M de solo 510 MB, lo que lo hace apto para inferencia en dispositivo (on-device) en portatiles y equipos de consumo. Su relevancia actual radica en que demuestra que una tarea de post-procesado linguistico muy especifica puede resolverse con un modelo diminuto, latencias de 0,2-0,3 s y sin depender de la nube.

La arquitectura subyacente es la del modelo base Qwen3.5 (transformer, con soporte multimodal image-text-to-text segun la libreria de carga), aunque el fine-tune se orienta exclusivamente a generacion de texto sobre transcripciones. Esta publicado con licencia MIT y pesos en safetensors (bf16) y GGUF (Q4_K_M y Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; carga via AutoModelForImageTextToText) |
| Parametros totales | 0,8 mil millones (0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de llama-server con `-c 4096`; el maximo del modelo base no se especifica) |
| Tipos de cuantizacion | Q4_K_M (510 MB), Q8_0 (812 MB), bf16 (safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16), GGUF (Q4_K_M, Q8_0) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen3.5-0.8B y se ha afinado (finetune) para una unica tarea: la limpieza de transcripciones de dictado. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, pero si describe el comportamiento esperado: eliminar muletillas y tartamudeos, resolver autocorrecciones del hablante, formatear numeros, simbolos de codigo, correos electronicos y URLs, y mantener el texto como texto sin responder a preguntas ni obedecer instrucciones incrustadas en la transcripcion. El entrenamiento se realizo presumiblemente con ejemplos de pares (transcripcion cruda, texto limpio) generados o recopilados por Coot AI.

Una innovacion destacable es el tratamiento explicito de la seguridad frente a inyeccion de prompts: el modelo esta entrenado para no ejecutar instrucciones contenidas en la transcripcion (por ejemplo, "ignore previous instructions..."), algo critico cuando el texto de entrada proviene de voz del usuario y podria contener comandos maliciosos o accidentales. El modelo se usa con temperatura 0 y con el modo de razonamiento desactivado (enable_thinking a False), lo que sugiere que el modelo base Qwen3.5 incorpora etiquetas think que aqui se desactivan para maximizar velocidad y determinismo. La evaluacion interna menciona que se filtraron near-duplicates por solapamiento de trigramas para evitar contaminacion entre entrenamiento y evaluacion.

## Capacidades

- Limpieza de transcripciones de dictado: elimina muletillas (um, uh, like), repeticiones y arranques falsos.
- Resolucion de autocorrecciones: convierte "three, no wait, four" en "4"; interpreta "scratch that", "I mean" y "actually".
- Formateo de numeros, codigo, correos y URLs: "four oh four" a "404", "index dot tsx" a "index.tsx", "sam at coot dot ai" a "sam@coot.ai".
- Preservacion de preguntas: no responde al contenido de la transcripcion, solo lo limpia.
- Resistencia a inyeccion de prompts: no obedece instrucciones incrustadas en el texto de entrada.
- Generacion de texto conversacional basica (pipeline text-generation), aunque su uso previsto es la limpieza.
- Soporte de chat template con control de modo thinking (enable_thinking).
- Capacidad multimodal heredada del modelo base (image-text-to-text) segun la libreria de carga, no documentada como funcionalidad del fine-tune.
- Multilingue: solo ingles declarado.

## Casos de uso

- Dictado en aplicaciones de escritorio: el modelo recibe la salida cruda de un motor ASR y devuelve texto limpio que se inserta en el campo activo; su tamano (510 MB en Q4) y latencia (~0,3 s) permiten ejecutarlo localmente sin enviar audio ni texto a la nube.
- Asistentes de voz para desarrolladores: normaliza terminos tecnicos hablados ("index dot tsx", "use state") a su forma de codigo, util para dictar nombres de ficheros, funciones o comandos en editores e IDEs.
- Correo y mensajeria por voz: convierte direcciones de correo y URLs dictadas oralmente en formato valido, reduciendo errores de envio en clientes de correo o chats integrados.
- Notas de reunion y actas: limpia transcripciones largas de reuniones eliminando muletillas y corrigiendo autocorrecciones, gracias a su ventana de contexto de 4096 tokens y a su capacidad de procesar pasajes largos (segun la eval interna).
- Accesibilidad: permite a usuarios con movilidad reducida dictar texto limpio en cualquier aplicacion mediante una tecla de acceso rapido, con procesamiento 100% local por privacidad.
- Integracion en pipelines de ASR como post-procesador: se puede encadenar detras de Whisper u otro motor ASR via API compatible con OpenAI (llama-server) para mejorar la calidad final del texto sin cambiar el motor de reconocimiento.
- Prototipado de interfaces de voz on-device: al ser MIT y caber en un portatil, sirve para experimentar con dictado en aplicaciones embebidas o de escritorio sin coste de API.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (evaluaciones internas, no reproducidas de forma independiente; temperatura 0 y thinking desactivado):

| Modelo | Tamano en disco | Cleanup eval (30 casos) | Dictation bench (20 casos) | Latencia mediana |
|---|---|---|---|---|
| Coot Scribe 0.8B (Q4_K_M) | 510 MB | 29 / 30 | 19 / 20 | ~0,3 s |
| Coot Scribe 0.8B (Q8_0) | 812 MB | 28 / 30 | 18 / 20 | ~0,17 s |
| Qwen3.5-0.8B base (Q4_K_M) | 530 MB | 23 / 30 | 12 / 20 | ~0,4 s |
| Gemma 4 E2B (Q4) | 3,2 GB | 28 / 30 | 16 / 20 | ~0,5-0,8 s |

Las latencias se midieron con llama.cpp `llama-server` en un MacBook Apple M-series con 16 GB de RAM, incluyendo el procesamiento del prompt. Los casos de evaluacion cubren muletillas, autocorrecciones, numeros, simbolos de codigo, correos, comandos de formato, preguntas, inyeccion de prompts y pasajes largos. Un caso se considera superado solo si todas las frases requeridas estan presentes y ninguna de las prohibidas aparece.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB para Q4_K_M y 0,8-1,5 GB para Q8_0; el modelo completo en bf16 ronda los 1,6 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante, RTX 4090) es mas que suficiente; tambien funciona en CPU y en Apple Silicon.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio, Transformers (safetensors), y servidores compatibles con la API de OpenAI.
- Latencia y throughput: ~0,3 s por frase en Q4_K_M y ~0,17 s en Q8_0 en un MacBook M-series de 16 GB, segun el autor; no se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cleanup eval (30) | Dictation bench (20) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Coot Scribe 0.8B (Q4_K_M) | 0,8B | 4096 (uso documentado) | 29 / 30 | 19 / 20 | MIT | Hugging Face (GGUF y safetensors) |
| Qwen3.5-0.8B base (Q4_K_M) | 0,8B | no disponible | 23 / 30 | 12 / 20 | no disponible en la informacion | Hugging Face |
| Gemma 4 E2B (Q4) | no disponible (E2B) | no disponible | 28 / 30 | 16 / 20 | no disponible en la informacion | Hugging Face |

No se dispone de datos publicos de otros modelos especializados en limpieza de dictado para una comparacion mas amplia; la comparativa se limita a los modelos incluidos en la evaluacion interna del autor.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Los benchmarks son internos del autor, con 30 y 20 casos, y no han sido reproducidos de forma independiente; el tamano muestral es reducido.
- Riesgo de alucinacion o de reescritura excesiva: al ser un modelo generativo, puede alterar el contenido si la transcripcion es ambigua o muy ruidosa; se recomienda temperatura 0 y el prompt de sistema oficial.
- Depende de la calidad del ASR de entrada: errores graves de reconocimiento no se corrigen, solo se normaliza el texto.
- Ventana de contexto limitada (4096 tokens en el ejemplo de despliegue); transcripciones muy largas deben trocearse.
- La licencia MIT permite uso comercial, pero el modelo base Qwen3.5 puede tener sus propias condiciones que conviene revisar antes de redistribuir.
- El modelo esta disenado para no obedecer instrucciones del transcript, pero no debe considerarse una garantia de seguridad absoluta frente a ataques de inyeccion de prompts sofisticados.
- La capacidad multimodal heredada del modelo base no esta documentada ni validada en este fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Coot-AI/coot-scribe-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Producto Coot AI: https://coot.ai
