# mradermacher/Zenex-extract-9b-GGUF

## Resumen

Zenex-extract-9b-GGUF es la version cuantizada en formato GGUF del modelo Zenex-extract-9b, un modelo de lenguaje de aproximadamente 8.950 millones de parametros desarrollado por el usuario zrypton y especializado en extraccion estructurada de informacion (structured extraction) con salida conforme a esquemas JSON. La cuantizacion ha sido realizada por mradermacher, un conocido publicador de versiones GGUF de modelos open source.

El modelo esta disenado para tareas de extraccion de datos estructurados a partir de texto libre, un caso de uso muy demandado en pipelines de procesamiento documental, ETL y automatizacion de flujos de datos. Su relevancia radica en que ofrece una alternativa de ~9B parametros, con licencia Apache 2.0 y pesos en GGUF, ejecutable en hardware de consumo mediante llama.cpp u Ollama.

Segun los metadatos, el modelo base emplea una arquitectura de la familia Qwen 3.5 (tag `qwen3_5_text`), ha sido ajustado mediante LoRA y fusionado (lora-merged), y esta orientado a un unico idioma: ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (tag `qwen3_5_text`); ajuste LoRA fusionado |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_S, f16 (listados en la model card); el autor menciona que existen quants adicionales (Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS) aunque no aparecen enlazados en la tabla |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizacion); el modelo base se distribuye en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo base Zenex-extract-9b esta construido sobre una arquitectura transformer de la familia Qwen 3.5 (segun el tag `qwen3_5_text`), con aproximadamente 8,95 mil millones de parametros. Ha sido sometido a un ajuste fino con LoRA que posteriormente se fusiono en los pesos (tag `lora-merged`), lo que indica un proceso de adaptacion sobre el modelo preentrenado para especializarlo en extraccion estructurada.

Segun los metadatos de la model card, el ajuste se realizo utilizando el dataset `interfaze-ai/sob`, orientado a tareas de extraccion de informacion estructurada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. El modelo se distribuye en bf16 en su version original y esta etiquetado como compatible con vLLM.

## Capacidades

- Extraccion estructurada de informacion: generacion de salidas conformes a esquemas JSON (`json-schema`) a partir de texto no estructurado.
- Generacion de texto conversacional (tag `conversational`).
- Integracion con pipelines de extraccion de sistemas (tag `system-one-extraction`).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Soporte en ingles como unico idioma declarado.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio o modo thinking.

## Casos de uso

- Extraccion de campos desde documentos: el modelo puede recibir texto libre (contratos, facturas, informes) y devolver un JSON conforme a un esquema predefinido, gracias a su ajuste especifico en structured extraction con json-schema.
- Pipelines ETL y automatizacion de datos: integrable en flujos de ingesta para convertir texto no estructurado en registros estructurados listos para bases de datos, aprovechando su compatibilidad con vLLM y endpoints.
- Procesamiento de formularios y solicitudes: extraccion de entidades y campos clave de formularios en ingles para sistemas de back-office.
- Enriquecimiento de bases de conocimiento: conversion de articulos o notas en ingles a entradas estructuradas con atributos definidos por esquema.
- Clasificacion y etiquetado con salida JSON: uso del modelo para asignar categorias y metadatos en formatos estrictos que facilitan el post-procesado.
- Despliegue en entornos con recursos limitados: al existir cuantizaciones GGUF (Q4_K_S de 5,5 GB), puede ejecutarse en GPU de consumo o incluso CPU mediante llama.cpp u Ollama, lo que lo hace adecuado para prototipos y despliegues en el borde.
- Evaluacion rapida de esquemas de extraccion: util en fase de investigacion para comparar la calidad de extraccion frente a otros modelos de tamano similar antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la cuantizacion Q4_K_S ocupa 5,5 GB en disco, por lo que se estima un uso de VRAM en torno a 6-8 GB segun el contexto y el backend; la version f16 ocupa 18,0 GB y requiere aproximadamente 20 GB de VRAM.
- GPU recomendadas: para f16, GPU de clase A100/H100 o RTX 4090 (24 GB); para Q4_K_S, GPU de consumo como RTX 3060 12 GB, RTX 4070 o superiores.
- Cabe en GPU de consumo: si, con la cuantizacion Q4_K_S en tarjetas de 8-12 GB; la version f16 no cabe en GPU de consumo de gama media.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (el modelo base esta etiquetado como compatible con vLLM), y otros backends que soporten GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zenex-extract-9b-GGUF | ~8,95B | No disponible | Extraccion estructurada / JSON | Apache 2.0 | GGUF en Hugging Face |
| Modelos Qwen 3.5 de ~9B | ~9B (segun familia) | No disponible | Proposito general | No disponible en esta ficha | Hugging Face |
| Otros modelos de extraccion estructurada de ~7-9B | No disponible | No disponible | Structured extraction | Variable | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas. Los modelos comparables mas directos serian otras variantes de la familia Qwen 3.5 de tamano similar y modelos especializados en extraccion JSON de ~7-9B parametros, pero no se aportan cifras de rendimiento ni de contexto para ninguno de ellos.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte para ingles (`en`); su rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: no se especifica la longitud de contexto, lo que impide planificar documentos largos sin validacion previa.
- Alucinacion: como todo modelo de ~9B, existe riesgo de generar campos o valores inventados en extracciones; se recomienda validar la salida contra el esquema JSON en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de entrenamiento (`interfaze-ai/sob`).
- Cuantizaciones: la model card solo enlaza Q4_K_S y f16; el resto de quants mencionados en los comentarios pueden no estar disponibles o estar pendientes de publicacion. Los quants ponderados/imatrix no estaban disponibles en el momento de la publicacion.
- Reputacion y adopcion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor del modelo base (zrypton) no dispone de informacion adicional verificable en la ficha; se recomienda evaluar con datos propios antes de adoptarlo en produccion.
- Sin datos de benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Hugging Face (repo GGUF): https://huggingface.co/mradermacher/Zenex-extract-9b-GGUF
- Modelo base: https://huggingface.co/zrypton/Zenex-extract-9b
- Pagina de resumen del autor de la cuantizacion: https://hf.tst.eu/model#Zenex-extract-9b-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset de entrenamiento: interfaze-ai/sob (referenciado en los metadatos; no se proporciona URL directa)
