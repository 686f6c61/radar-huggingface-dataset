# Gaym/Mellum2.1-12B-A2.5B-Instruct-Consumer-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Instruct-Consumer-GGUF es una cuantizacion en formato GGUF del modelo Mellum 2.1 Instruct desarrollado por JetBrains, publicada por el usuario Gaym. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 12 149 923 072 parametros totales, de los cuales solo 2,5B se activan por token, lo que permite velocidades de generacion muy superiores a las de un modelo denso de 12B. Esta pensado para trabajo rapido de codigo: preguntas sobre fragmentos de codigo, correcciones pequenas, bucles de tool calling y sub-agentes, con respuestas directas y sin preambulo de razonamiento.

La relevancia de esta publicacion concreta reside en la cuantizacion: el autor ha generado dos ficheros (IQ3_XS y Q6_K) usando datos de calibracion especificos para codigo y function calling, con el objetivo de reducir la divergencia respecto al modelo original en precision completa. Segun las mediciones del autor, IQ3_XS presenta una divergencia KL un 10,7 % menor que el IQ3_XS de bartowski en codigo, y Q6_K un 36,2 % menor que el Q6_K oficial de JetBrains en codigo. Ambos ficheros pasaron las 60 comprobaciones funcionales de tool calling y completaron una llamada de herramienta de dos turnos.

El modelo soporta una longitud de contexto de hasta 131 072 tokens y esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial. Esta disponible unicamente en ingles segun la model card. Los ficheros estan disenados para GPUs de consumo: IQ3_XS para tarjetas de 8 GB y Q6_K para 16 GB o Macs con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) |
| Parametros totales | 12 149 923 072 |
| Parametros activos | 2,5B por token |
| Longitud de contexto | 131 072 tokens |
| Tipos de cuantizacion | IQ3_XS (5,86 GiB), Q6_K (10,13 GiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 12,1B de parametros totales y 2,5B activos por token, lo que reduce el coste computacional por token generado en comparacion con un modelo denso del mismo tamano. Segun la model card, JetBrains entreno Mellum 2.1 Instruct con aprendizaje por refuerzo dentro de repositorios reales, con recompensa cuando las pruebas pasaban. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset en la informacion proporcionada.

La publicacion GGUF no modifica la arquitectura del modelo original: emplea los tipos de cuantizacion estandar de llama.cpp con el mismo diseno de tensores que los ficheros de referencia. La innovacion esta en la calibracion del cuantizador: 876 ejemplos completos (unos 300 000 tokens) de codigo de la libreria estandar de Python, conversaciones de function calling, documentacion de Python y prosa tecnica en chino. Los ejemplos se introducen completos para no truncar funciones ni intercambios de herramientas, y la capa de salida tambien se calibra, un paso que llama.cpp omite por defecto. El modelo requiere una build de llama.cpp que reconozca la arquitectura `mellum` (probada en el commit 1579b02).

## Capacidades

- Generacion de texto y respuestas directas sobre codigo, sin preambulo de razonamiento.
- Correccion de errores pequenos y explicacion de fragmentos de codigo.
- Tool calling y function calling, con soporte del chat template propio del modelo (requiere `--jinja` en llama.cpp). Los dos ficheros superaron las 60 comprobaciones funcionales y una llamada de dos turnos.
- Soporte para bucles de herramientas y sub-agentes en flujos multi-paso.
- Capacidades multilingues limitadas: la model card solo declara ingles.
- Contexto largo de hasta 131 072 tokens (probado a 8K y 32K en esta publicacion).
- No se mencionan capacidades de vision ni audio.
- No se menciona un modo de razonamiento extendido; JetBrains remite a Mellum 2.1 Thinking para tareas largas que se beneficien de razonamiento paso a paso.

## Casos de uso

- Asistente de codigo en local para desarrolladores con GPU de consumo: con IQ3_XS cabe en 8 GB de VRAM (6,35 GiB con contexto de 8K) y permite consultas rapidas sobre APIs y fragmentos de codigo sin enviar datos a la nube.
- Autocompletado y correccion de errores en el editor: el modelo responde directamente sin preambulo, lo que reduce la latencia percibida en sugerencias cortas dentro de un IDE o plugin.
- Agentes de codigo con tool calling: integrado mediante llama-server con `--jinja`, puede gestionar bucles de llamadas a herramientas en pipelines de CI/CD para tareas como leer archivos, ejecutar pruebas y proponer parches.
- Sub-agentes en orquestaciones multi-agente: su bajo coste por token (2,5B activos) y su velocidad (212 tokens/s en IQ3_XS sobre A40) lo hacen adecuado como trabajador rapido dentro de un sistema mayor.
- Servidor local compatible con la API de OpenAI: llama-server expone un endpoint OpenAI-compatible en `http://localhost:8080`, lo que permite sustituir llamadas a APIs externas en prototipos y herramientas internas.
- Documentacion tecnica y explicacion de codigo: con contexto de 32K puede procesar modulos completos y responder preguntas sobre su funcionamiento, aunque el rendimiento en prosa es ligeramente inferior al de la cuantizacion oficial de JetBrains en Q6_K.
- Despliegue en Macs con memoria unificada: Q6_K funciona en 16 GB (10,67 GiB con contexto de 8K) y ofrece 53 tokens/s en un Apple M5, util para desarrollo en portatil sin GPU dedicada.

## Benchmarks y rendimiento

La model card de la cuantizacion reporta divergencia KL media frente al modelo original en precision completa (menor es mejor), sobre 508 tokens de codigo y 508 tokens de prosa:

| Cuantizacion | Referencia | Muestra | Esta publicacion | Otro GGUF | Diferencia |
|---|---|---:|---:|---:|---|
| IQ3_XS | bartowski IQ3_XS | Codigo | 0,0741 | 0,0830 | 10,7 % mejor |
| IQ3_XS | bartowski IQ3_XS | Prosa | 0,3051 | 0,3164 | 3,6 % mejor |
| Q6_K | JetBrains Q6_K | Codigo | 0,0093 | 0,0146 | 36,2 % mejor |
| Q6_K | JetBrains Q6_K | Prosa | 0,0634 | 0,0596 | 6,3 % peor |

Coincidencia del siguiente token con el modelo original en la muestra de codigo: 97,8 % para Q6_K (igual que el GGUF sin cuantizar) y 95,3 % para IQ3_XS.

Rendimiento de generacion (contexto de 8K):

| Fichero | Memoria con 8K | Memoria con 32K | NVIDIA A40 | Apple M5 |
|---|---:|---:|---:|---:|
| IQ3_XS | 6,35 GiB | 6,71 GiB | 212 tokens/s | 67 tokens/s |
| Q6_K | 10,67 GiB | 11,03 GiB | 173 tokens/s | 53 tokens/s |

Para el modelo en precision completa, JetBrains reporta 89,1 % en HumanEval+ y 40,4 % en SWE-bench Verified segun la model card citada. No se han publicado en la informacion disponible resultados de benchmarks completos (MMLU, GSM8K u otros) para estas cuantizaciones concretas.

## Requisitos de hardware

- VRAM estimada: IQ3_XS requiere 6,35 GiB con contexto de 8K y 6,71 GiB con 32K; Q6_K requiere 10,67 GiB con 8K y 11,03 GiB con 32K.
- GPUs recomendadas: NVIDIA A40 para servidor; IQ3_XS esta pensado para GPUs de 8 GB y Q6_K para GPUs de 16 GB.
- Compatibilidad con GPU de consumo: IQ3_XS cabe en tarjetas de 8 GB; en un Mac de 8 GB el autor advierte que es un ajuste muy justo (6,2 GiB en contexto de 8K sobre un M5 de 24 GB dejaria menos de 2 GiB para el sistema).
- Macs: Q6_K funciona en equipos con 16 GB de memoria unificada; velocidades medidas de 67 tokens/s (IQ3_XS) y 53 tokens/s (Q6_K) en Apple M5.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli), con builds que soporten la arquitectura `mellum`. Ollama y LM Studio deberian encontrar los ficheros, pero solo llama.cpp fue probado en esta publicacion.
- Parametros de muestreo recomendados por JetBrains: `--temp 0.6 --top-p 0.95 --top-k 20`.
- Throughput medido: 212 tokens/s (IQ3_XS) y 173 tokens/s (Q6_K) en NVIDIA A40 con contexto de 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---:|---:|---|---|---|
| Mellum2.1-12B-A2.5B-Instruct-Consumer-GGUF (IQ3_XS / Q6_K) | 12,1B | 2,5B | 131 072 | Apache 2.0 | GGUF | Cuantizacion con calibracion en codigo; tool calling verificado |
| Mellum2.1-12B-A2.5B-Instruct (JetBrains, Q6_K oficial) | 12,1B | 2,5B | 131 072 | Apache 2.0 | GGUF | Referencia de cuantizacion oficial; peor divergencia en codigo que esta publicacion |
| Mellum2.1-12B-A2.5B-Instruct (precision completa) | 12,1B | 2,5B | 131 072 | Apache 2.0 | safetensors | Modelo original; 89,1 % HumanEval+, 40,4 % SWE-bench Verified |
| Mellum2.1-12B-A2.5B-Thinking | no disponible | no disponible | no disponible | no disponible | no disponible | Variante recomendada por JetBrains para tareas largas con razonamiento paso a paso |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card declara unicamente soporte de ingles; el rendimiento en castellano no esta documentado.
- La calibracion incluye prosa tecnica en chino, pero el modelo no declara soporte de chino ni de otros idiomas.
- Las mediciones de divergencia se basan en una muestra pequena (508 tokens de codigo y 508 de prosa), por lo que el autor advierte que deben interpretarse como una direccion y no como una garantia.
- Q6_K es ligeramente peor que el Q6_K oficial de JetBrains en prosa (6,3 % mas de divergencia), aunque mejor en codigo.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Requiere una build de llama.cpp que reconozca la arquitectura `mellum`; versiones antiguas no cargaran los ficheros.
- El tool calling depende del chat template del modelo; es necesario usar `--jinja` en llama.cpp.
- En Macs de 8 GB, IQ3_XS deja muy poca memoria libre para el sistema operativo.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base de JetBrains antes de un despliegue comercial.
- Para tareas largas y dificiles que requieran razonamiento paso a paso, JetBrains recomienda la variante Thinking en lugar de esta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Gaym/Mellum2.1-12B-A2.5B-Instruct-Consumer-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct
- Variante Thinking: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Benchmarks completos de la cuantizacion: https://huggingface.co/Gaym/Mellum2.1-12B-A2.5B-Instruct-Consumer-GGUF/blob/main/BENCHMARKS.md
- Resultados crudos de verificacion: https://huggingface.co/Gaym/Mellum2.1-12B-A2.5B-Instruct-Consumer-GGUF/blob/main/evidence/verification.json
- Directorio de evidencia (receta, calibracion, logs): https://huggingface.co/Gaym/Mellum2.1-12B-A2.5B-Instruct-Consumer-GGUF/tree/main/evidence
- Commit de llama.cpp probado: https://github.com/ggml-org/llama.cpp/tree/1579b02545274244eb159d204218d8dfab37baf0
