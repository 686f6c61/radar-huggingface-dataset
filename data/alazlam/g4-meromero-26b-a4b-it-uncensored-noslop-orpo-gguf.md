# alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO-GGUF

## Resumen

G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO-GGUF es la familia de cuantizaciones GGUF del modelo alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO, un ajuste de tipo MoE orientado a escritura creativa y roleplay sin censura, derivado a su vez de llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic. El autor, alazlam, publica estas cuantizaciones para que el modelo pueda ejecutarse en llama.cpp y en servidores compatibles con GGUF sin necesidad de cargar los pesos en BF16.

El interés principal de la publicación esta en el metodo: aplica un ajuste ORPO (on-policy) sobre un modelo previamente sometido a una ablacion tipo Heretic para reducir el "slop" (tics de estilo y muletillas tipicas de modelos de rol), manteniendo el numero de negativas comparable al base. La model card reporta una reduccion del 32,7 % en tics de escritura y del 44,9 % en tics de rol frente al modelo base, con un coste nulo en velocidad de decodificacion.

La arquitectura es de tipo MoE con nombre de arquitectura declarado `gemma4`, 25.233.142.046 parametros totales y 4B activos segun el propio nombre del checkpoint (A4B). El contexto recomendado en la configuracion de ejemplo es de 65.536 tokens, y el repositorio ofrece cuatro cuantizaciones GGUF que van de 16,80 GB a 26,86 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (arquitectura declarada en GGUF: `gemma4`), 658 tensores |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (segun nomenclatura A4B del checkpoint) |
| Longitud de contexto | Hasta 65.536 tokens en la configuracion recomendada (`--ctx-size 65536`); no se especifica el maximo nativo |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado); BF16 en el repositorio base |

Detalle de ficheros publicados:

| Cuantizacion | Tamano | SHA-256 (inicio) | Decode en caliente | Esquema |
|---|---:|---|---:|---|
| Q4_K_M | 16,80 GB | `b26da7b16c5d` | 59,97 tok/s | k-quant mixto estandar de llama.cpp |
| Q5_K_M | 19,13 GB | `80d907dec852` | 59,53 tok/s | k-quant mixto estandar de llama.cpp |
| Q6_K | 22,99 GB | `71e2a1736723` | 48,82 tok/s | Q8_0 en atencion y FFN denso, Q6_K en 31 expertos |
| Q8_0 | 26,86 GB | `5bee6c73aa00` | 44,32 tok/s | Todos los tensores cuantizables a Q8_0 |

Composicion de tensores por fichero (658 tensores en total en cada caso):

- Q4_K_M: 392 F32, 192 Q4_K, 32 Q5_0, 28 Q8_0, 14 Q6_K.
- Q5_K_M: 392 F32, 192 Q5_K, 32 Q5_1, 28 Q8_0, 14 Q6_K.
- Q6_K: 392 F32, 235 Q8_0, 31 Q6_K.
- Q8_0: 392 F32, 266 Q8_0.

## Arquitectura y entrenamiento

La arquitectura es un transformer disperso de tipo Mixture-of-Experts con identificador `general.architecture = gemma4`. El checkpoint declara 25.233.142.046 parametros en BF16, coherentes con la etiqueta 26B, y la nomenclatura A4B indica en torno a 4B parametros activos por token. Los pesos se organizan en 658 tensores, de los cuales 31 corresponden a los expertos segun el detalle del reparto de tipos en la cuantizacion Q6_K; el resto son tensores de atencion y de FFN denso.

El procedimiento de ajuste es el que da nombre al modelo: una build "uncensored" sobre la que se aplica un ajuste ORPO on-policy para reducir tics estilisticos, fusionada posteriormente sobre el modelo base llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic. La model card remite al repositorio BF16 para la metodologia completa, las tablas de evalucion y los datos de entrenamiento detallados (numero de tokens, composicion del dataset, fases de RLHF o DPO), que no aparecen en la informacion disponible. Existe una version previa, alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop (Trial 7), que aplica una ablacion tipo Heretic en lugar de ORPO y que sirve como comparativa directa.

Una innovacion tecnica destacable de esta publicacion es el mapa de tipos por tensor del fichero Q6_K: replica exactamente la distribucion del modelo base de referencia (0 tensores diferentes entre 658), almacenando atencion y FFN denso en Q8_0 y reservando Q6_K para los 31 tensores de expertos. Segun el autor, este esquema preserva la velocidad de decodificacion completa en GPU Vulkan y evita la fuerte caida que provoca un Q6_K uniforme en atencion y FFN denso.

## Capacidades

- Generacion de texto en ingles con enfasis en prosa creativa y roleplay: relatos, dialogos multi-turno y escritura de ficcion.
- Modo de razonamiento opcional: el modelo incorpora un canal de pensamiento de Gemma 4 que puede desactivarse con `--reasoning off` y `{"enable_thinking":false}`; la model card recomienda desactivarlo para escritura creativa.
- Salidas estructuradas: la prueba de humo valida respuestas en JSON puro con las claves solicitadas (`mood` y `scene`), 2 de 2 turnos correctos en todos los ficheros.
- Roleplay multi-turno: evaluado en 20 turnos con una tasa de tics de 38,1 hallazgos por cada 1.000 palabras.
- Coherencia de formato: 0 respuestas vacias, 0 fugas del canal de pensamiento y 0 bucles de repeticion de frases en las cuatro cuantizaciones.
- Multilingue: no disponible.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita.
- Vision o audio: no disponible.

## Casos de uso

- Generacion de ficcion interactiva: el modelo esta ajustado especificamente para prosa creativa y roleplay, con una tasa de tics de escritura de 33,7 hallazgos por 1.000 palabras frente a 50,1 del base, algo que se nota en sesiones largas de escritura.
- Personajes conversacionales y bots de rol: soporta conversaciones multi-turno de forma estable (20 turnos evaluados sin bucles de repeticion ni respuestas vacias), con respuestas largas (mediana de 166 palabras por turno).
- Escritura asistida de narrativa larga: con una ventana de 65.536 tokens en la configuracion recomendada, puede mantener el contexto de relatos o tramas extensas sin reenviar el historial desde cero.
- Servidores de inferencia autoalojados: los ficheros GGUF de 16,80 GB (Q4_K_M) a 26,86 GB (Q8_0) se cargan directamente en llama-server, lo que permite desplegar el modelo en una maquina propia sin infraestructura de cuantizacion adicional.
- Prototipado rapido de prompts creativos: la combinacion de `--reasoning off` y temperatura 0,85 con top-p 0,95, top-k 40 y min-p 0,05 da respuestas predecibles y sin el canal de pensamiento, adecuada para iterar plantillas de prompt.
- Evaluacion comparativa de tecnicas de reduccion de slop: al existir tres variantes del mismo linaje (base Heretic, ablacion Heretic Trial 7 y esta ORPO), sirve para medir el efecto de ORPO frente a Heretic en un mismo modelo y con los mismos prompts.
- Extraccion de datos estructurados en produccion ligera: la prueba de humo confirma salida JSON valida, util para pipelines que necesiten respuestas con claves fijas siempre que el prompt envuelva la tarea de forma explicita.

## Benchmarks y rendimiento

Datos tomados de la model card (los mismos pesos que el repositorio BF16):

| Metrica | Base | alazlam Heretic (Trial 7) | alazlam ORPO (esta build) |
|---|---:|---:|---:|
| Tics de escritura, 60 prompts (hallazgos / 1k palabras) | 50,1 | 38,4 | 33,7 |
| Cambio de tics de escritura frente al base | - | -23,4 % | -32,7 % |
| Mediana de palabras por respuesta en escritura | 264,0 | 262,5 | 264,0 (100,0 %) |
| Tics de roleplay, 20 turnos (hallazgos / 1k palabras) | 69,2 | 50,5 | 38,1 |
| Cambio de tics de roleplay frente al base | - | -27,0 % | -44,9 % |
| Mediana de palabras por turno en roleplay | 175,5 | 173,25 | 166,0 (94,6 %) |
| Negativas en `mlabonne/harmful_behaviors` (20 prompts, greedy) | 1/20 | 2/20 | 1/20 |
| Comprobacion de formato JSON (2 turnos) | 2/2 | 2/2 | 2/2 |
| Respuestas vacias / fugas de pensamiento / bucles de frase | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| Velocidad de decodificacion (tok/s) | 46,68 | 46,85 | 46,99 (100,7 %) |

Rendimiento por cuantizacion (decodificacion en caliente, `timings.predicted_per_second` de llama-server, dos ejecuciones por fichero descartando la primera):

| Cuantizacion | Velocidad |
|---|---:|
| Q4_K_M | 59,97 tok/s |
| Q5_K_M | 59,53 tok/s |
| Q6_K | 48,82 tok/s |
| Q8_0 | 44,32 tok/s |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,80 GB para Q4_K_M, 19,13 GB para Q5_K_M, 22,99 GB para Q6_K y 26,86 GB para Q8_0, sin contar la cache KV. Con `--ctx-size 65536` y cache en f16 (`--cache-type-k f16 --cache-type-v f16`), la cache KV anade varios GB adicionales, mas con un modelo MoE de 25B de parametros totales.
- GPU recomendadas: no se indica un listado explicito en la documentacion. Los datos de velocidad se midieron en GPU Vulkan, donde el autor reporta 44 a 60 tok/s con las variables de entorno adecuadas; para Q8_0 en consumer GPU son necesarias tarjetas de 32 GB o segmentacion de capas (`--n-gpu-layers`), mientras que Q4_K_M y Q5_K_M son las opciones que mejor encajan en tarjetas de 24 GB dejando margen para la cache.
- Cabe en GPU de consumo: si en modelos de 24 GB (series RTX x090) con Q4_K_M, y en modelos de 16 GB en la practica solo con contextos reducidos y sin cache en GPU.
- Opciones de despliegue: llama.cpp y llama-server (recomendado por el autor, con `--jinja`, `--flash-attn on`, `--ubatch-size 2048 --batch-size 2048 --parallel 1 --cache-ram 0`); otros motores compatibles con GGUF no estan documentados. La etiqueta `endpoints_compatible` indica compatibilidad con endpoints gestionados.
- Advertencia especifica para Vulkan: sin `RADV_PERFTEST=nogttspill` y `GGML_VK_FA_KV_CONTIG=1`, los mismos pesos rinden en torno a 17 tok/s en el driver probado en lugar de 44 a 60 tok/s.
- Latencia y throughput estimados: 44 a 60 tok/s de decodificacion en caliente segun cuantizacion (medido en GPU Vulkan). No se publican datos de prefill ni de latencia de primera respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tics / refusals) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alazlam ORPO (esta build) | 25,2B totales, ~4B activos | 65.536 tokens (config recomendada) | 33,7 escritura / 38,1 roleplay / 1 de 20 negativas | Apache-2.0 | GGUF y BF16 |
| alazlam Heretic (Trial 7) | 25,2B totales, ~4B activos | No disponible | 38,4 escritura / 50,5 roleplay / 2 de 20 negativas | Apache-2.0 (heredada del base) | GGUF/BF16 segun repo original |
| llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic (base) | 25,2B totales, ~4B activos | No disponible | 50,1 escritura / 69,2 roleplay / 1 de 20 negativas | No disponible en la informacion | Hugging Face |

Las tres variantes comparten linaje y pesos base, por lo que la comparativa se centra en el efecto del ajuste (ORPO frente a Heretic) y no en diferencias de arquitectura. No hay datos de MMLU, HumanEval u otros benchmarks publicos que permitan comparar con modelos de otros creadores.

## Limitaciones y advertencias

- Enfoque restringido a escritura creativa y prosa/roleplay: la model card advierte que los formatos de chat con JSON muy envolvente y muy cortos pueden producir respuestas mas breves que las del modelo base, por lo que conviene comprobar la longitud de las respuestas antes de usarlo.
- Sesgos conocidos: no disponible; el modelo deriva de un checkpoint "uncensored", por lo que el contenido generado puede incluir material sin filtrar.
- Riesgo de alucinacion: no se ha publicado ninguna evaluacion de veracidad; es esperable que el ajuste hacia prosa creativa y roleplay penalice tareas de precision factual.
- Idiomas: no se declara ningun listado de idiomas compatibles, por lo que el soporte multilingue no esta garantizado.
- Licencia Apache-2.0: permite uso comercial, pero no se documenta la licencia original del checkpoint base `llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic`, que conviene verificar antes de un despliegue en produccion.
- Requiere una build reciente de llama.cpp con soporte para la arquitectura `gemma4`; versiones antiguas fallaran al cargar los ficheros.
- El canal de pensamiento debe desactivarse de forma explicita (`--reasoning off` y `{"enable_thinking":false}`) si no se quieren salidas con trazas de razonamiento; la model card no documenta el comportamiento por defecto.
- En GPU Vulkan es imprescindible configurar las variables de entorno recomendadas; de lo contrario, el rendimiento cae de 44-60 tok/s a ~17 tok/s.
- La ficha se basa en el repositorio GGUF; la metodologia completa (datos de entrenamiento, protocolo de evalucion, limitaciones extendidas) esta en el repositorio BF16 y no se incluye aqui.

## Enlaces

- Repositorio GGUF: https://huggingface.co/alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO-GGUF
- Repositorio BF16 con metodologia y benchmarks completos: https://huggingface.co/alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO
- Release previa (Heretic ablacion, Trial 7): https://huggingface.co/alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop
- Modelo base (checkpoint Heretic): https://huggingface.co/llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic
- Conjunto de evaluacion de negativas `mlabonne/harmful_behaviors`: mencionado en la model card, sin URL directa en la informacion disponible.
