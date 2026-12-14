# dgneura/bolgujju-gemma3-tutor-gguf

## Resumen

BolGujju Guru es un ajuste fino (fine-tuning) del modelo `google/gemma-3-1b-it` orientado a la ensenanza trilingue gujarati-ingles-hindi para hablantes nativos de gujarati. Lo desarrolla el autor independiente dgneura como motor de la aplicacion movil BolGujju (`com.bolgujju.app`), una app de aprendizaje offline-first. El modelo se distribuye unicamente en formato GGUF cuantizado (Q4_K_M), pensado para ejecutarse en dispositivos Android e iOS mediante `llama.rn` (`llama.cpp`) sin conexion a internet.

La propuesta de valor principal es el tokenizador de Gemma 3: su vocabulario SentencePiece de 262.000 tokens representa el gujarati con unos 12 subtokens por palabra frente a los 38 fragmentos de byte-BPE de otros modelos, lo que reduce errores ortograficos y de diacriticos tanto en gujarati como en hindi en escritura devanagari. Con 999.885.952 parametros (aproximadamente 1.000 millones) y un archivo de 768,7 MB, el modelo cabe en telefonos con 3 GB de RAM o mas.

El ajuste esta especializado en cuatro tareas concretas: traduccion bidireccional entre los tres idiomas, correccion grammatical del ingles con explicaciones en gujarati, transcripcion fonetica en escritura gujarati y roleplay de dialogos cotidianos. No es un modelo de proposito general, sino un tutor de idiomas de nicho con contexto y capacidades acotadas al caso de uso de la app.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 3 1B IT) |
| Parametros totales | 999.885.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | gujarati (gu), hindi (hi), ingles (en) |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 0,8 GB |
| Tamano del archivo principal | 768,7 MB (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-1b-it`, un transformer decoder-only de aproximadamente 1.000 millones de parametros con el tokenizador SentencePiece de 262.000 tokens propio de la familia Gemma 3. Sobre esa base, dgneura aplica un ajuste fino supervisado orientado a instrucciones de tutoria linguistica, con el formato de chat de Gemma 3 (turnos `start_of_turn` de usuario y modelo) y un system prompt fijo que define el rol de tutor.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. La innovacion tecnica documentada es el aprovechamiento del tokenizador de Gemma 3 para reducir la fragmentacion del gujarati y el devanagari, lo que se traduce en menor tasa de errores de escritura y diacriticos en comparacion con modelos basados en byte-BPE. El resultado se exporta a GGUF y se cuantiza a Q4_K_M para inferencia en movil.

## Capacidades

- Traduccion bidireccional gujarati-ingles-hindi de uso cotidiano, con hindi en devanagari limpio y gujarati natural.
- Correccion grammatical del ingles con explicaciones en gujarati puro y equivalentes en hindi: tiempos verbales, formas V1/V2/V3, articulos (a/an/the), preposiciones (since/for/in/on/at) y concordancia sujeto-verbo.
- Coach de pronunciacion fonetica: transcripcion de frases en ingles y hindi a escritura gujarati legible.
- Roleplay de dialogos hablados: mercado, visita a casa, medico, banco/UPI, entrevista de oficina y viajes.
- Ejercicios gramaticales estructurados: preguntas tipo test, rellenar huecos y homonimos.
- Generacion de texto conversacional multi-turno en el formato de chat de Gemma 3.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Capacidades de agente o razonamiento multi-paso: no disponible (no documentado).
- Vision, audio o modo thinking: no disponible (el modelo base es texto).

## Casos de uso

- Tutoria de ingles para hablantes de gujarati: el modelo recibe una frase erronea y devuelve la correccion, la explicacion gramatical en gujarati y el equivalente en hindi, todo en una sola respuesta.
- Aprendizaje de hindi para gujarati-parlantes: traduccion y explicacion de vocabulario y estructuras en devanagari, con pronunciacion transcrita a escritura gujarati.
- Practica de conversacion por voz en la app: el modelo genera dialogos de roleplay (mercado, banco, entrevista) que la app reproduce y evalua, funcionando integramente offline.
- Correccion de redaccion en ingles en contextos cotidianos: revision de correos y mensajes con feedback explicado en la lengua materna del usuario.
- Preparacion de examenes de gramatica: generacion de preguntas tipo test, huecos y homonimos a partir de la logica de tutoria del modelo.
- Asistente de traduccion de bolsillo sin conexion: traduccion de frases de viaje o tramites en zonas sin cobertura, ejecutada en el propio telefono.
- Integracion en apps educativas de terceros: al ser GGUF con licencia Gemma, puede embeberse en aplicaciones moviles o de escritorio mediante `llama.cpp` o `llama.rn`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de traduccion o correccion gramatical.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,8-1,2 GB con Q4_K_M; la model card indica que funciona en telefonos Android con 3 GB de RAM o mas.
- GPU de escritorio recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) puede ejecutar el modelo con holgura; en A100 o H100 el cuello de botella sera el ancho de banda, no la memoria.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: `llama.cpp`, `llama.rn` (movil), Ollama (importando el GGUF), y servidores compatibles con la API de llama.cpp; la model card menciona `endpoints_compatible`.
- Latencia y throughput: no disponibles. Al ser un modelo de 1B en Q4_K_M, se espera inferencia interactiva en movil, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BolGujju Guru (este) | ~1.000 M | no disponible | gu, hi, en | Gemma | GGUF Q4_K_M |
| google/gemma-3-1b-it | ~1.000 M | no disponible | multilingue | Gemma | safetensors, GGUF |
| Qwen2.5-1.5B-Instruct | ~1.500 M | 32.768 tokens (segun documentacion publica de Qwen) | multilingue | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 1B Instruct | ~1.200 M | 128.000 tokens (segun documentacion publica de Meta) | multilingue | Llama 3.2 | safetensors, GGUF |

Frente a los modelos base generalistas, BolGujju Guru no compite en conocimiento general sino en especializacion: su ventaja es el ajuste fino para tutoria gujarati-hindi-ingles y el empaquetado movil. Frente a Qwen2.5-1.5B o Llama 3.2 1B, ofrece licencia Gemma (mas restrictiva que Apache 2.0) y un unico tamano de cuantizacion, pero un comportamiento afinado para una tarea concreta. No hay datos de benchmarks que permitan comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- Modelo de nicho: su rendimiento fuera de las tareas de tutoria gujarati-hindi-ingles (razonamiento general, codigo, matematicas) sera el del Gemma 3 1B base, limitado por su tamano.
- Riesgo de alucinacion: al ser un modelo de 1B ajustado, puede inventar traducciones, reglas gramaticales o pronunciaciones, especialmente con vocabulario poco frecuente; la model card pide explicitamente "nunca adivinar texto ilegible", lo que sugiere que el autor ha observado ese fallo.
- Sesgos: no documentados; al entrenarse sobre datos de una app educativa concreta, puede reflejar sesgos del corpus de dgneura y de Gemma 3.
- Contexto: la longitud de contexto no esta documentada; no se debe asumir la ventana nativa de Gemma 3 sin verificacion.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Gemma de Google, que imponen restricciones y obligaciones de atribucion; no es una licencia permisiva tipo Apache o MIT.
- Unica cuantizacion publicada (Q4_K_M): no hay versiones Q8, F16 ni safetensors, lo que limita el ajuste fino posterior y la evaluacion en precision completa.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion externa ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dgneura/bolgujju-gemma3-tutor-gguf
- Descarga directa del GGUF: https://huggingface.co/dgneura/bolgujju-gemma3-tutor-gguf/resolve/main/bolgujju-gemma3-q4_k_m.gguf
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Aplicacion BolGujju (identificador `com.bolgujju.app`): no disponible (sin URL publica en la informacion proporcionada)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
