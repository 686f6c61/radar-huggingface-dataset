# Enwove/Qwen3.8-27B-flyx

## Resumen

Qwen3.8-27B-flyx es un empaquetado del modelo base Qwen/Qwen3.8-27B realizado por el usuario Enwove para su motor de inferencia local FLYX. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribucion de los pesos del Qwen3.8-27B original en un formato propietario `.flyx` que integra, en un unico fichero, los pesos GGUF cuantizados, la capa MTP (multi-token prediction) del modelo y los drafters necesarios para decodificacion especulativa. El objetivo es ofrecer inferencia rapida y ligera en GPUs de consumo de las series RTX 30, 40 y 50 bajo Windows y Linux.

El modelo base Qwen3.8-27B pertenece a la familia Qwen3 de Alibaba, con 27 mil millones de parametros y una ventana de contexto de hasta 256K tokens segun la model card. La propuesta de valor de este repositorio no reside en el modelo en si, sino en la infraestructura de despliegue: FLYX selecciona automaticamente el tier de cuantizacion adecuado segun la VRAM de la tarjeta, el uso del monitor y la RAM disponible, y aplica decodificacion especulativa con drafters MTP y DFlash2 para acelerar la generacion.

En el momento de la consulta (1 de diciembre de 2026) el repositorio contiene unicamente el README: los ficheros `.flyx` estan en proceso de empaquetado y verificacion en tarjetas reales, y el tier NVFP4 para GPUs de 24 GB o mas aun se esta midiendo. Por tanto, se trata de un artefacto anunciado pero no publicado, con cero descargas y cero likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.8-27B (detalle no disponible en la informacion proporcionada) |
| Parametros totales | 27B (heredados del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K tokens (segun model card); tiers con contexto reducido segun VRAM |
| Tipos de cuantizacion | UD-IQ2_S, UD-IQ3_XXS, UD-IQ3_S, UD-IQ4_XS, NVFP4 (este ultimo en medicion) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.flyx` (contenedor propietario que embebe pesos GGUF, capa MTP y drafters) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer de 27B parametros desarrollado por Qwen (Alibaba). La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica si la arquitectura incorpora innovaciones como attention lineal o mezcla de expertos; los datos disponibles solo confirman el tamano y la ventana de contexto de 256K.

La innovacion tecnica relevante en este repositorio es el contenedor `.flyx`, que agrupa en un solo fichero los pesos GGUF byte a byte, la capa MTP del modelo y los drafters en orden. FLYX utiliza el primer drafter disponible, o el siguiente si proporciona un contexto mas largo, para aplicar decodificacion especulativa. Los drafters mencionados son MTP y DFlash2. El motor selecciona el tier de cuantizacion en funcion de la VRAM, el monitor conectado y la RAM, y por defecto prioriza el contexto mas largo, con una opcion `--prefer quality` para obtener el mejor tier que alcance 32K.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.8-27B (capacidades especificas no detalladas en la informacion proporcionada).
- Decodificacion especulativa acelerada mediante drafters MTP y DFlash2 integrados en el contenedor.
- Seleccion automatica de tier de cuantizacion segun hardware (VRAM, monitor, RAM).
- Soporte de contexto largo de hasta 256K tokens en los tiers adecuados.
- Ejecucion local en GPUs NVIDIA RTX serie 30, 40 y 50 bajo Windows y Linux.
- Soporte de tool calling, function calling, agentes o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: un desarrollador con una RTX 5070 Ti de 16 GB puede ejecutar el tier UD-IQ4_XS con 225K de contexto o el UD-IQ3_S con 256K, sin necesidad de infraestructura cloud.
- Asistentes de codigo en local: el contexto largo de hasta 256K permite cargar repositorios completos o ficheros extensos en la ventana del modelo para tareas de refactorizacion y explicacion de codigo.
- Procesamiento de documentos largos: informes, contratos o transcripciones que superan los 100K tokens pueden analizarse en una sola pasada con los tiers de contexto extendido.
- Servidores dedicados sin escritorio: en una maquina Linux sin entorno grafico, FLYX puede usar toda la VRAM de la tarjeta, lo que permite seleccionar tiers de mayor calidad (por ejemplo UD-IQ4_XS en 16 GB dedicados).
- Prototipado rapido de aplicaciones de IA: la instalacion se reduce a descargar FLYX desde sus releases y ejecutar `flyx run`, sin dependencias adicionales mas alla del driver NVIDIA 580 o superior.
- Evaluacion de decodificacion especulativa: investigadores interesados en medir el impacto de drafters MTP y DFlash2 sobre el throughput en distintas cuantizaciones y tarjetas pueden reproducir las cifras publicadas (por ejemplo 306 tok/s en RTX 5090 con UD-IQ3_XXS a 32K).

## Benchmarks y rendimiento

La model card incluye mediciones de velocidad y divergencia KL por tier y tarjeta, no benchmarks de calidad tipo MMLU o HumanEval.

| Tarjeta | Setup | Tier | Contexto | KL (menor es mejor) | Velocidad |
|---|---|---|---|---|---|
| 12 GB | Escritorio | No aplica: usar Qwen3.5-9B-flyx | - | - | - |
| 12 GB | Dedicada | UD-IQ3_XXS (mejor calidad, MTP) | 32K | 0.061 | 306 tok/s en RTX 5090 |
| 12 GB | Dedicada | UD-IQ2_S (contexto mas largo) | 256K | no disponible | 181 tok/s en RTX 5070 |
| 16 GB | Escritorio | UD-IQ3_S (mejor calidad) | 53K | no disponible | 193 tok/s |
| 16 GB | Escritorio | UD-IQ3_XXS (contexto mas largo) | 256K | no disponible | 185 tok/s |
| 16 GB | Dedicada | UD-IQ4_XS (mejor calidad) | 225K | no disponible | 169 tok/s |
| 16 GB | Dedicada | UD-IQ3_S (contexto mas largo) | 256K | no disponible | 227 tok/s |
| 24 GB o mas | Cualquiera | NVFP4 | en medicion | en medicion | en medicion |

Las velocidades de 16 GB corresponden a una RTX 5070 Ti. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde 12 GB en configuracion dedicada (tier UD-IQ3_XXS a 32K) hasta 24 GB o mas para el tier NVFP4 aun en medicion.
- En 12 GB con monitor conectado, el modelo no cabe: la model card recomienda usar Qwen3.5-9B-flyx.
- En 16 GB de escritorio, FLYX reserva 2.5 GiB para Windows y otros programas; en configuracion dedicada puede usar toda la VRAM.
- GPUs soportadas: NVIDIA RTX series 30, 40 y 50. Ejemplos citados: RTX 5090, RTX 5070, RTX 5070 Ti.
- Driver requerido: NVIDIA 580 o superior.
- Sistemas operativos: Windows y Linux.
- Opciones de despliegue: exclusivamente el motor FLYX, descargable desde sus releases en GitHub. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Throughput medido: entre 169 y 306 tok/s segun tier y tarjeta (ver tabla de benchmarks).
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Enwove/Qwen3.8-27B-flyx | 27B | hasta 256K | `.flyx` (GGUF + MTP + drafters) | Apache-2.0 | Anunciado, ficheros aun no subidos |
| Qwen/Qwen3.8-27B | 27B | hasta 256K | safetensors (presumiblemente) | no disponible en la informacion proporcionada | Modelo base publicado |
| Enwove/Qwen3.5-9B-flyx | 9B | no disponible | `.flyx` | no disponible | Recomendado para 12 GB con monitor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene aun los ficheros de pesos: solo el README. No es posible descargar ni ejecutar el modelo en el momento de la consulta.
- El formato `.flyx` es propietario y solo funciona con el motor FLYX; no hay soporte declarado para ecosistemas estandar como llama.cpp, vLLM u Ollama.
- Dependencia de GPU NVIDIA: no se menciona soporte para AMD, Intel o CPU.
- Requiere driver NVIDIA 580 o superior, lo que puede excluir sistemas con drivers mas antiguos.
- En tarjetas de 12 GB con monitor conectado el modelo no cabe; la alternativa recomendada es un modelo de 9B, con menor capacidad.
- La cuantizacion UD-IQ2_S, necesaria para 256K en 12 GB, presenta probablemente mayor perdida de calidad (KL no publicado para ese tier); la KL solo se ofrece para UD-IQ3_XXS (0.061).
- El tier NVFP4 para 24 GB o mas esta en medicion: sin datos de velocidad ni calidad.
- Sesgos, riesgo de alucinacion y limitaciones idiomaticas: no disponibles en la informacion proporcionada; dependen del modelo base Qwen3.8-27B.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B, cuya licencia no se detalla en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Enwove/Qwen3.8-27B-flyx
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor FLYX (GitHub): https://github.com/enwove/flyx
- Releases de FLYX: https://github.com/enwove/flyx/releases/latest
- Alternativa para 12 GB: https://huggingface.co/Enwove/Qwen3.5-9B-flyx
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
