# MindDex/gemma-4-E4B-it-litert-lm

## Resumen

Gemma 4 E4B es un modelo de lenguaje de Google disenado para ejecucion en dispositivo (on-device), construido con la misma tecnologia de investigacion que los modelos Gemini. Esta ficha corresponde a la variante cuantizada y empaquetada por MindDex en formato `.litertlm`, lista para desplegarse en Android, iOS, escritorio, IoT y web mediante el framework LiteRT-LM de Google, que anade gestion de KV-cache, plantillas de prompt y function calling sobre el runtime LiteRT (XNNPack para CPU y ML Drift para GPU).

El modelo es de tamano reducido y su proposito principal es ofrecer acceso privado a IA generativa sin conexion a internet. El fichero pesa 3,66 GB, con un decodificador de texto de 2,24 GB de pesos y 0,67 GB de parametros de embedding; los modulos de vision y audio se cargan bajo demanda para reducir el consumo de memoria. Soporta hasta 32k tokens de contexto segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, detalles internos no disponibles) |
| Parametros totales | No disponible (el sufijo E4B sugiere aproximadamente 4B efectivos; no confirmado) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 32k tokens |
| Tipos de cuantizacion | No disponible (empaquetado en formato LiteRT-LM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base google/gemma-4-E4B-it mas alla de indicar que pertenece a la familia Gemma 4 de Google, construida con la misma tecnologia que los modelos Gemini. Esta variante es una cuantizacion del modelo base (relacion `quantized`) empaquetada para el runtime LiteRT-LM.

El empaquetado LiteRT-LM mantiene los pesos principales en memoria y mapea los parametros de embedding en memoria (memory-mapped), lo que reduce el uso de memoria de trabajo en algunas plataformas. Los modulos de vision y audio se cargan dinamicamente cuando se necesitan. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto en dispositivo sin conexion a internet.
- Capacidades multimodales: la model card menciona modulos de vision y audio cargados bajo demanda.
- Function calling integrado en el framework LiteRT-LM.
- Gestion de KV-cache y plantillas de prompt a traves de LiteRT-LM.
- Ejecucion multiplataforma: Android, iOS, escritorio, IoT y web.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes privados sin conexion en movil: integracion en apps Android o iOS mediante LiteRT-LM para ofrecer generacion de texto y vision sin enviar datos a la nube, gracias a su tamano de 3,66 GB y a la carga bajo demanda de modulos de vision y audio.
- Atencion al cliente en dispositivos edge: conversaciones multi-turno con hasta 32k tokens de contexto gestionadas localmente en kioscos o terminales IoT, con function calling para consultar sistemas locales.
- Procesamiento de documentos en escritorio: uso del modulo de vision para extraer informacion de imagenes o capturas en aplicaciones de escritorio mediante la CLI de LiteRT-LM, sin conexion a internet.
- Automatizacion de flujos en IoT: function calling y plantillas de prompt para controlar dispositivos locales en entornos con conectividad limitada.
- Aplicaciones web con IA local: despliegue en el navegador mediante el runtime LiteRT-LM (existe una demo en Hugging Face Spaces), util para prototipos con privacidad por diseno.
- Prototipado rapido en movil: la app Google AI Edge Gallery permite probar el modelo directamente en Android e iOS antes de integrarlo en un producto.

## Benchmarks y rendimiento

La model card menciona que se ejecutaron benchmarks con 1024 tokens de prefill y 256 tokens de decode, contexto de 2048 tokens, inferencia en CPU acelerada con XNNPACK a 4 hilos y caches habilitadas, pero los resultados numericos no aparecen en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero del modelo ocupa 3,66 GB (2,24 GB de pesos del decodificador y 0,67 GB de embeddings); los embeddings se mapean en memoria y los modulos de vision y audio se cargan bajo demanda, por lo que el pico de memoria es inferior a la suma de todos los componentes.
- GPU recomendadas: no disponible; el runtime LiteRT acelera GPU mediante ML Drift y CPU mediante XNNPack.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; el modelo esta orientado a dispositivos edge (moviles, IoT, escritorio).
- Opciones de despliegue: LiteRT-LM (CLI de escritorio, Android, iOS, web), Google AI Edge Gallery y Hugging Face Spaces.
- Latencia y throughput: no disponibles; los benchmarks se ejecutaron con 1024 tokens de prefill y 256 de decode en CPU a 4 hilos, pero sin cifras publicadas en la informacion disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- No hay informacion sobre sesgos del modelo en la documentacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como modelo de ~4B orientado a dispositivo, cabe esperar mayor propension a errores que modelos de mayor tamano, aunque no hay datos que lo confirmen.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base google/gemma-4-E4B-it, ya que esta variante es una cuantizacion del mismo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un empaquetado de terceros (MindDex) y no la publicacion oficial de Google.
- El formato `.litertlm` es especifico de LiteRT-LM; para usarlo con vLLM, llama.cpp u otros runtimes habria que partir del modelo base en otro formato.
- El contexto maximo es de 32k tokens; tareas que requieran ventanas mayores no son viables.

## Enlaces

- [Modelo en Hugging Face (MindDex)](https://huggingface.co/MindDex/gemma-4-E4B-it-litert-lm)
- [Modelo base google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it)
- [Documentacion de LiteRT-LM](https://ai.google.dev/edge/litert-lm/overview)
- [CLI de LiteRT-LM](https://ai.google.dev/edge/litert-lm/cli)
- [Google AI Edge Gallery (Android)](https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery&pli=1)
- [Google AI Edge Gallery (iOS)](https://apps.apple.com/us/app/google-ai-edge-gallery/id6749645337)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/tylermullen/Gemma4)
