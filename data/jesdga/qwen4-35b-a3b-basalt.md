# jesdga/Qwen4-35B-A3B-Basalt

## Resumen

Qwen4-35B-A3B-Basalt es un fichero de pesos cuantizado y reempaquetado para el motor de inferencia Basalt, desarrollado por jesdga (Jesús Gulfo). No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint oficial Qwen/Qwen4-35B-A3B de Qwen, pensada para ejecutarse de forma local sobre GPUs NVIDIA Blackwell (sm_120) con una API compatible con OpenAI y Anthropic.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura del identificador. Basalt empaqueta en un único fichero autónomo los pesos, el tokenizador, el protocolo de chat, la torre de visión y el drafter MTP propio del modelo con su vocabulario de borrador.

La relevancia de esta ficha es fundamentalmente práctica: demuestra que un MoE de 35B puede servirse en una sola tarjeta Blackwell de 32 GB, e incluso en una de 16 GB manteniendo en RAM del sistema los expertos que no caben, con decodificación especulativa verificada y una calidad medida frente al BF16 original (KLD de 0,0230 y acuerdo top-1 del 95,19%). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, GDN (gated delta net), expertos compartidos, hyper-connections (4 streams, rango 256), torre de vision y drafter MTP |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`), 8.192 por defecto |
| Tipos de cuantizacion | Expertos enrutados NVFP4; atencion, GDN y expertos compartidos Q6_K con copias int8; router, alpha/beta GDN e indexer BF16; hyper-connections int8; embeddings, cabeza de salida y tabla n-gram Q8_0; drafter MTP Q8_0/BF16 con expertos Q2_0; torre de vision BF16 (normas y sesgos F32) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (modelo base y fichero); motor Basalt MIT |
| Formato de pesos | `.basalt` (fichero unico autocontenido, 45,4 GB / 42,3 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 256 expertos enrutados por capa y top-8 en la seleccion, junto con expertos compartidos. La arquitectura incorpora capas de atencion convencional y GDN (gated delta net), un indexador dedicado y hyper-connections de 4 streams con rango 256. Incluye una torre de vision para procesar imagenes y video, y un drafter MTP (multi-token prediction) propio del modelo que actua como cabecera de decodificacion especulativa.

Este fichero concreto no aporta informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO). Lo que si documenta es el proceso de conversion: los expertos enrutados se redondearon de BF16 a NVFP4 siguiendo la regla de Model Optimizer, mientras que las matrices de atencion, GDN y expertos compartidos se guardaron en Q6_K con copias int8 para los tensor cores. La innovacion tecnica destacable es el empaquetado: un unico fichero con pesos, tokenizador, protocolo de chat, torre de vision y drafter MTP con vocabulario de borrador propio, verificado token a token para que la salida sea la del modelo y no la del borrador. La tabla n-gram por capa se lee desde el SSD.

## Capacidades

- Generacion de texto, conversacion multi-turno y salida estructurada, con modos de decodificacion medidos por separado (conversacion, prosa y structured output).
- Procesamiento de imagenes de hasta 16.384 tokens fusionados y video de hasta 12.288 tokens por defecto, ampliable a 262.144 con `--video-max-tokens`.
- Decodificacion especulativa mediante el drafter MTP del propio modelo, activada por defecto y desactivable con `--spec 0`; los tokens redactados se verifican.
- Soporte de contexto largo de hasta 1.048.576 tokens, con cache KV reducible mediante `--kv int8`.
- Compatibilidad de API con OpenAI y Anthropic, lo que facilita la integracion con clientes existentes.
- Concurrencia de hasta 64 peticiones simultaneas.
- Capacidad de razonamiento extendido (thinking), mencionada de forma indirecta al indicar que el drafter DFlash 2 es mas rapido con thinking activado.
- Soporte opcional de un segundo drafter (DFlash 2 de RadixArk) mediante conversion local y `--drafter dflash2`.

## Casos de uso

- Despliegue local de un asistente conversacional: gracias a los 1.048.576 tokens de contexto y a la API compatible con OpenAI, se puede montar un chatbot multi-turno sobre una sola GPU Blackwell sin depender de servicios en la nube.
- Procesamiento de documentos largos: el contexto de hasta un millon de tokens permite resumir, extraer datos o responder preguntas sobre contratos, informes o bases de codigo extensas en una unica pasada.
- Analisis de imagenes y video: la torre de vision integrada admite hasta 16.384 tokens fusionados por imagen y 262.144 para video, util para inspeccion visual, moderacion de contenido o descripcion automatica de material audiovisual.
- Generacion de salida estructurada (JSON, formularios): el modo structured output alcanza 648 tok/s en RTX 5090, adecuado para pipelines de extraccion de datos y validacion.
- Servicio con alta concurrencia: con 64 peticiones simultaneas y un throughput agregado medido de 1.281 tok/s, encaja en backends de atencion al cliente o herramientas internas de equipo.
- Prototipado en hardware de gama media: en una RTX 5060 Ti de 16 GB, manteniendo en RAM los expertos que no caben (99,5% de expertos enrutados encontrados en VRAM), se obtienen 124-200 tok/s, suficiente para desarrollo y pruebas.
- Integracion en entornos con requisitos de privacidad: al ejecutarse en local con licencia Apache-2.0, permite procesar datos sensibles sin salir de la infraestructura propia.

## Benchmarks y rendimiento

Calidad frente al modelo BF16 original en transformers, evaluacion teacher-forced sobre 28 conversaciones escritas (12.383 tokens de asistente puntuados):

| Metrica | Valor |
|---|---|
| KLD media | 0,0230 ± 0,0028 |
| Acuerdo top-1 | 95,19% |
| Ratio de perplejidad | 1,0015 |

Velocidad en RTX 5090 a 400 W, `--kv int8`, una peticion a la vez, drafter MTP por defecto:

| Prueba | tok/s |
|---|---|
| Lectura de prompt, 16,7K tokens | 16.390 |
| Decodificacion, conversacion | 454 |
| Decodificacion, structured output | 648 |
| Decodificacion, prosa | 396 |

Throughput agregado con peticiones concurrentes: 417 tok/s (1 peticion), 924 (8), 1.278 (32) y 1.281 (64).

RTX 5060 Ti (16 GB) en solitario, expertos sobrantes en RAM: 124 tok/s en conversacion, 200 en structured output y 130 en prosa, con el 99,5% de expertos enrutados en VRAM.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero completo ocupa 45,4 GB (42,3 GiB); en una tarjeta de 32 GB caben todos los expertos, y en una de 16 GB los que no caben se mantienen en RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell (sm_120), con RTX 5090 como referencia medida; RTX 5060 Ti de 16 GB validada como configuracion minima funcional.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) de forma completa y en RTX 5060 Ti (16 GB) con volcado parcial a RAM.
- Opciones de despliegue: motor Basalt (necesaria una build con soporte Qwen4, PR #1263 hasta su publicacion), con API compatible con OpenAI y Anthropic. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; la lectura de prompt alcanza 16.390 tok/s y la decodificacion entre 396 y 648 tok/s en RTX 5090 segun el tipo de salida.
- Almacenamiento: la tabla n-gram por capa se lee desde el SSD, por lo que conviene disponer de almacenamiento rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt | 35B totales, 3B activos | Hasta 1.048.576 | `.basalt` / Basalt | Apache-2.0 | Hugging Face (este repo) |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | No disponible en esta ficha | BF16 / transformers | Apache-2.0 | Hugging Face (oficial) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales, 3B activos | No disponible en esta ficha | No disponible | No disponible | Hugging Face (drafter) |

La comparativa con alternativas de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es una release oficial de Qwen: es una conversion no oficial (cuantizada y reempaquetada) de los pesos originales, distribuida bajo la misma licencia Apache-2.0.
- Requiere una build de Basalt con soporte para Qwen4 (PR #1263 pendiente de publicacion en el momento de la ficha), lo que limita su uso a esa herramienta concreta.
- La cuantizacion NVFP4 de los expertos introduce una divergencia medible frente al BF16 (KLD 0,0230, acuerdo top-1 del 95,19%); en tareas muy sensibles a la precision puede ser preferible el checkpoint original.
- El rendimiento depende fuertemente del hardware: fuera de GPUs Blackwell (sm_120) el motor no esta soportado.
- En tarjetas de 16 GB, el volcado de expertos a RAM penaliza la velocidad y depende del ancho de banda del sistema.
- No se documentan los idiomas soportados ni sesgos conocidos del modelo base.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan evaluaciones de robustez o veracidad en la informacion disponible.
- El drafter DFlash 2 no esta incluido y debe convertirse localmente; su licencia y condiciones no se detallan.
- El uso comercial esta permitido por Apache-2.0, pero conviene verificar las condiciones del modelo base y de las dependencias del motor.

## Enlaces

- Hugging Face: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Pull request de soporte Qwen4: https://github.com/jesdga95/basalt/pull/1263
- Documentacion del modelo en Basalt: https://github.com/jesdga95/basalt/blob/qwen4-35b/docs/models/qwen4-35b-a3b.md
- Sitio web: https://basalt.jgulfo.com
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
