# Mamad8/MAGI-2-experts-1-2-4-bit

## Resumen

MAGI-2-experts-1-2-4-bit es una cuantizacion no oficial del modelo de generacion de video texto-a-video MAGI-2 de Sand.ai, publicada por el usuario Mamad8. La modificacion convierte los pesos originales de 16 bits en una mezcla de 1, 2 y 4 bits por experto, con el objetivo de ejecutar el modelo en una unica GPU de 24 GB dentro de un PC con 32 GB de RAM. El repositorio ocupa 696,1 GB e incluye tanto el fichero unico con todos los pesos como ficheros separados para el tronco (en 8 bits) y para los 147.456 expertos.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de generacion de video de gran tamano que, en su version original de 16 bits, no cabria en hardware de consumo. La cuantizacion es selectiva: en cada paso de inferencia se leen en 2 o 4 bits los expertos mas relevantes para el clip y en 1 bit el resto, con una media de 1,58 bits por paso. El autor reporta tiempos de generacion de entre 2 y 7 minutos para clips de 5 segundos a 896x512 con audio, dependiendo de la GPU, la RAM y la velocidad del SSD.

El modelo se distribuye bajo la licencia magi-model-community-license, restringida a uso no comercial y con prohibicion expresa de usar los pesos o sus salidas para entrenar otros modelos de IA. No es un modelo oficial de Sand.ai y no cuenta con su respaldo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base MAGI-2 de Sand.ai; estructura de mezcla de expertos con 147.456 expertos segun el autor) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 1, 2 y 4 bits por experto (media de 1,58 bits por paso por defecto); tronco en 8 bits; kernels propios de 8 bits |
| Idiomas soportados | No disponible |
| Licencia | magi-model-community-license (uso no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base MAGI-2 ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es que MAGI-2 emplea una estructura de mezcla de expertos con 147.456 expertos, y que la cuantizacion de Mamad8 actua sobre esos expertos de forma diferenciada: el tronco se almacena en 8 bits y los expertos se reparten entre 1, 2 y 4 bits segun su importancia en cada paso.

La innovacion tecnica destacable de esta version es la cuantizacion adaptativa por paso: en cada paso de inferencia se leen en 2 o 4 bits los expertos mas relevantes para el clip y en 1 bit el resto, con una media de 1,58 bits. El autor indica que el redondeo se ajusto a entradas registradas con una version publica de 4 bits. Ademas, la implementacion incluye kernels propios de 8 bits y realiza 64 lecturas simultaneas mientras la tarjeta computa, lo que permite solapar la lectura desde SSD con el calculo. El error de salida de los expertos frente a 16 bits, medido en dos prompts, es del 14,7 % en imagen y del 8,6 % en sonido con la configuracion por defecto de 1,58 bits.

## Capacidades

- Generacion de video texto-a-video con audio sincronizado.
- Generacion de clips de 5 segundos a resoluciones como 896x512 y 1280x720, con 16 pasos de muestreo.
- Cuantizacion configurable por experto (1, 2 o 4 bits) en cada paso de inferencia.
- Ejecucion en una unica GPU de 24 GB con 32 GB de RAM, leyendo los expertos desde SSD.
- Generacion de varias clips en una misma ejecucion compartiendo las lecturas de disco (cuatro prompts en 2 min 11 s por clip frente a 6 min 56 s para uno solo, en RTX 5090 con SSD de 3,5 GB/s).
- Integracion con ComfyUI mediante el nodo ComfyUI-MAGI2-Mamad.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue.

## Casos de uso

- Generacion de clips cortos en local para prototipado creativo: el modelo permite producir videos de 5 segundos con audio en una GPU de 24 GB, lo que facilita iterar sobre prompts sin depender de servicios en la nube.
- Produccion de material de archivo para proyectos audiovisuales pequenos: con resoluciones de 896x512 o 1280x720 y clips de 5 segundos, es adecuado para insertos, fondos animados o transiciones en piezas de video.
- Evaluacion de tecnicas de cuantizacion en modelos de video: el repositorio expone ficheros separados por nivel de bits (tronco en 8 bits, expertos en 1, 2 y 4 bits) y datos de error frente a 16 bits, lo que lo convierte en un banco de pruebas para investigar el impacto de la cuantizacion en calidad de imagen y audio.
- Integracion en flujos de ComfyUI: gracias al nodo ComfyUI-MAGI2-Mamad, el modelo se puede encadenar con otros nodos de postprocesado, escalado o composicion dentro de un pipeline visual.
- Generacion por lotes en una sola ejecucion: la capacidad de compartir lecturas de SSD entre varias generaciones reduce el tiempo por clip cuando se procesan varios prompts a la vez, util para producir variaciones de una misma escena.
- Investigacion sobre inferencia con pesos fuera de memoria: el esquema de lectura de 64 bloques simultaneos desde SSD mientras la GPU computa sirve como referencia para desplegar modelos de gran tamano en hardware con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor si proporciona datos de tiempo de generacion y de error de cuantizacion:

Tiempos para 5 segundos a 896x512 con sonido, 16 pasos, desde la cola hasta el MP4:

| Tarjeta | Memoria en uso | RAM | SSD | Clip |
|---|---|---|---|---|
| RTX 5090 | 24 GB en uso | 32 GB | 11,4 GB/s | 2 min 11 s |
| RTX 5090 | 24 GB en uso | 32 GB | 3,5 GB/s | 6 min 56 s |
| RTX 4090 | 24 GB | 61 GB | 7,4 GB/s | 3 min 45 s |
| RTX PRO 4500 | 24 GB en uso | 30 GB | 11,4 GB/s | 4 min 6 s |
| RTX PRO 4000 | 24 GB | 24 GB | 7,4 GB/s | 5 min 54 s |

Error de salida de los expertos frente a 16 bits, calculado en dos prompts:

| Bits medios | Imagen | Sonido |
|---|---|---|
| 2,25 | 8,8 % | 6,2 % |
| 1,58 (valor por defecto) | 14,7 % | 8,6 % |
| 1,4 | 17,5 % | 10,3 % |
| 1,25 | 20,3 % | 12,4 % |
| 2 (igual para todos los expertos) | 14,5 % | 15,5 % |

En clips de prueba, las personas en segundo plano se mantuvieron estables a 1,4 bits (2 clips) y cambiaron a 1,25 bits (1 clip).

## Requisitos de hardware

- VRAM: 24 GB en uso segun las pruebas del autor; el modelo esta disenado para una unica tarjeta de 24 GB.
- RAM del sistema: 32 GB en la mayoria de configuraciones probadas; 61 GB en el caso de la RTX 4090 y 24 GB en la RTX PRO 4000.
- GPU recomendadas segun las pruebas: RTX 5090 (24 GB en uso), RTX 4090 (24 GB), RTX PRO 4500 (24 GB en uso) y RTX PRO 4000 (24 GB).
- Almacenamiento: SSD rapido, con impacto directo en el tiempo de generacion (de 2 min 11 s con 11,4 GB/s a 6 min 56 s con 3,5 GB/s en RTX 5090).
- Tamano en disco: repositorio de 696,1 GB; el fichero unico `magi2_1-2-4bit.safetensors` ocupa 318 GB, el tronco en 8 bits 19,3 GB y los expertos entre 60,7 GB (1 bit) y 119,4 GB (4 bits).
- Opciones de despliegue: ComfyUI mediante el nodo ComfyUI-MAGI2-Mamad; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: entre 2 min 11 s y 6 min 56 s por clip de 5 segundos a 896x512 con 16 pasos, segun GPU, RAM y SSD; cuatro prompts en una misma ejecucion reducen el tiempo a 2 min 11 s por clip en RTX 5090 con SSD de 3,5 GB/s.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base sin cuantizar:

| Modelo | Cuantizacion | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|
| MAGI-2 (sand-ai) | 16 bits (original) | No disponible | No disponible en esta ficha | Hugging Face (sand-ai/MAGI-2) |
| MAGI-2-experts-1-2-4-bit (Mamad8) | 1, 2 y 4 bits por experto; tronco en 8 bits | 318 GB (fichero unico); 696,1 GB de repositorio | magi-model-community-license (no comercial) | Hugging Face (Mamad8/MAGI-2-experts-1-2-4-bit) |

## Limitaciones y advertencias

- Licencia restrictiva: uso exclusivamente no comercial. Ni los pesos ni las salidas pueden emplearse para entrenar otros modelos de IA. Se aplica la Acceptable Use Policy del autor.
- No es un modelo oficial de Sand.ai ni cuenta con su respaldo; los derechos de copyright pertenecen a SANDAI PTE. LIMITED.
- Perdida de calidad por cuantizacion: el error frente a 16 bits es del 14,7 % en imagen y del 8,6 % en sonido con la configuracion por defecto; a 1,25 bits el error sube al 20,3 % en imagen y al 12,4 % en sonido, y se observaron cambios en personas de fondo.
- Dependencia critica del SSD: el rendimiento varia mas de tres veces segun la velocidad de lectura del disco (de 2 min 11 s a 6 min 56 s en la misma GPU).
- Requisitos de almacenamiento elevados: 696,1 GB de repositorio y 318 GB para el fichero unico.
- No se documentan idiomas soportados, longitud de contexto ni arquitectura interna detallada.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinacion y sesgos: no se proporciona informacion especifica en la model card.
- El redondeo de la cuantizacion se ajusto a entradas registradas con una version publica de 4 bits, lo que puede introducir sesgos en funcion del tipo de prompt.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mamad8/MAGI-2-experts-1-2-4-bit
- Modelo base MAGI-2: https://huggingface.co/sand-ai/MAGI-2
- Nodo de ComfyUI: https://github.com/mamad8c/ComfyUI-MAGI2-Mamad
- Sitio web del nodo: https://mamad8c.github.io/ComfyUI-MAGI2-Mamad/
- Clips de ejemplo con prompts: https://github.com/mamad8c/ComfyUI-MAGI2-Mamad/blob/main/samples/README.md
- Video de ejemplo (moose, 720p): https://huggingface.co/Mamad8/MAGI-2-experts-1-2-4-bit/resolve/main/samples/moose_720p.mp4
- Video de ejemplo (station): https://huggingface.co/Mamad8/MAGI-2-experts-1-2-4-bit/resolve/main/samples/station.mp4
