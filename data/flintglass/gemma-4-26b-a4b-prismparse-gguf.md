# flintglass/Gemma-4-26B-A4B-PrismParse-GGUF

## Resumen

Gemma-4-26B-A4B-PrismParse es un modelo de lenguaje multimodal (image-text-to-text) con arquitectura Mixture of Experts (MoE) desarrollado por Flintglass Labs, derivado de la familia Google Gemma-4 y especializado en OCR y parsing de documentos. El modelo cuenta con 25.233.142.046 parametros totales y un regimen de aproximadamente 4B parametros activos por token (de ahi la denominacion A4B), lo que permite velocidades de inferencia propias de un modelo de 4B manteniendo la capacidad de un modelo de 26B. Se distribuye bajo licencia Apache-2.0.

La version aqui descrita es la cuantizacion GGUF para llama.cpp, que incluye un proyector de vision multimodal (`mmproj`) en BF16 necesario para procesar imagenes. Segun la model card, el modelo logra un barrido unanime en cinco benchmarks de documentos reales sobre 2.244 imagenes, con mejoras de +32,38 puntos en metrica Macro (de 51,97% a 84,35%), incluyendo 93,25% en DocVQA, 91,77% en LaTeX-OCR y 87,85% en PubTabNet.

Es relevante ahora porque combina un modelo MoE de gran tamano con capacidades de vision y OCR de alta precision en un formato GGUF ejecutable en hardware de consumo (24-32 GB de RAM o Apple Silicon), lo que democratiza el parsing de documentos estructurados (facturas, tablas, formulas LaTeX) sin necesidad de infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal vision-language |
| Parametros totales | 25.233.142.046 |
| Parametros activos | ~4B (regimen A4B) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `--ctx-size 8192`) |
| Tipos de cuantizacion | Q4_K_M (16 GB), Q5_K_M (18 GB), proyector de vision BF16 (1,2 GB) |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), proyector mmproj GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts sobre un transformer, con 25.233.142.046 parametros totales y aproximadamente 4B parametros activos por token, lo que reduce el coste computacional de inferencia sin sacrificar la capacidad del modelo completo. Es un modelo multimodal (pipeline image-text-to-text) que integra un proyector de vision (`mmproj`) en BF16 para convertir representaciones visuales en embeddings que el modelo de lenguaje procesa. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La especializacion en parsing de documentos (OCR, tablas, formulas LaTeX) se refleja en los benchmarks reportados sobre documentos reales, pero la informacion disponible no describe el proceso de entrenamiento ni las innovaciones tecnicas concretas (por ejemplo, atencion lineal o decodificacion especulativa). La cuantizacion GGUF esta verificada con `llama-cli` segun el autor.

## Capacidades

- Generacion de texto y razonamiento general en ingles y multilingue.
- Vision multimodal: procesamiento de imagenes mediante el proyector `mmproj`.
- OCR de documentos: extraccion de texto de imagenes de documentos.
- Parsing de documentos estructurados: facturas, recibos y tablas.
- Reconocimiento de formulas LaTeX (LaTeX-OCR, 91,77% reportado).
- Parsing de tablas (PubTabNet, 87,85% reportado).
- Respuesta a preguntas sobre documentos (DocVQA, 93,25% reportado).
- Salida estructurada tipo JSON para extraccion de campos.
- Soporte de conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking, audio: no disponible en la informacion.

## Casos de uso

- Extraccion de datos de facturas: el modelo procesa la imagen de una factura y devuelve lineas de detalle, subtotal, impuestos y total en JSON estricto, tal como muestra el ejemplo de la model card con `--temp 0`.
- Digitalizacion de tablas complejas: conversion de tablas escaneadas a formatos estructurados (HTML, Markdown o JSON) aprovechando el 87,85% en PubTabNet.
- Conversion de formulas matematicas a LaTeX: transcripcion de ecuaciones manuscritas o impresas en documentos academicos con 91,77% de precision reportada.
- Atencion al cliente sobre documentos: respuesta a preguntas sobre el contenido de recibos, polizas o contratos mediante DocVQA (93,25%).
- Procesamiento por lotes en local: ejecucion en estaciones de trabajo con 24-32 GB de RAM o Apple Silicon usando Q4_K_M, sin GPU dedicada, para pipelines de digitalizacion masiva.
- Servidor multimodal self-hosted: despliegue con `llama-server` y `--jinja` para exponer un endpoint compatible con clientes que envian imagenes y texto.
- Automatizacion de back-office: extraccion de campos de documentos contables y su volcado a sistemas ERP mediante salida JSON verificable.

## Benchmarks y rendimiento

Segun la model card, resultados sobre 2.244 imagenes de documentos reales (metrica Macro):

| Benchmark | Resultado |
|---|---|
| DocVQA | 93,25% |
| LaTeX-OCR | 91,77% |
| PubTabNet | 87,85% |
| Macro (global, 5 benchmarks) | 84,35% (desde 51,97%, +32,38 pts) |
| Barrido unanime | 5 de 5 benchmarks |

No se dispone de comparaciones numericas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere ~16 GB; Q5_K_M ~18 GB; el proyector de vision BF16 anade ~1,2 GB.
- GPU recomendadas: no especificadas en la informacion; por tamano, cabe en GPU consumer de 24 GB (RTX 3090, RTX 4090) con Q4_K_M, y en A100/H100 con margen amplio.
- Cabe en consumer GPU: si, con Q4_K_M en GPUs de 24 GB; tambien en Apple Silicon con 24-32 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-mtmd-cli`, `llama-cli`), Ollama (coleccion del autor), y presumiblemente otros backends GGUF; vLLM y TGI no confirmados para esta cuantizacion.
- Latencia y throughput: el autor describe velocidad de "4B-active" en Q4_K_M sobre 24-32 GB de RAM / Apple Silicon; no se publican cifras concretas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismParse (este) | 25,2B totales / ~4B activos | no disponible | OCR y parsing de documentos multimodal | apache-2.0 | GGUF en HF |
| Modelo base Gemma-4-26B-A4B | ~26B / ~4B activos | no disponible | LLM multimodal general | segun Gemma | no disponible |
| Alternativas OCR VLM de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma-4 hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente como en todo LLM; en extraccion de documentos conviene usar temperatura 0 y validacion posterior.
- Limitaciones de contexto o idioma: el contexto maximo no esta documentado; los idiomas declarados son ingles y multilingue, sin lista detallada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Gemma-4.
- Caveat para produccion: la cuantizacion Q4_K_M puede degradar la precision en tablas y formulas complejas frente a BF16; para casos exigentes se recomienda Q5_K_M.
- El modelo es una cuantizacion de terceros (Flintglass Labs), no una version oficial de Google; la verificacion de calidad recae en el autor.
- Requiere el proyector `mmproj` en BF16 para entradas de imagen; sin el, el modelo solo procesa texto.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismParse-GGUF
- Modelo base BF16 y benchmarks completos: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismParse
- Coleccion de cuantizaciones GGUF de Flintglass: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
