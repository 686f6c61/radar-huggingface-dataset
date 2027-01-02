# iphands/radio-lex-nano

## Resumen

radio-lex-nano es un modelo de reconocimiento automático del habla (ASR) en inglés especializado en comunicaciones de radio bidireccional, concretamente en repetidores GMRS. Lo ha desarrollado el usuario iphands como un ajuste fino completo del modelo Cohere Transcribe 2 Nano de Cohere Labs, entrenando todos los pesos (455.985.527 parámetros) sobre llamadas reales de radio, sin usar LoRA.

El modelo parte de la arquitectura Cohere Transcribe 2 Nano y se ha reentrenado con 652 horas de llamadas de radio transcritas por un modelo mayor (radio-lex-lora), aplicando corrupción deliberada de audio (ruido, desvanecimiento y cortes) durante el entrenamiento. El objetivo es reducir los errores típicos de ASR genérico en audio de radio: señales ruidosas, canales silenciosos, indicativos (callsigns) y llamadas difíciles.

Es relevante ahora porque demuestra que un modelo de 456 millones de parámetros puede superar a su base genérica en un dominio concreto (12,3 % de WER frente a 18,2 % del base) manteniendo un coste de ejecución muy bajo: 36 veces tiempo real en una CPU Xeon de 10 núcleos de 2013 mediante el motor en Rust cling-eng. La licencia Apache 2.0 facilita su uso y redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere Transcribe 2 Nano (modelo seq2seq de audio a texto, detalle interno no disponible) |
| Parametros totales | 455.985.527 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio mayor de 35 segundos se divide automáticamente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

radio-lex-nano es un ajuste fino completo (fine-tune de todos los pesos) de CohereLabs/cohere-transcribe-2.0-nano, un modelo de 456 millones de parámetros del pipeline automatic-speech-recognition de Hugging Face. No emplea LoRA ni adaptadores: los 456 millones de pesos originales se entrenaron de nuevo. El detalle interno de la arquitectura (número de capas, mecanismos de atención, encoder/decoder) no está disponible en la información proporcionada.

El entrenamiento utilizó 652 horas de llamadas de radio con transcripciones generadas por el modelo mayor radio-lex-lora, por lo que el modelo aprendió de transcripciones producidas por otro modelo, con sus posibles errores, y no de texto corregido por personas. Solo se usaron llamadas claras. Se realizaron tres rondas de entrenamiento completo con tasa de aprendizaje 5e-6; en cada ronda, la mitad de los clips se degradaron de forma intencionada con siseo añadido, desvanecimiento y cortes breves. Los datos de entrenamiento (grabaciones y transcripciones) no se han publicado.

## Capacidades

- Transcripción de voz a texto en inglés, orientada específicamente a llamadas de radio bidireccional y repetidores GMRS.
- Procesamiento de audio ruidoso, con fading y cortes, gracias a la aumentación durante el entrenamiento.
- División automática de audio de más de 35 segundos en fragmentos.
- Salida con marcas de tiempo por palabra y puntuación de confianza en JSON mediante cling-eng (el autor advierte que no ha medido la calidad de las marcas de tiempo).
- Procesamiento por lotes de múltiples grabaciones simultáneamente en cling-eng, que resulta mucho más rápido.
- Ejecución sin GPU mediante cling-eng (Rust puro, sin Python ni PyTorch) o con GPU mediante transformers (>=5.27.0).
- No se ha verificado soporte de tool calling, razonamiento multiturno ni capacidades multimodales distintas del audio.

## Casos de uso

- Transcripción de archivo de repetidores GMRS: el modelo puede convertir grabaciones de llamadas de radio en texto para mantener un registro consultable de la actividad del repetidor, con WER de 8,2 % en canales silenciosos y 12,3 % global en el conjunto de prueba del autor.
- Cumplimiento y auditoría de comunicaciones: permite revisar llamadas pasadas buscando indicativos o contenido concreto, aunque el autor advierte de que los indicativos deben verificarse antes de depender de ellos (44 de 49 indicativos encontrados, 6 erróneos).
- Operación en equipos sin GPU: cling-eng ejecuta el modelo en CPU a 36 veces tiempo real en un Xeon de 10 núcleos de 2013 con unos 2 GB de memoria, lo que permite desplegarlo en servidores modestos junto al repetidor.
- Procesamiento por lotes de horas de grabación: el autor indica que pasar varias grabaciones a la vez a cling-eng es mucho más rápido, lo que hace viable transcribir archivos históricos de radio en un equipo de consumo.
- Sistemas de ayuda a radioaficionados y operadores de radio de organizaciones: transcripción en directo de las comunicaciones difíciles de entender (llamadas "difíciles" con WER del 25,0 %), reduciendo la fatiga auditiva sin sustituir la decisión humana.
- Integración en pipelines de análisis de audio: la salida JSON con tiempos por palabra y confianza permite indexar transcripciones, buscar por franjas horarias y señalar segmentos de baja confianza para revisión manual.
- Validación de modelos de ASR en dominio radio: al publicar WER por categorías (ordinarias, difíciles, silenciosas), sirve de referencia para comparar otros ajustes finos sobre radio.

## Benchmarks y rendimiento

Resultados publicados por el autor en un conjunto de prueba de 102 llamadas corregidas a mano, ninguna usada en entrenamiento. WER = tasa de error de palabras (menor es mejor); mayúsculas y puntuación no cuentan.

| Modelo | Todas las llamadas | Llamadas ordinarias | Llamadas difíciles | Canales silenciosos | Indicativos encontrados (de 49) | Indicativos erróneos |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2 (stock) | 8,5 % | 5,6 % | 12,4 % | 8,2 % | 36 | 7 |
| Cohere Transcribe 2 Nano (stock) | 18,2 % | 10,4 % | 30,1 % | 18,3 % | 28 | 8 |
| radio-lex-lora | 9,2 % | 4,5 % | 17,1 % | 5,8 % | 43 | 11 |
| **radio-lex-nano** (este modelo) | 12,3 % | 5,1 % | 25,0 % | 8,2 % | 44 | 6 |
| radio-lex-nano-lora | 11,6 % | 5,5 % | 23,1 % | 5,8 % | 47 | 7 |

Composición del conjunto: 45 llamadas ordinarias (aleatorias), 35 difíciles (tres modelos de voz anteriores discrepaban en buena parte del texto; muchas suenan ruidosas o entrecortadas, aunque no se midió), 15 de canales silenciosos y 7 que solo cuentan en "todas las llamadas" (6 sin voz).

Puntos destacados del autor: frente al Nano original, alrededor de un tercio menos de errores de palabra (12,3 % frente a 18,2 %) y 44 indicativos frente a 28. Frente al mayor radio-lex-lora queda cerca en llamadas ordinarias pero claramente por detrás en difíciles; los modelos Nano fueron unas 4 veces más rápidos que el de 2B en sus pruebas. El autor recalca que la prueba es pequeña, proviene de los mismos repetidores que el entrenamiento y que un solo error nunca cuenta más que las palabras de la llamada.

## Requisitos de hardware

- Memoria: alrededor de 2 GB de RAM para ejecución en CPU con cling-eng; unos 1 GB de disco para el modelo (tamaño del repo: 0,9 GB).
- Ejecución en CPU: 36 veces tiempo real en un Xeon de 10 núcleos de 2013 con un modelo del mismo tamaño, sin Python ni PyTorch (requiere Rust 1.99 o superior en cling-eng).
- Ejecución en GPU: mediante transformers >=5.27.0 con `device_map="auto"`; VRAM exacta no disponible, pero 456 millones de parámetros en safetensors caben holgadamente en cualquier GPU de consumo actual (p. ej. RTX 4090) y en GA100/H100.
- Cabe en GPU de consumo: sí; el autor no da cifras concretas de VRAM ni recomienda modelos específicos.
- Opciones de despliegue:cling-eng (preferida por el autor, sin GPU), transformers con PyTorch (GPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo es de dominó secuencia a secuencia de audio, no estándar para esos motores).
- Latencia y rendimiento: 36 veces tiempo real en CPU (Xeon de 10 núcleos de 2013, tamaño equivalente); los Nano corrieron unas 4 veces más rápido que el modelo de 2B en las pruebas del autor. No hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Dominio | WER (todas) | WER (ordinarias) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| radio-lex-nano (este) | 456 M | Radio GMRS, inglés | 12,3 % | 5,1 % | Apache 2.0 | Hugging Face |
| Cohere Transcribe 2 Nano (base) | 456 M | ASR general, inglés | 18,2 % | 10,4 % | Apache 2.0 | Hugging Face |
| Cohere Transcribe 2 | no disponible | ASR general, inglés | 8,5 % | 5,6 % | Apache 2.0 | Hugging Face |
| radio-lex-lora | 2 B (según la nota del autor) | Radio GMRS, inglés | 9,2 % | 4,5 % | Apache 2.0 | Hugging Face |
| radio-lex-nano-lora | 456 M | Radio GMRS, inglés | 11,6 % | 5,5 % | Apache 2.0 | Hugging Face |

Todos los resultados son del conjunto de prueba del autor en llamadas de radio; el WER de los modelos generales en esta tabla también se midió en ese conjunto. No hay datos de benchmarks estándar (MMLU, HumanEval, etc.) porque es un modelo ASR.

## Limitaciones y advertencias

- Los indicativos pueden ser incorrectos o inventados: en la prueba del autor escribió 6 indicativos erróneos y encuentra 44 de 49; verificar siempre antes de confiar.
- Aprendió de llamadas reales, por lo que nombres e indicativos de esas llamadas podrían aparecer en su salida.
- Las llamadas ruidosas y entrecortadas siguen siendo difíciles (WER del 25,0 % en llamadas difíciles).
- Solo se ha entrenado y probado con llamadas de radio en inglés; no se han probado otros idiomas.
- Entrenado con transcripciones generadas por otro modelo (radio-lex-lora), no por personas, por lo que hereda los errores de ese modelo.
- El conjunto de prueba es pequeño (102 llamadas) y proviene de los mismos repetidores que el entrenamiento: se debe esperar peor rendimiento en otros sistemas de radio.
- La calidad de las marcas de tiempo por palabra no se ha medido.
- Riesgo de alucinación: el modelo puede escribir palabras o indicativos que nadie dijo; el autor recomienda no usarlo en aplicaciones donde un error pueda causar daño, como despacho de emergencias.
- Licencia Apache 2.0 con los pesos modificados respecto al modelo base de Cohere Labs; no es un producto de Cohere. El uso comercial está permitido por la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/iphands/radio-lex-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Card del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Cohere Transcribe 2: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Motor CPU cling-eng: https://github.com/iphands/cling-eng
- CLI de Hugging Face (descarga): https://huggingface.co/docs/huggingface_hub/guides/cli
