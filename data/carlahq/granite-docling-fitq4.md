# carlahq/granite-docling-fitq4

## Resumen

`carlahq/granite-docling-fitq4` es una distribucion en un unico archivo del modelo `ibm-granite/granite-docling-v2-500m` de IBM, empaquetada en el formato FITQ v1 para ejecutarse en el navegador mediante WebGPU a traves de `@carlahq/jax-runtime` (basado en `@jax-js/jax`). El modelo original es un modelo multimodal de 500 millones de parametros especializado en parsing de documentos y OCR, con arquitectura de vision (vision tower + connector) y decoder de texto tipo transformer.

La relevancia de esta variante es su empaquetado: un solo archivo `model.fitq` de 650,6 MiB que contiene 590 registros, con el decoder de texto cuantizado a 4 bits (FITQ4 con rotacion, `int8row` en el embedding atado) y la torre de vision junto con el connector en `F16` exacto (223 tensores). Esto elimina la necesidad de un repositorio `model.safetensors` separado y permite inferencia offline en el navegador sin servidor.

El modelo base esta bajo licencia Apache 2.0 y el pipeline declarado es `image-text-to-text`. No se dispone de informacion publicada sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text: vision tower + connector + decoder de texto transformer (base: granite-docling-v2-500m) |
| Parametros totales | 500M (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ4 (4-bit con rotacion) para el decoder de texto; F16 exacto para vision tower y connector |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ v1 (archivo unico `model.fitq`, 650,6 MiB, 590 registros); `tokenizer.json` binario de Granite |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `ibm-granite/granite-docling-v2-500m`, un modelo multimodal de 500M de parametros orientado a parsing de documentos y OCR, con un pipeline `image-text-to-text`. El empaquetado FITQ v1 separa dos componentes: el decoder de texto (`model.text_model.*`), cuantizado a 4 bits mediante FITQ4 con rotacion y embedding atado en formato `int8row`, y la torre de vision mas el connector (`model.vision_model.*`, 223 tensores), almacenados en `F16` exacto dentro del mismo archivo `model.fitq`. El contenedor total tiene 650,6 MiB y 590 registros.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base mas alla de las implicitas en su arquitectura multimodal y su especializacion en documentos.

## Capacidades

- Parsing de documentos y OCR: extraccion de texto y estructura a partir de imagenes de documentos, segun los tags `document-parsing` y `ocr`.
- Generacion de texto multimodal (`image-text-to-text`): el modelo recibe imagen y texto y produce texto.
- Conversacional: el tag `conversational` y la presencia de `chat_template.jinja` indican soporte de plantilla de chat.
- Inferencia en navegador via WebGPU: ejecucion offline con `@carlahq/jax-runtime` y `@jax-js/jax`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Parsing de documentos en el navegador: el modelo puede procesar imagenes de facturas, formularios o articulos directamente en el cliente mediante WebGPU, sin enviar documentos a un servidor, gracias al empaquetado en un unico archivo `model.fitq` de 650,6 MiB.
- OCR offline en aplicaciones web: integracion en aplicaciones que necesitan extraer texto de imagenes sin conexion ni backend, usando `createOfflineFitqSession` con `fitqUrl` y `tokenizerUrl` locales.
- Digitalizacion de documentos en entornos con privacidad estricta: al ejecutarse en el navegador del usuario, los documentos no salen del dispositivo, lo que es adecuado para datos sensibles.
- Extraccion de estructura de documentos (tablas, secciones): el modelo base esta especializado en `document-parsing`, por lo que puede convertir imagenes de documentos en texto estructurado.
- Prototipado rapido de pipelines de OCR: el formato de archivo unico y la carga via URL simplifican la experimentacion sin infraestructura de servidor.
- Aplicaciones educativas o de accesibilidad: conversion de imagenes de libros o apuntes a texto en el navegador para lectores o herramientas de estudio.
- Procesamiento por lotes en cliente: con `maxNewTokens` configurable (2048 en el ejemplo de la model card), se pueden generar respuestas largas para documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo `model.fitq` pesa 650,6 MiB (682.250.832 bytes); el consumo de memoria en WebGPU sera del orden de este tamano mas el overhead del runtime, aunque no se proporciona una cifra exacta.
- GPU recomendadas: no disponible en la informacion proporcionada; el requisito es un navegador con soporte de WebGPU.
- Cabe en consumer GPU: si, al tratarse de un modelo de 500M cuantizado a 4 bits en el decoder, es adecuado para GPUs de consumo con WebGPU; no se especifican modelos concretos.
- Opciones de despliegue: `@carlahq/jax-runtime` (`@jax-js/jax`) con WebGPU en navegador; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este formato FITQ.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| `carlahq/granite-docling-fitq4` | 500M | no disponible | Apache 2.0 | FITQ v1, WebGPU en navegador |
| `ibm-granite/granite-docling-v2-500m` | 500M | no disponible | Apache 2.0 | safetensors (modelo base) |
| Otros modelos de parsing de documentos | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva esta distribucion; no se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; al ser un modelo de OCR y parsing de documentos, la fidelidad de la extraccion depende de la calidad de la imagen de entrada.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; el modelo base tambien es Apache 2.0.
- Caveat de produccion: la distribucion depende de `@carlahq/jax-runtime` y de WebGPU, por lo que requiere un navegador compatible; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y poco validada por la comunidad.
- El ejemplo de la model card usa una URL con el nombre `granite-docling-v2-500m-fitq4`, distinto del ID del repositorio `carlahq/granite-docling-fitq4`; conviene verificar la ruta correcta antes de integrarlo.
- No se documentan opciones de despliegue en servidor (vLLM, llama.cpp, etc.) para este formato FITQ.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/carlahq/granite-docling-fitq4
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Archivo de pesos: https://huggingface.co/carlahq/granite-docling-fitq4/resolve/main/model.fitq
- Tokenizer: https://huggingface.co/carlahq/granite-docling-fitq4/resolve/main/tokenizer.json
