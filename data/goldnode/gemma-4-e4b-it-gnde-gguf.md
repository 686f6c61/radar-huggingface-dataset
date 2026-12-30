# goldnode/gemma-4-E4B-it-gnde-GGUF

## Resumen

Gemma 4 E4B (it) en formato GGUF cuantizado por el usuario goldnode bajo el prefijo "gnde". Se trata de una cuantizacion alternativa del modelo instructivo google/gemma-4-E4B-it, disenada para ajustarse a tarjetas graficas de gama baja (4 GB y 6 GB) con una fidelidad al modelo original superior a la de las cuantizaciones estandar del mismo nombre. El autor emplea matrices de importancia (imatrix) y una seleccion de formatos por tensor medida empiricamente, en lugar de las reglas fijas habituales de llama.cpp.

El resultado son dos ficheros: un IQ3_XXS de 3,33 GB que conserva el 90,5% de coincidencia de siguiente token con el modelo original (frente al 81,3% del IQ3_XXS estandar, que ademas pesa 0,7 GB mas) y un Q4_K_M de 5,31 GB con un 97,4% de coincidencia (frente al 92,7% del Q4_K_M estandar). La divergencia KL media baja de 0,310 a 0,082 en el caso IQ3_XXS y de 0,052 a 0,0066 en el Q4_K_M.

El modelo base tiene 7.518.069.290 parametros y se distribuye bajo licencia Apache 2.0 con enlace a la licencia de Gemma 4 de Google. Es relevante ahora porque permite ejecutar un modelo de 7,5B parametros en equipos sin GPU dedicada o con GPUs de 4-6 GB, manteniendo una calidad cercana al original, algo que las cuantizaciones estandar no logran a esos tamanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E4B-it; familia Gemma 4) |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE; la variante MoE de la familia es 26B-A4B) |
| Longitud de contexto | no disponible (las mediciones del autor se realizan a 8k de contexto) |
| Tipos de cuantizacion | IQ3_XXS (3,33 GB) y Q4_K_M (5,31 GB), generados con imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E4B-it, un modelo de 7,5B parametros de la familia Gemma 4 de Google en su variante instructiva. Los metadatos de este repositorio no detallan la arquitectura interna (tipo de atencion, capas, dimensiones) ni los datos de entrenamiento, por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion de esta publicacion no reside en el modelo base sino en el proceso de cuantizacion. El autor utiliza una matriz de importancia (incluida en el repo como gemma-4-E4B-it-gnde.imatrix.gguf) que indica que numeros pesan mas, y elige los formatos por tensor mediante medicion sobre el propio modelo en lugar de aplicar las reglas fijas estandar. Por ejemplo, en el Q4_K_M se asignan formatos distintos a q_proj, k_proj, o_proj, gate_proj y up_proj en los bloques iniciales (range(0, 5)), dejando Q6_K en el resto. La validacion se hizo frente al modelo a precision completa sobre 120 conversaciones generadas por el propio modelo, con ventanas de 512 tokens, midiendo divergencia KL media y coincidencia del siguiente token. El paquete tenspile permite reproducir el proceso sin PyTorch ni GPU.

## Capacidades

- Generacion de texto conversacional (etiqueta conversational; modelo instructivo "it").
- Codigo, razonamiento y matematicas: no hay informacion especifica sobre estas capacidades en el repositorio.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan listados).
- Capacidades especiales (vision, audio, modo de razonamiento): no disponible.
- Ejecucion local en llama.cpp, LM Studio, Ollama y tensrun mediante ficheros GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.

## Casos de uso

- Asistente conversacional en portatiles sin GPU: el fichero IQ3_XXS de 3,33 GB funciona en CPU pura a unos 11 tokens por segundo en un i7-10700K de 8 hilos, suficiente para chat interactivo sin acelerador dedicado.
- Chat local en tarjetas de 4 GB: el IQ3_XXS ocupa 2,7 GB a contexto de 8k, dejando aproximadamente 1 GB para el escritorio, por lo que es el fichero recomendado para GPUs de 4 GB con velocidad de ~133 tokens/s.
- Despliegue en tarjetas de 6-8 GB con mayor fidelidad: el Q4_K_M alcanza 92 tokens/s en una RTX 5060 Ti usando 4,0 GB a 8k de contexto y conserva el 97,4% de coincidencia con el original.
- Prototipos y pruebas de prompt en maquina de desarrollo: la familia gnde incluye versiones E2B, E4B, 12B y 26B-A4B que permiten migrar la misma aplicacion entre tamanos segun el hardware disponible.
- Servicios de generacion de texto en produccion con requisitos de contexto moderados (hasta 8k): mediante llama-server (-hf goldnode/gemma-4-E4B-it-gnde-GGUF:Q4_K_M) en infraestructura de gama media.
- Reproduccion de la cuantizacion para casos internos: con tenspile y la imatrix publicada se puede generar una mezcla de formatos a medida (por ejemplo, priorizando ciertas proyecciones) sin GPU ni PyTorch.
- Evaluacion comparativa de cuantizaciones: la tabla de divergencia KL y coincidencia de siguiente token del repositorio sirve como referencia objetiva frente a cuantizaciones estandar para decidir compromisos tamano/calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de calidad publicados son metricas de fidelidad de la cuantizacion frente al modelo original, medidas en llama.cpp y tensrun:

| Fichero | Tamano | Divergencia KL media | Mismo siguiente token | Fichero estandar | Tamano | Divergencia KL media | Mismo siguiente token |
|---|---|---|---|---|---|---|---|
| gnde IQ3_XXS | 3,33 GB | 0,082 | 90,5% | IQ3_XXS | 4,01 GB | 0,310 | 81,3% |
| gnde Q4_K_M | 5,31 GB | 0,0066 | 97,4% | Q4_K_M | 5,33 GB | 0,052 | 92,7% |

Rendimiento medido por el autor:

| Fichero | Tokens/s sin GPU (i7-10700K, 8 hilos) | Tokens/s con GPU (RTX 5060 Ti) | Memoria GPU a 8k de contexto |
|---|---|---|---|
| IQ3_XXS | 11 | 133 | 2,7 GB (tensrun: 2,8 GB) |
| Q4_K_M | 8 | 92 | 4,0 GB (tensrun: 4,2 GB) |

## Requisitos de hardware

- VRAM estimada: 2,7 GB para IQ3_XXS y 4,0 GB para Q4_K_M a contexto de 8k (medido en llama.cpp con unidades de tarjeta, es decir, GiB).
- GPUs recomendadas por el autor: 4 GB para IQ3_XXS; 6 GB u 8 GB para Q4_K_M (el Q4_K_M cabe con holgura en una RTX 5060 Ti de 8 GB o superior).
- Cabe en GPU de consumo: si, en tarjetas de 4, 6 y 8 GB; una RTX 4090 o 5090 ejecutaria Q4_K_M con memoria muy sobrada, aunque no hay mediciones publicadas para esas tarjetas.
- Tambien funciona en CPU pura (11 tokens/s en IQ3_XXS, 8 tokens/s en Q4_K_M sobre un i7-10700K).
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama y tensrun; cualquier programa que lea GGUF.
- Latencia y throughput: 133 tokens/s (IQ3_XXS) y 92 tokens/s (Q4_K_M) en RTX 5060 Ti; 11 y 8 tokens/s respectivamente en CPU, medidos al redactar respuestas en llama.cpp.
- Nota de configuracion: sin etiqueta, los programas eligen Q4_K_M; en tarjeta de 4 GB hay que pedir explicitamente la etiqueta :IQ3_XXS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it gnde IQ3_XXS | 7,5B | no disponible (8k medido) | 0,082 KL / 90,5% coincidencia, 3,33 GB | Apache 2.0 | HF (goldnode) |
| gemma-4-E4B-it estandar IQ3_XXS | 7,5B | no disponible (8k medido) | 0,310 KL / 81,3% coincidencia, 4,01 GB | Apache 2.0 | otros publicadores |
| gemma-4-E4B-it gnde Q4_K_M | 7,5B | no disponible (8k medido) | 0,0066 KL / 97,4% coincidencia, 5,31 GB | Apache 2.0 | HF (goldnode) |
| gemma-4-E4B-it estandar Q4_K_M | 7,5B | no disponible (8k medido) | 0,052 KL / 92,7% coincidencia, 5,33 GB | Apache 2.0 | otros publicadores |
| gemma-4-E2B-it gnde | no disponible | no disponible | no disponible | Apache 2.0 | HF (goldnode) |
| gemma-4-12B-it gnde | no disponible | no disponible | no disponible | Apache 2.0 | HF (goldnode) |
| gemma-4-26B-A4B-it gnde (MoE) | no disponible | no disponible | no disponible | Apache 2.0 | HF (goldnode) |

Las variantes E2B, 12B y 26B-A4B pertenecen a la misma familia gnde del mismo autor; el repositorio indica que E2B es mas rapido y E4B mas capaz en tarjetas de 4 GB, y que 12B y 26B-A4B son mas capaces a partir de 8 y 12 GB respectivamente.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion sobre sesgos en la ficha del repositorio.
- Riesgo de alucinacion: el modelo base es de 7,5B parametros y no se publican benchmarks de tarea; en uso real debe validarse la salida. Las cuantizaciones agresivas (IQ3_XXS) conservan solo el 90,5% de coincidencia con el siguiente token del original, por lo que pueden degradar tareas sensibles.
- Contexto: las mediciones y recomendaciones del autor se hacen a 8k de tokens; no se indica la longitud maxima real del modelo base. En tarjeta de 4 GB, el IQ3_XXS deja aproximadamente 1 GB libre a 8k, por lo que no es prudente superar ese contexto.
- Idiomas: no hay lista de idiomas publicada; no debe asumirse soporte multilingue sin verificar con el modelo base.
- Licencia: Apache 2.0 con enlace a la licencia de Gemma 4 de Google; deben revisarse las condiciones de dicho enlace para uso comercial.
- Reputacion del publicador: el repo tiene 0 likes y 2600 descargas, y las mediciones de calidad proceden del propio autor, no de una evaluacion independiente.
- No se publican cuantizaciones estandar Q8_0, Q6_K, etc. en este repo; solo los dos ficheros gnde, lo que limita la comparacion interna.
- El procedimiento de cuantizacion depende de la imatrix publicada y de una validacion sobre 120 conversaciones; su generalizacion a otros dominios no esta garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-E4B-it-gnde-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Versiones gnde relacionadas: https://huggingface.co/goldnode/gemma-4-E2B-it-gnde-GGUF , https://huggingface.co/goldnode/gemma-4-12B-it-gnde-GGUF , https://huggingface.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF
- Herramienta de ejecucion tensrun: https://github.com/goldnode/tensrun
- Herramienta de cuantizacion tenspile: https://github.com/tenslib/tenspile-python
