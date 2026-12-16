# client-onnx-hub/opus-mt-de-en

## Resumen

`client-onnx-hub/opus-mt-de-en` es una exportacion a ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-de-en`, empaquetada especificamente para su uso con `@huggingface/transformers` (Transformers.js) en entornos cliente como navegadores o Node.js. El modelo subyacente pertenece a la familia OPUS-MT de la Universidad de Helsinki, basada en la arquitectura Marian (transformer encoder-decoder), y realiza traduccion de aleman a ingles.

El repositorio no contiene pesos PyTorch originales, sino artefactos de runtime ONNX en dos precisiones: `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU). Esto permite ejecutar la traduccion directamente en el dispositivo del usuario sin backend servidor, lo que resulta relevante para aplicaciones web con requisitos de privacidad o baja latencia.

El modelo se distribuye bajo licencia Apache 2.0, con un tamano de repositorio de 0,4 GB. No se proporcionan datos sobre numero de parametros, longitud de contexto ni composicion del entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, text2text-generation) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8) y fp16 |
| Idiomas soportados | aleman (origen) e ingles (destino) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-de-en` emplea la arquitectura Marian, un transformer encoder-decoder disenado para traduccion automatica neuronal. La exportacion mantiene la topologia original, con grafos de decoder fusionados y deduplicados cuando aplica, y anade variantes cuantizadas para inferencia en cliente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica unicamente que los pesos PyTorch originales se alojan en el repositorio upstream y que este repositorio solo replica los artefactos ONNX y los ficheros del tokenizer. La innovacion tecnica destacable es el empaquetado para Transformers.js con doble precision (`q8` para WASM/CPU y `fp16` para WebGPU), lo que habilita inferencia local en navegador.

## Capacidades

- Traduccion de texto de aleman a ingles (pipeline `translation`).
- Generacion de texto seq2seq mediante arquitectura encoder-decoder.
- Ejecucion en cliente con Transformers.js, tanto sobre WASM/CPU (`q8`) como sobre WebGPU (`fp16`).
- Integracion con el ecosistema `@huggingface/transformers` y ficheros `tokenizer.json` incluidos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Soporte multilingue limitado al par aleman-ingles.

## Casos de uso

- Traduccion en navegador sin backend: una aplicacion web puede cargar el modelo `q8` via Transformers.js y traducir texto aleman a ingles localmente, evitando enviar contenido a un servidor y reduciendo latencia de red.
- Extension de navegador para lectura: un plugin que traduzca al vuelo articulos o correos en aleman usando WebGPU con la variante `fp16`, sin salida de datos del dispositivo.
- Procesamiento de formularios y documentos en cliente: traduccion de campos o descripciones introducidas en aleman dentro de una aplicacion web antes de enviarlas a un backend, manteniendo el modelo en el dispositivo.
- Prototipado rapido de pipelines de traduccion: desarrolladores que quieran validar un flujo de traduccion aleman-ingles en Node.js o en el navegador sin montar infraestructura de servidor ni GPU.
- Aplicaciones con requisitos de privacidad: escenarios donde el texto no puede abandonar el dispositivo (sanidad, legal, documentacion interna) y se necesita una traduccion basica aleman-ingles.
- Educacion y demos interactivas: notebooks o paginas de demostracion que ilustran inferencia ONNX en cliente con modelos Marian cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el repositorio ocupa 0,4 GB y las variantes `q8` y `fp16` reducen el peso respecto a los pesos originales.
- GPU recomendadas: no disponible. Al estar orientado a Transformers.js, el objetivo principal es ejecucion en navegador (WASM/CPU con `q8`, WebGPU con `fp16`) y en Node.js.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; la variante `fp16` esta pensada para WebGPU, accesible en navegadores con soporte WebGPU en GPUs de consumo.
- Opciones de despliegue: `@huggingface/transformers` / Transformers.js (WASM y WebGPU). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-de-en | no disponible | no disponible | apache-2.0 | ONNX (q8, fp16) | Hugging Face, Transformers.js |
| Helsinki-NLP/opus-mt-de-en | no disponible | no disponible | apache-2.0 | PyTorch | Hugging Face (upstream) |
| Otros modelos de traduccion aleman-ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo upstream, ya que no se dispone de datos de benchmarks ni de especificaciones de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo traduce de aleman a ingles; no soporta otros pares de idiomas.
- No se documentan datos de sesgos, evaluacion de calidad ni metricas BLEU/COMET en la informacion disponible.
- Riesgo de alucinacion y errores de traduccion inherente a modelos seq2seq; no hay evaluacion publicada en este repositorio.
- La longitud de contexto no esta documentada, lo que dificulta planificar el troceado de textos largos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la atribucion y terminos del repositorio upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Al ser una exportacion ONNX para Transformers.js, no se garantiza compatibilidad con runtimes de servidor como vLLM o TGI.
- La fecha de creacion indicada (2026-12-16) debe verificarse antes de citar el modelo en documentacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-de-en
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-de-en
- Libreria Transformers.js: https://github.com/huggingface/transformers.js
