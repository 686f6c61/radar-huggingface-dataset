# MindDex/gemma-4-E2B-it-litert-lm

## Resumen

Gemma 4 E2B es un modelo de lenguaje ligero de la familia Gemma 4 de Google, disenado especificamente para ejecucion en dispositivo (on-device) en Android, iOS, escritorio, IoT y web. Esta ficha corresponde a la variante `MindDex/gemma-4-E2B-it-litert-lm`, una cuantizacion del modelo base `google/gemma-4-E2B-it` empaquetada en formato `.litertlm` para su uso con el framework LiteRT-LM de Google.

LiteRT-LM es una capa de orquestacion construida sobre LiteRT, el runtime multiplataforma de Google que aporta aceleracion por hardware mediante XNNPack (CPU) y ML Drift (GPU). La pila incorpora gestion de cache KV, plantillas de prompt y soporte de function calling, y es la misma tecnologia que alimenta la aplicacion Google AI Edge Gallery.

El modelo emplea un esquema de cuantizacion especifico para movil que mezcla pesos de 2, 4 y 8 bits, con un footprint de pesos de tan solo 0,8 GB para casos de uso solo texto y mapeo en memoria para los 1,12 GB de parametros de embedding. Los modulos de vision y audio se cargan bajo demanda para reducir el consumo de memoria. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, modelo E2B); detalles especificos no disponibles |
| Parametros totales | No disponible (la model card menciona 1,12 GB de parametros de embedding, sin cifra total) |
| Parametros activos | No disponible |
| Longitud de contexto | 2048 tokens en los entornos de benchmark; limite maximo no disponible |
| Tipos de cuantizacion | Mixta: 2 bits, 4 bits y 8 bits (esquema de cuantizacion para movil de Gemma 4) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de indicar que pertenece a la familia Gemma 4, construida con la misma investigacion y tecnologia que los modelos Gemini de Google. La variante E2B esta optimizada para uso en dispositivo. No se especifican datos de entrenamiento (numero de tokens, composicion del dataset, ni si hubo RLHF o DPO) en la informacion disponible.

La innovacion tecnica destacable es el esquema de cuantizacion para movil de Gemma 4, que combina pesos de 2, 4 y 8 bits. Segun la model card, esto permite un footprint de pesos de 0,8 GB para uso solo texto, con mapeo en memoria para los 1,12 GB de embeddings. Ademas, los modulos de vision y audio se cargan bajo demanda. El runtime LiteRT-LM aporta aceleracion via XNNPack (CPU) y ML Drift (GPU), junto con gestion de cache KV, plantillas de prompt y function calling.

## Capacidades

- Generacion de texto y razonamiento en dispositivo.
- Soporte multimodal: la model card menciona modulos de vision y audio cargados bajo demanda.
- Function calling / tool calling, gestionado por la capa LiteRT-LM.
- Gestion de cache KV y plantillas de prompt mediante LiteRT-LM.
- Ejecucion privada sin conexion a internet (on-device).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes privados en movil: el modelo se ejecuta totalmente en dispositivo sin conexion, lo que permite ofrecer generacion de texto a usuarios que requieren privacidad de datos y funcionamiento offline en Android o iOS.
- Integracion en aplicaciones Android via Google AI Edge Gallery: el modelo esta empaquetado en `.litertlm` y es compatible con la pila LiteRT-LM, lo que facilita su despliegue en apps Android con aceleracion XNNPack (CPU) o ML Drift (GPU).
- Automatizacion de IoT y dispositivos edge: con un footprint de pesos de 0,8 GB en modo texto, el modelo cabe en dispositivos con memoria limitada para tareas de generacion de texto y clasificacion local.
- Aplicaciones web en el navegador: la model card enlaza una demo en Hugging Face Spaces, lo que indica viabilidad de ejecucion en entorno web para prototipado y demos interactivas.
- Function calling en agentes locales: la capa LiteRT-LM aporta soporte de function calling, util para construir agentes sencillos que invoquen herramientas locales en escritorio o movil.
- Procesamiento multimodal bajo demanda: los modulos de vision y audio se cargan solo cuando se necesitan, adecuado para apps que combinan texto con analisis de imagen o audio de forma ocasional.
- Prototipado rapido con CLI de escritorio: el modelo puede probarse en escritorio mediante la CLI de LiteRT-LM antes de integrarlo en produccion.

## Benchmarks y rendimiento

La model card indica que los benchmarks se realizaron con 1024 tokens de prefill y 256 tokens de decode, con una longitud de contexto de 2048 tokens, mediante LiteRT-LM. Sin embargo, los resultados numericos concretos no estan disponibles en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,8 GB para los pesos en modo solo texto, mas 1,12 GB de parametros de embedding mapeados en memoria; los modulos de vision y audio se cargan bajo demanda.
- GPU recomendadas: no disponibles de forma especifica; la pila LiteRT-LM acelera en CPU via XNNPack y en GPU via ML Drift.
- Compatibilidad con GPU de consumo: no disponible; el diseno esta orientado a dispositivos moviles y edge, no a GPUs de escritorio de gama alta.
- Opciones de despliegue: LiteRT-LM (Android, iOS, escritorio, IoT, web), Google AI Edge Gallery, CLI de LiteRT-LM y Hugging Face Spaces.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; como modelo de lenguaje generativo, existe riesgo inherente.
- Limitaciones de contexto: los benchmarks se realizaron con contexto de 2048 tokens; el limite maximo no esta disponible.
- Idiomas soportados: no disponibles, lo que impide evaluar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base `google/gemma-4-E2B-it`.
- Caveat de produccion: el formato `.litertlm` esta ligado al framework LiteRT-LM; no es directamente compatible con runtimes estandar como vLLM, llama.cpp u Ollama.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2026-12-22), lo que sugiere que es una cuantizacion reciente sin validacion comunitaria.
- El tamano del repo es de 33,2 GB, muy superior al footprint de pesos en memoria (0,8 GB), lo que puede indicar artefactos adicionales o multiples variantes empaquetadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MindDex/gemma-4-E2B-it-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Documentacion de LiteRT-LM: https://ai.google.dev/edge/litert-lm/overview
- CLI de LiteRT-LM: https://ai.google.dev/edge/litert-lm/cli
- Blog de cuantizacion de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Google AI Edge Gallery (Android): https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery
- Google AI Edge Gallery (iOS): https://apps.apple.com/us/app/google-ai-edge-gallery/id6749645337
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/tylermullen/Gemma4
