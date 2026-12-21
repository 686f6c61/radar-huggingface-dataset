# kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_S-12.51GB-GGUF

## Resumen

Particle Muse Glimmer 1.5 30B Q3_K_S es una cuantizacion GGUF del modelo base Meta Muse Glimmer 1.5 30B, publicada por Kinetic Forge en Hugging Face. El archivo principal ocupa 12,51 GB y esta pensado para ejecutarse con llama.cpp en equipos con memoria limitada, ya que reduce el uso de memoria frente a la variante Q3_K_M del mismo autor. El modelo base tiene 27.854.794.240 parametros segun los metadatos del Hub, aunque el nombre comercial lo etiqueta como 30B.

La relevancia de esta ficha esta en que ofrece una alternativa cuantizada de bajo consumo para un modelo de 30B, con soporte de contexto de 65.536 tokens en las pruebas del autor y un modo de razonamiento configurable mediante etiquetas think. El autor reporta 13,96 GiB de uso pico de GPU y 96,6 tokens por segundo de decodificacion en una RTX 5090 con contexto de 65.536 tokens, flash attention y caches FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible) |
| Parametros totales | 27.854.794.240 segun metadatos del Hub; nombre comercial 30B |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en las pruebas del autor; el comando de ejemplo usa 8.192 |
| Tipos de cuantizacion | Q3_K_S (12,51 GB) y Q3_K_M (13,68 GB); el archivo Q3_K_S contiene 417 tensores Q3_K, 1 Q6_K y 313 F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, con politica de uso de Meta |
| Formato de pesos | GGUF |
| Libreria | llama.cpp (probado con b12977) |
| Tamano del repo | 26,2 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Relacion con el base | quantized |
| Pipeline | text-generation |
| Etiquetas relevantes | llama.cpp, gguf, muse-glimmer, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. El autor indica que se trata de una cuantizacion directa de la conversion BF16 fijada de Meta Muse Glimmer 1.5 30B mediante llama.cpp b12977, sin fine-tuning. El archivo contiene 417 tensores Q3_K, un tensor Q6_K y 313 tensores en F32.

El modelo base se distribuye con componentes separados para vision y un asistente DFlash, que no estan incluidos en este GGUF. La model card menciona un modo de razonamiento configurable con etiquetas think y el parametro reasoning_effort, con valores como high. No se indican datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, segun el pipeline text-generation y la etiqueta conversational.
- Modo de razonamiento configurable mediante etiquetas think y el parametro reasoning_effort, con valores como high.
- Compatibilidad con la API de llama.cpp en el endpoint /v1, lo que permite integrarlo con clientes compatibles con OpenAI.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling: no se documenta en la model card; el comando de ejemplo indica que las pruebas se hicieron sin herramientas.
- Capacidades de vision: no incluidas en este GGUF; el proyector de vision es un componente separado del modelo base.
- Capacidades de agentes y razonamiento multi-paso: no documentadas de forma especifica, aunque el modo de razonamiento sugiere soporte para cadenas de pensamiento.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con un contexto de hasta 65.536 tokens, lo que permite mantener historiales largos y documentos extensos en memoria en equipos con una GPU de gama alta.
- Generacion de codigo en local: al ejecutarse con llama.cpp y exponer una API compatible con /v1, puede integrarse en editores y pipelines de desarrollo para autocompletado y generacion de scripts sin depender de servicios en la nube.
- Razonamiento asistido con modo think: el parametro reasoning_effort permite activar un modo de razonamiento alto para tareas de analisis, planificacion o resolucion de problemas, a costa de consumir mas tokens de contexto.
- Prototipado de aplicaciones de IA: el endpoint HTTP local de llama-server facilita probar aplicaciones cliente antes de desplegar en infraestructura mayor.
- Procesamiento de documentos largos: con 65.536 tokens de contexto, el modelo puede resumir o responder preguntas sobre documentos extensos en una sola pasada, siempre que la memoria de la GPU lo permita.
- Evaluacion de cuantizaciones: este build es util para comparar calidad y velocidad frente a Q3_K_M e INT4 en un mismo entorno, como hace el autor con pruebas de probabilidad, Python y JSON.
- Despliegue en estaciones de trabajo con una sola GPU: el uso pico de 13,96 GiB en una RTX 5090 lo hace adecuado para entornos de desarrollo con una unica GPU de gama alta.

## Benchmarks y rendimiento

El autor publica resultados de rendimiento en una RTX 5090 con contexto de 65.536 tokens, caches FP16, flash attention, un slot y limite de salida de 10.000 tokens:

| Build | Archivo | Uso pico de GPU | Decodificacion (tok/s) | Tokens de salida | Tiempo para tres peticiones |
|---|---:|---:|---:|---:|---:|
| Q3_K_S | 12,51 GB | 13,96 GiB | 96,6 | 3.017 | 31,5 s |
| Q3_K_M | 13,68 GB | 15,05 GiB | 89,6 | 2.685 | 30,3 s |
| Meta INT4 | 15,69 GB | 16,75 GiB | 80,4 | 2.800 | 35,1 s |

El autor advierte de que se trata de una ejecucion corta para detectar problemas de exportacion y que es demasiado pequena para clasificar precision o predecir velocidad diaria. Los tres builds pasaron las mismas comprobaciones de probabilidad, Python y JSON. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,96 GiB de uso pico de GPU reportado en una RTX 5090 con contexto de 65.536 tokens, incluyendo escritorio y procesos en segundo plano.
- GPU recomendadas: el autor probo en una RTX 5090; no se indican otras GPU recomendadas.
- Cabe en GPU de consumo: si, en GPU de gama alta con al menos 16 GB de VRAM efectivos; el autor no ha probado este build en un Mac de 16 GB.
- Opciones de despliegue: llama.cpp con soporte para Muse Glimmer (probado con b12977), mediante llama-server; tambien es compatible con el endpoint /v1 para clientes API.
- Parametros de ejecucion sugeridos: temperatura 1.0, top-p 0.95, top-k 64, min-p 0, -ngl 999, -fa on, -np 1 y -c 8192 en el ejemplo.
- Latencia y throughput: 96,6 tokens por segundo de decodificacion en RTX 5090 con contexto de 65.536 tokens; el tiempo de tres peticiones fue de 31,5 s incluyendo procesamiento de prompt y generacion, sin contar la carga del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Particle Muse Glimmer 1.5 30B Q3_K_S | 27.854.794.240 | 65.536 en pruebas | 96,6 tok/s en RTX 5090; 13,96 GiB pico | Apache 2.0 | GGUF en Hugging Face |
| Particle Muse Glimmer 1.5 30B Q3_K_M | 27.854.794.240 | 65.536 en pruebas | 89,6 tok/s en RTX 5090; 15,05 GiB pico | Apache 2.0 | GGUF en Hugging Face |
| Muse Glimmer 1.5 30B INT4 de Meta | no disponible | no disponible | 80,4 tok/s en RTX 5090; 16,75 GiB pico | no disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- La cuantizacion Q3_K_S es agresiva y puede degradar la calidad frente al modelo base BF16; el autor no publica una evaluacion de precision.
- La model card advierte de que las pruebas son demasiado cortas para predecir velocidad diaria o clasificar precision.
- El modelo base puede alucinar; no se documentan tasas de alucinacion.
- No se dispone de informacion sobre sesgos conocidos.
- Los idiomas soportados no estan documentados.
- El proyector de vision y el asistente DFlash no estan incluidos y no se han probado con este build.
- La licencia Apache 2.0 se acompania de una politica de uso de Meta que debe revisarse antes de un uso comercial.
- El contexto de 65.536 tokens consume memoria adicional; el autor recomienda dejar espacio para el escritorio y la cache de contexto y no ha probado el build en un Mac de 16 GB.
- El modo de razonamiento consume tokens del mismo contexto que el prompt y la respuesta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_S-12.51GB-GGUF
- Descarga directa del GGUF: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_S-12.51GB-GGUF/resolve/main/Particle-Muse-Glimmer-1.5-30B-Q3_K_S.gguf?download=true
- Variante Q3_K_M: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_M-13.68GB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Conversion BF16 de ggml-org: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF/tree/4d7120d7c9272fb8b6a99856c30d1a551dcbc2aa
- Build INT4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Licencia Apache 2.0: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_S-12.51GB-GGUF/blob/main/LICENSE
- Politica de uso de Meta: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_S-12.51GB-GGUF/blob/main/USAGE_POLICY.md
