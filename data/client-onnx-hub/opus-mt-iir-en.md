# client-onnx-hub/opus-mt-iir-en

## Resumen

`client-onnx-hub/opus-mt-iir-en` es una exportacion a ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-iir-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki (Helsinki-NLP) dentro del proyecto OPUS. El modelo traduce desde el grupo de lenguas indoiranias (`iir`, que incluye hindi, urdu, persa, bengali y otras lenguas indoarias e iranias) hacia ingles. La version publicada por `client-onnx-hub` no entrena un modelo nuevo: empaqueta los pesos originales en formato ONNX con variantes cuantizadas para su uso con Transformers.js (`@huggingface/transformers`) en navegador o en Node.js.

La relevancia de esta ficha radica en que permite ejecutar traduccion indoirania-ingles completamente en el cliente, sin servidor, con un repositorio de apenas 0,4 GB y dos variantes de precision: `q8` (INT8, pensada para WASM y CPU) y `fp16` (pensada para WebGPU). Al estar basada en la arquitectura Marian de OPUS-MT, es un modelo encoder-decoder de tipo transformer, ligero y especializado en una unica direccion de traduccion, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Marian / OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q8` (INT8) y `fp16` |
| Idiomas soportados | grupo indoiranio (`iir`) a ingles; lista concreta de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/`), con `tokenizer.json` incluido |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-iir-en`, un modelo Marian de traduccion neuronal entrenado por Helsinki-NLP sobre corpus del proyecto OPUS. Marian emplea una arquitectura transformer encoder-decoder clasica, optimizada para traduccion automatica de un unico par de idiomas o grupo de idiomas, con un vocabulario compartido y decodificacion autoregresiva. La model card de esta exportacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos pertenecen al repositorio upstream y no estan disponibles en la informacion proporcionada.

La aportacion especifica de `client-onnx-hub` consiste en exportar los grafos a ONNX, fusionar y deduplicar grafos del decodificador cuando corresponde, y generar dos variantes cuantizadas: `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU). El layout `onnx/` junto con `tokenizer.json` esta pensado para cargarse directamente con Transformers.js. No se indica en la informacion disponible ninguna innovacion adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion automatica de lenguas del grupo indoiranio (`iir`) hacia ingles.
- Ejecucion en el cliente mediante Transformers.js, tanto en navegador (WASM/CPU con `q8`, WebGPU con `fp16`) como en Node.js.
- Inferencia sin servidor: no requiere backend de GPU ni API externa.
- Modelo de una sola direccion (`iir` a `en`); no se documenta traduccion inversa.
- No se documentan capacidades de generacion general, razonamiento, codigo, matematicas, vision, tool calling ni modo de razonamiento extendido.
- Capacidad multilingue limitada al grupo de lenguas de origen cubierto por el modelo upstream; la lista exacta de idiomas no esta disponible.

## Casos de uso

- Traduccion en navegador de contenido en hindi, urdu, persa o bengali a ingles sin enviar texto a un servidor: el modelo se carga con Transformers.js y la variante `q8` permite ejecutarlo en WASM/CPU en equipos sin GPU.
- Extension de navegador para lectura de paginas en lenguas indoiranias: el modelo traduce parrafos seleccionados en el cliente, con la variante `fp16` sobre WebGPU cuando hay aceleracion disponible.
- Procesamiento de formularios o comentarios de usuarios en aplicaciones web multilingues: el texto en lengua indoirania se normaliza a ingles antes de pasarlo a un pipeline de analisis o moderacion.
- Traduccion por lotes en entornos Node.js sin infraestructura de GPU: el repositorio de 0,4 GB cabe en un contenedor ligero y se ejecuta con ONNX Runtime en CPU.
- Prototipado y demos de traduccion offline: al no depender de una API, es adecuado para entornos con conectividad limitada o requisitos de privacidad estrictos.
- Preprocesado en pipelines de datos: conversion de corpus en lenguas indoiranias a ingles para indexacion, busqueda semantica o entrenamiento de modelos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,4 GB y la variante `q8` en INT8 reduce aun mas el peso en memoria.
- GPU recomendadas: no se especifican; la variante `fp16` esta pensada para WebGPU (cualquier GPU con soporte WebGPU en navegador) y la `q8` para WASM/CPU.
- Cabe en GPU de consumo: si, al tratarse de un modelo Marian de traduccion de tamano reducido; no se detallan modelos concretos como RTX 4090 o similares.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador y Node.js; ONNX Runtime; no se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `client-onnx-hub/opus-mt-iir-en` | no disponible | no disponible | no disponible | Apache 2.0 | ONNX para Transformers.js |
| `Helsinki-NLP/opus-mt-iir-en` | no disponible | no disponible | no disponible | Apache 2.0 | PyTorch (upstream) |
| `Helsinki-NLP/opus-mt-en-iir` | no disponible | no disponible | no disponible | Apache 2.0 | PyTorch (direccion inversa) |
| Otros modelos OPUS-MT por par de idiomas | no disponible | no disponible | no disponible | Apache 2.0 | PyTorch / ONNX segun exportacion |

La comparativa se limita a variantes de la misma familia OPUS-MT; no se dispone de datos de benchmarks ni de parametros para comparar con alternativas de otros proveedores.

## Limitaciones y advertencias

- Modelo de traduccion de una sola direccion (`iir` a `en`); no traduce de ingles a lenguas indoiranias.
- La lista exacta de lenguas indoiranias cubiertas no esta disponible, por lo que conviene verificar el comportamiento en la lengua concreta de interes.
- Riesgo de alucinacion y de traducciones inexactas inherente a los modelos Marian de OPUS-MT, especialmente en textos largos o dominios especializados.
- No se documentan sesgos conocidos en la informacion disponible; los sesgos del modelo upstream pueden persistir en la exportacion.
- La longitud de contexto no esta documentada; los modelos OPUS-MT suelen tener ventanas cortas, por lo que textos largos deben segmentarse.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribucion al modelo upstream `Helsinki-NLP/opus-mt-iir-en`.
- Esta publicacion es un espejo de artefactos ONNX y tokenizer; los pesos PyTorch originales se alojan en el repositorio upstream.
- No hay datos publicados de benchmarks ni de latencia, por lo que las estimaciones de rendimiento en produccion deben medirse directamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-iir-en
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-iir-en
- Libreria Transformers.js: https://www.npmjs.com/package/@huggingface/transformers
- Proyecto OPUS (Helsinki-NLP): https://opus.nlpl.eu/
