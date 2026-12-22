# MstJeon410/mt_slm_doc_parse-4b-general-v1

## Resumen

`MstJeon410/mt_slm_doc_parse-4b-general-v1` es un ajuste fino (fine-tune) de `Qwen/Qwen3.5-4B` orientado a la conversion de imagenes de paginas de documentos en Markdown estructurado. Lo publica el usuario MstJeon410 en Hugging Face con licencia Apache 2.0 y un unico commit (creado y actualizado el 21 de diciembre de 2026, con 4 descargas y 0 likes en el momento de la consulta).

El modelo mantiene la arquitectura del base (etiqueta `qwen3_5`, pipeline `image-text-to-text`, libreria `transformers`) y se distribuye con cuantizacion 4-bit GPTQ (group size 128, simetrica, sin act-order) aplicada a las capas de proyeccion del modelo de lenguaje, mientras que la torre de vision, los embeddings y las normalizaciones permanecen en bf16. El repositorio ocupa 4,1 GB en safetensors.

Su relevancia practica es acotada pero concreta: cubre la tarea de document parsing multimodal (imagen de pagina a Markdown con tablas HTML, ecuaciones LaTeX y tablas de datos de graficos) con un modelo de ~4B parametros cuantizado a 4 bits, lo que permite desplegarlo en GPUs de gama media o consumer con kernels tipo `gptq_marlin` en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta `qwen3_5`), derivada de Qwen/Qwen3.5-4B; torre de vision + modelo de lenguaje con proyecciones cuantizadas |
| Parametros totales | 4B nominales (heredados del base Qwen/Qwen3.5-4B); recuento no verificado en el repo |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit GPTQ (group size 128, simetrica, sin act-order) en capas de proyeccion del LLM; bf16 en torre de vision, embeddings y norms |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 4,1 GB), libreria transformers; compatible con vLLM (kernel `gptq_marlin`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, un modelo multimodal de tipo image-text-to-text con torre de vision y modelo de lenguaje Transformer. El autor no modifica la arquitectura: el propio README indica "Same architecture as the base". La unica intervencion tecnica documentada es la cuantizacion post-entrenamiento 4-bit GPTQ de las capas de proyeccion del LLM (group size 128, simetrica, sin act-order), dejando en bf16 la torre de vision, los embeddings y las normalizaciones. Esta combinacion mixta de precisiones es habitual para preservar la calidad de la percepcion visual y de las capas sensibles mientras se reduce el coste de memoria del decoder.

El ajuste fino se orienta a una tarea especifica: convertir una imagen de pagina de documento en Markdown, incluyendo tablas en HTML, ecuaciones en LaTeX y tablas de datos extraidas de graficos. No se proporcionan en la model card datos sobre numero de tokens de entrenamiento, composicion del dataset, metodo de ajuste (SFT, RLHF, DPO) ni hiperparametros. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de la propia cuantizacion GPTQ.

## Capacidades

- Conversion de imagen de pagina de documento a Markdown estructurado.
- Generacion de tablas en formato HTML a partir de contenido tabular en la imagen.
- Transcripcion de ecuaciones matematicas a LaTeX.
- Extraccion de datos de graficos y su volcado como tablas de datos.
- Razonamiento multimodal imagen-texto (heredado del base Qwen/Qwen3.5-4B).
- Conversacion multimodal (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en vLLM con kernel `gptq_marlin`.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Capacidades especiales adicionales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo recibe la imagen de la pagina y devuelve Markdown con tablas HTML, lo que facilita el posterior parseo de lineas, importes e impuestos en un pipeline de contabilidad. Es adecuado porque la tarea de extraccion tabular es exactamente para la que se ajusto.
- Conversion de articulos cientificos a Markdown: permite pasar paginas con ecuaciones a LaTeX y tablas a HTML, generando una version estructurada lista para indexar en un buscador o en una base de conocimiento.
- Extraccion de datos de graficos en informes: el modelo puede volcar series numericas de graficos a tablas, util en informes financieros o tecnicos donde los datos solo aparecen representados visualmente.
- Pipeline de ingestion documental para RAG: al convertir paginas a Markdown limpio con tablas y formulas preservadas, se mejora la calidad del chunking y de la recuperacion semantica frente a OCR plano.
- Procesamiento de documentacion tecnica y manuales: conversion de paginas con diagramas tabulares y formulas a Markdown para publicacion en wikis o documentacion interna.
- Digitalizacion de formularios y registros historicos: extraccion de tablas escaneadas a HTML para su carga en bases de datos estructuradas.
- Servicio de OCR estructurado en produccion: despliegue en vLLM con `gptq_marlin` para servir peticiones concurrentes de imagen-a-Markdown con un modelo de ~4B cuantizado a 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (ni de document parsing ni del base Qwen/Qwen3.5-4B) y el repositorio no aporta comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 4,1 GB en safetensors con cuantizacion 4-bit GPTQ; en ejecucion hay que sumar el overhead de activaciones, KV cache y la torre de vision en bf16, por lo que se estima un consumo en torno a 5-7 GB para contextos cortos (estimacion propia, no verificada en la model card).
- GPU recomendadas: cualquier GPU con al menos ~8 GB de VRAM para inferencia en 4-bit; para produccion con vLLM y `gptq_marlin`, GPUs Ampere o superiores (A100, H100, L40S, RTX 3090/4090).
- Cabe en consumer GPU: si, previsiblemente en RTX 3060 12 GB, RTX 4070/4080/4090 y GPUs equivalentes con 8 GB o mas; no se confirma en la documentacion.
- Opciones de despliegue: vLLM con kernel `gptq_marlin` (mencionado explicitamente), `transformers` (libreria declarada) y endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MstJeon410/mt_slm_doc_parse-4b-general-v1 | ~4B (4-bit GPTQ) | no disponible | Document parsing multimodal (imagen a Markdown) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Modelo multimodal generalista | no disponible en esta ficha | Hugging Face |
| Otros modelos de document parsing (p. ej. ajustes de Qwen2.5-VL, Donut, Nougat) | variable | no disponible | OCR / parsing de documentos | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre este ajuste y alternativas de la misma categoria; la comparativa se limita a parametros, enfoque y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan analisis de sesgo.
- Riesgo de alucinacion: inherente a los modelos generativos; en tareas de OCR estructurado puede inventar celdas, valores o formulas cuando la imagen es de baja calidad, por lo que conviene validar la salida en produccion.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados; la model card no los documenta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-4B, que no se detalla en esta ficha.
- Caveat de precision: la cuantizacion 4-bit GPTQ puede degradar ligeramente la exactitud en tablas densas y formulas complejas frente a bf16; se recomienda evaluar en el dominio concreto antes de desplegar.
- Madurez del repositorio: 4 descargas y 0 likes, creado y actualizado el mismo dia, sin benchmarks ni dataset de entrenamiento publicados; se trata de un ajuste comunitario de bajo respaldo.
- Recuento de parametros no verificado: la propia ficha de Hugging Face advierte que el recuento de parametros no esta verificado, por lo que el tamano de pesos y la VRAM deben medirse en el entorno real.

## Enlaces

- Hugging Face: https://huggingface.co/MstJeon410/mt_slm_doc_parse-4b-general-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repos o demos) asociados a este modelo.
