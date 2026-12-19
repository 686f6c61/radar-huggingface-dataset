# modeling247/Qwen-Image-2.1-PE-T2I-Heretic-IQ4R-RAD

## Resumen

Qwen-Image-2.1-PE-T2I-Heretic-IQ4R-RAD es una cuantizacion en formato radiance (`.rad`) del modelo pottokao/Qwen-Image-2.1-PE-T2I-Heretic, un "prompt enhancer" para generacion texto-a-imagen (T2I) basado en Qwen-Image 2.1. Su funcion es recibir una descripcion breve del usuario (por ejemplo, "un faro en una costa tormentosa") y reescribirla como un caption largo y estructurado, que es el tipo de entrada con la que el generador Qwen-Image fue entrenado. El modelo se sirve junto al generador de imagenes en el mismo motor radiance y ambos se intercambian automaticamente en la GPU.

El modelo original parte de la arquitectura Qwen-Image 2.1 (familia Qwen, etiquetada como `qwen35` en el motor radiance) y ha sido sometido a un proceso de "abliteracion" o descensura (sufijo "Heretic") antes de ser cuantizado a IQ4R mediante GPTQ con 145 reglas de calibracion. El contenedor ocupa 7,03 GiB frente a los 16,60 GiB del checkpoint bf16 original, lo que permite mantenerlo residente en una tarjeta grafica de consumo o profesional junto a otros modelos mediante park/restore en RAM del host.

Es relevante porque resuelve un problema practico de los pipelines de generacion de imagenes: los modelos T2I rinden mucho mejor con prompts largos y detallados, pero los usuarios escriben instrucciones cortas. Este modelo automatiza esa expansion y, al estar cuantizado a 4 bits con solo 6,86 GiB residentes, puede convivir en una unica GPU con el generador de imagenes, reduciendo el coste de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo de la familia Qwen-Image 2.1 (arch `qwen35` en radiance), con torre de vision |
| Parametros totales | no disponible (el checkpoint bf16 ocupa 16,60 GiB; la cuantizacion resultante, 7,03 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | 12288 tokens recomendados en la configuracion de referencia (el system prompt ocupa ~2,4k tokens) |
| Tipos de cuantizacion | IQ4R (`w8a8_fwht128`, GPTQ); cabezal de salida en bf16, embeddings en i8, torre de vision en bf16 |
| Idiomas soportados | ingles (en) |
| Licencia | qwen-research (licencia de investigacion Qwen; los pesos cuantizados son derivados sin restricciones adicionales) |
| Formato de pesos | radiance `.rad` (contenedor propietario del motor StillDeadCode/radiance) |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo de la familia Qwen-Image 2.1 con capacidad de razonamiento (thinking tokens) y una torre de vision que se mantiene intacta en bf16 tras la cuantizacion, lo que permite que el modelo siga leyendo imagenes (relevante para el modelo hermano de edicion I2I). El checkpoint base pottokao/Qwen-Image-2.1-PE-T2I-Heretic deriva del modelo oficial Qwen/Qwen-Image-2.1-PE-T2I, al que se le aplico un proceso de descensura ("Heretic") y un ajuste especifico para la tarea de reescritura de prompts T2I.

La cuantizacion se realizo en dos pasadas: conversion del contenedor bf16, calibracion con el motor sobre un corpus de 79 documentos con Hessians reales y cuantizacion GPTQ mediante `rad-convert` con una receta de 145 reglas. Se cuantizaron 144 matrices de pesos sin fallos de calibracion, con un error de pesos del orden de 1e-1. No todo el modelo esta en 4 bits: el cabezal de salida se mantiene en bf16 (1,89 GiB), los embeddings en i8 (0,95 GiB) y la torre de vision en bf16 (0,85 GiB), por lo que el contenedor final supone aproximadamente el 42 % del tamano bf16 en lugar del 25 % teorico de una cuantizacion 4-bit pura. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto con modo de razonamiento (etiquetas think) orientado a la reescritura de prompts T2I.
- Transformacion de briefs cortos en captions largos y estructurados (salidas de 2,7k a 5,4k caracteres).
- Respuesta en formato JSON con la clave `rewritten_prompt` al final del mensaje, lista para alimentar un endpoint de generacion de imagenes.
- Soporte de conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Capacidad de vision heredada de la torre bf16 intacta (util en el modelo hermano I2I; en este T2I el uso principal es texto).
- Multilingue: solo ingles.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Pipeline de generacion texto-a-imagen con expansion automatica de prompts: el modelo recibe la descripcion corta del usuario, la reescribe como caption detallado y el generador Qwen-Image produce la imagen. Reduce la brecha entre la entrada del usuario y el formato de entrenamiento del generador.
- Servicio de imagenes en una unica GPU: al ocupar solo 6,86 GiB residentes, el enhancer y el generador (28,78 GiB en IQ8R) pueden compartir tarjeta mediante park/restore en RAM del host, con coste de intercambio de 0,5-1,5 s.
- Herramienta de autoría para artistas y disenadores: convierte ideas breves en descripciones ricas que el usuario puede revisar y editar antes de generar la imagen, mejorando el control sobre el resultado.
- Generacion de variaciones de prompt a partir de una misma semilla textual: con temperatura 1,0, top_p 0,95 y top_k 20, el modelo produce reescrituras diversas del mismo brief para explorar estilos.
- Integracion en aplicaciones de chat o asistentes creativos: mediante la API compatible con OpenAI, cualquier frontend puede enviar el system prompt del repositorio y obtener el JSON con el prompt expandido.
- Evaluacion de modelos T2I: usar el enhancer como componente fijo para normalizar los prompts de entrada y comparar generadores de imagenes en igualdad de condiciones.
- Prototipado en entornos de investigacion con GPU unica: el modelo cabe en tarjetas de 8-12 GiB y permite experimentar con pipelines T2I completos sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento medidos que aparecen en la model card son de latencia e intercambio en una tarjeta AMD R9700 de 31,9 GiB con 64 GiB de RAM de host:

| Medicion | Valor |
|---|---|
| Memoria residente del enhancer | 6,86 GiB |
| Tiempo de carga | ~11 s |
| Reescritura T2I | 13-21 s (600-900 thinking tokens, salida 2,7-5,4k caracteres) |
| Turno completo enhance→generate (1024x1024) | ~20-28 s |
| Generacion sola con qwen-image residente | ~4 s |
| Park en RAM del host | ~0,1-0,25 s |
| Restore del enhancer desde park | ~0,5-1,5 s |
| Restore de qwen-image desde park | ~1,6 s |

## Requisitos de hardware

- VRAM estimada para inferencia: 6,86 GiB residentes en la configuracion medida (contenedor de 7,03 GiB); el checkpoint bf16 original ocupa 16,60 GiB.
- GPU recomendadas: la medicion de referencia se realizo en una AMD R9700 de 31,9 GiB; por tamano, el modelo cabe en GPU de consumo de 8-12 GiB (RTX 3060 12 GB, RTX 4070, RTX 4080) y en GPUs profesionales (A100, H100, RTX 4090) con margen amplio.
- Cabida en GPU de consumo: si, con 8 GiB o mas de VRAM dedicada, aunque conviene reservar headroom si la tarjeta tambien gestiona pantalla (la configuracion de ejemplo usa `gpu-headroom-mib: 1024`).
- Opciones de despliegue: motor radiance (`docker.io/stilldeadcode/radiance:2.9.0` o superior), con API compatible con OpenAI en `/v1/chat/completions`; soporta `tp: 1`, `max-num-seqs: 1`, `kv-cache-dtype: i8` y park/restore en RAM del host. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: reescritura de 13-21 s por prompt con 600-900 thinking tokens; el cuello de botella es el razonamiento, no el intercambio de modelos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modeling247/Qwen-Image-2.1-PE-T2I-Heretic-IQ4R-RAD | no disponible (7,03 GiB en IQ4R) | 12288 tokens | sin benchmarks publicados; 13-21 s por reescritura | qwen-research | Hugging Face, formato `.rad` |
| pottokao/Qwen-Image-2.1-PE-T2I-Heretic | no disponible (16,60 GiB en bf16) | no disponible | sin benchmarks publicados | other (Qwen Research) | Hugging Face, transformers |
| Qwen/Qwen-Image-2.1-PE-T2I | no disponible | no disponible | sin benchmarks publicados | Qwen Research License | Hugging Face, transformers |
| modeling247/Qwen-Image-2.1-PE-I2I-Heretic-IQ4R-RAD | no disponible | 24576 tokens recomendados | sin benchmarks publicados | qwen-research | Hugging Face, formato `.rad` |

El modelo I2I hermano no es intercambiable con este T2I: el contrato de respuesta forma parte del entrenamiento y los checkpoints no son compatibles entre si.

## Limitaciones y advertencias

- El modelo esta descensurado ("Heretic"): puede generar contenido que otros modelos rechazarian; el despliegue en produccion requiere politicas de moderacion propias.
- Solo soporta ingles; los prompts en otros idiomas pueden degradar la calidad de la reescritura.
- Requiere el archivo `system_prompt.txt` del repositorio de forma obligatoria: sin el, el modelo es inutil porque el contrato de respuesta T2I esta codificado en ese prompt.
- Licencia qwen-research: conviene revisar los terminos de la Qwen Research License antes de uso comercial; los pesos cuantizados son derivados sin restricciones adicionales segun la model card.
- No se puede mezclar con el enhancer I2I: los checkpoints T2I e I2I no son intercambiables.
- El formato `.rad` solo es compatible con el motor radiance; no hay versiones GGUF ni safetensors de esta cuantizacion.
- El contexto recomendado es de 12288 tokens; valores superiores se desperdician porque el system prompt (~2,4k tokens) mas la reescritura no lo necesitan.
- La cuantizacion IQ4R no es 4-bit pura (cabezal y torre de vision en bf16, embeddings en i8), por lo que el ahorro de memoria es del ~58 % frente a bf16, no del 75 %.
- No hay benchmarks publicados que permitan comparar la calidad de la reescritura frente a alternativas.
- Riesgo de alucinacion en la expansion de prompts: el modelo puede anadir detalles no solicitados que alteren la intencion original del usuario.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/modeling247/Qwen-Image-2.1-PE-T2I-Heretic-IQ4R-RAD
- Modelo base (Heretic): https://huggingface.co/pottokao/Qwen-Image-2.1-PE-T2I-Heretic
- Modelo upstream oficial: https://huggingface.co/Qwen/Qwen-Image-2.1-PE-T2I
- Generador de imagenes Qwen-Image 2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia: https://huggingface.co/pottokao/Qwen-Image-2.1-PE-T2I-Heretic/blob/main/LICENSE
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Modelo hermano I2I: https://huggingface.co/modeling247/Qwen-Image-2.1-PE-I2I-Heretic-IQ4R-RAD
