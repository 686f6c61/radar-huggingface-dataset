# glyd/Qwen3.5-4B-kestrel

## Resumen

Qwen3.5-4B-kestrel es una cuantizacion de 6,5 bits por peso del modelo Qwen/Qwen3.5-4B, publicada por el usuario glyd bajo licencia Apache-2.0. Se trata de un checkpoint "lossy" (con perdida) generado una sola vez a partir de los pesos bf16 originales, que reduce el tamano de descarga de 8,4 GB a 3,4 GB (un 59% menos) manteniendo una divergencia KL de 0,00883 frente al modelo original, medida sobre WikiText-2. El modelo base es un transformer de Qwen con 4.205.751.296 parametros declarados por el autor (3.422.193.049 segun los safetensors del repo).

La relevancia de esta ficha es practica: permite ejecutar un modelo de la familia Qwen3.5 de ~4B parametros en GPUs de consumo con contextos de hasta 32k tokens, a velocidades de 201 tok/s en una RTX 4090. Sin embargo, el checkpoint solo funciona con el motor propietario de Glyd (version 0.33.0 o superior), no con vLLM ni transformers, lo que limita su portabilidad. Ademas, la parte de vision del modelo original no esta incluida: es un modelo exclusivamente de texto.

La ficha se basa unicamente en la model card y los metadatos del repositorio de Hugging Face; no se dispone de informacion sobre el dataset de entrenamiento original, los idiomas soportados ni resultados de benchmarks estandar, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 declarados por el autor; 3.422.193.049 segun safetensors |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k tokens (soportado en RTX 4090, L40S y RTX A6000) |
| Tipos de cuantizacion | 6,5 bits por peso (checkpoint "kestrel", ~8-bit segun etiqueta del Hub) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria glyd) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-4B es un transformer de la familia Qwen3.5, pero la model card no detalla su arquitectura interna (atencion, capas, cabezas), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo unico documentado es el proceso de cuantizacion: los pesos bf16 originales (commit 851bf6e8) se cuantizaron una sola vez a aproximadamente 6,5 bits por peso, produciendo un checkpoint de 3,4 GB con una divergencia KL de 0,00883 frente al bf16 sobre WikiText-2. El autor aclara que la etiqueta "8-bit precision" del Hub cuenta bytes empaquetados y no refleja la precision real por peso.

La innovacion tecnica destacable no esta en el modelo sino en el formato: Glyd ofrece distintos niveles de cuantizacion ("kestrel" y "swift") con distintos compromisos entre tamano, velocidad y fidelidad. El nivel "swift" ocupa 2,9 GB (65% menos que bf16), tiene una KL de 0,0252 y alcanza 227 tok/s en RTX 4090, mientras que "kestrel" prioriza la fidelidad (KL 0,00883) a costa de tamano y velocidad (201 tok/s). No se documentan tecnicas de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5-4B, aunque no se documentan resultados especificos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no se listan en el repo).
- Vision: no incluida; el autor indica explicitamente que la parte de vision del modelo original no forma parte de este checkpoint.
- Contexto largo: soporta hasta 32k tokens en las GPUs probadas por el autor.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno con hasta 32k tokens de contexto en una unica GPU de consumo, lo que permite mantener historiales largos sin truncar en aplicaciones de escritorio o prototipos.
- Generacion de texto en estaciones de trabajo con RTX 4090: con 201 tok/s y 4,6 GB de memoria a 4k de contexto, es viable para herramientas de escritura asistida, resumen y reescritura en local sin depender de la nube.
- Procesamiento de documentos largos: el soporte de 32k tokens permite resumir o extraer informacion de contratos, informes o articulos que no caben en ventanas de 4k-8k.
- Prototipado rapido de aplicaciones de IA: al ocupar solo 3,4 GB en disco y 4,5-4,7 GB de VRAM, se puede desplegar en un solo servidor L40S o A6000 para entornos de desarrollo y pruebas.
- Investigacion sobre cuantizacion: el checkpoint es util como caso de estudio de cuantizacion de 6,5 bits con metrica KL documentada, para comparar fidelidad frente a otros esquemas (por ejemplo, el nivel "swift" del mismo autor).
- Generacion de codigo en local: aunque no hay benchmarks publicados, el modelo base Qwen3.5-4B esta orientado a tareas de codigo; el checkpoint permite ejecutarlo en una GPU de consumo para autocompletado o generacion de fragmentos en editores.
- Chatbot de atencion al cliente con contexto medio: para conversaciones de hasta 32k tokens en hardware modesto, siempre que se acepte la dependencia del motor Glyd y la ausencia de vision.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si documenta metricas de fidelidad y velocidad de la cuantizacion:

| Metrica | bf16 (original) | kestrel (este repo) | swift (alternativa) |
|---|---|---|---|
| Tamano | 8,4 GB | 3,4 GB | 2,9 GB |
| Reduccion vs bf16 | – | 59% | 65% |
| KL vs bf16 (WikiText-2) | 0 | 0,00883 | 0,0252 |
| Tokens/s en RTX 4090 | no disponible | 201 | 227 |

Rendimiento por GPU (medido el 2026-10-09 con glyd 0.29.4, contexto de 4k):

| GPU | Tokens/s | Primer token | Memoria a 4k | Contexto 32k |
|---|---|---|---|---|
| RTX 4090 | 201 | 103 ms | 4,6 GB | si |
| L40S | 162 | 85 ms | 4,7 GB | si |
| RTX A6000 | 148 | 134 ms | 4,5 GB | si |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4,5-4,7 GB a 4k de contexto; el autor confirma que cabe un contexto de 32k en RTX 4090, L40S y RTX A6000.
- GPUs recomendadas: RTX 4090 (201 tok/s), L40S (162 tok/s), RTX A6000 (148 tok/s).
- Cabe en GPU de consumo: si, en RTX 4090 (y presumiblemente en otras GPUs con 8 GB o mas de VRAM, aunque no se documenta).
- Opciones de despliegue: exclusivamente el motor Glyd (`glyd run`), version 0.33.0 o superior, sobre Linux con GPU NVIDIA y driver 580 o superior. No es compatible con vLLM ni con transformers.
- Latencia y throughput: primer token entre 85 y 134 ms segun GPU; throughput de 148 a 201 tok/s en contexto de 4k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3.5-4B-kestrel (este) | ~4,2B (3,4B en safetensors) | 32k | 3,4 GB | Apache-2.0 | Solo motor Glyd |
| Qwen3.5-4B-swift (mismo autor) | ~4,2B | 32k | 2,9 GB | Apache-2.0 | Solo motor Glyd |
| Qwen/Qwen3.5-4B (bf16 original) | ~4,2B | no disponible | 8,4 GB | Apache-2.0 | Ecosistema estandar (vLLM, transformers, etc.) |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento real frente a otros modelos de ~4B parametros. La comparativa se limita a tamano, contexto y opciones de despliegue.

## Limitaciones y advertencias

- Cuantizacion con perdida: la divergencia KL de 0,00883 frente a bf16 implica que las probabilidades del siguiente token se desvian del modelo original; puede degradar tareas sensibles a la precision.
- Dependencia de un motor propietario: solo funciona con Glyd (Linux, GPU NVIDIA, driver 580+). No es compatible con vLLM ni transformers, lo que dificulta su integracion en pipelines existentes.
- Sin vision: la parte multimodal del modelo base no esta incluida; solo procesa texto.
- Idiomas no documentados: no se puede confirmar el soporte multilingue ni la calidad en castellano.
- Sin benchmarks de calidad publicados: no hay datos de MMLU, HumanEval ni GSM8K, por lo que el rendimiento real en tareas especificas es desconocido.
- Riesgo de alucinacion: inherente a los modelos de ~4B parametros; no se documentan mitigaciones.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- Licencia Apache-2.0: permite uso comercial, pero el motor necesario para ejecutarlo tambien es Apache-2.0, lo que facilita la adopcion aunque no elimina la dependencia tecnica.
- Poca adopcion: 35 descargas y 1 like en el momento de la consulta; el proyecto es muy reciente y no cuenta con validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/glyd/Qwen3.5-4B-kestrel
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Version alternativa "swift": https://huggingface.co/glyd/Qwen3.5-4B-swift
- Repositorio del motor Glyd: https://github.com/surya-koritala/Glyd
- Instalador de Glyd: https://getglyd.com/install.sh
