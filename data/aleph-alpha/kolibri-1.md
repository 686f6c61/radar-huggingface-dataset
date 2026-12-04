# Aleph-Alpha/Kolibri-1

## Resumen

Kolibri-1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Aleph Alpha Research GmbH, publicado bajo licencia Apache 2.0. Se trata de la variante cuantizada en FP8 del modelo Bienenelfe-1, del que hereda arquitectura y capacidades. Con 78.100 millones de parametros totales y solo 3.460 millones activos por token, el modelo esta disenado para ofrecer un rendimiento alto en aleman e ingles a un coste de inferencia bajo, manteniendo la capacidad de un modelo mucho mayor.

El modelo incorpora un modo de razonamiento explicito y soporte de tool calling, y esta optimizado tanto para contextos largos como para eficiencia en el servicio. Su ventana de contexto nativa es de 262.144 tokens, aunque la codificacion posicional aplicada unicamente en las capas de ventana deslizante permite extenderla, en principio, a longitudes arbitrarias; se ha validado calidad y eficiencia hasta 1.048.576 tokens. La precision FP8 con cuantizacion por bloques de 128x128 reduce el peso del modelo a unos 78 GB, lo que lo hace desplegable en configuraciones de una o dos GPU de gama alta.

La relevancia de Kolibri-1 radica en su enfoque deliberado en solo dos idiomas (aleman e ingles) como eleccion de profundidad frente a amplitud, junto con un tokenizador adaptado a la estructura morfologica del aleman. Aleph Alpha es firmante del Codigo de Practica GPAI de la UE, lo que anade un marco de gobernanza relevante para despliegues en el espacio regulatorio europeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 50 capas con atencion 4:1 SWA:GQA, 384 expertos por capa (1 compartido, 6 enrutados) |
| Parametros totales | 78.103.074.560 (78B) |
| Parametros activos | 3.457.573.120 (3,46B) por token |
| Longitud de contexto | 1.048.576 tokens validados; nativa 262.144; recomendado <=262.144 |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) con bloques 128x128 y activaciones cuantizadas dinamicamente; embeddings, LM head, normas y router MoE en bfloat16 |
| Idiomas soportados | Aleman e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Aleph-Alpha/Bienenelfe-1-BF16 |
| Fecha de publicacion | 3 de octubre de 2026 |
| Knowledge cutoff | 18 de junio de 2026 (EN y DE) |
| Modo razonamiento | Si |
| Tool calling | Si |

## Arquitectura y entrenamiento

Kolibri-1 es un transformer MoE de 50 capas que combina atencion de ventana deslizante (SWA) y atencion con consultas agrupadas (GQA) en una proporcion 4:1. Cada capa contiene 384 expertos, de los cuales uno es compartido y seis se enrutan por token, lo que resulta en 3,46B parametros activos sobre un total de 78B. El entrenamiento empleo Muon y Exact Quantile Balancing. La codificacion posicional se aplica unicamente en las capas de ventana deslizante, lo que permite extender el contexto sin escalado posicional.

El preentrenamiento se realizo sobre 20 billones (20T) de tokens de un corpus bilingue filtrado (aproximadamente 62,5% ingles, 23,9% aleman y 13,6% codigo), combinando datos web curados, reescrituras y traducciones sinteticas y fuentes de alta calidad. Posteriormente se realizo un mid-training de 3,44T tokens y una fase final de extension de contexto de 201B tokens. El post-entrenamiento incluyo SFT con datos bilingues filtrados (open source y sinteticos) y RL sobre un conjunto amplio de entornos que cubren razonamiento, uso agentico y seguimiento de instrucciones. El computo de preentrenamiento se ejecuto sobre 768 NVIDIA B200 durante 21 dias (392k GPUh), con un total de 6,4e23 FLOPs.

## Capacidades

- Generacion de texto y razonamiento multi-paso en aleman e ingles.
- Modo de razonamiento explicito (etiquetas think) activable.
- Tool calling y function calling para integracion en pipelines y orquestadores.
- Razonamiento agentico multi-paso con validacion de resultados por el sistema llamante.
- Generacion y asistencia de codigo (aproximadamente 13,6% del corpus de preentrenamiento).
- Extraccion estructurada de informacion y salidas estructuradas.
- Retrieval-augmented generation (RAG) sobre documentacion propia.
- Procesamiento de documentos largos gracias a su ventana de contexto extendida.
- Capacidades multilingues limitadas a aleman e ingles (eleccion deliberada de profundidad sobre amplitud).
- Tokenizador adaptado a la estructura de palabras del aleman.

## Casos de uso

- Asistentes conversacionales en aleman e ingles: el modelo gestiona conversaciones multi-turno con contexto largo (hasta 262.144 tokens recomendados) y mantiene coherencia en intercambios extensos, adecuado para atencion al cliente y asistencia interna.
- Procesamiento de documentos largos: analisis de contratos, informes o expedientes completos en una sola pasada gracias a la ventana de contexto extendida y a la atencion hibrida SWA/GQA que reduce el coste por token.
- RAG sobre material propio de una organizacion: el modelo responde preguntas sobre corpus internos combinando recuperacion y generacion, con salidas estructuradas y citables.
- Orquestacion agentica y tool calling: integracion en capas de orquestacion que llaman APIs, ejecutan codigo o lanzan busquedas, con validacion de resultados por parte del sistema llamante.
- Asistencia a la programacion: generacion y revision de codigo en entornos de desarrollo, con soporte de razonamiento explicito para tareas de depuracion compleja.
- Extraccion estructurada de informacion: conversion de texto no estructurado (correos, formularios, articulos) en JSON u otros formatos validables, aprovechando el modo de razonamiento y el tool calling.
- Sistemas de soporte a la decision: el modelo actua en el lado advisory, presentando evidencia y opciones de borrador para que un humano decida, sin ser el componente decisorio.
- Herramientas internas de conocimiento e investigacion: busqueda y sintesis sobre documentacion corporativa en aleman e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Huella de memoria del modelo: aproximadamente 78 GB en pesos FP8.
- Minimo: 2x A100 80 GB, 2x H100 SXM5, 1x H200, 1x B200 o 1x B300.
- Recomendado: 2x H100 SXM5, 2x H200, 1x B200 o 1x B300.
- No cabe en GPU de consumo convencionales (RTX 4090, 24 GB) en precision FP8 completa; requeriria cuantizaciones adicionales no documentadas en la informacion disponible.
- Opciones de despliegue: transformers (libreria indicada); endpoints compatibles segun tags. No se detallan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. La arquitectura MoE con 3,46B parametros activos y la atencion 4:1 SWA:GQA estan disenadas para reducir el coste computacional por token.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. Se indica a continuacion una comparativa estructural basica con el modelo del que deriva:

| Modelo | Parametros totales | Parametros activos | Contexto | Precision | Licencia |
|---|---|---|---|---|---|
| Kolibri-1 | 78B | 3,46B | 1.048.576 (validado) | FP8 | Apache 2.0 |
| Bienenelfe-1-BF16 | 78B | 3,46B | 1.048.576 (validado) | BF16 | Apache 2.0 |

No disponible para otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre datos web curados y sinteticos, puede heredar sesgos presentes en esas fuentes.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido facticamente incorrecto, especialmente en tareas de conocimiento implicito.
- Limitaciones de idioma: solo aleman e ingles; no se garantiza calidad en otros idiomas.
- Limitaciones de contexto: aunque se valida hasta 1.048.576 tokens, se recomienda no superar 262.144 tokens para eficiencia de servicio y tareas complejas.
- Restricciones de licencia: Apache 2.0 permite uso comercial; Aleph Alpha es firmante del Codigo de Practica GPAI de la UE, lo que puede implicar obligaciones de gobernanza en despliegues europeos.
- Uso previsto: integracion en sistemas con revision humana; no disenado para operacion autonoma sin supervision ni como componente decisorio en sistemas de soporte a la decision.
- Coste de memoria: aunque solo se activan 3,46B parametros por token, el modelo completo (78 GB en FP8) debe residir en memoria, lo que limita el despliegue a GPU de gama alta.
- Fecha de corte de conocimiento: 18 de junio de 2026; informacion posterior solo accesible mediante tool use.

## Enlaces

- Hugging Face: https://huggingface.co/Aleph-Alpha/Kolibri-1
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1-BF16
- Tech report (arXiv): https://arxiv.org/pdf/2610.31945
- Tech blog: https://aleph-alpha.com/en/blog/bienenelfe-has-landed-a-sovereign-open-weight-model/
- Codigo de Practica GPAI de la UE: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Referencias adicionales en tags: arxiv:2512.11614, arxiv:2601.17858
